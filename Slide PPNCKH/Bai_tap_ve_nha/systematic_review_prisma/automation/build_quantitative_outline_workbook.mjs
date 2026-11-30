import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import fs from "node:fs/promises";
import os from "node:os";
import path from "node:path";
import { createRequire } from "node:module";

const require = createRequire(path.join(process.env.HK261_NODE_MODULES, "package.json"));
const { Workbook, SpreadsheetFile } = require("@oai/artifact-tool");
const JSZip = require("jszip");

const [sourceArg, outputArg, previewDir] = process.argv.slice(2);
assert(sourceArg && outputArg, "Usage: node <script> <outline.md> <workbook.xlsx> [preview-dir]");
const source = path.resolve(sourceArg);
const output = path.resolve(outputArg);
const base = path.dirname(source);
const root = execFileSync("git", ["rev-parse", "--show-toplevel"], { cwd: base, encoding: "utf8" }).trim();
const tracked = new Set(execFileSync("git", ["ls-files", "-z"], { cwd: root, encoding: "utf8" }).split("\0"));
const lines = (await fs.readFile(source, "utf8")).split(/\r?\n/);
const markdownLinks = /\[([^\]]+)\]\(<([^>]+)>\)/g;

const primary = ["", "01 PRISMA", "02 Phê duyệt", "03 Phân loại", "04 RQ5", "05 Appraisal", "06 Nghiên cứu", "07 Kết quả RQ5", "08 Ma trận", "09 Truy vết"];
const appendix = {
  "9.1": "09a Quyết định ưu tiên", "9.2": "09b S2 toàn văn", "9.3": "09c Đối chiếu R1–R2",
  "9.4": "09d Tiêu đề–tóm tắt", "9.5": "09e Sổ số đo bổ sung", "9.6": "09f Sổ nguồn",
  "9.7": "09g Kỹ thuật", "9.8": "09h Thiết lập",
};

function cells(line) {
  return line.trim().slice(1, -1).split(/(?<!\\)\|/).map((part) => part.trim());
}
function display(text) {
  return text.replaceAll("&#124;", "|").replaceAll("\\|", "|");
}

const tables = [];
const notes = [];
const evidence = [];
let section = 0;
let subsection = "";
let heading = "";
let seenCoverage = false;
let seenAppraisal = false;
for (let i = 0; i < lines.length; i++) {
  const line = lines[i];
  const top = /^## (\d+)\./.exec(line);
  if (top) {
    section = Number(top[1]);
    subsection = "";
    heading = line.slice(3);
  } else if (line.startsWith("### ")) {
    heading = line.slice(4);
    subsection = /^9\.\d+/.exec(heading)?.[0] ?? "";
  }

  const group = subsection || String(section);
  const matches = [...line.matchAll(markdownLinks)];
  for (const [, label, target] of matches) {
    const absolute = path.resolve(base, decodeURIComponent(target));
    assert(tracked.has(path.relative(root, absolute)), "Untracked evidence: " + target);
    evidence.push({ group, heading, line: i + 1, label, target, absolute });
  }
  if (/^\|[\s:|\-]+\|$/.test(lines[i + 1] ?? "") && line.startsWith("|")) {
    const headers = cells(line);
    let sheet = appendix[subsection] ?? primary[section];
    if (section === 6 && seenCoverage) sheet = "06b Bao phủ";
    if (section === 8 && seenAppraisal) sheet = "08b 460 đánh giá";
    seenCoverage ||= section === 6;
    seenAppraisal ||= section === 8;
    tables.push({ section, group, heading, sheet, headers, line: i + 1, rows: [] });
    i++;
  } else if (line.startsWith("|")) {
    const table = tables.at(-1);
    const data = cells(line);
    assert.equal(data.length, table.headers.length, "Columns at line " + (i + 1));
    table.rows.push({ data, line: i + 1 });
  } else if (line.trim()) {
    notes.push([group, i + 1, heading || "Mở đầu", line]);
  }
}

assert.equal(tables.length, 38);
assert.equal(evidence.length, 61);
assert.equal(new Set(evidence.map(({ absolute }) => absolute)).size, 36);
const outcomeTables = tables.filter(({ section }) => section === 7);
assert.deepEqual(outcomeTables.map(({ rows }) => rows.length), [51, 46, 3, 3, 2]);
assert(outcomeTables.every(({ headers }) => JSON.stringify(headers) === JSON.stringify(outcomeTables[0].headers)));

