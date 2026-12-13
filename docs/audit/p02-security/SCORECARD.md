# P02 security control assessment

V4.0 P02 security revalidation | 2026-12-13 | Public-safe record. Live main `0cb2bce162ebb26be1c1987fe9f203e61e827386`; accepted P01 candidate `ad58871ba4562825e88d04e41a7aed48287c1ee7`. Only primary profile repository changes, on a dedicated draft branch. Earlier nine PRs and original rubric retained. No raw account screenshots, private project identifiers, sensitive filenames, credential values or security alert details published.

The [original 25-control rubric](../ACCEPTANCE_CRITERIA.md) remains unchanged. P01 live **52/100**, candidate **70/100**; no points added. S1=4, S2=4 based on previously accepted applicable account and scanning evidence, S3=0, S4=4 on confirmed mapping scope, in both scopes. Broader P02 owner-only checks below are supplemental assurance checks, not silently added to or substituted for S2. Unavailable checks are never deemed PASS. E3 remains uncorrected in this security phase; no live score change. Final portfolio acceptance withheld.

| ID | Control | Evidence status | Evidence | Limit / next action |
|---|---|---|---|---|
| SEC-01 | 2FA and passkeys | VERIFIED PRIOR | PS01 | Owner-provided configuration already evaluated; no new authentication change. |
| SEC-02 | Recovery methods | PARTIAL EVIDENCE | PS01 | Recovery capability shown; secure storage and independent recovery readiness not demonstrated. |
| SEC-03 | Sessions and devices | BLOCKED | PS02 | Review current sessions and devices in owner settings. |
| SEC-04 | Personal access tokens | BLOCKED | PS02 | Review fine-grained/classic token scopes, expiry and last usage; never share values. |
| SEC-05 | OAuth applications | BLOCKED | PS02 | Review authorized OAuth scopes and necessity. |
| SEC-06 | GitHub Apps | PARTIAL EVIDENCE | PS03 | Connector installation inventory and prior repository integration evidence only; full account authorization review required. |
| SEC-07 | SSH and GPG keys | BLOCKED | PS02 | Owner reviews keys and signing identities; no key material required. |
| SEC-08 | Commit email privacy | BLOCKED | PS02 | Verify current privacy settings and local Git configuration without disclosing address. |
| SEC-09 | Repository collaborators | PARTIAL EVIDENCE | PS03 | Owner role verified; complete collaborator inventory and access necessity not verified. |
| SEC-10 | Organization boundaries | PARTIAL EVIDENCE | PS03 | Connector membership result scoped to available access; owner verifies organization boundaries. |
| SEC-11 | Actions permissions and default token | VERIFIED PRIOR + SOURCE | PS01,PS04 | Prior owner settings plus actual workflow declarations; no expanded permission. |
| SEC-12 | Untrusted pull-request execution | VERIFIED SOURCE / PARTIAL PLATFORM | PS04 | Read-only quality workflow, no privileged PR event in inspected primary source; owner policy previously evaluated. Not a comprehensive sandbox test. |
| SEC-13 | Branch protection and rulesets | FAIL | PS05 | Effective protection not established; controlled release transition outstanding. |
| SEC-14 | Dependabot alerts and security updates | VERIFIED PRIOR | PS01 | Primary repository prior owner evidence; no account-wide assurance. |
| SEC-15 | Secret scanning and push protection | VERIFIED PRIOR | PS01 | Prior owner evidence supports original S2; not a complete history or content scan. |
| SEC-16 | Code scanning | BLOCKED | PS02 | No current revision-specific platform analysis result established. |
| SEC-17 | Security policies | IMPLEMENTED CANDIDATE | PS04 | Primary candidate policy exists; live publication and other repository policies outside this fix. |
| SEC-18 | Resolved dependency vulnerabilities | BLOCKED | PS06 | Manifest/lockfile presence and prior primary alert state do not establish resolved transitive vulnerability status. |
| SEC-19 | Tracked environment/credential filename hygiene | PARTIAL EVIDENCE | PS06 | Path-only screening; no sensitive contents retrieved. Private owner review needed for findings outside primary repo. |
| SEC-20 | Sensitive data in Git history | BLOCKED | PS02,PS06 | No exhaustive history/content scan; no claim of absence. |
| SEC-21 | Workflow supply chain | IMPLEMENTED CANDIDATE / PARTIAL INVENTORY | PS04,PS06,PS07 | Primary pinned action checks and proposed reviewed version updates; other public workflows need separately authorized remediation. |
| SEC-22 | Deployment boundaries | VERIFIED PRIOR | PS08 | Confirmed scope retained; recheck immediately before release. |

See [issues](ISSUE_REGISTER.md), [backlog](BACKLOG.md), [evidence](EVIDENCE_REGISTER.md).
