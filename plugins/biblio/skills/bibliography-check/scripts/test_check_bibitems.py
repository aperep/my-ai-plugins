import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import check_bibitems as scanner


class BibliographyComparisonTests(unittest.TestCase):
    def setUp(self):
        self.body = r"A.~Actual and C.~Other, \emph{Geometric invariant theory}, Example Journal \textbf{7} (2020), 12--18."
        self.parsed = scanner.parse_fields(self.body)
        self.hit = {
            "title": "Geometric invariant theory",
            "authors": [{"name": "Alice Actual"}, {"name": "Chris Other"}],
            "year": 2020,
        }

    def compare(self, hits=None, mathnet=None):
        return scanner.compare(self.parsed, hits or [], "title", mathnet or [])

    def test_mathnet_candidate_is_not_a_verification(self):
        status, notes = self.compare(mathnet=["/rus/sm123"])
        self.assertEqual(status, "PARTIAL")
        self.assertIn("record metadata not checked", "\n".join(notes))
        self.assertIn("not verified: title, year, authors", "\n".join(notes))

    def test_author_mismatch_or_order_is_major(self):
        for authors in (
            [{"name": "Beth Different"}, {"name": "Chris Other"}],
            list(reversed(self.hit["authors"])),
        ):
            with self.subTest(authors=authors):
                status, notes = self.compare([{**self.hit, "authors": authors}])
                self.assertEqual(status, "MAJOR")
                self.assertIn("authors differ", "\n".join(notes))

    def test_unavailable_or_ambiguous_author_fields_are_unverified(self):
        for authors in (
            None,
            [{"name": "Other, Chris"}],
            [{"name": "Maria García López"}],
            [{"name": "María De La López"}],
        ):
            with self.subTest(authors=authors):
                status, notes = self.compare([{**self.hit, "authors": authors}])
                self.assertEqual(status, "PARTIAL")
                self.assertIn("not verified: authors", "\n".join(notes))

    def test_cyrillic_vs_transliteration_is_not_a_certain_mismatch(self):
        self.parsed = scanner.parse_fields(
            r"А.~Иванов, \emph{Geometric invariant theory} (2020)."
        )
        status, notes = self.compare([{**self.hit, "authors": [{"name": "Alex Ivanov"}]}])
        self.assertEqual(status, "PARTIAL")
        self.assertIn("not verified: authors", "\n".join(notes))

    def test_supported_matches_and_unchecked_fields_are_separate(self):
        status, notes = self.compare([{**self.hit, "authors": [
            {"name": "Alice B. Actual"}, {"name": "Chris Other"},
        ]}])
        self.assertEqual(status, "PARTIAL")
        self.assertIn("verified (Semantic Scholar): year, title, author first initials/surnames/order", notes)
        self.assertIn("not verified: venue, volume, pages", notes)

    def test_title_comparison_does_not_drop_math_symbols(self):
        for bib, remote in (
            (r"The $\alpha$ conjecture", r"The $\beta$ conjecture"),
            ("A + B", "A - B"),
        ):
            with self.subTest(bib=bib, remote=remote):
                self.parsed["title"] = bib
                status, notes = self.compare([{**self.hit, "title": remote}])
                self.assertEqual(status, "PARTIAL")
                self.assertIn("not verified: title", "\n".join(notes))

    def test_existing_miss_and_year_discrepancy(self):
        self.assertEqual(self.compare()[0], "MISS")
        self.assertEqual(self.compare([{**self.hit, "year": 2021}])[0], "MAJOR")

    def test_cli_prints_a_partial_status_for_mathnet_hit(self):
        output = io.StringIO()
        with (
            patch("sys.argv", ["check_bibitems.py", "-"]),
            patch("sys.stdin", io.StringIO(r"\bibitem{Fixture} " + self.body)),
            patch.object(scanner, "ss_lookup", return_value=([], "miss")),
            patch.object(scanner, "mathnet_search", return_value=(["/rus/sm123"], None)),
            patch.object(scanner.time, "sleep"),
            patch.object(scanner.urllib.request, "urlopen", side_effect=AssertionError("network")),
            redirect_stdout(output),
        ):
            scanner.main()
        self.assertIn("[Fixture] PARTIAL", output.getvalue())


if __name__ == "__main__":
    unittest.main()
