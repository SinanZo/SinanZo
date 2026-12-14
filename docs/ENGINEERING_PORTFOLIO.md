# Sinan Zuaiter (SinanZo) — Engineering portfolio and reproducible evidence

This is the engineering evidence index for [Sinan Zuaiter (SinanZo)](../README.md), Founder & CEO of Jawareer in Amman, Jordan. It documents this public profile repository, not a claim of work performed for any client or employer. Other projects are not selected for public promotion until their rights, security and quality evidence are confirmed.

## Selected demonstration: public GitHub profile automation

**Problem:** maintain a bilingual executive profile with trustworthy, dated public repository statistics, without personal credentials or paid services, with automated generation and reviewed publication.

**Design:** a small Python standard-library pipeline, repository-local SVG assets, a Markdown/HTML profile and read-only CI. A separate scheduled refresh generates validated artifacts with read-only repository access. Explicit owner-triggered publication can create a review branch using job-scoped contents-write access; only an owner-reviewed PR can publish the cards. The profile has no application server, database, external image generator or runtime package dependencies.

```mermaid
flowchart LR
    A[GitHub public REST API] --> B[Public-only filtering and aggregation]
    B --> C[Dark and light SVG cards]
    C --> D[Profile README]
    E[Offline fixture tests] --> F[Quality validator]
    D --> F
    C --> F
    F --> G[Read-only CI evidence]
```

### Engineering decisions

| Decision | Reason | Evidence |
|---|---|---|
| Standard library only | Reduce setup complexity and dependencies | [Generator](../scripts/update_public_stats.py) |
| Public-only repository filter | Avoid exposing private or unrelated repository data | [Statistics tests](../tests/test_public_stats.py) |
| Local theme-matched SVGs | Keep profile assets under version control | [Source validator](../scripts/validate_profile.py) |
| Separate validation and refresh | Keep routine quality checks and scheduled generation read-only; isolate manual publication | [Quality workflow](../.github/workflows/profile-quality.yml) and [refresh workflow](../.github/workflows/update-profile.yml) |
| Bilingual text and descriptive links | Make the portfolio understandable without its graphics | [Profile](../README.md) |
| Explicit evidence boundaries | Separate source correctness from live visual, security and external availability assurance | [Maintenance guidelines](PROFILE_GUIDELINES.md) |

### Reproduce the checks

Use Python 3.10 or newer from the repository root. No package installation or token is needed for offline validation.

```bash
python3 scripts/validate_profile.py
python3 -m unittest discover -s tests -v
```

The offline suite checks data filtering, empty input, pagination, escaping, invalid responses, profile accessibility source rules, navigation, theme mapping and unresolved claim regressions. It also checks the engineering evidence document and workflow boundaries. The normal quality workflow runs these commands automatically on pushes and pull requests.

Optional online refresh: `python3 scripts/update_public_stats.py` uses the public GitHub REST API and updates the local SVGs and matching dated Markdown summary. Review the diff and publish only through an owner-reviewed PR. This is not required for the offline tests.

### Verification and limitations

Inspect the [public workflow history](https://github.com/SinanZo/SinanZo/actions) for exact revision-specific results. A successful test run does not establish live GitHub rendering, account security, external deployment status, legal publication rights or code quality in other repositories.

## Detailed case studies

- [Privacy-conscious profile automation](portfolio/case-studies/PROFILE_AUTOMATION.md): public data filtering, static output, reproducibility and guarded review publication.
- [Accessible bilingual visual engineering](portfolio/case-studies/ACCESSIBLE_SVG.md): local design tokens, theme parity, asset budgets and accessibility verification limits.

Both case studies concern the same approved repository; neither implies an additional approved commercial project. Original reference projects remain [proposals](portfolio/REFERENCE_PROJECTS.md), not implemented products.

## Portfolio selection policy

The profile automation is the only currently selected public demonstration. Further candidate projects require explicit owner approval of the showcase selection and confirmation that code, branding, datasets and other assets may be presented publicly. A public GitHub listing or a software license alone does not prove those rights.

Selection gates: documented purpose and architecture, reproducible setup and checks, revision-matched CI evidence, appropriate license and publication rights, safe public content, security review, and relevant engineering contribution. No project is recommended for pins solely because it is public, popular or has a recent successful unrelated workflow. No changes to pins or other repositories are made by this portfolio.

For maintainers: the [acceptance criteria](audit/ACCEPTANCE_CRITERIA.md) define the separate portfolio-wide acceptance requirements.

See [protected refresh maintenance](PROFILE_GUIDELINES.md#v41--protected-refresh-maintenance) for the proposed publication sequence and its limits.

See the maintained [architecture](ARCHITECTURE.md), [setup](SETUP.md), [testing](TESTING.md) and [publication boundaries](DEPLOYMENT.md) for current candidate instructions. Git is required for the temporary local repository tests; no actual GitHub write credential is required.

## Existing reusable engineering resource

[Bidi HTML Audit](https://github.com/SinanZo/bidi-html-audit) is an existing separately MIT-licensed utility. See its [license](https://github.com/SinanZo/bidi-html-audit/blob/main/LICENSE), [tests and documentation](https://github.com/SinanZo/bidi-html-audit) and [P15 draft maintenance change](https://github.com/SinanZo/bidi-html-audit/pull/11). Its source checks are heuristic, not full browser accessibility verification. The link is a resource reference, not additional rights clearance, pin approval, a released P15 version or a claim of community adoption.
