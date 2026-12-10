# Profile guidelines — v3.0

- Edit the public profile in README.md. Keep project details public and owner-approved.
- Header, venture and activity assets have separate dark/light palettes, with descriptive alt text.
- Venture cards are original, local SVGs; they are not official company logo assets.
- The public statistics card uses the unauthenticated GitHub public REST API; it excludes private repositories and forks. Counts describe public repositories, not coding proficiency or private work. Stars are intentionally omitted. The live contribution graph remains the authoritative contribution record; do not copy a stale or owner-only total into a public card.
- The weekly refresh runs Mondays at 05:17 UTC if Actions and its write permission are enabled. It also runs on relevant pushes and can be triggered manually. The last successful card remains in place if the API fails. No personal access token is required.
- To refresh locally: run `python3 scripts/update_public_stats.py` and review the generated SVG.
- No private repository names, client information, credentials, visitor counters, or invented accomplishments should be added.
- Review links and rendering in both GitHub themes and on a narrow viewport after edits.
- Installation: extract this archive into a checkout of SinanZo/SinanZo, preserving paths (including .github), review and commit. Do not upload the ZIP itself as the profile README.
