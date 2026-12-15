# Public inventory reliability — P12

The card counts explicitly public, owned, non-fork repositories, including empty and archived repositories. The profile repository is identified by its name matching the owner case-insensitively. Other repositories are not a claim of completed products. Primary-language counts describe repositories, not lines of code, proficiency or contributions. Null or empty language is unreported. Top three are sorted by count descending, then name. No stars, followers, contribution totals, tokens or private names are generated.

## Implementation

[Generator](../scripts/update_public_stats.py): independent retrieval, eligible-record validation, aggregation, rendering, pair validation and staged replacement. Local requests default to no authentication; hosted read-only generation uses the step-scoped repository token on the fixed public-user API endpoint, with redirects refused. The explicit write-permission publication job makes no inventory API request; it imports the validated same-run read-only artifact and repeats validation. Requests use a stable sort, 100 records per page, a 100-page ceiling, 15-second per-request timeout and 150-second retry/page budget (socket timeouts are not a strict whole-response deadline). HTTP 408/429/500/502/503/504 and rate-indicated 403, transport errors and timeouts retry at most three attempts with 2/4-second backoff and bounded Retry-After/reset handling (maximum 8-second wait). Long rate limits or permanent failures stop with a sanitized error. Malformed JSON/schema, duplicate eligible IDs/names and pagination overflow fail rather than fabricate a partial snapshot. A moving upstream inventory is not a transactional API snapshot; verify again before release.

Both themes use one timezone-aware UTC date and identical semantic content. The full top-language labels are escaped in the accessible description; long labels are shortened visually. Before changing files, render both, enforce static SVG and size/geometry checks, and compare semantic parity. Stage both files in the destination filesystem, replace each atomically and roll back ordinary second-write failures. Two files cannot be atomically renamed together: process termination, disk failure or failed rollback can leave a mixed pair; verify both with the validator and restore the reviewed Git revision before publishing. Local concurrent refreshes are unsupported; hosted jobs are serialized. No generated data is uploaded or committed after a failed check.

## Run and review

```sh
python3 scripts/update_public_stats.py
python3 scripts/validate_profile.py
python3 -O scripts/validate_profile.py
python3 -m unittest discover -s tests -v
```

Networked generation is optional for local development; tests use synthetic fixtures. The explicit validator fails even under optimized Python. On failure do not replace or publish the last reviewed snapshot. Inspect generic errors privately, retry after the rate limit clears, and compare the actual two-card diff before a reviewed PR. No credentials or live commercial records are needed.

P12 connector-derived snapshot dated 2026-12-14 UTC: 9 public repositories, 1 profile, 8 other; JavaScript 3, TypeScript 3, Python 2, 1 unreported. Public search plus each individual repository metadata record was inspected. Cards staged from those verified aggregates using the renderer format; no hosted online refresh dispatched. Revalidate before publication. See [CI/CD](CI_CD.md) and [publication boundaries](DEPLOYMENT.md).

P13: a native Markdown text equivalent (`assets/activity/public-stats.md`) is generated from the same SVG description, staged with both cards, checked for exact consistency and included in the reviewed publication allowlist. Three individual replacements are not a cross-file transaction; rollback and pre-publication checks apply to the complete snapshot.

P17 rejects contradictory nonpublic visibility metadata and responses completing beyond the configured retrieval deadline. This does not make a socket read a hard real-time cancellation. The three-output snapshot remains non-transactional across process crashes; only reviewed verified outputs may be published. See the release trial in [CI/CD](CI_CD.md).
