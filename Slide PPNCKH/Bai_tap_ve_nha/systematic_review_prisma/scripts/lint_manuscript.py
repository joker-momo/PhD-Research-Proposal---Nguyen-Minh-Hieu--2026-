#!/usr/bin/env python3
"""Check HK261 manuscript source, PRISMA evidence, and an optional built PDF."""

import argparse
import re
import sys
from pathlib import Path

from manuscript_evidence_checks import DOI_VALUE, check_pdf, check_prisma

HK261_ROOT = Path(__file__).resolve().parent.parent
IEEE_DIRECTORY = Path("manuscript/ieee_journal")
DEFAULT_ENTRY = HK261_ROOT / IEEE_DIRECTORY / "main.tex"
TEX_INPUT = re.compile(r"\\(?:input|include)\s*\{([^{}]+)\}")
BIB_INPUT = re.compile(r"\\(?:bibliography|addbibresource)(?:\[[^\]]*\])?\s*\{([^{}]+)\}")
ABSTRACT = re.compile(r"\\begin\s*\{abstract\}(.*?)\\end\s*\{abstract\}", re.S)
CITATION = re.compile(
    r"\\(?:[A-Za-z]*cite[A-Za-z]*|nocite|label|ref|eqref|pageref)"
    r"\*?\s*(?:\[[^\]]*\]\s*){0,2}\{[^{}]*\}"
)
DOI_FIELD = re.compile(
    r'(?:^|(?<=[,\n]))[ \t]*doi\s*=\s*(?:\{([^{}]*)\}|"([^"]*)"|([^,\n}]+))',
    re.I,
)
DOI_COMMAND = re.compile(r"\\doi\s*\{([^{}]*)\}")
WORD = re.compile(r"[\w]+(?:[’'./–-][\w]+)*")
GREEK = re.compile(
    r"[\N{GREEK CAPITAL LETTER ALPHA}-\N{GREEK CAPITAL LETTER OMEGA}"
    r"\N{GREEK SMALL LETTER ALPHA}-\N{GREEK SMALL LETTER OMEGA}]"
)
PATTERNS = {
    "VOICE": (
        r"\b(?:R[12]\s+(?:reported|confirmed|identified)|According\s+to\s+R[12])\b",
        re.I,
    ),
    "ARTIFACT": (
        r"\b(?:cell\s+[A-Z]{1,3}\d+|PROJECT_ONLY_LINKS(?:\.md)?|held in the project)\b"
        r"|(?:/(?:Users|Volumes|home|tmp)/|[A-Za-z]:\\Users\\)",
        re.I,
    ),
    "PLACEHOLDER": (r"\b(?:TBD|TODO)\b", 0),
    "TYPO": (
        r"\b(?:Eventdriven-|airedge--cloud|Mid-Airdriven-|Profiledriven|"
        r"CommMin-|UAVS\b|orkload-)|Cohen['’]s\s+is\b",
        0,
    ),
}
APPROVAL = re.compile(r"\b(?:pending confirmation|awaits confirmation)\b", re.I)
REPORT_ID = re.compile(r"\b(?:R0\d{3}|ID\s+\d+)\b")
EMAIL = re.compile(r"\b[\w.+-]+@[\w.-]+\.[a-z]{2,}\b", re.I)
ABSTRACT_SHORTHAND = re.compile(r"\b(?:R[12]|RoB|S[1-4]|R0\d{3})\b")
EDITORIAL_NOTES = {
    "TERM": re.compile(r"\b(?:fulltext|real time (?=inference|processing|scheduling))\b", re.I),
    "UNIT": re.compile(r"(?<=\d)(?:GHz|MHz|kHz|Hz|MiB|MB|KiB|kB|ms|fps)\b|\b\d+B (?=payload\b)"),
    "FILLER": re.compile(r"\bit is (?:worth noting|important to note) that\b", re.I),
}
ABBREVIATIONS = {
    "UAV": r"unmanned aerial vehicles?",
    "DNN": r"deep neural networks?",
    "CNN": r"convolutional neural networks?",
    "LLM": r"large language models?",
}


def blank(match: re.Match[str]) -> str:
    return "".join("\n" if character == "\n" else " " for character in match[0])


def read_source(path: Path) -> str:
    return re.sub(r"(?<!\\)%[^\n]*", blank, path.read_text(encoding="utf-8"))


def dependency(parent: Path, base: Path, target: str, suffix: str) -> Path:
    name = Path(target.strip())
    if name.suffix != suffix:
        name = Path(f"{name}{suffix}")
    for directory in (base, parent.parent):
        found = directory / name
        if found.is_file():
            return found.resolve()
    raise FileNotFoundError(f"{parent}: cannot resolve {target.strip()}")


def collect(entry: Path) -> tuple[dict[Path, str], set[Path]]:
    sources: dict[Path, str] = {}
    bibliographies: set[Path] = set()
    pending = [entry]
    while pending:
        path = pending.pop()
        if path in sources:
            continue
        text = read_source(path)
        sources[path] = text
        pending.extend(
            dependency(path, entry.parent, target, ".tex")
            for target in reversed(TEX_INPUT.findall(text))
        )
        bibliographies.update(
            dependency(path, entry.parent, target, ".bib")
            for inputs in BIB_INPUT.findall(text)
            for target in inputs.split(",")
        )
    return sources, bibliographies


