"""Offline regression checks for profile source, without network or browser claims."""
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ProfileContentTests(unittest.TestCase):
    def check(self, transform=lambda text: text, success=True, optimized=False):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for folder in ("assets", "docs", "scripts", "tests"):
                shutil.copytree(ROOT / folder, root / folder, ignore=shutil.ignore_patterns("__pycache__"))
            for name in ("CONTRIBUTING.md", "SECURITY.md", "SUPPORT.md", "CHANGELOG.md"):
                shutil.copyfile(ROOT / name, root / name)
            readme = (ROOT / "README.md").read_text(encoding="utf-8")
            (root / "README.md").write_text(transform(readme), encoding="utf-8")
            result = subprocess.run(
                [sys.executable, *(["-O"] if optimized else []), str(root / "scripts/validate_profile.py")],
                capture_output=True, text=True, timeout=20,
            )
            self.assertEqual(result.returncode == 0, success, result.stdout + result.stderr)

    def test_current_source_passes(self):
        self.check()

    def test_optimized_validator_still_rejects_broken_links(self):
        self.check(lambda s: s + "\n[invalid](./missing-file.md)\n", False, optimized=True)

    def test_missing_alt_fails(self):
        self.check(lambda s: s.replace('alt="Sinan Zuaiter — Founder, CEO and Technology Entrepreneur. Amman, Jordan."', 'alt=""', 1), False)

    def test_broken_navigation_fails(self):
        self.check(lambda s: s.replace("#arabic-profile", "#missing-section", 1), False)

    def test_missing_rtl_fails(self):
        self.check(lambda s: s.replace('dir="rtl"', 'dir="ltr"', 1), False)

    def test_wrong_theme_mapping_fails(self):
        self.check(lambda s: s.replace('srcset="./assets/banners/header-light.svg"', 'srcset="./assets/banners/header-dark.svg"', 1), False)

    def test_unreconciled_year_fails(self):
        self.check(lambda s: s + "\nFounder since 2016\n", False)


if __name__ == "__main__":
    unittest.main()
