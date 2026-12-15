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


    def test_quality_concurrency_preserves_required_check(self):
        source = (ROOT / ".github/workflows/profile-quality.yml").read_text()
        self.assertIn("  validate:\n", source)
        self.assertIn("  push:\n  pull_request:\n  workflow_dispatch:", source)
        self.assertIn("group: \x24{{ github.workflow }}-\x24{{ github.event_name }}-\x24{{ github.ref }}", source)
        self.assertIn("cancel-in-progress: true", source)
        self.assertIn("python3 -m compileall -q scripts tests", source)
        self.assertIn('test "$(git rev-parse HEAD)" = "$GITHUB_SHA"', source)

    def test_refresh_checkout_and_permissions_are_explicit(self):
        source = (ROOT / ".github/workflows/update-profile.yml").read_text()
        refresh, publish = source.split("\n  publish:\n", 1)
        self.assertIn("permissions:\n  contents: read", refresh)
        self.assertNotRegex(refresh, r"(?m)^\s+\w+:\s+write\s*$")
        self.assertIn("ref: \x24{{ github.sha }}\n          persist-credentials: false", refresh)
        self.assertIn("permissions:\n      contents: write", publish)
        self.assertIn("ref: main\n          persist-credentials: true", publish)
        self.assertIn("github.event_name == 'workflow_dispatch' && inputs.publish_branch", publish)
        for job, step in ((refresh, "Generate public statistics"), (publish, "Import verified snapshot")):
            self.assertIn('test "$(git rev-parse HEAD)" = "$GITHUB_SHA"', job)
            self.assertLess(job.index("Verify checkout and Python version"), job.index(step))
        self.assertIn("needs: refresh", publish)
        self.assertIn("artifact-ids: ${{ needs.refresh.outputs.artifact_id }}", publish)
        self.assertNotIn("scripts/update_public_stats.py", publish)

    def test_generated_output_checked_before_artifact_or_write(self):
        source = (ROOT / ".github/workflows/update-profile.yml").read_text()
        refresh, publish = source.split("\n  publish:\n", 1)
        for job, generation, destination in ((refresh, "Generate public statistics", "Upload proposed statistics cards"),
                                             (publish, "Import verified snapshot", "Publish proposed review branch")):
            ordered = (generation, "Validate generated assets",
                       "Run offline regression suite on generated assets", destination)
            positions = [job.index(name) for name in ordered]
            self.assertEqual(positions, sorted(positions))
            self.assertIn("run: python3 -m unittest discover -s tests -v", job)
        self.assertNotIn("continue-on-error:", source)

    def test_read_only_artifacts_require_generated_allowlist(self):
        for filename in ("update-profile.yml", "release-verification.yml"):
            source = (ROOT / ".github/workflows" / filename).read_text()
            self.assertIn("PROFILE_STATS_VERIFY_ONLY=1 python3 scripts/publish_stats_branch.py", source)
            self.assertLess(source.index("PROFILE_STATS_VERIFY_ONLY=1"), source.index("uses: actions/upload-artifact@"))

    def test_api_token_scoped_to_read_only_generation(self):
        main = (ROOT / ".github/workflows/update-profile.yml").read_text()
        refresh, publish = main.split("\n  publish:\n", 1)
        trial = (ROOT / ".github/workflows/release-verification.yml").read_text()
        for source in (refresh, trial):
            self.assertEqual(source.count("PROFILE_STATS_API_TOKEN:"), 1)
            self.assertIn("PROFILE_STATS_API_TOKEN: ${{ github.token }}", source)
            self.assertIn("contents: read", source)
        self.assertNotIn("PROFILE_STATS_API_TOKEN:", publish)
        self.assertIn("id: snapshot", refresh)
        self.assertIn("artifact_id: ${{ steps.snapshot.outputs.artifact-id }}", refresh)
        self.assertLess(publish.index("Download validated snapshot"), publish.index("Import verified snapshot"))

    def test_candidate_artifact_roundtrip_is_read_only(self):
        source = (ROOT / ".github/workflows/release-verification.yml").read_text()
        trial, roundtrip = source.split("\n  artifact-roundtrip:\n", 1)
        self.assertIn("id: snapshot", trial)
        self.assertIn("artifact_id: ${{ steps.snapshot.outputs.artifact-id }}", trial)
        self.assertIn("needs: refresh-trial", roundtrip)
        self.assertIn("artifact-ids: ${{ needs.refresh-trial.outputs.artifact_id }}", roundtrip)
        self.assertIn("persist-credentials: false", roundtrip)
        self.assertIn("--import-snapshot", roundtrip)
        self.assertIn("cmp ", roundtrip)
        self.assertIn("PROFILE_STATS_VERIFY_ONLY=1", roundtrip)
        self.assertNotRegex(source, r"(?m)^\s+\w+:\s+write\s*$")
        self.assertNotIn("PROFILE_STATS_API_TOKEN:", roundtrip)
        self.assertNotIn("git push", roundtrip)

    def test_refresh_inputs_and_serial_execution(self):
        source = (ROOT / ".github/workflows/update-profile.yml").read_text()
        self.assertIn("branches: [main]", source)
        self.assertIn("default: false", source)
        self.assertIn("group: public-profile-statistics", source)
        self.assertIn("cancel-in-progress: false", source)
        self.assertIn("'assets/design-tokens.json'", source)
        self.assertIn("'scripts/validate_profile.py'", source)
        self.assertIn("retention-days: 14", source)
        self.assertIn("if-no-files-found: error", source)

    def test_safe_failure_reporting_without_deployment_or_extra_secrets(self):
        for path in (ROOT / ".github/workflows").glob("*.y*ml"):
            source = path.read_text()
            self.assertNotRegex(source, r"(?im)^\s*continue-on-error:\s*true")
            self.assertNotRegex(source, r"(?i)\x24{{\s*secrets\.")
            self.assertNotRegex(source, r"(?i)\b(?:vercel|hostinger|netlify|render)\b.*\bdeploy\b")
            self.assertIn("if: failure()", source)
            self.assertIn('"$GITHUB_STEP_SUMMARY"', source)
            self.assertIn("timeout-minutes: 5", source)


if __name__ == "__main__":
    unittest.main()
