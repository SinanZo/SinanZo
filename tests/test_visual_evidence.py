"""Synthetic report regressions; real rendering is tested by the browser job."""
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from verify_visual_evidence import check, WIDTHS, THEMES, TARGETS, PAIRS


class VisualEvidenceTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.sha = "a"*40
        self.report = {"revision": self.sha, "browser": "fixture", "rows": [],
                       "svg": [{"asset": name, "found": True, "clipped": 0, "overlap": 0}
                               for pair in PAIRS for name in pair]}
        for target in TARGETS:
            for width in WIDTHS:
                for theme in THEMES:
                    stem = f"{target}-{width}-{theme}"
                    pairs = PAIRS if target != "live-profile" else tuple(
                        p for p in PAIRS if p[0] != "profile-automation.svg")
                    row = {"target": target, "width": width, "theme": theme, "status": "OBSERVED",
                           "screenshot": stem+".png", "fullPage": stem+"-full.png",
                           "keyboard": {"focusable": True, "tabMoved": True},
                           "metrics": {"found": True, "viewport": width, "actualTheme": theme,
                                       "docScroll": width, "areaWidth": width, "areaScroll": width,
                                       "missingNames": 0, "brokenAnchors": [], "rtl": 1, "headings": [1, 2],
                                       "url": f"https://github.com/SinanZo/SinanZo/blob/{self.sha}/README.md",
                                       "images": [{"src": p[0 if theme == "dark" else 1], "loaded": True,
                                                   "alt": "fixture", "overflow": False} for p in pairs]}}
                    for key in ("screenshot", "fullPage"):
                        (self.root / row[key]).write_bytes(b"\x89PNG\r\n\x1a\n")
                    self.report["rows"].append(row)

    def test_complete_matrix(self):
        self.assertEqual(check(self.report, self.root, self.sha), 42)

    def test_missing_public_case_fails(self):
        self.report["rows"].pop()
        with self.assertRaisesRegex(ValueError, "matrix"):
            check(self.report, self.root, self.sha)

    def test_wrong_revision_fails(self):
        with self.assertRaisesRegex(ValueError, "revision"):
            check(self.report, self.root, "b"*40)

    def test_missing_screenshot_fails(self):
        (self.root / self.report["rows"][-1]["fullPage"]).unlink()
        with self.assertRaisesRegex(ValueError, "screenshot"):
            check(self.report, self.root, self.sha)

    def test_public_focus_failure_fails(self):
        self.report["rows"][-1]["keyboard"]["tabMoved"] = False
        with self.assertRaisesRegex(ValueError, "keyboard"):
            check(self.report, self.root, self.sha)

    def test_wrong_image_theme_fails(self):
        self.report["rows"][-1]["metrics"]["images"][0]["src"] = "header-light.svg"
        with self.assertRaisesRegex(ValueError, "theme"):
            check(self.report, self.root, self.sha)

    def test_public_overflow_fails(self):
        self.report["rows"][-1]["metrics"]["docScroll"] += 100
        with self.assertRaisesRegex(ValueError, "observations"):
            check(self.report, self.root, self.sha)
