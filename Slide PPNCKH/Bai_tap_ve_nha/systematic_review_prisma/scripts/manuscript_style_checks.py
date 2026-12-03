"""Deterministic editorial checks for HK261 source and public evidence."""

import re
from collections.abc import Iterator
from hashlib import sha256
from io import BytesIO
from pathlib import Path, PurePosixPath
from xml.etree import ElementTree
from zipfile import ZipFile

REVIEWER = r"(?:R[12]|(?:the\s+)?(?:lead|first|second|corresponding)\s+(?:reviewer|author))"
ATTEST = r"(?:reported|confirmed|identified|stated|told\s+us|said|noted|cho\s+biết|xác\s+nhận)"
VOICE = re.compile(
    rf"\b(?:{REVIEWER}\s+{ATTEST}|(?:according\s+to|as\s+{ATTEST}\s+by|theo(?:\s+lời)?)\s+{REVIEWER}"
    rf"|(?:as|speaking\s+as)\s+(?:an?\s+)?(?:independent\s+|external\s+)?"
    rf"reviewer\s*,?\s*(?:I|we|my|our)\b)\b",
    re.I,
)
BRAND = r"(?:ChatGPT|(?:OpenAI\s+)?Codex|(?:Google\s+)?Gemini|Claude(?:\s+Code)?|GPT-[\w.]+|Copilot)"
TOOL = rf"(?:{BRAND}|(?:generative\s+)?AI(?:\s+(?:agent|assistant|tool|model))?)"
ACTIVITY = (
    r"(?:literature\s+screening|(?:full[-\s]text|title[-\s]and[-\s]abstract)\s+screening|"
    r"screening\s+(?:decisions?|dispositions?)|(?:initial\s+)?data\s+extraction|extracted\s+(?:values|data)|"
    r"recheck|source\s+(?:checks|records|verification)|eligibility(?:\s+(?:criteria|decisions?))?|"
    r"(?:(?:original|included)\s+)?(?:PDFs|full\s+texts|paper|manuscript(?:\s+(?:text|draft))?)|"
    r"reviewer\s+(?:comments?|judgments?)|risk[-\s]of[-\s]bias\s+(?:ratings?|judgments?)|editorial\s+review|language\s+editing|"
    r"sàng\s+lọc(?:\s+tài\s+liệu)?|trích\s+xuất\s+dữ\s+liệu|bản\s+thảo|hồ\s+sơ\s+nguồn)"
)
AI_WORKFLOW = re.compile(
    rf"\b(?:as\s+an?\s+(?:AI\s+(?:language\s+)?model|LLM)|"
    rf"(?:AI[-\s]+(?:assisted|generated|performed|supported)|tool[-\s]+performed)\s+(?:{ACTIVITY}|screening|extraction|disposition\s+audit)|"
    rf"{TOOL}\s+(?:(?:was|were|has|had|also|been|used|to|helped|assisted|with|in|"
    rf"drafting|editing|in\s+writing)\s+){{0,7}}"
    rf"(?:checked|checking|drafted|edited|reviewed|screened|extracted|audited|verified|classified|wrote|proofread|"
    rf"suggested|proposed|performed|assist(?:ed)?|hỗ\s+trợ|nhận\s+xét|viết|soạn|rà|kiểm\s+tra|đề\s+xuất)"
    rf"\s+(?:(?:with|in|drafting|editing)\s+){{0,3}}"
    rf"(?:(?:the|this|our|its|all|both|initial|preliminary)\s+|\d+\s+){{0,4}}{ACTIVITY}|"
    rf"{ACTIVITY}\s+(?:was\s+|were\s+)?(?:checked|drafted|written|edited|reviewed|screened|"
    rf"extracted|audited|verified|performed|generated)\s+by\s+{TOOL}|"
    rf"(?:đối\s+soát|sàng\s+lọc|trích\s+xuất)\s+(?:có|do)\s+{TOOL}\s+hỗ\s+trợ|"
    rf"{TOOL}\s+(?:assessments?|ratings?|judgments?)\s+(?:(?:were|was)\s+)?(?:endorsed|adopted)\s+by\s+{REVIEWER}|"
    rf"{TOOL}\s+(?:acted\s+as|served\s+as|đóng\s+vai\s+trò(?:\s+là)?)\s+(?:an?\s+|người\s+)?(?:reviewer|assessor|phản\s+biện)|"
    rf"(?:system\s+prompt|chat\s+transcript)\s+(?:for|of|from|with)\s+{TOOL}|"
    rf"(?:reviewer|assessor|extractor|prepared\s+by|người\s+rà|người\s+thực\s+hiện)\s*[:=]\s*{TOOL})\b",
    re.I,
)
EVIDENCE_ARTIFACT = re.compile(
    r"\b(?:(?:cell|ô)\s+[A-Z]{1,3}\d+)\b|/(?:Users|Volumes|home|tmp)/|[A-Za-z]:\\Users\\",
    re.I,
)
DISCLOSURE = re.compile(
    r"(?im)^[ \t]*(?:\\textbf\{|\\paragraph\*?\{)(?:Use of Generative AI|Sử dụng AI tạo sinh):?\}"
    r"[^\n]*(?:\n(?![ \t]*(?:\n|$|\\(?:section|subsection|paragraph|par|textbf|begin|end)\b))[^\n]+)*"
)
BYLINE = re.compile(r"\\author\s*\{((?:[^{}]|\{[^{}]*\})*?)(?=\\thanks\b|\})", re.S)
AI_BYLINE = re.compile(
    r"\b(?:ChatGPT|Codex|Gemini|Claude\s+Code|GPT-[\w.]+|Copilot|OpenAI|Anthropic|AI\s+(?:assistant|agent))\b"
    r"|(?<![\w-])(?:Claude|(?-i:AI))(?=\s*(?:[,;&]|\band\b|$))",
    re.I,
)
AI_ROLE_VALUE = re.compile(
    r"(?:ChatGPT|(?:OpenAI\s+)?Codex|(?:Google\s+)?Gemini|Claude(?:\s+Code)?|Copilot|AI assistant)",
    re.I,
)
TEX_COMMENT = re.compile(r"(?<!\\)%[^\n]*")
PUBLIC_TEXT = {".md", ".txt", ".csv", ".json", ".psv", ".tex"}
ARCHIVE_NAME = "HK261_IEEE_S1-S4.zip"
ZIP_EVIDENCE = ("prisma_2020_checklist.md", "supplement_s4.md", "README.md")
ACKNOWLEDGMENTS = {
    ("ieee_journal", "sections", language, "acknowledgment.tex") for language in ("en", "vi")
}
# Change these only with the author's approval of the new wording.
DISCLOSURE_SHA256 = {
    "en": "22b61d22f8fc7fa3c2d7c59e4ff419f92d951b8c5affe115fc7b5d59491a609b",
    "vi": "170bace7924ce5c8c55d2f30cc67d3c101c9f94b8c05dbb1308eb12ac03a1422",
}
DISCLOSED_TOOL_NAME = re.compile(r"\b(?:Gemini|Codex)\b", re.I)
XLSX_NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"


