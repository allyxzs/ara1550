import json, os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from voter_checker.core import analyze, chart_svg, demo_payload
from voter_checker.web import PAGE
ROOT = os.path.join(os.path.dirname(__file__), "..")
class Core(unittest.TestCase):
    def test_demo_score_and_steps(self):
        r = analyze(demo_payload()); self.assertEqual(r["age"], 28)
        self.assertEqual(r["obligation"], "mandatory"); self.assertEqual(r["readiness_score"], 40)
        self.assertIn("birth_or_marriage_certificate", r["missing_documents"])
        self.assertTrue(any("transfer" in s for s in r["next_steps"]))
    def test_optional_bands(self):
        self.assertEqual(analyze({"birth_date": "2010-01-01", "reference_date": "2026-12-18"})["obligation"], "optional")
        self.assertEqual(analyze({"birth_date": "1950-01-01", "reference_date": "2026-12-18"})["obligation"], "optional")
        self.assertEqual(analyze({"birth_date": "2015-01-01", "reference_date": "2026-12-18"})["obligation"], "not_yet_eligible")
    def test_ready_voter(self):
        r = analyze({"birth_date": "1990-05-05", "registered": True, "moved_recently": False,
                     "documents": ["photo_id", "proof_of_address", "birth_or_marriage_certificate"],
                     "polling_place_known": True})
        self.assertEqual(r["readiness_score"], 100)
    def test_invalid(self):
        with self.assertRaises(ValueError): analyze({"birth_date": "nope"})
        with self.assertRaises(ValueError): analyze([1])
    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(), chart_svg()); self.assertIn("#38bdf8", chart_svg())
    def test_trilingual_page_and_readmes(self):
        for token in ('"en"', '"pt"', '"es"', 'data-lang="en"', 'data-lang="pt"', 'data-lang="es"', "localStorage"):
            self.assertIn(token, PAGE)
        for key in ("title", "run", "disclaimer", "heroTitle"):
            self.assertGreaterEqual(PAGE.count('"'+key+'"'), 3, key)
        for f in ("README.md", "README.pt-BR.md", "README.es.md"):
            self.assertTrue(os.path.exists(os.path.join(ROOT, f)), f)
        en = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
        self.assertIn("README.pt-BR.md", en); self.assertIn("README.es.md", en)
if __name__ == "__main__": unittest.main()
