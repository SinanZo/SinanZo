"""Offline security guard tests; synthetic fixtures only, no secret values."""
import subprocess
import tempfile
import sys
import unittest
from unittest.mock import patch
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from security_checks import sensitive_filename, tracked_sensitive_count, tracked_symlink_count, validate_static_svg, scan_tracked_snapshot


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

    def test_extended_filename_hygiene(self):
        for name in ("fixture.keystore", "fixture.ppk", "fixture.kdbx", "id_dsa", "id_ecdsa"):
            self.assertTrue(sensitive_filename(name))
        self.assertFalse(sensitive_filename("fixture.pub"))

    def test_no_tracked_symlinks(self):
        if not (ROOT / ".git").exists():
            self.skipTest("Requires a Git checkout for tracked-path validation")
        self.assertEqual(tracked_symlink_count(ROOT), 0,
                         "Tracked symlink indicator; inspect privately")

    def test_symlink_index_detection(self):
        with tempfile.TemporaryDirectory() as directory:
            def git(*args, data=None):
                return subprocess.run(["git", *args], cwd=directory, input=data,
                                      capture_output=True, check=True).stdout
            git("init", "-q")
            self.assertEqual(tracked_symlink_count(directory), 0)
            blob = git("hash-object", "-w", "--stdin", data=b"synthetic-target").strip().decode()
            git("update-index", "--add", "--cacheinfo", f"120000,{blob},fixture-link")
            self.assertEqual(tracked_symlink_count(directory), 1)

    def test_tracked_snapshot_scans_index_without_logging_values(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            def git(*args):
                return subprocess.run(["git", *args], cwd=root, capture_output=True,
                                      check=True, timeout=15)
            git("init", "-q")
            (root / "safe.md").write_text("ordinary text", encoding="utf-8")
            git("add", "safe.md")
            self.assertEqual(scan_tracked_snapshot(root), (1, 0))
            (root / "untracked.txt").write_text("ghp_" + "x" * 36, encoding="utf-8")
            self.assertEqual(scan_tracked_snapshot(root), (1, 0))
            (root / "safe.md").write_text("ghp_" + "x" * 36, encoding="utf-8")
            self.assertEqual(scan_tracked_snapshot(root), (1, 0))
            git("add", "safe.md")
            self.assertEqual(scan_tracked_snapshot(root), (1, 1))
            (root / "safe.md").write_text("-----BEGIN " + "PRIVATE KEY-----", encoding="utf-8")
            git("add", "safe.md")
            self.assertEqual(scan_tracked_snapshot(root), (1, 1))

    def test_tracked_snapshot_rejects_binary_and_size_overflow(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            def git(*args):
                return subprocess.run(["git", *args], cwd=root, capture_output=True,
                                      check=True, timeout=15)
            git("init", "-q")
            (root / "data").write_bytes(b"a" * 8)
            git("add", "data")
            with patch("security_checks.MAX_TRACKED_BLOB_BYTES", 7):
                with self.assertRaisesRegex(ValueError, "content-size budget"):
                    scan_tracked_snapshot(root)
            (root / "data").write_bytes(b"a\x00b")
            git("add", "data")
            with self.assertRaisesRegex(ValueError, "Unsupported tracked blob"):
                scan_tracked_snapshot(root)

    def test_tracked_snapshot_rejects_symlinks(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            subprocess.run(["git", "init", "-q"], cwd=root, check=True)
            (root / "link").symlink_to("target")
            subprocess.run(["git", "add", "link"], cwd=root, check=True)
            with self.assertRaisesRegex(ValueError, "Unsupported tracked index"):
                scan_tracked_snapshot(root)

    def test_quality_enforces_snapshot_security_gate(self):
        source = (ROOT / ".github/workflows/profile-quality.yml").read_text()
        self.assertIn("run: python3 scripts/security_checks.py", source)
        self.assertLess(source.index("Run tracked snapshot security gate"),
                        source.index("Run offline regression suite"))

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
