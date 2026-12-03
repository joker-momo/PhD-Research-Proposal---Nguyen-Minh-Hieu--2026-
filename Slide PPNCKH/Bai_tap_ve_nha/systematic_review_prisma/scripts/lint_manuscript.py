#!/usr/bin/env python3
"""Check HK261 manuscript source, PRISMA evidence, and an optional built PDF."""

import argparse
import re
import sys
from pathlib import Path
from xml.etree.ElementTree import ParseError
from zipfile import BadZipFile

from manuscript_evidence_checks import DOI_VALUE, check_figure_exports, check_pdf, check_prisma
from manuscript_hcmut_checks import (
    MANUAL_CONTENT, MANUAL_SUBMISSION, RESULT_SIGNAL, check_hcmut_affiliation,
    check_hcmut_bibliography, check_hcmut_structure,
)
from manuscript_style_checks import (
    ACKNOWLEDGMENTS, ARCHIVE_NAME, blank, disclosure_findings, editorial_findings, evidence_documents,
)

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
    "ARTIFACT": (
        r"\b(?:cell\s+[A-Z]{1,3}\d+|PROJECT_ONLY_LINKS(?:\.md)?|held in the project)\b"
        r"|(?:/(?:Users|Volumes|home|tmp)/|[A-Za-z]:\\Users\\)",
        re.I,
    ),
    "PLACEHOLDER": (r"\b(?:TBD|TODO)\b", 0),
    "TYPO": (
        r"\b(?:Eventdriven-|airedge--cloud|Mid-Airdriven-|Profiledriven|"
        r"CommMin-|UAVS\b|orkload-|SAC2reports\b|Amathrminf\b)|Cohen['’]s\s+is\b",
        0,
    ),
}
AUDIT_VOICE = re.compile(r"\b(?:attestations?|account records|R[12]['’]s account|retained in the project)\b", re.I)
INTERNAL_DATE = re.compile(r"\b(?:(?:2[7-9]|30)\s+November|(?:[1-9]|[12]\d|3[01])\s+December)\b", re.I)
BACKWARD_SEARCH = re.compile(r"\bbackward (?:check|search) on 30 November(?: 2026)?\b", re.I)
TABLE_TYPO = re.compile(r"\bILP formulation:[ \t]*PPO\b|\bSim[ \t]*&|\\compactcolumnheading\{Sim\}")
CYRILLIC = re.compile(r"[\u0400-\u052f]")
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
    entry: Path, limit: int, submission: bool, *, prisma_root: Path | None, pdf: Path | None,
    hcmut: bool, evidence_zip: Path | None, hard_gate: bool = False,
    figure_scripts: tuple[Path, ...] = (),
) -> int:
    sources, bibliographies = collect(entry)
    errors = 0
    abstracts = 0
    source_dois: set[str] = set()

    def report(code: str, path: Path | str, text: str, offset: int, detail: str, *, note: bool = False):
        nonlocal errors
        line = text.count("\n", 0, offset) + 1
        level = "NOTE" if note else "FAIL"
        print(f"{level} {code} {path}:{line}: {detail}")
        errors += not note

    lock_disclosure = entry.parent == DEFAULT_ENTRY.parent
    if lock_disclosure:
        language = "vi" if entry.name == "main_vi.tex" else "en"
        required = entry.parent / "sections" / language / "acknowledgment.tex"
        references = [
            path
            for path, text in sources.items()
            for target in TEX_INPUT.findall(text)
            if dependency(path, entry.parent, target, ".tex") == required
        ]
        if references != [entry]:
            report("AI_DISCLOSURE", entry, sources[entry], 0, "expected one direct acknowledgment input")

    for path, text in sources.items():
        prose = CITATION.sub(blank, text)
        acknowledgment = path in {
            entry.parent.joinpath(*parts[1:]) for parts in ACKNOWLEDGMENTS
        }
        if lock_disclosure:
            language = required.parent.name if path == required else None
            for code, offset, detail in disclosure_findings(text, language=language):
                report(code, path, text, offset, detail)
        for code, hit in editorial_findings(prose, format=".tex", acknowledgment=acknowledgment):
            report(code, path, text, hit.start(), repr(hit[0]))
        for code, (pattern, flags) in PATTERNS.items():
            for hit in re.finditer(pattern, prose, flags):
                report(code, path, text, hit.start(), repr(hit[0]))
        for code, pattern in EDITORIAL_NOTES.items():
            for hit in pattern.finditer(prose):
                report(code, path, text, hit.start(), repr(hit[0]), note=True)
        if hard_gate:
            for code, pattern in (("AUDIT_VOICE", AUDIT_VOICE), ("TABLE_TYPO", TABLE_TYPO), ("CYRILLIC", CYRILLIC)):
                for hit in pattern.finditer(prose):
                    report(code, path, text, hit.start(), repr(hit[0]))
            if path.name in {"technical_architecture.tex", "technical_evaluation.tex"}:
                for hit in re.finditer(r"(?m)^\s*\\cite\{[^}]+\}\\newline\s*(\(20\d{2}\))(?=\s*&)", text):
                    report("TABLE_YEAR", path, text, hit.start(1), "wrap table year in \\mbox")
            date_prose = BACKWARD_SEARCH.sub(blank, re.sub(r"[~]", " ", prose))
            for hit in INTERNAL_DATE.finditer(date_prose):
                report("INTERNAL_DATE", path, text, hit.start(), repr(hit[0]))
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
            if hcmut and count < 150:
                report("HCMUT_ABSTRACT_MIN", path, text, abstract.start(), f"{count} words; expected at least 150")
            if hcmut and not RESULT_SIGNAL.search(body):
                report("HCMUT_ABSTRACT_RESULTS", path, text, abstract.start(), "verify that the abstract gives a main numerical result", note=True)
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

    bib_sources = {
        path: re.sub(r"(?m)^[ \t]*%[^\n]*", blank, path.read_text(encoding="utf-8"))
        for path in sorted(bibliographies)
    }
    for path, text in bib_sources.items():
        if hard_gate:
            for hit in CYRILLIC.finditer(text):
                report("CYRILLIC", path, text, hit.start(), repr(hit[0]))
        for pattern in (DOI_FIELD, DOI_COMMAND):
            for field in pattern.finditer(text):
                value = next(part for part in field.groups() if part is not None)
                if not DOI_VALUE.fullmatch(value):
                    report("DOI", path, text, field.start(), repr(value))
                else:
                    source_dois.add(value.casefold())

    if hcmut:
        check_hcmut_structure(sources, entry, WORD, report)
        check_hcmut_bibliography(sources, bib_sources, report)
        report("HCMUT_MANUAL", entry, "", 0, MANUAL_CONTENT, note=True)
        if submission:
            check_hcmut_affiliation(entry, sources[entry], EMAIL, report)
            report("HCMUT_MANUAL", entry, "", 0, MANUAL_SUBMISSION, note=True)

    evidence_directory = prisma_root / IEEE_DIRECTORY if prisma_root is not None else None
    archive_disclosures = []
    for path, text, suffix, acknowledgment in evidence_documents(evidence_directory, evidence_zip):
        from_archive = path.startswith(f"{evidence_zip}!")
        if lock_disclosure and (from_archive or path.startswith(f"{evidence_directory}/")):
            language = Path(path).parent.name if acknowledgment else None
            if from_archive and language is not None:
                archive_disclosures.append(language)
            for code, offset, detail in disclosure_findings(text, language=language):
                report(code, path, text, offset, detail)
        for code, hit in editorial_findings(text, format=suffix, acknowledgment=acknowledgment):
            report(code, path, text, hit.start(), repr(hit[0]))

    if lock_disclosure and evidence_zip is not None and sorted(archive_disclosures) != ["en", "vi"]:
        report("AI_DISCLOSURE", evidence_zip, "", 0, "expected one English and one Vietnamese acknowledgment")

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
    if hard_gate:
        scripts = set(figure_scripts) | set(entry.parent.glob("*.py")) | set((entry.parent / "scripts").rglob("*.py"))
        record_checks("FIGURE_EXPORT", check_figure_exports(scripts))
    if pdf is not None:
        record_checks("PDF", check_pdf(
            pdf, source_dois, check_text=hard_gate,
            ieee_english=hard_gate and entry == DEFAULT_ENTRY,
        ))
    if hard_gate and not errors:
        print("ALL LINT GATES PASSED")

    status = "FAIL" if errors else "PASS"
    print(f"{status}: {errors} error(s); {len(sources)} TeX and {len(bibliographies)} BibTeX file(s)")
    return int(bool(errors))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("compiled_pdf", nargs="?", type=Path, help="run the hard gate on this compiled PDF")
    parser.add_argument("--hard-gate", action="store_true", help="enable strict source and compiled PDF checks")
    parser.add_argument("--figure-script", action="append", type=Path, default=[], help="also check a figure script outside the manuscript directory")
    parser.add_argument("--entry", type=Path, default=DEFAULT_ENTRY)
    parser.add_argument("--max-words", type=int, default=250)
    parser.add_argument("--submission", action="store_true", help="fail on pending author approval")
    parser.add_argument("--prisma-root", type=Path, help="HK261 evidence root for a custom entry")
    parser.add_argument("--pdf", type=Path, help="check a built PDF and its DOI annotations")
    parser.add_argument("--hcmut", action="store_true", help="apply HK261 HCMUT writing checks")
    parser.add_argument("--evidence-zip", type=Path, help="scan a submission ZIP's reader-facing text")
    args = parser.parse_args()
    if args.compiled_pdf is not None and args.pdf is not None:
        parser.error("specify the PDF once, as a positional argument or with --pdf")
    hard_gate = args.hard_gate or args.compiled_pdf is not None
    pdf = args.compiled_pdf or args.pdf
    if hard_gate and (pdf is None or not pdf.is_file()):
        print("BLOCKED: hard gate requires an existing compiled PDF", file=sys.stderr)
        return 2
    if args.max_words < 1:
        parser.error("--max-words must be positive")
    if args.hcmut and args.max_words < 150:
        parser.error("--hcmut requires --max-words of at least 150")
    try:
        entry = args.entry.resolve()
        prisma_root = args.prisma_root or (HK261_ROOT if entry == DEFAULT_ENTRY else None)
        evidence_zip = args.evidence_zip
        if evidence_zip is None and entry == DEFAULT_ENTRY:
            evidence_zip = entry.parent / ARCHIVE_NAME
        return lint(
            entry, args.max_words, args.submission, prisma_root=prisma_root,
            pdf=pdf, hcmut=args.hcmut, evidence_zip=evidence_zip, hard_gate=hard_gate,
            figure_scripts=tuple(args.figure_script),
        )
    except (OSError, ValueError, KeyError, TypeError, IndexError, BadZipFile, ParseError) as error:
        print(f"BLOCKED: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