def blank(match: re.Match[str]) -> str:
    return re.sub(r"[^\n]", " ", match[0])


def editorial_findings(
    text: str, *, format: str, acknowledgment: bool = False,
) -> Iterator[tuple[str, re.Match[str]]]:
    if format == ".tex":
        text = TEX_COMMENT.sub(blank, text)
        for byline in BYLINE.finditer(text):
            hit = AI_BYLINE.search(text, byline.start(1), byline.end(1))
            if hit:
                yield "AI_AUTHOR", hit
    # Keep offsets while supporting formatting and LaTeX nonbreaking spaces.
    prose = re.sub(r"(?<=\S)~(?=\S)", " ", text)
    prose = re.sub(r"\*{1,2}|\\(?:textbf|emph|textit)\{|[{}]", blank, prose)
    for hit in VOICE.finditer(prose):
        yield "VOICE", hit
    if format in {".md", ".txt"}:
        for hit in EVIDENCE_ARTIFACT.finditer(prose):
            yield "EVIDENCE_ARTIFACT", hit
    visible_ai = mask_disclosure(text, prose) if acknowledgment else prose
    for hit in AI_WORKFLOW.finditer(visible_ai):
        yield "AI_WORKFLOW", hit
    if format == ".xlsx":
        hit = AI_ROLE_VALUE.fullmatch(text.strip())
        if hit:
            yield "AI_WORKFLOW", hit


