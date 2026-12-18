import json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from fossil_record_atlas.core import compute, demo, DEMO_INPUT
from fossil_record_atlas.grafico import grafico_svg
from fossil_record_atlas.web import PAGE
ROOT = os.path.join(os.path.dirname(__file__), "..")
class Core(unittest.TestCase):
    def test_demo_first_value(self): self.assertAlmostEqual(demo()["result"]["preservation_score"], 52.6, places=3)
    def test_demo_keys(self): self.assertEqual(sorted(demo()["result"]), sorted(['preservation_score', 'burial_time_kyr', 'dating_uncertainty_myr', 'phanerozoic_position_pct', 'fossil_density_proxy']))
    def test_compute_deterministic(self): self.assertEqual(compute(DEMO_INPUT), compute(dict(DEMO_INPUT)))
    def test_invalid_raises(self):
        bad = dict(DEMO_INPUT); bad["age_mya"] = 5000
        with self.assertRaises(Exception): compute(bad)
    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg()); self.assertIn("<svg", grafico_svg())
    def test_grafico_file_matches(self):
        with open(os.path.join(ROOT, "assets", "grafico.svg"), encoding="utf-8") as f: self.assertEqual(f.read(), grafico_svg())
class Trilingual(unittest.TestCase):
    def test_i18n_same_keys(self):
        m = re.search(r"const I18N=(\{.*\});const FIELDS", PAGE, re.S); self.assertIsNotNone(m)
        i18n = json.loads(m.group(1)); self.assertEqual(sorted(i18n), ["en", "es", "pt"])
        self.assertEqual(sorted(i18n["en"]), sorted(i18n["pt"])); self.assertEqual(sorted(i18n["en"]), sorted(i18n["es"]))
    def test_selector_and_storage(self):
        for token in ['data-lang="en"', 'data-lang="pt"', 'data-lang="es"', "localStorage", 'lang="en"']: self.assertIn(token, PAGE)
    def test_readmes_exist_and_link(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh: txt = fh.read()
            for link in ["README.md", "README.pt-BR.md", "README.es.md"]: self.assertIn(link, txt)
            self.assertIn("assets/demo.gif", txt)
    def test_assets_exist(self):
        for f in ["assets/logo.svg", "assets/print.png", "assets/demo.gif", "assets/grafico.svg"]:
            self.assertGreater(os.path.getsize(os.path.join(ROOT, f)), 100, f)
if __name__ == "__main__": unittest.main()