const book = Workbook.create();
const sheets = new Map();
const allLinks = new Map();
let nextTable = 1;

function sheet(name) {
  if (!sheets.has(name)) {
    const ws = book.worksheets.add(name);
    ws.showGridLines = false;
    ws.freezePanes.freezeRows(4);
    const title = ws.getRange("A1:C1");
    title.merge();
    title.format.fill = "#142E40";
    title.format.rowHeight = 32;
    ws.getCell(0, 0).values = [[name]];
    title.format.font = { name: "Aptos", size: 16, bold: true, color: "#FFFFFF" };
    sheets.set(name, { ws, row: 2, widths: [] });
    allLinks.set(name, []);
  }
  return sheets.get(name);
}

function link(name, row, col, target, external = false) {
  const addr = sheet(name).ws.getCell(row, col);
  addr.format.font.color = "#126580";
  allLinks.get(name).push({ row, col, target, external });
}
function relativeLink(absolute) {
  return path.relative(path.dirname(output), absolute).split(path.sep)
    .map((segment) => encodeURIComponent(segment)).join("/");
}
function toValue(text, header) {
  if (header === "Phiên bản truy vấn") return { value: text };
  if (/^\d{4}-\d{2}-\d{2}$/.test(text) && /Ngày/.test(header)) {
    const days = Date.parse(text + "T00:00:00Z") / 86_400_000 + 25569;
    return { value: days, format: "yyyy-mm-dd" };
  }
  // The measurement ledgers use English thousands separators. The Vietnamese
  // summary tables use a comma as a decimal separator only for percentages.
  if (/^-?[1-9]\d{0,2}(?:,\d{3})+$/.test(text)) {
    const digits = text.replaceAll(",", "");
    if (digits.replace("-", "").length > 15) return { value: text };
    return { value: Number(digits), format: "#,##0" };
  }
  if (text.includes(",") && !text.endsWith("%")) return { value: text };
  const numeric = /^(-?(?:0|[1-9]\d*)(?:[.,]\d+)?)(%)?$/.exec(text);
  if (!numeric || numeric[1].replace(/[^\d]/g, "").length > 15) return { value: text };
  const number = numeric[1].replace(",", ".");
  const places = number.split(".")[1]?.length ?? 0;
  const format = "0" + (places ? "." + "0".repeat(places) : "") + (numeric[2] ?? "");
  return { value: Number(numeric[2] ? number + "e-2" : number), format };
}

function table(name, title, headers, rows, options = {}) {
  const entry = sheet(name);
  const { ws, widths } = entry;
  const start = entry.row + 1;
  const label = ws.getRangeByIndexes(entry.row, 0, 1, Math.min(headers.length, 4));
  label.merge();
  label.format.fill = "#DCEEF0";
  label.format.font = { name: "Aptos", size: 11, bold: true, color: "#142E40" };
  label.format.wrapText = true;
  label.format.verticalAlignment = "center";
  label.format.rowHeight = 32;
  ws.getCell(entry.row, 0).values = [[title]];
  const block = ws.getRangeByIndexes(start, 0, rows.length + 1, headers.length);
  const values = rows.map((row) => row.map((cell, col) =>
    options.typed && typeof cell === "string" ? toValue(cell, headers[col]) : { value: cell }));
  block.setNumberFormat([headers.map(() => "@"), ...values.map((row) =>
    row.map(({ value, format }) => format ?? (typeof value === "number" ? "0" : "@")))]);
  block.values = [headers, ...values.map((row) => row.map(({ value }) => value))];
  block.format.font = { name: "Aptos", size: 11, color: "#17344A" };
  block.format.verticalAlignment = "center";
  block.format.wrapText = true;
  const excelTable = ws.tables.add(block, true, "HK261_" + nextTable++);
  excelTable.style = "TableStyleMedium2";
  excelTable.showFilterButton = true;
  const headerStyle = ws.getRangeByIndexes(start, 0, 1, headers.length).format;
  headerStyle.fill = "#19546A";
  headerStyle.font = { name: "Aptos", size: 11, color: "#FFFFFF", bold: true };
  headerStyle.rowHeight = 32;

  const localWidths = headers.map((header, col) => {
    const lengths = rows.map((row) => String(row[col] ?? "").length).sort((a, b) => a - b);
    const typical = lengths[Math.floor(lengths.length * 0.85)] ?? 12;
    const min = Math.min(26, Math.max(13, header.length + 4));
    const width = options.widths?.[col] ?? Math.max(min, Math.min(53, typical + 4));
    widths[col] = Math.max(widths[col] ?? 0, width);
    return width;
  });
  for (const [index, row] of values.entries()) {
    const y = start + 1 + index;
    const wrapped = Math.max(...row.map(({ value }, col) => Math.ceil(String(value ?? "").length / (localWidths[col] * 0.88))));
    ws.getRangeByIndexes(y, 0, 1, 1).format.rowHeight = Math.min(280, Math.max(21, wrapped * 15 + 5));
  }
  entry.row = start + rows.length + 3;
  return { headerRow: start, firstRow: start + 1 };
}

