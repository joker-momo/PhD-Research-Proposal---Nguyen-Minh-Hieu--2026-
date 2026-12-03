"""Exercise the installed shell entry point with minimal LaTeX projects."""

import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).with_name("lint_manuscript.sh").resolve()


class ManuscriptLintTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.entry = self.write(
            "main.tex",
            r"""\author{A. Author\thanks{author@example.org}}
\maketitle
\input{sections/methods}
\bibliography{refs}
""",
        )
        self.write(
            "sections/methods.tex",
            r"""\input{abstract}
\input{adjudication_audit_table}
We checked the report~\cite{R0121}. Cohen's $\kappa$ is 0.613.
% R1 reported that R0001 is pending confirmation.
""",
        )
        self.abstract = self.write(
            "sections/abstract.tex", r"\begin{abstract}A short review.\end{abstract}" + "\n"
        )
        self.write("adjudication_audit_table.tex", r"\begin{tabular}{l}R0091\end{tabular}")
        self.write(
            "refs.bib",
            '@article{R0121,\n doi = {10.1109/JIOT.2026.1234567},\n'
            ' note = {\\doi{10.1109/JIOT.2026.1234567}}\n}\n',
        )

    def write(self, name, contents):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(contents, encoding="utf-8")
        return path

    def run_lint(self, *arguments):
        return subprocess.run(
            ["bash", str(SCRIPT), "--entry", str(self.entry), *arguments],
            cwd="/",
            env={**os.environ, "HK261_PYTHON": sys.executable},
            text=True,
            capture_output=True,
            check=False,
        )

    def test_nested_sources_allow_citation_keys_comments_and_audit_table(self):
        result = self.run_lint("--max-words", "3")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("3 words (limit 3)", result.stdout)
        self.assertIn("4 TeX and 1 BibTeX file(s)", result.stdout)

    def test_find_prose_regressions_with_file_and_line(self):
        source = self.root / "sections/methods.tex"
        source.write_text(
            source.read_text()
            + "\nR1 reported that R0121 used raw κ, Cell A14 and Eventdriven- in UAVS.\n"
            + "Ask a.author@example.org for the draft. TODO.\n",
            encoding="utf-8",
        )
        result = self.run_lint()
        self.assertEqual(result.returncode, 1)
        for code in ("VOICE", "ARTIFACT", "MATH", "TYPO", "REPORT_ID", "EMAIL", "PLACEHOLDER"):
            self.assertIn(f"FAIL {code}", result.stdout)
        self.assertIn("methods.tex:6", result.stdout)

    def test_stricter_abstract_limit_and_shorthand(self):
        self.abstract.write_text(
            r"\begin{abstract}R1 wrote the abstract.\end{abstract}", encoding="utf-8"
        )
        result = self.run_lint("--max-words", "3")
        self.assertEqual(result.returncode, 1)
        self.assertIn("FAIL LENGTH", result.stdout)
        self.assertIn("FAIL SHORTHAND", result.stdout)

    def test_invalid_doi_whitespace_and_cyrillic(self):
        self.write(
            "refs.bib",
            '@article{key,\n doi =\n"10.1109/ЛОТ.2026.1234567",\n'
            ' note = {\\doi{10.3390/drones 10060410}}\n}\n',
        )
        result = self.run_lint()
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout.count("FAIL DOI"), 2)

    def test_pending_approval_is_blocking_only_in_submission_mode(self):
        self.entry.write_text(
            self.entry.read_text() + "\nApproval of the manuscript awaits confirmation.\n",
            encoding="utf-8",
        )
        draft = self.run_lint()
        self.assertEqual(draft.returncode, 0)
        self.assertIn("NOTE APPROVAL", draft.stdout)
        submission = self.run_lint("--submission")
        self.assertEqual(submission.returncode, 1)
        self.assertIn("FAIL APPROVAL", submission.stdout)

    def test_missing_input_blocks_scan(self):
        (self.root / "sections/methods.tex").unlink()
        result = self.run_lint()
        self.assertEqual(result.returncode, 2)
        self.assertIn("BLOCKED", result.stderr)
        self.assertIn("sections/methods", result.stderr)

    def test_no_abstract_fails_scan(self):
        self.abstract.write_text("Ordinary prose", encoding="utf-8")
        result = self.run_lint()
        self.assertEqual(result.returncode, 1)
        self.assertIn("expected one abstract; found 0", result.stdout)

    def test_editorial_notes_flag_first_use_terms_and_attached_units(self):
        self.abstract.write_text(
            r"\begin{abstract}UAVs ran real time inference at 10ms. "
            r"It is worth noting that unmanned aerial vehicles (UAVs) used a 7B model."
            r"\end{abstract}",
            encoding="utf-8",
        )
        result = self.run_lint()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        for code in ("TERM", "UNIT", "ABBREVIATION", "FILLER"):
            self.assertEqual(result.stdout.count(f"NOTE {code}"), 1)
        self.abstract.write_text(
            r"\begin{abstract}Unmanned aerial vehicles (UAVs) ran real-time inference "
            r"in 10\,ms with a 200 B payload and a 7B model.\end{abstract}",
            encoding="utf-8",
        )
        self.assertNotIn("NOTE", self.run_lint().stdout)

    def write_prisma_evidence(self):
        decisions = {
            "INCLUDE": [f"R{i:04d}" for i in range(1, 49)],
            "EXCLUDE": [f"R{i:04d}" for i in range(49, 137)],
            "AWAITING_CLASSIFICATION": [],
        }
        s2 = self.write(
            "manuscript/sn_computer_science/supplement_s2_eligibility.csv",
            "report_id,final_disposition\n"
            + "".join(f"{key},{decision}\n" for decision, keys in decisions.items() for key in keys),
        )
        ledger = self.write(
            "restart_2026_11_26/prisma/prisma_counts.json",
            json.dumps({
                "counts": {
                    "raw_records": 887, "duplicate_records_removed": 87, "records_screened": 800,
                    "records_excluded": 660, "reports_sought": 140, "reports_not_retrieved": 4,
                    "reports_assessed": 136, "included_reports": 48, "reports_excluded": 88,
                    "reports_awaiting_classification": 0,
                },
                "report_ids_by_fulltext_decision": decisions,
            }),
        )
        self.write("manuscript/ieee_journal/evidence file.md", "## P01 — Objective and unit\n")
        checklist = self.write(
            "manuscript/ieee_journal/prisma_2020_checklist.md",
            "| 9 | Data collection | Partial | [Evidence](evidence%20file.md#p01--objective-and-unit) |\n"
            "| 19 | Results | Partial | [Evidence](evidence%20file.md) |\n"
            "## PRISMA 2020 for Abstracts\n| 9 | Other | Complete | |\n",
        )
        return s2, ledger, checklist

    def test_prisma_checks_locked_counts_ids_status_and_evidence_links(self):
        s2, ledger, checklist = self.write_prisma_evidence()
        result = self.run_lint("--prisma-root", str(self.root))
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("PASS PRISMA", result.stdout)
        s2.write_text(s2.read_text().replace("R0001,", "R0500,"))
        data = json.loads(ledger.read_text())
        data["counts"]["raw_records"] += 1
        ledger.write_text(json.dumps(data))
        checklist.write_text(
            checklist.read_text().replace("| 9 | Data collection | Partial |", "| 9 | Data collection | Complete |")
            .replace("p01--objective-and-unit", "unknown-heading")
            .replace("[Evidence](evidence%20file.md)", "")
            + "[Missing](unavailable.csv)\n"
        )
        result = self.run_lint("--prisma-root", str(self.root))
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        for detail in (
            "INCLUDE report IDs differ from S2", "raw_records does not reconcile",
            "item 9 must appear once with status Partial", "missing evidence heading",
            "item 19 must link to evidence", "missing evidence file",
        ):
            self.assertIn(detail, result.stdout)

    @unittest.skipUnless(importlib.util.find_spec("pypdf"), "pypdf is required for PDF fixtures")
    def test_pdf_checks_readability_and_exact_doi_targets(self):
        from pypdf import PdfWriter
        from pypdf.annotations import Link

        pdf = self.root / "main.pdf"

        def write_pdf(target):
            writer = PdfWriter()
            writer.add_blank_page(width=300, height=400)
            writer.add_annotation(0, Link(rect=(10, 10, 50, 20), url=target))
            writer.write(pdf)

        write_pdf("https://doi.org/10.1109/jiot.2026.1234567")
        result = self.run_lint("--pdf", str(pdf))
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("1 distinct DOI targets match the bibliography", result.stdout)
        write_pdf("https://doi.org/10.1109/unexpected")
        result = self.run_lint("--pdf", str(pdf))
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("DOI targets missing from PDF", result.stdout)
        self.assertIn("DOI targets absent from source bibliography", result.stdout)
        pdf.write_bytes(b"%PDF-1.7\ntruncated")
        result = self.run_lint("--pdf", str(pdf))
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("cannot read PDF structure", result.stdout)


if __name__ == "__main__":
    unittest.main()
