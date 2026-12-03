"""Exercise the installed shell entry point with minimal LaTeX projects."""

import subprocess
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


if __name__ == "__main__":
    unittest.main()