const indexName = "Mục lục";
const notesName = "Ghi chú gốc";
const evidenceName = "Minh chứng";
sheet(indexName);

const sourceRows = evidence.map(({ group, heading, line, label, target }) => [group, heading, line, label, target]);
const firstEvidenceRow = new Map();
const records = [];
for (const sourceTable of tables) {
  if (sourceTable.section !== 7) {
    records.push(sourceTable);
    continue;
  }
  if (sourceTable !== outcomeTables[0]) continue;
  records.push({
    ...sourceTable, heading: "Sổ 105 dòng kết quả",
    headers: ["Trạng thái", ...sourceTable.headers],
    rows: outcomeTables.flatMap(({ heading, rows }) => rows.map(({ data, line }) => ({
      data: [heading.split(" · ")[0], ...data], line,
    }))),
  });
}

for (const { sheet: name } of records) sheet(name);
sheet(notesName);
sheet(evidenceName);

const evidencePosition = table(evidenceName, "Liên kết minh chứng từ dàn ý",
  ["Mục", "Phần trong dàn ý", "Dòng dàn ý", "Mở tệp", "Đường dẫn tương đối"], sourceRows,
  { widths: [13, 46, 14, 36, 68] });
for (const [i, entry] of evidence.entries()) {
  const y = evidencePosition.firstRow + i;
  if (!firstEvidenceRow.has(entry.group)) firstEvidenceRow.set(entry.group, y);
  link(evidenceName, y, 3, relativeLink(entry.absolute), true);
}
table(notesName, "Ghi chú, mẫu số và giới hạn theo dòng gốc",
  ["Mục", "Dòng dàn ý", "Phần trong dàn ý", "Văn bản gốc"], notes, { widths: [13, 14, 43, 120] });

