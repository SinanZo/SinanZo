# Case study 01 — Privacy-conscious profile automation

**Scope and status:** approved public profile repository demonstration; unreleased candidate. This case study concerns the maintained portfolio code, not client projects, commercial outcomes or a claim of sole authorship.

## Problem statement and objectives

Public engineering profiles need trustworthy, dated activity information without exposing private repository identifiers or requiring credentials. The objectives are repeatable public inventory aggregation, locally hosted graphics, reproducible offline validation and a reviewed publication process.

## Architecture and technology choices

```mermaid
flowchart TD
    A[GitHub public repository API] --> B[Python validation and filtering]
    B --> C[Repository and language counts]
    C --> D[Paired local SVG cards]
    D --> E[Source validator and offline checks]
    E --> F[Proposed artifact or review branch]
    F --> G[Owner-reviewed publication]
```

The [generator](../../../scripts/update_public_stats.py) uses Python 3.10+ standard-library facilities for network requests, JSON, aggregation, escaping and file output. The repository uses Markdown, local SVG, [shared design tokens](../../../assets/design-tokens.json), Git and pinned GitHub Actions. There is no application server, database, personal access token or runtime package installation.

## Implementation approach and engineering challenges

- Paginate public repository metadata; accept only explicitly public, owned, non-fork records. Reject malformed response shapes, invalid included language metadata and incomplete pagination rather than claiming partial totals.
- Aggregate primary-language counts with a stable sort; report the top three and preserve the dated snapshot's limitations. Escape XML text and shorten long visual labels while preserving full top-language labels in the description.
- Generate matching dark/light cards; verify safe SVG, local references, source-level accessibility and semantic parity.
- Separate read-only quality checks and proposed artifact generation from a guarded, explicitly requested review-branch publication job. The publication helper rejects unexpected working-tree changes, wrong event/ref and existing branch names.

The implementation deliberately avoids making a contribution-count, popularity, proficiency or commercial performance claim from repository metadata.

## Security and scalability

Public-only filtering minimizes data exposure. The [quality workflow](../../../.github/workflows/profile-quality.yml) has read-only repository access; the proposed [refresh workflow](../../../.github/workflows/update-profile.yml) isolates its manual write-capable job. Its token is job-scoped, not branch-scoped. Temporary Git tests exercise the [publication helper](../../../scripts/publish_stats_branch.py) without external writes. Do not infer production branch enforcement, complete secret scanning or account-wide security.

Pagination, network timeouts and a 100-page ceiling bound online retrieval; exceeding the ceiling fails rather than silently truncating. Static local assets need no app infrastructure. The design has not been load-tested, and no throughput or scaling guarantee is claimed.

## Accessibility and verification

The cards have descriptive alternatives and SVG title/description elements. Native text and links remain available; the GitHub contribution graph is authoritative. See the [visual engineering case study](ACCESSIBLE_SVG.md).

At [P09 commit 438c71f5](https://github.com/SinanZo/SinanZo/commit/438c71f53cf55a5c441b2faf9f3e5ac6c50adc83), the actual [push CI](https://github.com/SinanZo/SinanZo/actions/runs/49217146267) and [pull request CI](https://github.com/SinanZo/SinanZo/actions/runs/49217154477) passed **64 tests each**, covering filtering, pagination, invalid input, escaping, temporary Git publication tests, documentation and design checks. These are historical revision-specific results, not a new hosted refresh or production release.

Run the reviewed checkout offline:

```sh
python3 scripts/validate_profile.py
python3 -m unittest discover -s tests -v
```

## Preview and known limitations

[Dark statistics card](../../../assets/activity/public-stats.svg) · [Light statistics card](../../../assets/activity/public-stats-light.svg). These are actual local SVG assets, not live profile screenshots. No private screenshots or external commercial data are used. A publication-cleared, actual GitHub screenshot is not established.

The dated card must be revalidated before release. Hosted protected publication, current production rendering, external destination availability and independent account protection remain separate gates. No verified adoption, revenue or load metrics exist in this case study.

## Public source and attribution

[Repository](https://github.com/SinanZo/SinanZo) · [Architecture](../../ARCHITECTURE.md) · [Testing](../../TESTING.md) · [Security](../../../SECURITY.md). This is a maintained public portfolio demonstration; the repository has no standalone open-source license. Publication of these case-study facts is not a grant of redistribution rights or a claim that all contributions were performed by one person.

## Related engineering evidence

Return to the [engineering portfolio index](../../ENGINEERING_PORTFOLIO.md) or [SinanZo profile](../../../README.md). Both case studies document the same approved profile repository, not commercial deployment or rights to other projects.
