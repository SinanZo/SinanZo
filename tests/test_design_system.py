"""Offline visual policy checks, not browser/font rendering certification."""
import json
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NS = "{http://www.w3.org/2000/svg}"
TOKENS = json.loads((ROOT / "assets/design-tokens.json").read_text())
PAIRS = (
    ("banners/header-dark.svg", "banners/header-light.svg", "hero"),
    ("projects/jawareer.svg", "projects/jawareer-light.svg", "venture"),
    ("projects/sooqtafahom.svg", "projects/sooqtafahom-light.svg", "venture"),
    ("projects/profile-automation.svg", "projects/profile-automation-light.svg", "caseStudy"),
    ("activity/public-stats.svg", "activity/public-stats-light.svg", "activity"),
)


def luminance(color):
    channels = [int(color[i:i+2], 16) / 255 for i in (1, 3, 5)]
    linear = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in channels]
    return sum(a * b for a, b in zip(linear, (0.2126, 0.7152, 0.0722)))


def contrast(a, b):
    x, y = sorted((luminance(a), luminance(b)))
    return (y + 0.05) / (x + 0.05)


def geometry(node):
    return (node.tag, {k: v for k, v in node.attrib.items() if k not in ("fill", "stroke")},
            node.text, tuple(geometry(child) for child in node))


class DesignSystemTests(unittest.TestCase):
    def test_inventory_size_and_dimensions(self):
        expected = {path for dark, light, _ in PAIRS for path in (dark, light)}
        actual = {str(p.relative_to(ROOT / "assets")) for p in (ROOT / "assets").rglob("*.svg")}
        self.assertEqual(actual, expected)
        for dark, light, kind in PAIRS:
            for path in (dark, light):
                asset = ROOT / "assets" / path
                self.assertLessEqual(asset.stat().st_size, TOKENS["limits"]["maxSvgBytes"])
                root = ET.parse(asset).getroot()
                w, h = TOKENS["canvasWidth"], TOKENS["dimensions"][kind]
                self.assertEqual(root.get("viewBox"), f"0 0 {w} {h}")
                self.assertEqual((int(root.get("width")), int(root.get("height"))), (w, h))

    def test_full_theme_geometry_and_semantic_parity(self):
        for dark, light, _ in PAIRS:
            a, b = (ET.parse(ROOT / "assets" / p).getroot() for p in (dark, light))
            self.assertEqual(geometry(a), geometry(b), dark)
            for root in (a, b):
                self.assertEqual(root.get("aria-labelledby"), "title desc")
                for tag in ("title", "desc"):
                    node = root.find(NS + tag)
                    self.assertEqual(node.get("id"), tag)
                    self.assertTrue(node.text.strip())

    def test_palette_and_text_contrast(self):
        for dark, light, _ in PAIRS:
            for theme, path in (("dark", dark), ("light", light)):
                c = TOKENS["themes"][theme]
                root = ET.parse(ROOT / "assets" / path).getroot()
                self.assertEqual(root.find(NS + "rect").get("fill"), c["background"])
                for node in root.iter():
                    for attr in ("fill", "stroke"):
                        if attr in node.attrib:
                            self.assertIn(node.get(attr), set(c.values()) | {"none"})
                for node in root.iter(NS + "text"):
                    self.assertGreaterEqual(contrast(node.get("fill"), c["background"]),
                                            TOKENS["limits"]["minTextContrast"], path)

    def test_text_conservative_geometry(self):
        # One em per visible codepoint: conservative source approximation for these
        # short labels, not actual glyph bounds or a browser clipping measurement.
        for dark, light, _ in PAIRS:
            for path in (dark, light):
                root = ET.parse(ROOT / "assets" / path).getroot()
                w, h = int(root.get("width")), int(root.get("height"))
                for node in root.iter(NS + "text"):
                    x, y, f = map(float, (node.get("x"), node.get("y"), node.get("font-size")))
                    self.assertGreaterEqual(x, 6, path)
                    self.assertGreaterEqual(y - f, 6, path)
                    self.assertLessEqual(y + f * 0.25, h - 6, path)
                    self.assertLessEqual(x + f * len(node.text or ""), w - 6, path)

    def test_readme_links_and_non_logo_policy(self):
        source = (ROOT / "README.md").read_text()
        for path in ("docs/DESIGN_SYSTEM.md", "docs/ACCESSIBILITY_GUIDELINES.md"):
            self.assertIn(f"](./{path})", source)
            self.assertTrue((ROOT / path).is_file())
        for name in ("jawareer", "sooqtafahom"):
            root = ET.parse(ROOT / f"assets/projects/{name}.svg").getroot()
            self.assertIn("not an official logo", root.find(NS + "desc").text)


if __name__ == "__main__":
    unittest.main()
