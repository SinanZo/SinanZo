"""Offline security guard tests; synthetic fixtures only, no secret values."""
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from security_checks import sensitive_filename, tracked_sensitive_count, validate_static_svg


def svg(body):
    return ('<svg xmlns="http://www.w3.org/2000/svg">' + body + '</svg>').encode()


class SecurityGuardTests(unittest.TestCase):
    def test_all_current_assets(self):
        paths = list((ROOT / "assets").rglob("*.svg"))
        self.assertEqual(len(paths), 10)
        for path in paths:
            validate_static_svg(path.read_bytes())

    def test_active_elements_rejected(self):
        for body in ("<script/>", "<foreignObject/>", "<animate/>", "<image/>", "<style/>"):
            with self.subTest(body=body), self.assertRaises(ValueError):
                validate_static_svg(svg(body))

    def test_external_and_event_attributes_rejected(self):
        for body in ('<rect onclick="noop"/>', '<g style="fill:red"/>',
                     '<rect fill="url(https://example.invalid/a)"/>',
                     '<path href="https://example.invalid/a"/>'):
            with self.subTest(body=body), self.assertRaises(ValueError):
                validate_static_svg(svg(body))

    def test_xml_directives_rejected(self):
        for prefix in (b'<!DOCTYPE svg>', b'<?xml version="1.0"?>'):
            with self.subTest(prefix=prefix), self.assertRaises(ValueError):
                validate_static_svg(prefix + svg("<rect/>"))

    def test_local_paint_reference_allowed(self):
        validate_static_svg(svg('<defs><pattern id="grid"/></defs><rect fill="url(#grid)"/>'))

    def test_sensitive_filename_heuristic(self):
        for path in ("config/.env", ".env.local", "certs/test.pem", "keys/id_ed25519",
                     "nested/credentials.json"):
            self.assertTrue(sensitive_filename(path))
        for path in (".env.example", "docs/SECURITY.md", "assets/header.svg"):
            self.assertFalse(sensitive_filename(path))

    def test_tracked_path_hygiene(self):
        if not (ROOT / ".git").exists():
            self.skipTest("Requires a Git checkout for tracked-path validation")
        self.assertEqual(tracked_sensitive_count(ROOT), 0,
                         "Tracked sensitive-filename indicator; inspect privately")

    def test_refresh_is_main_only_and_pins_checkout(self):
        quality = (ROOT / ".github/workflows/profile-quality.yml").read_text()
        refresh = (ROOT / ".github/workflows/update-profile.yml").read_text()
        self.assertEqual(refresh.count("if: github.ref == 'refs/heads/main'"), 2)
        self.assertNotIn("git push", refresh)
        self.assertIn("publish_branch:", refresh)
        self.assertIn("ref: main", refresh)
        for workflow in (quality, refresh):
            self.assertRegex(workflow, r"uses: actions/checkout@[0-9a-f]{40}\b")
            self.assertNotIn("pull_request_target:", workflow)


if __name__ == "__main__":
    unittest.main()
