# Profile automation architecture

This is the technical architecture of the reviewed candidate, not a description of the older live profile. The repository is a static Markdown/SVG portfolio and a Python standard-library automation project. It does not contain the source of the featured commercial ventures.

## Components

| Component | Responsibility |
|---|---|
| [README](../README.md) | Bilingual identity, approved ventures and engineering evidence |
| [Design tokens](../assets/design-tokens.json) | Shared palette, typography and geometry |
| [Statistics generator](../scripts/update_public_stats.py) | Paginate the public GitHub repository API, filter for explicitly public owned non-fork records, aggregate primary languages, generate dated dark/light cards |
| [Source validator](../scripts/validate_profile.py) | Resolve README references, verify theme mapping, navigation, Arabic markup and SVG structure |
| [Security checks](../scripts/security_checks.py) | Restrict SVG content and support offline defensive checks |
| [Publication helper](../scripts/publish_stats_branch.py) | In an explicitly approved hosted main dispatch, reject unexpected working-tree changes and publish only generated cards to a unique review branch |
| [Quality workflow](../.github/workflows/profile-quality.yml) | Run offline validation and regression tests on pushes and pull requests |
| [Refresh workflow](../.github/workflows/update-profile.yml) | Proposed read-only generation/artifacts and separately guarded review-branch publication |

## Data and trust boundaries

The online generator requests public repository metadata without a personal access token. Only the owner, public/non-fork flags and primary-language values are relevant to the aggregate. Invalid response shapes, invalid included language values or pagination overflow stop generation rather than accepting a partial result. Output is two local SVG cards; the native GitHub contribution graph is separate. No database, application authentication, server, runtime package or external image service is required.

Offline validation and fixture tests do not require network access. The publication job has job-scoped write access, not a branch-scoped token. Its source guards and temporary Git tests do not prove effective hosted branch protection.

See [setup](SETUP.md), [testing](TESTING.md), [deployment boundaries](DEPLOYMENT.md) and the existing [engineering case study](ENGINEERING_PORTFOLIO.md). Actual GitHub rendering, current external links, account security and publication rights are separate evidence gates.

P12 additionally validates eligible repository identity (ID/name), distinguishes profile from other repositories, bounds transient retries, and stages/validates both cards before replacement. See [statistics reliability](STATISTICS.md) for limitations.
