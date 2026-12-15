"""Local Git integration tests; temporary repositories only, no external writes."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from publish_stats_branch import CARDS, publish, verify_generated_changes


class PublishStatsTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "work"
        self.remote = Path(temp.name) / "remote.git"
        self.root.mkdir()
        self.git("init", "--bare", str(self.remote))
        self.git("init", "-b", "main")
        self.git("config", "user.name", "Fixture")
        self.git("config", "user.email", "fixture@example.invalid")
        for name in CARDS:
            target = self.root / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text("old", encoding="utf-8")
        self.git("add", ".")
        self.git("commit", "-m", "initial")
        self.git("remote", "add", "origin", str(self.remote))
        self.git("push", "origin", "main")
        self.baseline = self.git("rev-parse", "HEAD")
        self.env = {"GITHUB_EVENT_NAME": "workflow_dispatch",
                    "GITHUB_REF": "refs/heads/main",
                    "GITHUB_RUN_ID": "123", "GITHUB_RUN_ATTEMPT": "1",
                    "GITHUB_SHA": self.baseline.decode()}

    def git(self, *args):
        return subprocess.run(["git", *args], cwd=self.root,
                              check=True, capture_output=True, timeout=15).stdout.strip()

    def change(self):
        for name in CARDS:
            (self.root / name).write_text("new", encoding="utf-8")

    def test_publish_only_review_branch(self):
        self.change()
        branch = publish(self.root, self.env)
        self.assertEqual(branch, "automation/profile-stats-123-1")
        self.assertEqual(self.git("ls-remote", "origin", "refs/heads/main").split()[0], self.baseline)
        remote_head = self.git("ls-remote", "origin", f"refs/heads/{branch}").split()[0]
        self.assertEqual(remote_head, self.git("rev-parse", "HEAD"))
        changed = self.git("diff", "--name-only", self.baseline.decode(), "HEAD").decode().splitlines()
        self.assertEqual(set(changed), set(CARDS))

    def test_read_only_allowlist_accepts_only_snapshot_changes(self):
        self.assertEqual(verify_generated_changes(self.root), set())
        self.change()
        self.assertEqual(len(verify_generated_changes(self.root)), 3)
        (self.root / "unexpected.txt").write_text("fixture", encoding="utf-8")
        with self.assertRaises(ValueError):
            verify_generated_changes(self.root)

    def test_read_only_allowlist_rejects_staged_changes(self):
        self.change()
        self.git("add", "--", CARDS[0])
        with self.assertRaises(ValueError):
            verify_generated_changes(self.root)

    def test_no_changes_no_branch(self):
        self.assertIsNone(publish(self.root, self.env))
        self.assertEqual(self.git("ls-remote", "origin", "refs/heads/automation/*"), b"")

    def test_unexpected_worktree_change_rejected(self):
        self.change()
        (self.root / "unexpected.txt").write_text("fixture", encoding="utf-8")
        with self.assertRaises(ValueError):
            publish(self.root, self.env)

    def test_non_manual_or_non_main_rejected(self):
        self.change()
        for changes in ({"GITHUB_EVENT_NAME": "schedule"}, {"GITHUB_REF": "refs/heads/other"},
                        {"GITHUB_RUN_ID": "invalid"}):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                publish(self.root, {**self.env, **changes})

    def test_event_revision_mismatch_rejected(self):
        self.change()
        with self.assertRaisesRegex(ValueError, "Checkout does not match"):
            publish(self.root, {**self.env, "GITHUB_SHA": "a"*40})

    def test_remote_main_advance_rejected(self):
        other = self.root.parent / "other"
        self.git("clone", str(self.remote), str(other))
        def run(*args):
            subprocess.run(["git", *args], cwd=other, check=True,
                           capture_output=True, timeout=15)
        run("switch", "main")
        run("config", "user.name", "Fixture")
        run("config", "user.email", "fixture@example.invalid")
        run("commit", "--allow-empty", "-m", "concurrent maintenance")
        run("push", "origin", "main")
        self.change()
        with self.assertRaisesRegex(ValueError, "Remote main changed"):
            publish(self.root, self.env)
        self.assertEqual(self.git("ls-remote", "origin", "refs/heads/automation/*"), b"")

    def test_existing_review_branch_rejected(self):
        self.change()
        self.git("push", "origin", "HEAD:refs/heads/automation/profile-stats-123-1")
        with self.assertRaises(ValueError):
            publish(self.root, self.env)


if __name__ == "__main__":
    unittest.main()