def disclosure_findings(text: str, *, language: str | None) -> Iterator[tuple[str, int, str]]:
    """Check the fixed disclosure and restrict tool names to that paragraph."""
    visible = mask_disclosure(text, text) if language is not None else text
    for hit in DISCLOSED_TOOL_NAME.finditer(visible):
        yield "AI_TOOL_NAME", hit.start(), repr(hit[0])

    paragraphs = list(DISCLOSURE.finditer(text))
    if language is None:
        for paragraph in paragraphs:
            yield "AI_DISCLOSURE", paragraph.start(), "disclosure outside its acknowledgment"
    elif len(paragraphs) != 1:
        yield "AI_DISCLOSURE", 0, f"expected one locked disclosure, found {len(paragraphs)}"
    else:
        paragraph = paragraphs[0]
        digest = sha256(" ".join(paragraph[0].split()).encode("utf-8")).hexdigest()
        if digest != DISCLOSURE_SHA256[language]:
            yield "AI_DISCLOSURE", paragraph.start(), "locked disclosure text changed"


def mask_disclosure(text: str, prose: str) -> str:
    parts = []
    start = 0
    for match in DISCLOSURE.finditer(text):
        parts.extend((prose[start:match.start()], blank(match)))
        start = match.end()
    parts.append(prose[start:])
    return "".join(parts)


def workbook_text(data: bytes) -> Iterator[tuple[str, str]]:
    """Read text cells without launching Excel or evaluating formulas."""
    def text_nodes(element):
        return "".join(node.text or "" for node in element.iter(f"{XLSX_NS}t"))

    with ZipFile(BytesIO(data)) as workbook:
        names = workbook.namelist()
        shared = []
        if "xl/sharedStrings.xml" in names:
            shared = [text_nodes(item) for item in ElementTree.fromstring(workbook.read("xl/sharedStrings.xml"))]
        for name in names:
            if not re.fullmatch(r"xl/worksheets/sheet\d+\.xml", name):
                continue
            root = ElementTree.fromstring(workbook.read(name))
            for cell in root.iter(f"{XLSX_NS}c"):
                kind = cell.get("t")
                if kind == "inlineStr":
                    value = text_nodes(cell)
                elif kind in {"s", "str"}:
                    node = cell.find(f"{XLSX_NS}v")
                    if node is None or node.text is None:
                        continue
                    value = shared[int(node.text)] if kind == "s" else node.text
                else:
                    continue
                if value:
                    yield f"{Path(name).stem}/{cell.get('r', '?')}", value


def evidence_documents(
    source_directory: Path | None, zip_path: Path | None,
) -> Iterator[tuple[str, str, str, bool]]:
    if source_directory is not None:
        paths = [source_directory / name for name in ZIP_EVIDENCE]
        paths.extend(sorted(source_directory.with_name("sn_computer_science").glob("supplement*.md")))
        for path in paths:
            if path.is_file():
                yield str(path), path.read_text(encoding="utf-8"), path.suffix, False
    if zip_path is not None:
        with ZipFile(zip_path) as archive:
            for member in archive.infolist():
                path = PurePosixPath(member.filename)
                suffix = path.suffix.lower()
                locator = f"{zip_path}!{member.filename}"
                if suffix in PUBLIC_TEXT and not member.is_dir():
                    acknowledgment = tuple(path.parts[-4:]) in ACKNOWLEDGMENTS
                    yield locator, archive.read(member).decode("utf-8-sig"), suffix, acknowledgment
                elif suffix == ".xlsx":
                    for cell, value in workbook_text(archive.read(member)):
                        yield f"{locator}/{cell}", value, suffix, False
