"""Offline checks for the public engineering evidence and workflow boundaries."""
import re
import unittest
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]


class PortfolioEvidenceTests(unittest.TestCase):
    def test_evidence_document_local_links_resolve(self):
        doc = ROOT / "docs" / "ENGINEERING_PORTFOLIO.md"
        content = doc.read_text(encoding="utf-8")
        links = re.findall(r"\]\(([^)]+)\)", content)
        local = [link for link in links if not link.startswith(("https://", "http://", "#"))]
        self.assertGreaterEqual(len(local), 8)
        for link in local:
            target = (doc.parent / unquote(link.split("#", 1)[0])).resolve()
            self.assertTrue(target.is_relative_to(ROOT), link)
            self.assertTrue(target.is_file(), link)

    def test_profile_links_to_evidence(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("](./docs/ENGINEERING_PORTFOLIO.md)", readme)

    def test_offline_reproduction_commands_documented(self):
        doc = (ROOT / "docs/ENGINEERING_PORTFOLIO.md").read_text(encoding="utf-8")
        for command in ("python3 scripts/validate_profile.py", "python3 -m unittest discover -s tests -v"):
            self.assertIn(command, doc)
        self.assertIn("does not establish live GitHub rendering", doc)
        self.assertIn("publication rights", doc)

    def test_workflow_permission_boundaries(self):
        quality = (ROOT / ".github/workflows/profile-quality.yml").read_text(encoding="utf-8")
        refresh = (ROOT / ".github/workflows/update-profile.yml").read_text(encoding="utf-8")
        self.assertRegex(quality, r"(?m)^permissions:\n  contents: read$")
        self.assertRegex(refresh, r"(?m)^permissions:\n  contents: read$")
        self.assertRegex(refresh, r"(?m)^    permissions:\n      contents: write$")
        self.assertIn("persist-credentials: false", quality)
        self.assertNotIn("git push", quality)
        self.assertNotIn("git push", refresh)
        self.assertIn("python3 scripts/publish_stats_branch.py", refresh)
        self.assertIn("persist-credentials: false", refresh)
        self.assertIn("github.event_name == 'workflow_dispatch' && inputs.publish_branch", refresh)
        self.assertRegex(refresh, r"uses: actions/upload-artifact@[0-9a-f]{40}\b")
        self.assertIn("branches: [main]", refresh)
        self.assertIn("python3 -m unittest discover -s tests -v", quality)


if __name__ == "__main__":
    unittest.main()
