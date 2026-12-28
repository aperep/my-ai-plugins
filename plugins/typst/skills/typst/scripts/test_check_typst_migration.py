import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from check_typst_migration import scan


SCRIPT = Path(__file__).with_name("check_typst_migration.py")


class TypstMigrationTests(unittest.TestCase):
    def test_detects_each_command_with_one_backslash(self):
        for command in (
            "usepackage", "documentclass", "begin", "end",
            "cite", "ref", "label", "section",
        ):
            with self.subTest(command=command):
                errors, warnings = scan(f"\\{command}{{example}}")
                self.assertEqual((len(errors), len(warnings)), (1, 0))

        for command in ("frac", "textbf", "emph"):
            with self.subTest(command=command):
                errors, warnings = scan(f"\\{command}{{example}}")
                self.assertEqual((len(errors), len(warnings)), (0, 1))

    def test_native_typst_is_clean(self):
        self.assertEqual(scan("= Introduction\n*Term* and $a / b$"), ([], []))

    def test_math_attachment_fixture_has_no_latex_residue(self):
        fixture = SCRIPT.parent.parent / "evals" / "math-attachments.typ"
        self.assertEqual(scan(fixture.read_text(encoding="utf-8")), ([], []))

    def test_cli_distinguishes_errors_warnings_and_clean_input(self):
        cases = (
            (r"\section{Introduction}", 1, "Found 1 error(s), 0 warning(s)."),
            (r"\textbf{term}", 0, "Warnings: 1"),
            ("= Introduction", 0, "Warnings: 0"),
        )
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "migration.typ"
            for source, status, summary in cases:
                with self.subTest(source=source):
                    path.write_text(source + "\n", encoding="utf-8")
                    result = subprocess.run(
                        [sys.executable, str(SCRIPT), str(path)],
                        capture_output=True,
                        text=True,
                    )
                    self.assertEqual(result.returncode, status, result.stdout)
                    self.assertIn(summary, result.stdout)


if __name__ == "__main__":
    unittest.main()
