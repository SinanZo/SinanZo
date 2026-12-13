"""Regression checks for executive portfolio architecture and source boundaries."""
import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SECTIONS = (
    "01 — Executive Identity", "02 — Featured Products & Ventures",
    "03 — Engineering Case Studies", "04 — Core Capabilities",
    "05 — Technology Ecosystem", "06 — Engineering Activity",
    "07 — Open Source & Knowledge", "08 — Collaboration & Contact",
)


class ExecutiveReadmeTests(unittest.TestCase):
    def setUp(self):
        self.source = (ROOT / "README.md").read_text(encoding="utf-8")

    def test_eight_sections_in_order(self):
        self.assertEqual(tuple(re.findall(r"(?m)^## (.+)$", self.source)), SECTIONS)

    def test_all_primary_navigation_anchors_present(self):
        for heading in SECTIONS:
            slug = re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")
            self.assertIn(f"](#{slug})", self.source)
        self.assertIn("](#arabic-profile)", self.source)

    def test_compact_matched_header(self):
        for theme in ("dark", "light"):
            root = ET.parse(ROOT / f"assets/banners/header-{theme}.svg").getroot()
            width, height = int(root.get("width")), int(root.get("height"))
            self.assertLessEqual(height / width, 0.19)
        self.assertNotIn("<table", self.source.lower())
        self.assertNotRegex(self.source, r"(?m)^\|.*\|$")

    def test_approved_showcase_and_evidence(self):
        ventures = self.source.split("## 02", 1)[1].split("## 03", 1)[0]
        self.assertEqual(re.findall(r"(?m)^### (.+)$", ventures),
                         ["Jawareer — IT & Marketing Solutions",
                          "SooqTafahom — Digital marketplace initiative"])
        evidence = self.source.split("## 03", 1)[1].split("## 04", 1)[0]
        for link in ("./docs/ENGINEERING_PORTFOLIO.md",
                     "./scripts/update_public_stats.py", "./scripts/validate_profile.py",
                     "./tests/test_public_stats.py"):
            self.assertIn(f"]({link})", evidence)
            self.assertTrue((ROOT / link).is_file())

    def test_native_activity_no_external_badges_or_counters(self):
        self.assertIn("https://github.com/SinanZo#contribution-activity", self.source)
        self.assertNotRegex(self.source, r"(?i)<img[^>]+src=['\"]https?://")
        self.assertNotRegex(self.source, r"!\[[^\]]*\]\(https?://")
        self.assertNotRegex(self.source, r"(?i)visitor.counter|github-readme-stats|shields\.io")
        self.assertIn("not contribution totals", self.source)


if __name__ == "__main__":
    unittest.main()
