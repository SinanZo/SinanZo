# Original engineering reference projects — proposed roadmap

These are proposals, not existing repositories, implemented products or approved publication decisions. Do not create empty repositories, copy proprietary code, publish real datasets or grant a license without authorization. Each project must pass a substantive functionality, reproducibility, security, documentation and rights review before a public release or a portfolio pin.

| Proposed repository | Minimum useful implementation | Verification gates |
|---|---|---|
| bilingual-nextjs-starter | English/Arabic locale routing, correct lang/dir, localized metadata, responsive layouts, one accessible form using synthetic content | Typecheck, production build, locale/navigation tests, keyboard and viewport checks |
| analytics-tracking-toolkit | Typed event schema, consent-aware dispatch to a local mock transport, validation and redaction of prohibited fields, deterministic export | Unit/integration tests for validation, consent denial, duplicates and privacy; no live customer events |
| saas-starter-kit | Synthetic tenants, server-enforced tenant isolation and roles, session handling, one functional tenant-scoped resource | Authorization matrix, cross-tenant denial tests, migration/build checks, dependency review |
| ai-automation-lab | Deterministic mock-model workflow, structured input/output validation, redaction, bounded retries and explicit approval for side effects | Offline fixture tests, failure/retry checks, no external paid service or real credentials required |
| engineering-playbook | Original decision records, release and incident runbooks, example CI and reproducible safety checklists using fictional projects | Substantive reviewed content, executable examples, link/command checks, no internal procedures or proprietary templates |
| engineering-portfolio | Optional standalone static evidence index consuming approved case-study manifests, not a duplicate empty profile | At least two distinct authorized projects, validated source/evidence links, accessibility checks, reproducible build |

Suggested sequence: bilingual starter, analytics toolkit, AI lab, then SaaS starter after a threat-model and isolation design review. Keep the portfolio index and playbook in the existing approved profile unless standalone scope is justified. Start from independent public documentation and synthetic fixtures; preserve exact contribution attribution. Avoid unnecessary infrastructure, paid dependencies and automatic production publication. Each eventual repository needs its own rights decision, development branch, tests and review. Existing approved work remains in [the portfolio index](../ENGINEERING_PORTFOLIO.md).
