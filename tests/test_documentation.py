"""Offline local Markdown link and command-contract checks for maintained guides."""
import re
import tempfile
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
PAGES = ("README.md", "CONTRIBUTING.md", "SECURITY.md", "SUPPORT.md",
         "CHANGELOG.md", "docs/ARCHITECTURE.md", "docs/SETUP.md",
         "docs/TESTING.md", "docs/DEPLOYMENT.md",
         "docs/PROFILE_GUIDELINES.md", "docs/ENGINEERING_PORTFOLIO.md",
         "docs/portfolio/case-studies/PROFILE_AUTOMATION.md",
         "docs/portfolio/case-studies/ACCESSIBLE_SVG.md",
         "docs/portfolio/REFERENCE_PROJECTS.md", "docs/CI_CD.md", "docs/STATISTICS.md")
COMMANDS = ("python3 scripts/validate_profile.py",
            "python3 -m unittest discover -s tests -v")


def without_fences(source):
    return re.sub(r"(?ms)^ {0,3}[\x60]{3,}[^\n]*\n.*?^ {0,3}[\x60]{3,}[ \t]*$", "", source)


def anchors(source):
    result = set()
    for heading in re.findall(r"(?m)^#{1,6} (.+)$", without_fences(source)):
        slug = re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")
        name, suffix = slug, 1
        while name in result:
            name = f"{slug}-{suffix}"
            suffix += 1
        result.add(name)
    return result


def local_link_errors(root, page):
    source = without_fences(page.read_text(encoding="utf-8"))
    errors = []
    for link in re.findall(r"\]\(([^)\s]+)\)", source):
        parsed = urlsplit(link)
        if parsed.scheme in ("http", "https") or parsed.netloc:
            continue
        target = (page.parent / unquote(parsed.path)).resolve() if parsed.path else page
        if parsed.scheme or not target.is_relative_to(root) or not target.is_file():
            errors.append(link)
        elif parsed.fragment and target.suffix.lower() == ".md":
            if unquote(parsed.fragment) not in anchors(target.read_text(encoding="utf-8")):
                errors.append(link)
    return errors


class DocumentationTests(unittest.TestCase):
    def test_maintained_pages_and_local_links(self):
        for relative in PAGES:
            page = ROOT / relative
            self.assertTrue(page.is_file(), relative)
            self.assertEqual(local_link_errors(ROOT, page), [], relative)

    def test_broken_link_and_anchor_detected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            page = root / "README.md"
            page.write_text("# Start\n[valid](#start)\n[missing](missing.md)\n"
                            "[bad](#unknown)\n[escape](../outside.md)\n", encoding="utf-8")
            self.assertEqual(local_link_errors(root, page),
                             ["missing.md", "#unknown", "../outside.md"])

    def test_offline_commands_match_workflow(self):
        workflow = (ROOT / ".github/workflows/profile-quality.yml").read_text()
        for relative in ("README.md", "docs/SETUP.md", "docs/TESTING.md"):
            source = (ROOT / relative).read_text(encoding="utf-8")
            for command in COMMANDS:
                self.assertIn(command, source, relative)
                self.assertIn("run: " + command, workflow)
        self.assertTrue((ROOT / "scripts/validate_profile.py").is_file())
        self.assertTrue((ROOT / "tests").is_dir())

    def test_scope_and_required_guide_links(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for path in ("docs/ARCHITECTURE.md", "docs/SETUP.md",
                     "docs/TESTING.md", "docs/DEPLOYMENT.md",
                     "SUPPORT.md", "CHANGELOG.md"):
            self.assertIn(f"](./{path})", readme)
        setup = (ROOT / "docs/SETUP.md").read_text(encoding="utf-8")
        self.assertIn("No runtime package installation", setup)
        self.assertIn("there is no application build command".lower(), setup.lower())
        self.assertFalse((ROOT / ".env.example").exists())


if __name__ == "__main__":
    unittest.main()
