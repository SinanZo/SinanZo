"""Source-level regression checks for the approved profile workflow policy."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class WorkflowPolicyTests(unittest.TestCase):
    def test_all_workflow_action_references_pinned(self):
        workflows = sorted((ROOT / ".github" / "workflows").glob("*.y*ml"))
        self.assertTrue(workflows)
        found = 0
        for path in workflows:
            source = path.read_text(encoding="utf-8")
            for match in re.finditer(r"(?m)^\s*(?:-\s*)?uses:\s*([^#\s]+)", source):
                found += 1
                self.assertRegex(match.group(1), r"^[\w.-]+/[\w./-]+@[0-9a-f]{40}$")
        self.assertGreaterEqual(found, 4)

    def test_no_privileged_pr_trigger(self):
        for path in (ROOT / ".github" / "workflows").glob("*.y*ml"):
            source = path.read_text(encoding="utf-8")
            self.assertNotRegex(source, r"\bpull_request_target\s*:")
            self.assertNotRegex(source, r"\bworkflow_run\s*:")

    def test_quality_job_is_read_only(self):
        source = (ROOT / ".github/workflows/profile-quality.yml").read_text()
        self.assertRegex(source, r"(?m)^permissions:\n  contents: read$")
        self.assertNotRegex(source, r"(?m)^\s+\w+:\s+write\s*$")
        self.assertIn("persist-credentials: false", source)
        self.assertIn("timeout-minutes: 5", source)

    def test_action_updates_are_bounded(self):
        config = (ROOT / ".github/dependabot.yml").read_text(encoding="utf-8")
        self.assertIn('package-ecosystem: "github-actions"', config)
        self.assertIn('directory: "/"', config)
        self.assertIn('interval: "weekly"', config)
        self.assertIn("open-pull-requests-limit: 3", config)
        self.assertNotIn("registries:", config)


if __name__ == "__main__":
    unittest.main()