def lint(
    entry: Path, limit: int, submission: bool, *, prisma_root: Path | None, pdf: Path | None
) -> int:
    sources, bibliographies = collect(entry)
    errors = 0
    abstracts = 0
    source_dois: set[str] = set()

    def report(code: str, path: Path, text: str, offset: int, detail: str, *, note: bool = False):
        nonlocal errors
        line = text.count("\n", 0, offset) + 1
        level = "NOTE" if note else "FAIL"
        print(f"{level} {code} {path}:{line}: {detail}")
        errors += not note

    for path, text in sources.items():
        prose = CITATION.sub(blank, text)
        for code, (pattern, flags) in PATTERNS.items():
            for hit in re.finditer(pattern, prose, flags):
                report(code, path, text, hit.start(), repr(hit[0]))
        for code, pattern in EDITORIAL_NOTES.items():
            for hit in pattern.finditer(prose):
                report(code, path, text, hit.start(), repr(hit[0]), note=True)
        for hit in APPROVAL.finditer(prose):
            report("APPROVAL", path, text, hit.start(), repr(hit[0]), note=not submission)
        for hit in GREEK.finditer(text):
            report("MATH", path, text, hit.start(), f"use a LaTeX command for {hit[0]!r}")
        if path.name != "adjudication_audit_table.tex":
            for hit in REPORT_ID.finditer(prose):
                report("REPORT_ID", path, text, hit.start(), repr(hit[0]))
        title_end = text.find(r"\maketitle") if path == entry else -1
        for email in EMAIL.finditer(prose):
            paragraph = prose[:email.start()].rsplit("\n\n", 1)[-1]
            if email.start() >= title_end and "Data Availability" not in paragraph:
                report("EMAIL", path, text, email.start(), "correspondence address in prose")
        for abstract in ABSTRACT.finditer(prose):
            abstracts += 1
            body = re.sub(r"\\[A-Za-z]+\*?", "", abstract[1])
            count = len(WORD.findall(body))
            line = text.count("\n", 0, abstract.start()) + 1
            print(f"ABSTRACT {path}:{line}: {count} words (limit {limit})")
            if count > limit:
                report("LENGTH", path, text, abstract.start(), f"{count} exceeds {limit}")
            for hit in ABSTRACT_SHORTHAND.finditer(abstract[1]):
                report("SHORTHAND", path, text, abstract.start(1) + hit.start(), repr(hit[0]))
            for abbreviation, expansion in ABBREVIATIONS.items():
                hit = re.search(rf"\b{abbreviation}s?\b", body)
                if hit and not re.search(rf"{expansion}\s*\($", body[:hit.start()], re.I):
                    report(
                        "ABBREVIATION", path, text, abstract.start(1),
                        f"check definition at first abstract use of {hit[0]}",
                        note=True,
                    )

    if abstracts != 1:
        report("ABSTRACT", entry, "", 0, f"expected one abstract; found {abstracts}")

    for path in sorted(bibliographies):
        text = re.sub(r"(?m)^[ \t]*%[^\n]*", blank, path.read_text(encoding="utf-8"))
        for pattern in (DOI_FIELD, DOI_COMMAND):
            for field in pattern.finditer(text):
                value = next(part for part in field.groups() if part is not None)
                if not DOI_VALUE.fullmatch(value):
                    report("DOI", path, text, field.start(), repr(value))
                else:
                    source_dois.add(value.casefold())

    def record_checks(group: str, result: tuple[list[str], str]) -> None:
        nonlocal errors
        failures, summary = result
        for failure in failures:
            print(f"FAIL {group} {failure}")
        if not failures:
            print(f"PASS {group} {summary}")
        errors += len(failures)

    if prisma_root is not None:
        checklist = prisma_root / IEEE_DIRECTORY / "prisma_2020_checklist.md"
        record_checks("PRISMA", check_prisma(prisma_root, checklist))
    if pdf is not None:
        record_checks("PDF", check_pdf(pdf, source_dois))

    status = "FAIL" if errors else "PASS"
    print(f"{status}: {errors} error(s); {len(sources)} TeX and {len(bibliographies)} BibTeX file(s)")
    return int(bool(errors))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--entry", type=Path, default=DEFAULT_ENTRY)
    parser.add_argument("--max-words", type=int, default=250)
    parser.add_argument("--submission", action="store_true", help="fail on pending author approval")
    parser.add_argument("--prisma-root", type=Path, help="HK261 evidence root for a custom entry")
    parser.add_argument("--pdf", type=Path, help="check a built PDF and its DOI annotations")
    args = parser.parse_args()
    if args.max_words < 1:
        parser.error("--max-words must be positive")
    try:
        entry = args.entry.resolve()
        prisma_root = args.prisma_root or (HK261_ROOT if entry == DEFAULT_ENTRY else None)
        return lint(entry, args.max_words, args.submission, prisma_root=prisma_root, pdf=args.pdf)
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"BLOCKED: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