const location = (name, row = 0) => "'" + name.replaceAll("'", "''") + "'!A" + (row + 1);
const reportId = /^R\d{4}$/;
for (const record of records) {
  const { section, group, sheet: name, heading, headers, rows, line } = record;
  const originalReportCol = headers.findIndex((header) => header === "Báo cáo" || header === "Mã");
  const groupEvidenceRow = firstEvidenceRow.get(group) ?? firstEvidenceRow.get(group === "9.7" ? "9.8" : "");
  const title = ({ 18: "Lượt truy vấn", 29: "Độ bao phủ theo nguồn", 39: "Luồng PRISMA", 57: "Lý do loại",
    74: "Quyết định ghi riêng", 87: "Ma trận trạng thái R1–R2", 102: "Năm và loại ấn phẩm",
    176: "Bảng chéo cơ chế và cấu trúc", 185: "Bảng chéo cơ chế và môi trường",
    215: "Dòng số theo miền", 226: "Bao phủ theo cơ chế" })[line] ?? heading;
  const pos = table(name, title, [...headers, "Dòng dàn ý", "Minh chứng"], rows.map(({ data, line }) =>
    [...data.map((cell) => display(cell.replace(markdownLinks, "$1"))), line,
      groupEvidenceRow !== undefined ? "Nguồn theo mục" : "Ghi chú gốc"]), { typed: true });
  for (const [i, { data }] of rows.entries()) {
    const y = pos.firstRow + i;
    link(name, y, headers.length + 1, groupEvidenceRow !== undefined ? location(evidenceName, groupEvidenceRow) : location(notesName));
    for (const [col, raw] of data.entries()) {
      const match = [...raw.matchAll(markdownLinks)][0];
      if (match) link(name, y, col, relativeLink(path.resolve(base, decodeURIComponent(match[2]))), true);
      if (headers[col] === "DOI" && /^10\.\d{4,}\//.test(raw)) link(name, y, col, "https://doi.org/" + encodeURI(raw), true);
    }
    const id = data[originalReportCol];
    if (section !== 9 || !["9.3", "9.4"].includes(group)) {
      if (reportId.test(id ?? "")) {
        const pdf = path.resolve(base, "../../fulltext_retrieval/pdf", id + ".pdf");
        if (tracked.has(path.relative(root, pdf))) link(name, y, originalReportCol, relativeLink(pdf), true);
      }
    }
  }
}

const indexRows = [...sheets.keys()].slice(1).map((name) => {
  const entries = records.filter(({ sheet }) => sheet === name);
  const description = new Set(entries.map(({ heading }) => heading));
  return [name, entries.length || 1, entries.reduce((count, { rows }) => count + rows.length, 0)
    || (name === notesName ? notes.length : evidence.length), [...description].join(" · ")
    || (name === notesName ? "Giữ toàn văn các ghi chú, giới hạn và mẫu số ngoài bảng." : "Liên kết gốc trong dàn ý, theo thứ tự xuất hiện.")];
});
const index = table(indexName, "Tra cứu HK261 · Dàn ý IEEE 8c0d001",
  ["Mở trang", "Số bảng Excel", "Số dòng dữ liệu", "Nội dung"], indexRows, { widths: [34, 16, 19, 80] });
for (const [i, [name]] of indexRows.entries()) link(indexName, index.firstRow + i, 0, location(name));
const indexNotes = [
  ["Mở dàn ý Markdown", "Nguồn của tệp Excel. Có thể dùng số dòng trong mỗi bảng để đối chiếu."],
  ["Lọc dữ liệu", "Dùng nút lọc trên đầu mỗi bảng. Mục lục, mã báo cáo, DOI và cột Minh chứng có liên kết bấm được khi có đích."],
  ["Giá trị và mẫu số", "Một số đo đơn lưu dạng số. Chuỗi nhiều giá trị, khoảng, tỷ số và dấu xấp xỉ giữ nguyên. Mẫu số nằm trong cột điều kiện, tiêu đề hoặc Ghi chú gốc."],
  ["Vị trí tệp", "Mở Excel từ thư mục này trong bản sao repo để các liên kết tương đối tìm được minh chứng. Liên kết mã báo cáo mở bản PDF đang lưu trong repo."],
];
const indexSheet = sheet(indexName);
for (const [i, [label, instruction]] of indexNotes.entries()) {
  const y = indexSheet.row + i;
  indexSheet.ws.getCell(y, 0).values = [[label]];
  const description = indexSheet.ws.getRangeByIndexes(y, 1, 1, 3);
  description.merge();
  description.format.wrapText = true;
  description.format.verticalAlignment = "center";
  description.format.rowHeight = 34;
  indexSheet.ws.getCell(y, 1).values = [[instruction]];
}
link(indexName, indexSheet.row, 0, relativeLink(source), true);

for (const { ws, widths } of sheets.values()) {
  for (const [i, width] of widths.entries()) ws.getCell(0, i).format.columnWidth = width;
}
book.recalculate();
const inspection = await book.inspect({ kind: "table", range: "'01 PRISMA'!A29:D35", tableMaxRows: 7, tableMaxCols: 4 });
const prismaRows = JSON.parse(inspection.ndjson).values;
for (const [label, count] of [["Loại toàn văn", 90], ["Chờ phân loại", 0], ["Báo cáo đưa vào", 46]]) {
  assert(prismaRows.some(([name, value]) => name === label && value === count), label);
}
if (previewDir) {
  await fs.mkdir(previewDir, { recursive: true });
  for (const [i, [name, { widths }]] of [...sheets].entries()) {
    const maxCol = Math.min(widths.length, 4);
    const preview = await book.render({ sheetName: name, range: "A1:" + String.fromCharCode(64 + maxCol) + "8", scale: 0.8 });
    await fs.writeFile(path.join(previewDir, String(i + 1).padStart(2, "0") + ".png"), new Uint8Array(await preview.arrayBuffer()));
  }
}

const scratch = await fs.mkdtemp(path.join(os.tmpdir(), "hk261-workbook-"));
let zip;
try {
  const archive = await SpreadsheetFile.exportXlsx(book);
  const intermediate = path.join(scratch, "workbook.xlsx");
  await archive.save(intermediate);
  zip = await JSZip.loadAsync(await fs.readFile(intermediate));
} finally {
  await fs.rm(scratch, { recursive: true, force: true });
}
const xmlEscape = (text) => text.replaceAll("&", "&amp;").replaceAll('"', "&quot;").replaceAll("<", "&lt;").replaceAll(">", "&gt;").replaceAll("'", "&apos;");
const NS_REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships";
const NS_PACK = "http://schemas.openxmlformats.org/package/2006/relationships";
function columnName(index) {
  let label = "";
  for (let n = index + 1; n > 0; n = Math.floor((n - 1) / 26)) label = String.fromCharCode(65 + (n - 1) % 26) + label;
  return label;
}

// Artifact Tool authors the workbook. Add native hyperlink relationships for
// portable paths and worksheet locations that its worksheet API cannot set.
for (const [i, [name, links]] of [...allLinks].entries()) {
  if (!links.length) continue;
  const member = "xl/worksheets/sheet" + (i + 1) + ".xml";
  const xml = await zip.file(member).async("string");
  const prefix = /<([a-zA-Z0-9]+:)worksheet\b/.exec(xml)?.[1] ?? "";
  const refs = new Set();
  const relationships = [];
  const tags = links.map(({ row, col, target, external }) => {
    const ref = columnName(col) + (row + 1);
    assert(!refs.has(ref), name + " " + ref);
    refs.add(ref);
    if (!external) return '<' + prefix + 'hyperlink ref="' + ref + '" location="' + xmlEscape(target) + '"/>';
    const id = "rIdHK261Link" + (relationships.length + 1);
    relationships.push('<Relationship Id="' + id + '" Type="' + NS_REL + '/hyperlink" Target="' + xmlEscape(target) + '" TargetMode="External"/>');
    return '<' + prefix + 'hyperlink ref="' + ref + '" r:id="' + id + '"/>';
  });
  assert(!xml.includes("<" + prefix + "hyperlinks"), name);
  const before = /<(?:[a-zA-Z0-9]+:)?(?:printOptions|pageMargins|pageSetup|headerFooter|rowBreaks|colBreaks|customProperties|cellWatches|ignoredErrors|smartTags|drawing|legacyDrawing|picture|oleObjects|controls|webPublishItems|tableParts|extLst)(?=[\s/>])|<\/(?:[a-zA-Z0-9]+:)?worksheet>/;
  const insert = xml.search(before);
  assert(insert >= 0, name);
  zip.file(member, xml.slice(0, insert) + '<' + prefix + 'hyperlinks xmlns:r="' + NS_REL + '">' + tags.join("") + "</" + prefix + "hyperlinks>" + xml.slice(insert));
  if (!relationships.length) continue;
  const relMember = member.replace(/\/([^/]+)$/, "/_rels/$1.rels");
  const existing = zip.file(relMember);
  const rels = existing ? await existing.async("string") : '<Relationships xmlns="' + NS_PACK + '"></Relationships>';
  assert(rels.includes("</Relationships>"), name);
  zip.file(relMember, rels.replace("</Relationships>", relationships.join("") + "</Relationships>"));
}

await fs.writeFile(output, await zip.generateAsync({ type: "nodebuffer", compression: "DEFLATE" }));
console.log(JSON.stringify({
  sourceTables: tables.length,
  sourceRows: tables.reduce((n, item) => n + item.rows.length, 0),
  notes: notes.length,
  evidence: evidence.length,
  sheets: sheets.size,
  links: [...allLinks.values()].reduce((n, list) => n + list.length, 0),
}));
