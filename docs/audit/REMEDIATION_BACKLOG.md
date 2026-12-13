# Remediation backlog

V4.0 | 2026-12-13 | Phase 00 | Public-safe record

| Task | Issue | Phase | Action | Acceptance gate | Status |
|---|---|---|---|---|---|
| T01 | ISS-01 | P00 | Establish nine governance documents | G1–G3 | Verified on branch |
| T02 | ISS-01 | P00 | Dedicated branch, PR, read-back and exact diff verification | G4 | Verified on branch |
| T03 | ISS-03 | P01 | Read-only review of account identity and both themes on wide/narrow viewport | I4,V3 | Open |
| T04 | ISS-04 | P01 | Verify public links and qualify venture claims | E4,D2 | Open |
| T05 | ISS-02 | P02 | Add owner-safe bilingual profile content without replacing existing features | I3 | Open |
| T06 | ISS-07 | P02 | Review relevant profile repository metadata and supported update path | D1 | Open |
| T07 | ISS-06 | P03 | Audit owner-approved public showcase projects and pins; no unrelated writes | Q3,D3 | Open |
| T08 | ISS-05 | P04 | Obtain private security and deployment evidence; approvals before settings changes | S2,S3,S4 | Open |
| T09 | All | P05 | Re-run applicable checks against final revision and reconcile score | All | Open |

Dependencies: T02 before acceptance of T01; T03/T04 before profile redesign; ownership and deployment review before project changes; restricted approvals before permission/security changes. No scope expansion by implication.

## Phase 01 — 2026-12-13
| Task | Issue | Phase | Action | Gate | Status |
|---|---|---|---|---|---|
| T10 | ISS-01 | P01 | Confirm final P00 push and PR CI job results | G4,Q1 | Done |
| T11 | ISS-03 | P01/P02 | Obtain current GitHub profile screenshots at narrow/wide viewport in both themes; verify professional photo, public account fields and pins | I4,V3,D3 | Blocked by visual access |
| T12 | ISS-04,ISS-08 | P01/P02 | Recheck inaccessible venture/social URLs using a normal browser; reconcile founder vs establishment milestone with owner evidence | E4,D2 | Open |
| T13 | ISS-06,ISS-09 | P03 | Select owner-approved projects; confirm publication rights and relevance; audit reproducible evidence before changes | Q3,D3 | Open |
| T14 | ISS-07 | P02 | Prepare profile-repository homepage and curated topic proposal; do not change settings during discovery | D1 | Open |
| T15 | ISS-01 | P01 | Append public-safe discovery records to existing draft PR; revalidate exact scope, arithmetic and latest CI | G1–G4 | Candidate |

T03 and T04 partially executed; T07 inventory stage executed, pins and technical acceptance remain incomplete. No destructive, visibility, account, production or unrelated repository changes.
