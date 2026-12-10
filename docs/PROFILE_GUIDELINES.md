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
