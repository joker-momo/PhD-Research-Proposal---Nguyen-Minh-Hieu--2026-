"""Compare the exported workbook with every table cell and locator in the outline."""

from collections import Counter
from datetime import datetime
from decimal import Decimal
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote

from openpyxl import load_workbook
from openpyxl.utils.cell import range_boundaries


LINK = re.compile(r"\[([^\]]+)\]\(<([^>]+)>\)")
DATA = re.compile(r"^\|.*\|$")
DIVIDER = re.compile(r"^\|[\s:|\-]+\|$")
NUMBER = re.compile(r"(-?(?:0|[1-9]\d*)(?:[.,]\d+)?)(%)?")


def fields(line):
    return [cell.strip() for cell in re.split(r"(?<!\\)\|", line[1:-1])]


def source_content(source):
    words = source.read_text(encoding="utf-8").splitlines()
    headers, rows, notes, links = {}, {}, {}, []
    for index, line in enumerate(words):
        if not line.strip() or DIVIDER.fullmatch(line):
            continue
        n = index + 1
        links.extend((n, label, target) for label, target in LINK.findall(line))
        if DATA.fullmatch(line):
            if index + 1 < len(words) and DIVIDER.fullmatch(words[index + 1]):
                current = fields(line)
                headers[n] = current
            else:
                rows[n] = current, fields(line)
        else:
            notes[n] = line
    return headers, rows, notes, links


def compare_cell(cell, header, raw):
    visible = LINK.sub(r"\1", raw).replace("&#124;", "|").replace(r"\|", "|")
    number = NUMBER.fullmatch(raw)
    if not visible:
        assert cell.value in (None, ""), (cell.coordinate, cell.value)
    elif raw in {"11,824", "18,665"}:
        assert cell.value == int(raw.replace(",", "")) and cell.number_format == "#,##0", (raw, cell.value)
    elif isinstance(cell.value, datetime):
        assert "Ngày" in header and cell.value.date().isoformat() == raw, (header, raw)
    elif cell.data_type == "n":
        assert number and header != "Phiên bản truy vấn", (header, raw, cell.value)
        value = Decimal(number[1].replace(",", "."))
        if number[2]:
            value /= 100
            assert cell.number_format.endswith("%"), cell.coordinate
        precision = len(re.split(r"[.,]", number[1])[1]) if re.search(r"[.,]", number[1]) else 0
        if precision:
            fmt = "0." + "0" * precision + ("%" if number[2] else "")
            assert cell.number_format == fmt, (raw, cell.number_format, fmt)
        assert Decimal(str(cell.value)) == value, (raw, cell.value)
    else:
        assert cell.value == visible and cell.data_type != "f", (header, raw, cell.value)


def verify(source, workbook):
    headers, original_rows, original_notes, original_links = source_content(source)
    assert len(headers) == 38 and len(original_links) == 61
    book = load_workbook(workbook, data_only=False)
    root = Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], cwd=source.parent, text=True).strip())
    tracked = set(subprocess.check_output(["git", "ls-files", "-z"], cwd=root, text=True).split("\0"))
    actual_rows = {}
    actual_notes = {}
    actual_links = []
    native_links = Counter()
    filter_count = 0
    represented_headers = set()
    for ws in book.worksheets:
        assert ws.freeze_panes == "A5", ws.title
        for table in ws.tables.values():
            assert table.autoFilter is not None and table.autoFilter.ref == table.ref, table.name
            filter_count += 1
            left, top, right, bottom = range_boundaries(table.ref)
            keys = [ws.cell(top, col).value for col in range(left, right + 1)]
            for y in range(top + 1, bottom + 1):
                row = list(ws[y][left - 1:right])
                for cell in row:
                    assert cell.data_type != "f", (ws.title, cell.coordinate)
                    link = cell.hyperlink
                    if not link:
                        continue
                    if link.location:
                        match = re.fullmatch(r"'([^']+)'!A(\d+)", link.location)
                        assert match and match[1] in book.sheetnames, link.location
                        assert book[match[1]][f"A{match[2]}"].value is not None, link.location
                        native_links["internal"] += 1
                    elif link.target.startswith("https://doi.org/"):
                        assert unquote(link.target.removeprefix("https://doi.org/")) == cell.value
                        native_links["doi"] += 1
                    else:
                        target = (workbook.parent / unquote(link.target)).resolve()
                        assert target.is_file(), link.target
                        assert str(target.relative_to(root)) in tracked, link.target
                        if re.fullmatch(r"R\d{4}", str(cell.value)):
                            assert target.stem == cell.value and target.suffix == ".pdf"
                            native_links["report_pdf"] += 1
                        else:
                            native_links["local"] += 1
                if "Dòng dàn ý" not in keys:
                    continue
                n = row[keys.index("Dòng dàn ý")].value
                if ws.title == "Ghi chú gốc":
                    actual_notes[n] = row[3].value
                elif ws.title == "Minh chứng":
                    target = (workbook.parent / unquote(row[3].hyperlink.target)).resolve()
                    assert target == (source.parent / unquote(row[4].value)).resolve(), n
                    actual_links.append((n, row[3].value, row[4].value))
                else:
                    assert n not in actual_rows, n
                    actual_rows[n] = row
                    original_headers, original_values = original_rows[n]
                    start = int(keys[0] == "Trạng thái")
                    assert keys[start:-2] == original_headers, (ws.title, n)
                    represented_headers.add(tuple(original_headers))
                    for cell, header, raw in zip(row[start:-2], original_headers, original_values, strict=True):
                        compare_cell(cell, header, raw)

    assert actual_rows.keys() == original_rows.keys()
    assert actual_notes == original_notes
    assert actual_links == original_links
    assert filter_count == 37 and len(book.worksheets) == 21
    index_source = next(cell.hyperlink for cell in book["Mục lục"]["A"] if cell.value == "Mở dàn ý Markdown")
    assert (workbook.parent / unquote(index_source.target)).resolve() == source
    assert native_links["report_pdf"] > 500 and native_links["doi"] >= 40
    assert represented_headers == {tuple(header) for header in headers.values()}
    rq5 = Counter(book["07 Kết quả RQ5"].cell(y, 1).value for y in range(5, 110))
    assert rq5 == {"Đối sánh": 51, "Mô tả": 46, "Đang treo": 3, "Tham chiếu chéo": 3, "Số tham chiếu": 2}
    s2 = Counter(book["09b S2 toàn văn"].cell(y, 2).value for y in range(5, 141))
    assert s2 == {"INCLUDE": 46, "EXCLUDE": 90} or s2 == {"Đưa vào": 46, "Loại": 90}, s2
    assert [len(book[name].tables) for name in ("09c Đối chiếu R1–R2", "09d Tiêu đề–tóm tắt", "08b 460 đánh giá")] == [1, 1, 1]
    print(f"PASS: {len(original_rows)} source rows, {len(original_notes)} source notes, "
          f"{len(actual_links)} original links, {filter_count} filterable tables, {dict(native_links)}.")


if __name__ == "__main__":
    verify(*(Path(arg).resolve() for arg in sys.argv[1:]))
