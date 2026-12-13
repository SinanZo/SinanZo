# Profile guidelines — v3.1

- Edit the public profile in README.md. Keep project details public and owner-approved.
- Header, venture and activity assets have separate dark/light palettes, with descriptive alt text.
- Venture cards are original, local SVGs; they are not official company logo assets.
- The public statistics card uses the unauthenticated GitHub public REST API; it excludes private repositories and forks. Counts describe public repositories, not coding proficiency or private work. Stars are intentionally omitted. The live contribution graph remains the authoritative contribution record; do not copy a stale or owner-only total into a public card.
- The weekly refresh runs Mondays at 05:17 UTC if Actions and its write permission are enabled. It also runs on relevant pushes and can be triggered manually. The last successful card remains in place if the API fails. No personal access token is required.
- To refresh locally: run `python3 scripts/update_public_stats.py` and review the generated SVG.
- No private repository names, client information, credentials, visitor counters, or invented accomplishments should be added.
- Review links and rendering in both GitHub themes and on a narrow viewport after edits.
- Quality checks: run `python3 scripts/validate_profile.py` and `python3 -m unittest discover -s tests -v`. The read-only quality workflow validates each push and pull request. The weekly refresh runs the offline tests and validates SVGs before committing.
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
- The scheduled/manual refresh job has a main-ref guard; existing workflow token permission declarations are unchanged. Do not run or merge production-linked automation without the applicable review.
- Offline security tests include tracked-filename hygiene (Git checkout required), static SVG restrictions and workflow source boundaries. No secret contents are read by the filename check. These checks are not platform secret/dependency scanning, account security or deployment assurance.
