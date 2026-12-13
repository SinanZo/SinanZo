"""Offline tests for public profile statistics; no network, credentials or dependencies."""
import io
import json
import runpy
import shutil
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]

def repository(language="TypeScript", private=False, fork=False, owner="SinanZo"):
    return {"language": language, "private": private, "fork": fork,
            "owner": {"login": owner}, "stargazers_count": 99}

class PublicStatsTests(unittest.TestCase):
    def generate(self, pages):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "scripts").mkdir()
            script = root / "scripts" / "update_public_stats.py"
            shutil.copyfile(ROOT / "scripts" / script.name, script)
            (root / "assets").mkdir()
            shutil.copyfile(ROOT / "assets/design-tokens.json", root / "assets/design-tokens.json")
            responses = [io.BytesIO(json.dumps(page).encode()) for page in pages]
            with patch("urllib.request.urlopen", side_effect=responses) as request:
                runpy.run_path(str(script), run_name="__main__")
                self.assertEqual(request.call_count, len(pages))
                for call in request.call_args_list:
                    self.assertNotIn("Authorization", call.args[0].headers)
            dark = (root / "assets/activity/public-stats.svg").read_text()
            light = (root / "assets/activity/public-stats-light.svg").read_text()
            ET.fromstring(dark)
            ET.fromstring(light)
            self.assertNotIn("stars", dark.lower())
            self.assertNotIn("stars", light.lower())
            self.assertIn("#111827", dark)
            self.assertIn("#F6F8FA", light)
            return dark, light

    def test_filters_private_forks_and_other_owners(self):
        dark, light = self.generate([[repository(), repository("Python"),
                                      repository("SECRET", private=True),
                                      repository("FORK", fork=True),
                                      repository("OTHER", owner="Elsewhere")]])
        for card in (dark, light):
            self.assertIn("2 public non-fork repositories", card)
            self.assertIn("Python: 1", card)
            self.assertNotIn("SECRET", card)
            self.assertNotIn("FORK:", card)
            self.assertNotIn("OTHER", card)

    def test_missing_or_ambiguous_visibility_fields_are_excluded(self):
        missing_fork = repository("UNVERIFIED")
        del missing_fork["fork"]
        malformed_owner = repository("UNVERIFIED")
        malformed_owner["owner"] = None
        ambiguous = repository("UNVERIFIED")
        ambiguous["private"] = 0
        dark, light = self.generate([[repository(), missing_fork, malformed_owner, ambiguous]])
        for card in (dark, light):
            self.assertIn("1 public non-fork repositories", card)
            self.assertNotIn("UNVERIFIED", card)

    def test_theme_recolor_preserves_language_text(self):
        dark, light = self.generate([[repository("#111827")]])
        for card in (dark, light):
            self.assertIn("#111827: 1", card)

    def test_empty_result(self):
        dark, _ = self.generate([[]])
        self.assertIn("0 public non-fork repositories", dark)
        self.assertIn("Not reported", dark)

    def test_pagination(self):
        dark, _ = self.generate([[repository()] * 100, [repository("Python")]])
        self.assertIn("101 public non-fork repositories", dark)
        self.assertIn("TypeScript: 100", dark)

    def test_xml_escaping(self):
        dark, _ = self.generate([[repository("A&B < C")]])
        self.assertIn("A&amp;B &lt; C", dark)

    def test_long_language_label_preserves_full_description(self):
        name = "A" * 80
        dark, light = self.generate([[repository(name)]])
        for card in (dark, light):
            root = ET.fromstring(card)
            ns = "{http://www.w3.org/2000/svg}"
            self.assertIn(name, root.find(ns + "desc").text)
            self.assertTrue(any("…" in node.text for node in root.iter(ns + "text")))

    def test_invalid_response_does_not_write(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "scripts").mkdir()
            script = root / "scripts" / "update_public_stats.py"
            shutil.copyfile(ROOT / "scripts" / script.name, script)
            with patch("urllib.request.urlopen", return_value=io.BytesIO(b'{"error":"rate limit"}')):
                with self.assertRaises(RuntimeError):
                    runpy.run_path(str(script), run_name="__main__")
            self.assertFalse((root / "assets").exists())

if __name__ == "__main__":
    unittest.main()
