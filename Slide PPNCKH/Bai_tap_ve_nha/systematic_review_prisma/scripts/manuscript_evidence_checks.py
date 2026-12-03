"""Local evidence checks used by the HK261 manuscript linter."""

import ast
import csv
import json
import re
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit


LOCKED_COUNTS = {
    "included_reports": 48,
    "reports_excluded": 88,
    "reports_awaiting_classification": 0,
}
DECISION_TO_COUNT = {
    "INCLUDE": "included_reports",
    "EXCLUDE": "reports_excluded",
    "AWAITING_CLASSIFICATION": "reports_awaiting_classification",
}
FLOW_STEPS = {
    "raw_records": ("duplicate_records_removed", "records_screened"),
    "records_screened": ("records_excluded", "reports_sought"),
    "reports_sought": ("reports_not_retrieved", "reports_assessed"),
    "reports_assessed": tuple(LOCKED_COUNTS),
}
PARTIAL_ITEMS = (9, 19)
MARKDOWN_LINK = re.compile(r"(?<!!)\[[^\]\n]+\]\(([^()\n]+)\)")
MARKDOWN_HEADING = re.compile(r"(?m)^ {0,3}#{1,6}[ \t]+(.+?)(?:[ \t]+#+)?[ \t]*$")
DOI_VALUE = re.compile(r"10\.[0-9]{4,9}/[!-~]+")


def heading_anchors(path: Path) -> set[str]:
    text = path.read_text(encoding="utf-8")
    anchors: set[str] = set()
    duplicates: Counter[str] = Counter()
    for heading in MARKDOWN_HEADING.findall(text):
        slug = re.sub(r"[^\w -]", "", heading.lower()).replace(" ", "-")
        index = duplicates[slug]
        anchors.add(f"{slug}-{index}" if index else slug)
        duplicates[slug] += 1
    return anchors


def check_prisma(root: Path, checklist: Path) -> tuple[list[str], str]:
    failures = []
    s2 = root / "manuscript/sn_computer_science/supplement_s2_eligibility.csv"
    ledger = root / "restart_2026_11_26/prisma/prisma_counts.json"
    data = json.loads(ledger.read_text(encoding="utf-8"))
    counts = data["counts"]
    decision_ids = data["report_ids_by_fulltext_decision"]

    with s2.open(encoding="utf-8", newline="") as source:
        rows = list(csv.DictReader(source))
    s2_ids = [row["report_id"] for row in rows]
    decisions = {row["final_disposition"] for row in rows}
    invalid = decisions - DECISION_TO_COUNT.keys()
    if not all(s2_ids) or len(set(s2_ids)) != len(s2_ids) or invalid:
        failures.append(f"{s2}: empty or duplicate report IDs, or unknown statuses: {sorted(invalid)}")

    for decision, field in DECISION_TO_COUNT.items():
        locked = LOCKED_COUNTS[field]
        ids = {row["report_id"] for row in rows if row["final_disposition"] == decision}
        registered = decision_ids[decision]
        if counts[field] != locked or len(ids) != locked:
            failures.append(
                f"{ledger}: {decision} expected {locked}; S2 has {len(ids)}, ledger has {counts[field]}"
            )
        if sorted(ids) != sorted(registered):
            failures.append(f"{ledger}: {decision} report IDs differ from S2")

    for upstream, downstream in FLOW_STEPS.items():
        if counts[upstream] != sum(counts[key] for key in downstream):
            failures.append(f"{ledger}: {upstream} does not reconcile with {', '.join(downstream)}")

    text = checklist.read_text(encoding="utf-8")
    main_table = text.split("## PRISMA 2020 for Abstracts", 1)[0]
    for item in PARTIAL_ITEMS:
        rows = re.findall(rf"(?m)^\| *{item} *\|[^|\n]*\|([^|\n]+)\|([^\n]*)", main_table)
        statuses = [status for status, _ in rows]
        if [status.strip() for status in statuses] != ["Partial"]:
            failures.append(f"{checklist}: item {item} must appear once with status Partial")
        elif not MARKDOWN_LINK.search(rows[0][1]):
            failures.append(f"{checklist}: item {item} must link to evidence")

    anchors: dict[Path, set[str]] = {}
    for link in MARKDOWN_LINK.finditer(text):
        target = urlsplit(link[1].strip("<>"))
        if target.scheme or target.netloc:
            continue
        path = (checklist.parent / unquote(target.path)).resolve() if target.path else checklist
        line = text.count("\n", 0, link.start()) + 1
        if not path.is_file():
            failures.append(f"{checklist}:{line}: missing evidence file {target.path}")
        elif target.fragment and path.suffix.lower() == ".md":
            if path not in anchors:
                anchors[path] = heading_anchors(path)
            if unquote(target.fragment) not in anchors[path]:
                failures.append(f"{checklist}:{line}: missing evidence heading {link[1]}")

    return failures, "S2 and ledger agree at 48/88/0, items 9 and 19 are Partial, local evidence links checked"


PDF_TEXT_DEFECT = re.compile(
    r"Cohen['’]s\s*is\b|\b(?:CommMin-|UAVS\b|Eventdriven-|Mid-Airdriven-|Profiledriven|airedge--cloud)"
    r"|ILP formulation:\s*PPO\b|\b20\d{2}\)\s*\(|\[\s+\d+\]|[\u0400-\u052f]"
)
IEEE_LABELS = (
    ("Unweighted Cohen", r"Cohen['’]s\s*κ\s*is\b", "agreement statistic κ"),
    ("TABLE II", r"\bAnalyt\.\s+Sim\.", "Table II headers"),
    ("TABLE VI", r"\bComm-Min\b", "Table VI comparator"),
    ("TABLE VI", r"\bparticipating\s+UA\s*Vs\b", "Table VI UAVs label"),
    ("Fig. 5. Engineering appraisal", r"\bNetwork and mobility realism\b", "Figure 5 label"),
    ("TABLE VIII", r"\*\s*R1 verified the two marked reports", "Table VIII footnote"),
)


