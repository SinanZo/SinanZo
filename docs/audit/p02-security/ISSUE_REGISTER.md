# P02 security issue register

V4.0 P02 security revalidation | 2026-12-13 | Public-safe record. Live main `0cb2bce162ebb26be1c1987fe9f203e61e827386`; accepted P01 candidate `ad58871ba4562825e88d04e41a7aed48287c1ee7`. Only primary profile repository changes, on a dedicated draft branch. Earlier nine PRs and original rubric retained. No raw account screenshots, private project identifiers, sensitive filenames, credential values or security alert details published.

| ID | Priority | Controls | Evidence | Finding | Root cause / limitation | Recommended action | Acceptance evidence | Status |
|---|---|---|---|---|---|---|---|---|
| PSI-01 | Critical | SEC-13 | PS05 | Effective change protection not established. | Approved release and protection transition incomplete. | Follow R0–R6; no broad bypass. | Actual enforcement and hosted publication evidence. | OPEN |
| PSI-02 | High | SEC-03–05,07–08 | PS02 | Account access, credential and privacy review incomplete. | Owner-only settings not accessible. | Owner reviews sessions, token scopes/expiry, apps, keys and commit privacy privately. | Sanitized owner evidence for each control. | BLOCKED |
| PSI-03 | High | SEC-06,09–10 | PS03 | Full access inventory and organizational boundaries unverified. | Connector is not a full admin inventory. | Owner verifies authorized applications, collaborators, membership and least privilege. | Approved scope and access review. | BLOCKED |
| PSI-04 | High | SEC-18–20 | PS06 | Complete dependency and confidentiality assurance unavailable. | Path and manifest metadata cannot establish content/history safety. | Private, authorized dependency and history review; separately authorize any corrective action. | Sanitized scan results and owner-approved disposition. | BLOCKED |
| PSI-05 | High | SEC-21 | PS04,PS06,PS07 | Supply-chain maintenance needs continuous reviewed pin checks. | Action maintenance differs across projects. | Add primary candidate pin regression checks and bounded Dependabot action updates; other projects only with approval. | Candidate CI passes; future update PRs reviewed and revalidated. | CANDIDATE IMPLEMENTED |
| PSI-06 | Medium | SEC-16 | PS02 | Code scanning result unavailable. | No verified platform scan result in scope. | Review code-scanning setup and results before requiring checks. | Applicable revision-specific result or documented limitation. | BLOCKED |
| PSI-07 | Medium | SEC-02 | PS01 | Recovery readiness not fully verified. | Configuration evidence is not proof of secure storage. | Confirm recovery materials securely stored and alternatives available. | Owner attestation without codes or key material. | BLOCKED |
| PSI-08 | High | SEC-11–13,17 | PS04,PS05 | Candidate protections not released; actual hosted operation pending. | Existing stacked release remains held. | Revalidate complete stack, release only on approval, test protected publication. | Live approved revision, effective policy and runtime evidence. | OPEN |

These are public-safe issue categories, not sensitive findings or an assertion of compromise. P01 RBA and earlier ISS records remain intact. No additional rubric deductions for overlapping issues.
