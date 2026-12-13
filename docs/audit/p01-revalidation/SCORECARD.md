# P01 live baseline and candidate revalidation

V4.0 P01 revalidation | 2026-12-13 | Public-safe documentation only.

Live main inspected: `0cb2bce162ebb26be1c1987fe9f203e61e827386`. Existing stacked candidate inspected: `9b35bd952873dd91757a2006a9ba385d0cf6d0a8` (PR #8). Historical scores remain intact; this point-in-time audit does not authorize release or remediation. Raw owner security/hosting evidence, private project information, sensitive paths and values are excluded.

Use the unchanged [original 25-control rubric](../ACCEPTANCE_CRITERIA.md), 4 points each; PARTIAL 2 only for specified subchecks; FAIL/BLOCKED 0. No popularity points. Main and candidate are separate scopes. Current live baseline **52/100** (historical 50 +4 S2 +2 S4 -4 E3). Current previously reviewed candidate **70/100** (historical 74 -4 E3); previous acceptance records remain historical, not overwritten. No extra points for this documentation. G1–G4 on live remain based on deployed files; audit drafts are not live governance. Prior S2/S4 owner evidence retained within confirmed scope; no new secret inspection.

| ID | Area | Control | Max | Main status | Main points | Candidate status | Candidate points | Evidence |
|---|---|---|---:|---|---:|---|---:|---|
| G1 | Governance | Scope and change policy | 4 | PARTIAL | 2 | PASS | 4 | RB01,RB02 |
| G2 | Governance | Nine required governance files | 4 | FAIL | 0 | PASS | 4 | RB01 |
| G3 | Governance | Traceability | 4 | FAIL | 0 | PASS | 4 | RB01 |
| G4 | Governance | Controlled delivery | 4 | FAIL | 0 | PASS | 4 | RB01 |
| I1 | Identity | Executive positioning | 4 | PASS | 4 | PASS | 4 | RB02,RB08 |
| I2 | Identity | Capability coverage | 4 | PASS | 4 | PASS | 4 | RB02 |
| I3 | Identity | Bilingual positioning | 4 | PARTIAL | 2 | PASS | 4 | RB02 |
| I4 | Identity | Profile photograph and metadata | 4 | BLOCKED | 0 | BLOCKED | 0 | RB03 |
| V1 | Visual | Local assets and accessibility basics | 4 | PASS | 4 | PASS | 4 | RB04,RB06 |
| V2 | Visual | Theme parity | 4 | PASS | 4 | PASS | 4 | RB04,RB06 |
| V3 | Visual | Rendered usability | 4 | BLOCKED | 0 | BLOCKED | 0 | RB03 |
| E1 | Evidence | Honest metrics design | 4 | PASS | 4 | PASS | 4 | RB02,RB05 |
| E2 | Evidence | Statistics test coverage | 4 | PASS | 4 | PASS | 4 | RB06 |
| E3 | Evidence | Statistics reconciliation | 4 | FAIL | 0 | FAIL | 0 | RB05,RB07 |
| E4 | Evidence | Venture claims | 4 | PARTIAL | 2 | PASS | 4 | RB02,RB08 |
| S1 | Security | Workflow baseline hygiene | 4 | PASS | 4 | PASS | 4 | RB09 |
| S2 | Security | Security assurance | 4 | PASS | 4 | PASS | 4 | RB10 |
| S3 | Security | Change protection assurance | 4 | FAIL | 0 | FAIL | 0 | RB11 |
| S4 | Security | Deployment safety | 4 | PASS | 4 | PASS | 4 | RB09,RB12 |
| Q1 | Engineering | CI evidence | 4 | PASS | 4 | PASS | 4 | RB06 |
| Q2 | Engineering | Reproducible maintenance | 4 | PASS | 4 | PASS | 4 | RB06,RB09 |
| Q3 | Engineering | Portfolio engineering evidence | 4 | BLOCKED | 0 | BLOCKED | 0 | RB07,RB13 |
| D1 | Discoverability | Profile repository metadata | 4 | PARTIAL | 2 | PARTIAL | 2 | RB07 |
| D2 | Discoverability | External links | 4 | BLOCKED | 0 | BLOCKED | 0 | RB08 |
| D3 | Discoverability | Curated public repositories | 4 | FAIL | 0 | FAIL | 0 | RB03,RB07,RB13 |

Main remaining 48; candidate remaining 30. Candidate revalidation excludes this audit documentation's own CI until checked. Neither scope is final accepted. See [issue register](ISSUE_REGISTER.md), [backlog](BACKLOG.md), [evidence](EVIDENCE_REGISTER.md).