def literal_keyword(call: ast.Call, name: str) -> object:
    for keyword in call.keywords:
        if keyword.arg == name and isinstance(keyword.value, ast.Constant):
            return keyword.value.value
    return None


def figure_exports_with_left_margin(nodes: list[ast.AST]) -> set[ast.Call]:
    exports = set()
    for node in nodes:
        for _, statements in ast.iter_fields(node):
            if not isinstance(statements, list):
                continue
            for previous, current in zip(statements, statements[1:]):
                if not isinstance(previous, ast.Expr) or not isinstance(current, ast.Expr):
                    continue
                adjustment, export = previous.value, current.value
                if not isinstance(adjustment, ast.Call) or not isinstance(export, ast.Call):
                    continue
                adjust_func, export_func = adjustment.func, export.func
                if not isinstance(adjust_func, ast.Attribute) or not isinstance(export_func, ast.Attribute):
                    continue
                if (adjust_func.attr, export_func.attr) != ("subplots_adjust", "savefig"):
                    continue
                left = literal_keyword(adjustment, "left")
                if type(left) in {int, float} and left >= 0.28 and ast.dump(adjust_func.value) == ast.dump(export_func.value):
                    exports.add(export)
    return exports


def check_figure_exports(paths: set[Path]) -> tuple[list[str], str]:
    failures = []
    count = 0
    for path in sorted(paths):
        try:
            tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        except SyntaxError as error:
            failures.append(f"{path}:{error.lineno}: {error.msg}")
            continue
        nodes = list(ast.walk(tree))
        margin_exports = figure_exports_with_left_margin(nodes)
        for call in nodes:
            if not isinstance(call, ast.Call):
                continue
            name = getattr(call.func, "attr", getattr(call.func, "id", None))
            if name != "savefig":
                continue
            count += 1
            padding = literal_keyword(call, "pad_inches")
            tight = literal_keyword(call, "bbox_inches") == "tight"
            if call not in margin_exports and not (tight and type(padding) in {int, float} and padding >= 0.06):
                failures.append(
                    f"{path}:{call.lineno}: savefig requires bbox_inches='tight' and pad_inches >= 0.06 "
                    "or an immediately preceding left margin >= 0.28 on the same figure"
                )
    return failures, f"{count} savefig calls checked in {len(paths)} Python files"


def pdf_text_findings(pages: list[str], *, ieee_english: bool) -> list[str]:
    failures = []
    for number, page in enumerate(pages, 1):
        if not page.strip():
            failures.append(f"page {number}: no extractable text")
        for hit in PDF_TEXT_DEFECT.finditer(page):
            failures.append(f"page {number}: {hit[0]!r}")
    if ieee_english:
        for anchor, pattern, description in IEEE_LABELS:
            candidates = [
                page for page in pages
                if re.search(rf"(?m)^{re.escape(anchor)}(?:\s|[.:]|$)", page) or
                not anchor.startswith("TABLE") and anchor in page
            ]
            if not any(re.search(pattern, page) for page in candidates):
                failures.append(f"{anchor}: missing or malformed {description}")
    return failures


def check_pdf(
    path: Path, expected_dois: set[str], *, check_text: bool = False, ieee_english: bool = False,
) -> tuple[list[str], str]:
    try:
        from pypdf import PdfReader
        from pypdf.errors import PdfReadError
    except ImportError as error:
        raise OSError("PDF check requires an interpreter with pypdf (set HK261_PYTHON)") from error

    failures = []
    dois: set[str] = set()
    try:
        with path.open("rb") as stream:
            reader = PdfReader(stream, strict=True)
            if reader.is_encrypted:
                return [f"{path}: encrypted PDF cannot be verified"], ""
            page_count = len(reader.pages)
            if page_count < 1 or reader.root_object["/Pages"]["/Count"] != page_count:
                failures.append("page tree count does not match the readable pages")
            for number, page in enumerate(reader.pages, 1):
                if page.mediabox.width <= 0 or page.mediabox.height <= 0:
                    failures.append(f"page {number} has invalid page dimensions")
                for annotation in page.get("/Annots") or []:
                    action = annotation.get_object().get("/A")
                    if action is None:
                        continue
                    uri = action.get_object().get("/URI")
                    if not uri:
                        continue
                    target = urlsplit(uri)
                    if target.hostname not in {"doi.org", "dx.doi.org"}:
                        continue
                    doi = unquote(target.path.removeprefix("/"))
                    if target.scheme not in {"http", "https"} or not DOI_VALUE.fullmatch(doi):
                        failures.append(f"page {number} has a malformed DOI target: {uri!r}")
                    else:
                        dois.add(doi.casefold())
            if check_text:
                failures.extend(pdf_text_findings(
                    [page.extract_text() for page in reader.pages], ieee_english=ieee_english,
                ))
            for name, destination in reader.named_destinations.items():
                if not 0 <= reader.get_destination_page_number(destination) < page_count:
                    failures.append(f"named destination {name!r} has no page")
    except (PdfReadError, ValueError, KeyError, TypeError, AttributeError) as error:
        return [f"{path}: cannot read PDF structure: {error}"], ""

    missing = expected_dois - dois
    unexpected = dois - expected_dois
    if missing:
        failures.append(f"DOI targets missing from PDF: {', '.join(sorted(missing))}")
    if unexpected:
        failures.append(f"DOI targets absent from source bibliography: {', '.join(sorted(unexpected))}")
    return failures, f"{path}: {page_count} pages, {len(dois)} distinct DOI targets match the bibliography"
