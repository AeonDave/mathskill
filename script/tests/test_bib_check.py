import importlib.util
import json
import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "bib_check.py"
spec = importlib.util.spec_from_file_location("bib_check", SCRIPT)
bib_check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bib_check)


def feed(*entries):
    """An Atom feed shaped like the arXiv API response (only the elements the checker reads)."""
    body = "".join(f"""
  <entry>
    <id>http://arxiv.org/abs/{ident}</id>
    <title>{title}</title>
    <updated>{updated}T21:26:49Z</updated>
    <published>{published}T22:40:05Z</published>
    {"".join(f"<author><name>{name}</name></author>" for name in authors)}
  </entry>""" for ident, title, published, updated, authors in entries)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<feed xmlns="http://www.w3.org/2005/Atom" '
            f'xmlns:arxiv="http://arxiv.org/schemas/atom">{body}\n</feed>')


def work(title, family, year, subtitle=()):
    return {"status": "ok", "message-type": "work", "message": {
        "title": [title], "subtitle": list(subtitle), "type": "journal-article",
        "author": [{"given": "A.", "family": family, "sequence": "first"}],
        "issued": {"date-parts": [[year, 5]]}, "published-print": {"date-parts": [[year, 5]]},
        "created": {"date-parts": [[2006, 4, 24]]}}}


CANNED = {
    "crossref": {
        "10.2307/2118559": work("Modular Elliptic Curves and Fermat's Last Theorem", "Wiles", 1995),
        "10.1000/missing": None,
    },
    "arxiv": {
        "2302.05537": feed(("2302.05537v6", "Strong Bounds for\n 3-Progressions", "2023-02-10", "2024-10-28",
                            ["Zander Kelley", "Raghu Meka"])),
        "math/0211159": feed(("math/0211159v1", "The entropy formula for the Ricci flow and its geometric "
                              "applications", "2002-11-11", "2002-11-11", ["Grisha Perelman"])),
        "2302.99999": feed(),
    },
    "search": {
        "ring theoretic properties of certain hecke algebras": {"status": "ok", "message": {"items": [
            {"title": ["Something else"], "author": [{"family": "Other"}], "issued": {"date-parts": [[1990]]}},
            {"title": ["Ring-Theoretic Properties of Certain Hecke Algebras"],
             "author": [{"family": "Taylor"}, {"family": "Wiles"}], "issued": {"date-parts": [[1995]]}},
        ]}},
        "a title nobody wrote": {"status": "ok", "message": {"items": []}},
    },
}

CLEAN = textwrap.dedent(r"""
    @string{annals = "Annals of Mathematics"}
    @comment{an inherited file}
    @article{Wil95,
      author  = {Wiles, Andrew},
      title   = {Modular elliptic curves and {F}ermat's {L}ast {T}heorem},
      journal = annals,
      year    = 1995,
      doi     = {https://doi.org/10.2307/2118559},
    }
    @misc{KM23,
      author        = "Kelley, Zander and Meka, Raghu",
      title         = "Strong bounds for 3-progressions",
      year          = {2023},
      eprint        = {2302.05537v3},
      archivePrefix = {arXiv},
    }
    @misc{Per02,
      author = {Grisha Perelman},
      title  = {The entropy formula for the {R}icci flow and its geometric applications},
      year   = {2002},
      note   = {arXiv:math/0211159},
    }
    @article{TW95,
      author = {Taylor, Richard and Wiles, Andrew},
      title  = {Ring-theoretic properties of certain {H}ecke algebras},
      year   = {1995},
    }
    """)


class BibCheckTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.work = Path(temporary.name)
        (self.work / "canned.json").write_text(json.dumps(CANNED), encoding="utf-8")

    def run_check(self, bib, *extra):
        (self.work / "refs.bib").write_text(bib, encoding="utf-8")
        return subprocess.run([sys.executable, "-B", str(SCRIPT), "refs.bib", "--offline", "canned.json", *extra],
                              cwd=self.work, text=True, capture_output=True, timeout=30)

    def test_matching_entries_are_clean(self):
        result = self.run_check(CLEAN)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("4 entries checked, 0 findings", result.stdout)

    def test_wrong_year_title_and_author_are_reported(self):
        bib = CLEAN.replace("year    = 1995", "year    = 1996")
        bib = bib.replace("Strong bounds for 3-progressions", "Strong bounds for 4-progressions")
        bib = bib.replace("author = {Grisha Perelman}", "author = {Grigori Perelmann}")
        result = self.run_check(bib)
        self.assertEqual(result.returncode, 1)
        self.assertIn("Wil95: YEAR", result.stdout)
        self.assertIn("1995", result.stdout)
        self.assertIn("KM23: TITLE", result.stdout)
        self.assertIn("Per02: AUTHOR", result.stdout)
        self.assertIn("3 findings", result.stdout)

    def test_arxiv_year_between_first_and_latest_version_is_accepted(self):
        for year, ok in (("2024", True), ("2022", False), ("2025", False)):
            result = self.run_check(CLEAN.replace("year          = {2023}", f"year = {{{year}}}"))
            self.assertEqual(result.returncode == 0, ok, result.stdout)

    def test_unresolved_identifiers_and_titles(self):
        bib = textwrap.dedent("""
            @article{Ghost, author = {Nobody, A.}, title = {Lost}, year = {2001}, doi = {10.1000/MISSING}}
            @misc{Phantom, author = {Nobody, A.}, title = {Lost}, year = {2023}, eprint = {2302.99999}}
            @article{Imagined, author = {Nobody, A.}, title = {A title nobody wrote}, year = {2020}}
            @misc{Bare, howpublished = {conversation}}
            """)
        result = self.run_check(bib)
        self.assertEqual(result.returncode, 1)
        for line in ("Ghost: UNRESOLVED", "Phantom: UNRESOLVED", "Imagined: UNRESOLVED", "Bare: UNCHECKED"):
            self.assertIn(line, result.stdout)

    def test_a_failed_lookup_is_never_clean(self):
        result = self.run_check("@article{X, title = {T}, year = {2000}, doi = {10.1000/not-canned}}\n")
        self.assertEqual(result.returncode, 1)
        self.assertIn("X: LOOKUP FAILED", result.stdout)

    def test_usage_errors(self):
        missing = subprocess.run([sys.executable, "-B", str(SCRIPT), "absent.bib", "--offline", "canned.json"],
                                 cwd=self.work, text=True, capture_output=True, timeout=30)
        self.assertEqual(missing.returncode, 2)
        (self.work / "bad.json").write_text("{", encoding="utf-8")
        result = self.run_check(CLEAN, "--offline", "bad.json")
        self.assertEqual(result.returncode, 2)
        self.assertEqual(self.run_check("@article{Broken, title = {unclosed\n").returncode, 2)

    def test_parser_and_normalisation(self):
        entries = bib_check.parse_bib(CLEAN)
        self.assertEqual([entry["key"] for entry in entries], ["Wil95", "KM23", "Per02", "TW95"])
        self.assertEqual(entries[0]["fields"]["journal"], "Annals of Mathematics")
        self.assertEqual(bib_check.arxiv_id(entries[1]["fields"]), "2302.05537")
        self.assertEqual(bib_check.arxiv_id(entries[2]["fields"]), "math/0211159")
        self.assertEqual(bib_check.normalize(r"Sur la fonction {\zeta}(s) de {R}iemann et ses z\'eros"),
                         bib_check.normalize("Sur la fonction <i>ζ</i>(s) de Riemann et ses zéros"))
        self.assertEqual(bib_check.surname(r"de la Vall{\'e}e Poussin, Charles and Hadamard, J."),
                         "de la vallee poussin")
        self.assertEqual(bib_check.surname("Andrew Wiles and Richard Taylor"), "wiles")
        self.assertEqual(bib_check.surname("{The mathlib Community}"), "the mathlib community")


if __name__ == "__main__":
    unittest.main()
