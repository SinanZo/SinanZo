# P02 security remediation backlog

V4.0 P02 security revalidation | 2026-12-13 | Public-safe record. Live main `0cb2bce162ebb26be1c1987fe9f203e61e827386`; accepted P01 candidate `ad58871ba4562825e88d04e41a7aed48287c1ee7`. Only primary profile repository changes, on a dedicated draft branch. Earlier nine PRs and original rubric retained. No raw account screenshots, private project identifiers, sensitive filenames, credential values or security alert details published.

| Priority | Task | Issue | Owner | Gate |
|---|---|---|---|---|
| P0 | Controlled release and effective protection | PSI-01,PSI-08 | Owner + reviewer | Revalidate full stack and get separate release/settings authorization; actual hosted trial. |
| P1 | Review sessions, tokens, applications, keys, commit privacy | PSI-02,PSI-03 | Owner | Private current settings review; no revocation/rotation without approval. |
| P1 | Review resolved dependencies and confidential data exposure | PSI-04 | Owner + authorized security reviewer | Private sanitized evidence; no secret retrieval in public reports. |
| P1 | Review primary supply-chain controls | PSI-05 | Profile maintainer | Review candidate pinned-action regression checks and proposed Dependabot updates; merge only on approval. |
| P2 | Evaluate code scanning | PSI-06 | Owner | Verify applicability and successful analysis before making it required. |
| P2 | Verify recovery readiness | PSI-07 | Owner | Confirm independent recovery methods and secure offline storage; never share codes. |

Manual paths: account Settings > Password and authentication, Sessions, Developer settings > Personal access tokens, Applications, SSH and GPG keys, Emails, Organizations, Security log. Repository Settings > Collaborators, Actions > General, Rulesets, Branches, Advanced Security, Deploy keys, GitHub Apps. Repository Security and quality > Dependabot, Secret scanning, Code scanning. Review only; never publish raw settings, tokens, key data or alert details. Other repository changes, credential changes and history rewriting require explicit approval.
