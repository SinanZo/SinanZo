"""Offline evidence-contract checks; no external URL or authorship verification."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASES = ("PROFILE_AUTOMATION.md", "ACCESSIBLE_SVG.md")
BASE = ROOT / "docs/portfolio/case-studies"


class CaseStudyTests(unittest.TestCase):
    def test_both_case_studies_integrated_and_source_linked(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        index = (ROOT / "docs/ENGINEERING_PORTFOLIO.md").read_text(encoding="utf-8")
        for name in CASES:
            source = (BASE / name).read_text(encoding="utf-8")
            self.assertIn(f"](./docs/portfolio/case-studies/{name})", readme)
            self.assertIn(f"](portfolio/case-studies/{name})", index)
            self.assertIn("https://github.com/SinanZo/SinanZo", source)
            self.assertIn("## Problem statement and objectives", source)
            self.assertIn("## Architecture and technology choices", source)
            self.assertIn("## Implementation approach and engineering challenges", source)
            self.assertRegex(source, r"(?m)^## Security and scalability")
            self.assertIn("## Public source and attribution", source)
            self.assertIn("candidate", source)
            self.assertIn("https://github.com/SinanZo/SinanZo/actions/runs/", source)

    def test_asset_snapshot_metrics_match_actual_files(self):
        source = (BASE / "ACCESSIBLE_SVG.md").read_text(encoding="utf-8")
        assets = list((ROOT / "assets").rglob("*.svg"))
        sizes = [p.stat().st_size for p in assets]
        # Dynamic statistics cards can change size after a reviewed refresh.
        # Current size budgets remain tested in test_design_system.py.
        self.assertIn(f"| Local SVG files | {len(sizes)} |", source)
        self.assertIn(f"| Matching theme pairs | {len(sizes) // 2} |", source)
        self.assertIn("| Combined raw SVG bytes | 9,004 |", source)
        self.assertIn("| Largest raw SVG file | 1,256 bytes |", source)
        self.assertTrue(all(0 < n <= 4096 for n in sizes))

    def test_reference_projects_are_proposals_not_public_claims(self):
        source = (ROOT / "docs/portfolio/REFERENCE_PROJECTS.md").read_text(encoding="utf-8")
        names = set(re.findall(r"(?m)^\| ([a-z-]+) \|", source))
        self.assertEqual(names, {"engineering-portfolio", "bilingual-nextjs-starter",
                                 "saas-starter-kit", "ai-automation-lab",
                                 "analytics-tracking-toolkit", "engineering-playbook"})
        self.assertIn("proposals, not existing repositories", source)
        self.assertIn("Do not create empty repositories", source)


if __name__ == "__main__":
    unittest.main()
