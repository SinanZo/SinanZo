# Profile guidelines — v3.1

- Edit the public profile in README.md. Keep project details public and owner-approved.
- Header, venture and activity assets have separate dark/light palettes, with descriptive alt text.
- Venture cards are original, local SVGs; they are not official company logo assets.
- The public statistics card uses the unauthenticated GitHub public REST API; it excludes private repositories and forks. Counts describe public repositories, not coding proficiency or private work. Stars are intentionally omitted. The live contribution graph remains the authoritative contribution record; do not copy a stale or owner-only total into a public card.
- The proposed weekly refresh generates validated downloadable cards Mondays at 05:17 UTC with read-only repository access. It also runs on relevant main pushes and can be triggered manually. Publication requires an owner-reviewed pull request; the last published card remains in place until a reviewed update merges. No personal access token is required.
- To refresh locally: run `python3 scripts/update_public_stats.py` and review the generated SVG.
- No private repository names, client information, credentials, visitor counters, or invented accomplishments should be added.
- Review links and rendering in both GitHub themes and on a narrow viewport after edits.
- Quality checks: run `python3 scripts/validate_profile.py` and `python3 -m unittest discover -s tests -v`. The read-only quality workflow validates each push and pull request. The weekly refresh runs offline tests and validates SVGs before artifact upload or manual review-branch creation.
- External project and social links require periodic manual verification; GitHub-native rendering, mobile layout, account security and other repositories are outside the automated profile checks.
- Keep the public portfolio free of confidential audit findings and unverified credentials.

## V4.0 — P02 maintenance

- Maintain one descriptive text H1, stable section navigation, descriptive link labels, four theme image pairs and image alternatives. Use vertically stacked text rather than wide expertise tables.
- Maintain substantive Arabic content within the RTL/language-marked block; keep English and Arabic descriptions aligned when changing positioning. GitHub may sanitize markup: inspect actual GitHub rendering in both themes and on narrow/wide screens before visual acceptance.
- Keep venture descriptions limited to public offerings and stated initiative goals; avoid unsupported deployment, outcome or founding-year claims. Retain the founding chronology in audit records until reconciled.
- Run both existing quality commands. The validator now checks image source pairing, text H1, internal anchors, Arabic content and disputed-year regressions. Offline tests do not prove live rendering or external link availability.
- Proposed profile repository homepage: https://jawareer.info. Proposed topics: portfolio, full-stack-development, ai-automation, digital-transformation, bilingual, saas. These are recommendations only; no metadata settings changed in P02.
- Keep all existing venture links and public statistics behavior; do not infer popularity or publication rights. See governance evidence and blockers under docs/audit/.

## V4.0 — P03 evidence maintenance

- Keep [engineering portfolio evidence](ENGINEERING_PORTFOLIO.md) grounded in actual repository source and revision-specific CI. Re-run the offline checks after edits; never treat historical success as a new test execution.
- The profile automation is the only selected public demonstration for now. Other projects require explicit selection/publication-rights confirmation and appropriate technical and security review before showcasing. Do not publish sensitive audit findings or associate them with project names.
- Preserve existing profile links, theme assets, automation and evidence boundaries. No external projects, pin settings, hosting settings or account permissions are modified by this evidence document.

## V4.0 — P04 defensive maintenance

- See the [security policy](../SECURITY.md). Static SVG validation now uses a narrow element/attribute allowlist; new asset capabilities require deliberate review and tests.
- The public statistics generator excludes records without explicit public/non-fork flags and a matching owner. Invalid included language metadata fails before card writes. Theme conversion changes paint attributes rather than arbitrary text.
- The scheduled/manual refresh jobs have main-ref guards; scheduled generation is read-only and an explicit manual publication job retains contents-write access for a review branch only. Do not run or merge production-linked automation without the applicable review.
- Offline security tests include tracked-filename hygiene (Git checkout required), static SVG restrictions and workflow source boundaries. No secret contents are read by the filename check. These checks are not platform secret/dependency scanning, account security or deployment assurance.

## V4.1 — Protected refresh maintenance

- The default scheduled/manual generation job uploads only the two validated statistics cards as a 14-day artifact. It has read-only repository contents access and no persisted checkout credential.
- After approved release, an owner may run the refresh on main with the optional publish_branch input enabled. This regenerates and validates the cards, then creates a unique automation/profile-stats-<run>-<attempt> branch if card changes exist. The script rejects unexpected tracked/untracked changes, wrong event/ref and existing review branches. No force push, direct main push, automatic PR creation or auto-approval.
- Open a PR from that branch to main manually, inspect that only the intended two SVG files changed, confirm the validate check succeeds and merge only after review and applicable release approval. Alternatively download the artifact and commit the two validated cards on an owner-created review branch, or regenerate locally from current main.
- GitHub Actions-generated pushes do not themselves guarantee push-triggered CI. The owner-created PR must run normal pull request CI; do not rely on the generation job as the required status check.
- The manual job retains existing repository contents-write capability at job scope; this is not a branch-scoped token. Do not add bypasses, personal tokens or automated PR creation permissions. Actual protected-branch operation remains unverified until an authorized release and owner-run trial.

## P04 — Executive branding maintenance

- Use the approved [account field specification](portfolio/EXECUTIVE_PROFILE.md); actual personal profile settings require owner application and verification. Preserve username and existing photo.
- The owner identifies 2016 as the start of the entrepreneurial journey. Use that exact distinction in both language blocks, not a company founding or registration date. Existing SVGs remain unchanged.
- Contact priority: Jawareer services, verified LinkedIn destination, then reproducible GitHub engineering evidence. Do not add private contact details or unapproved projects. Direct link checks and actual visitor rendering remain separate acceptance gates.

## P06 — Visual system

- Maintain the [design system](DESIGN_SYSTEM.md), [accessibility guidelines](ACCESSIBILITY_GUIDELINES.md) and local design tokens. Five pairs share palette, typography and semantic content. The stats generator reads tokens; keep both variants in sync and retain the existing protected publication boundary. Verify actual GitHub rendering independently.

## P09 — Developer documentation

Current candidate uses five theme pairs and a standard-library Python pipeline. Follow [setup](SETUP.md), [architecture](ARCHITECTURE.md), [testing](TESTING.md) and [publication boundaries](DEPLOYMENT.md). The historical sections above are retained as phase records; current configuration is defined by actual source and workflows. No runtime environment file or application build is required. See [candidate changelog](../CHANGELOG.md) for user-facing changes.

## P11 — CI/CD maintenance

Follow [CI/CD assurance](CI_CD.md). The validate check name and all push/PR triggers are preserved; superseded quality runs are cancelled within the same event/ref group. Refresh remains serialized and the full regression suite now validates generated output before artifact or review-branch publication. No hosted refresh or production release is authorized by these changes.

## P12 — Statistics reliability

Follow [statistics reliability](STATISTICS.md). Use one UTC snapshot, preserve the last reviewed pair on failure and never infer activity totals. The legacy live workflow remains unchanged until approved controlled release.
