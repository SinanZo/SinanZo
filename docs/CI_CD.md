# CI/CD assurance — P11

This guide describes the reviewed profile candidate, not the older live default branch. No production deployment is authorized by this guide.

| Workflow | Trigger and boundary | Checks and output |
|---|---|---|
| [Profile quality](../.github/workflows/profile-quality.yml) | Push, pull request, manual; read-only; no persisted checkout credential | Exact event SHA check, Python version floor, syntax compilation, local validator, full offline regression suite |
| [Statistics refresh](../.github/workflows/update-profile.yml) | Weekly Monday 05:17 UTC, relevant main push, default manual generation on main | Read-only exact-event checkout; generation, validator, full regression suite on generated output; two-card artifact retained 14 days |
| Explicit review-branch publication (same refresh workflow) | Manual main dispatch with publish_branch enabled | Main checkout must match event SHA; same post-generation validation; guarded review-branch helper, no automatic PR or merge |

## Design decisions

Quality concurrency is separated by workflow, event and ref; a superseding run in the same group cancels the older run. Push and PR checks remain independent, with no path filters that could leave the required validate check pending. The job name remains validate. Refresh runs share a separate serialized group and are not deliberately cancelled in progress. Design tokens and validator changes are included among relevant main refresh inputs.

Both workflow files use existing full commit-SHA action pins. The runner-provided Python is checked for a 3.10+ version, not an exact reproducible patch version; the runner image is mutable. The project has no runtime package install, lockfile, application build, static type-checker, third-party linter or app E2E environment. Syntax compilation is not a type check or lint check. Do not add costly checks for a nonexistent application. Existing offline integration, security, accessibility source, and documentation tests remain required.

Read-only jobs do not persist checkout credentials. The explicit publish job intentionally retains the checkout credential under job-scoped contents-write permission for its review-branch push. It is not a branch-scoped credential. This is a remaining trust boundary; do not introduce a personal token, bypass or broad PR permissions. Event SHA checks prevent running source fetched from a moved main tip in that dispatch. No publish is attempted before generation and full post-generation checks pass. Failure steps emit generic summaries, never secrets or raw private findings.

Weekly [Dependabot](../.github/dependabot.yml) configuration limits action version PRs to three; review all updates and matching CI before merging. The two workflows serve distinct purposes and neither is redundant. No external deployment integration has been added.

## Evidence and release boundary

The historical default branch refresh uses direct main publication and remains unchanged. The candidate transition must be separately authorized and revalidated before enabling effective branch protection. Quality CI on this draft is not proof that the revised scheduled or manual refresh works on hosted main. See [publication boundaries](DEPLOYMENT.md) and [testing](TESTING.md). Verify actual run IDs and conclusions for the exact revision, confirm required checks are enforced, then separately approve any hosted protected-refresh trial. For failed publication, inspect whether a review branch was created before retrying. Do not force-push, disable required checks, or dispatch production-linked workflows without approval.

P12 adds optimized-mode validation to quality CI and includes statistics test changes in main refresh paths. See [statistics reliability](STATISTICS.md). The candidate hosted refresh remains unexecuted.

## P17 release verification

The dedicated [read-only refresh trial](../.github/workflows/release-verification.yml) runs only on the consolidated release branch, with exact checkout, no persisted credentials, real public data generation, optimized validator and full regression tests. It uploads all three snapshot outputs but cannot publish a Git branch. The production scheduled and explicit manual review-branch workflows still require authorized post-release verification. The visual workflow now also covers the release branch and main for relevant changes. No new external deployment.

P17 continuation: the publication helper independently matches the event SHA and verifies the remote main tip before staging and immediately before its normal non-force review-branch push. A moved or unreadable base fails closed; a remote can still change after the check, so owner review against the current base is mandatory. Visual QA now requires the complete public and local matrix, revision, actual themes, image selection, named links, no page overflow, public focus probes and screenshot files. Unverified external destinations remain explicitly separate; no certification is inferred.

P19-R01: the read-only main and candidate refresh generation steps receive the repository-scoped `github.token` only in their API generation environment, under contents-read permissions. The generator rejects redirects; no personal credential is needed. The explicit publication job imports only the validated same-run read-only artifact; it makes no inventory request and repeats all validation before any review-branch push. Checkout is pinned to verified upstream v6 commit `d23441a48e516b6c34aea4fa41551a30e30af803` (Node 24). Hosted evidence for this revision is pending.

P19-R02: manual main publication depends on successful read-only generation. A pinned Node 24 download action retrieves the artifact by exact ID from the same run. The importer refuses unexpected names, symlinks, oversized files, mismatched native text and dirty tracked outputs; it validates both themes before staged replacement. Publication still requires exact event/main checks and explicit manual approval. No hosted production publication trial has run.

P19-R03: candidate refresh additionally exercises an independent read-only hosted artifact roundtrip at the same event SHA, using the exact artifact ID and production import helper. The three imported files must match the artifact byte-for-byte and pass all validators and regressions. This checks the handoff without a remote push or write permission; it does not constitute a hosted main publication trial.
