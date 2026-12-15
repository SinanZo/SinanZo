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

## Phase 02 — 2026-12-13
| Task | Issue | P02 status / action |
|---|---|---|
| T05 | ISS-02 | Done on candidate; bilingual profile and offline checks |
| T06,T14 | ISS-07 | Proposal prepared in profile guidelines; metadata changes not authorized in P02 |
| T11 | ISS-03 | Blocked; actual GitHub screenshots in both themes at wide/narrow widths and photo/pins needed |
| T12 | ISS-04,ISS-08 | Partially done: qualified venture descriptions and removed unresolved year labels; direct external verification and chronology still open |
| T13 | ISS-06,ISS-09 | Open; P03 owner-approved showcase evidence and publication rights |
| T16 | ISS-01,ISS-02,ISS-04 | P02 source checks and six offline regression tests added; existing five tests preserved |
| T17 | ISS-01 | Dedicated stacked PR #2 and exact diff/read-back/CI validation; no merge |

Next: P03 read-only selection and evidence review within approved scope; P04 restricted assurance, P05 independent acceptance. No account settings, external hosting, production branches or unrelated repositories changed.

## Phase 03 — 2026-12-13
| Task | Issue | P03 disposition |
|---|---|---|
| T13 | ISS-06,ISS-09 | Public inventory, README/manifest and source sampling, exact-head CI and license review completed where accessible; final shortlist approval and rights checks pending |
| T18 | ISS-06 | Public-safe profile engineering case study, architecture and reproducible commands added; four regression tests added |
| T19 | ISS-10 | Restricted security/hygiene and publication-rights follow-up for proposed projects; no external repo changes or sensitive public disclosures |
| T20 | ISS-06 | Obtain explicit owner-approved showcase selection, then validate project-specific setup, test evidence, licensing and assets before promotion |
| T21 | ISS-01 | Verify stacked draft PR #3, exact change scope, earlier PR integrity, read-back and final-revision CI |

P03 selection order: primary profile demonstration first; then documented full-stack candidates; then specialized web/frontend/mobile candidates; empty repository not showcase-ready. No names of unrelated projects included here. Actual pins/settings unchanged. Next P04 assurance review under existing restrictions; P03 remaining selection gates stay open.

## Phase 04 — 2026-12-13
| Task | Issue | P04 disposition |
|---|---|---|
| T08 | ISS-05 | Available security/DevOps source and public metadata reviewed; restricted platform/account and effective protection evidence pending |
| T19 | ISS-10 | Additional project hygiene/rights follow-up remains restricted; no unrelated repositories modified |
| T22 | ISS-11 | Add security policy, credential-filename ignore rules, strict static SVG guard and public-statistics safeguards |
| T23 | ISS-11 | Add main-ref refresh job guard without modifying existing permission declarations; production execution not performed |
| T24 | ISS-01,ISS-11 | Verify ten new offline tests, stacked draft PR #4, exact compare, governance read-back and final CI |
| T25 | ISS-05 | Obtain owner-side sanitized platform scanning, account protections, branch/ruleset/exception and deployment mapping evidence; changes only with explicit authorization |

Do not enable settings or run production refresh as part of P04. No sensitive findings published. Next P05 independent acceptance with all remaining mandatory gates explicitly held open.

## Phase 05 — 2026-12-13
| Task | Issue | P05 disposition |
|---|---|---|
| T26 | ISS-12 | Consolidate current scorecard, closure mapping and consistency checks |
| T27 | ISS-07 | Owner applies approved homepage and curated topics; reverify D1 (B06) |
| T28 | ISS-03,ISS-04,ISS-05,ISS-06,ISS-07 | Execute remaining owner-side evidence gates using the final acceptance closure matrix |
| T29 | ISS-01 | Review and release stacked PRs in dependency order only after explicit authorization and integration/protection review; revalidate actual main after each approved merge |

All earlier open tasks remain applicable. No permission changes or release action authorized by P05.

## V4.1 — B03-R01 — 2026-12-13
| Task | Issue | V4.1 disposition |
|---|---|---|
| T25 | ISS-05 | S2 owner evidence reviewed; effective enforcement and deployment mapping still open |
| T30 | ISS-13 | Implement read-only artifact generation and optional manual review-branch publication; verify source and temporary Git remote tests |
| T31 | ISS-13 | After explicit release approval and deployment review, verify hosted generation, owner-triggered review branch, owner-created PR CI and protected merge compatibility |
| T32 | ISS-01 | Reconcile existing PR #6, exact chain and new PR #7; revalidate final CI and score ledger |

No automated PR creation permission is needed. Keep default read-only settings, no bypasses. No settings activation or production merge authorized in this phase.

## V4.1 — B04-R01 — 2026-12-13
| Task | Issue | V4.1 B04 disposition |
|---|---|---|
| T25 | ISS-05 | External mapping evidence verified; effective branch protection still open |
| T31 | ISS-13 | Hosted generation and owner-reviewed publication require separately authorized release/runtime actions |
| T33 | ISS-05 | B04 mapping verification completed; recheck before release if integration scope changes |
| T34 | ISS-01,ISS-13 | Controlled release plan prepared; owner authorization, transition and rollback readiness, exact CI, safe hosted verification and active protection remain gates |

No merge, workflow dispatch, account/settings action or hosting change authorized by B04.

## P03 — Privacy, confidentiality and IP revalidation — 2026-12-13
| Priority | Task | Issues | Owner | Gate |
|---|---|---|---|---|
| P0 | Privately assess potential credential/data exposure and approve incident response if confirmed | PVI-02 | Owner + security reviewer | Sanitized scan evidence; separate authorization for rotation/history actions |
| P1 | Review exact project ownership, contracts, code and asset rights | PVI-01,PVI-04 | Owner + rights holder | Written approval and provenance for selected scope |
| P1 | Review historical metadata, discussions and future commit privacy | PVI-03 | Owner | Private disposition; no history edits without approval |
| P1 | Verify visitor visibility and contribution settings | PVI-05 | Owner + reviewer | Sanitized signed-in/out rendering evidence |
| P2 | Adopt disclosure policy and synthetic template | PVI-06 | Profile maintainer | Approved draft review; no new portfolio publication until cleared |

Do not alter any other repository or visibility. No remediation of protected third-party material without approval.

## P04 — Executive profile and branding revalidation — 2026-12-13
| Priority | Task | Issue | Owner | Completion evidence |
|---|---|---|---|---|
| P1 | Apply approved public account field specification, preserve username/photo | BRI-01 | Owner | Public field read-back and visual verification |
| P1 | Verify exact LinkedIn and SooqTafahom links in normal browser | BRI-02 | Owner/reviewer | Direct destination and identity match |
| P2 | Apply approved repository homepage and curated topics separately | BRI-03 | Owner | Repository metadata read-back |

No account, settings or metadata mutation in this phase.

## P05 — Executive engineering README revalidation — 2026-12-13
| Priority | Task | Evidence gate |
|---|---|---|
| P1 | Review candidate profile in GitHub branch rendering, mobile/tablet/desktop in both themes | Actual viewport evidence, no clipping or illegibility |
| P1 | Preserve fresh public card reconciliation through approved release | Recheck current inventory and actual published cards; approved protected refresh |
| P1 | Review selected project rights and direct links | Owner-approved scope, verified destinations |

No duplicate score deductions or unapproved production actions.

## P06 — Premium visual system — 2026-12-14
P1: inspect actual GitHub candidate at mobile/tablet/desktop in both themes and check signed-out/in profile after approved release; review clipping, scaling, focus and screen-reader behavior. P1: verify approved protected hosted refresh after release; preserve token layout. No release or settings authorization in P06.

## P07 — Public repository engineering review — 2026-12-14
P0: owner-approved rights and deployment mapping for proposed projects; private review and disposition of priority engineering/security findings. P1: isolated exact-revision build/test and current dependency assurance on separately authorized project branches. P1: revalidate profile release readiness after new candidate stages. P2: select approved original public engineering demonstrations; verify rights and actual pins. Empty repositories remain unscored. Individual action register delivered privately.

## P08 — Repository metadata and discoverability — 2026-12-14
P1: apply the approved primary profile fields in [the metadata specification](../portfolio/REPOSITORY_METADATA.md), then retrieve description, homepage and topics from GitHub REST metadata. P1: confirm the exact owner-approved showcase scope, rights and live destinations; apply only appropriate metadata. P2: verify social previews and actual pins in the repository/profile interface. Preserve names, visibility, licenses, repository settings and production branches outside separately authorized actions.

## P09 — Professional repository documentation — 2026-12-14
P1: review and approve this candidate documentation, revalidate complete release stack and verify actual production revision separately. P1: confirm exact additional project scope and rights before repository-specific documentation branches. Preserve existing licenses and do not add unnecessary environment files or fictional build steps. P2: inspect external link destinations and actual GitHub rendering after authorized release.

## P10 — Engineering portfolio and flagship evidence — 2026-12-14
P1: obtain exact project-specific ownership, attribution and disclosure authorization before promoting additional work. P1: validate selected metadata, actual pins and source/CI evidence in the profile interface; do not fill all slots with unapproved projects. P2: implement a substantive independent reference project only after scope and rights review, with real tests and documentation. P1: maintain controlled release and actual GitHub rendering gates.

## P11 — CI/CD and GitHub Actions assurance — 2026-12-14
P0: revalidate the complete release stack, replace legacy direct-main refresh through approved release, then verify effective protection and separately authorized hosted refresh. P1: review matching CI and required validate check for exact revision; review bounded Dependabot action updates after release. P2: review exact runtime/toolchain pinning if reproducibility scope expands; no new paid services. Additional project CI changes require repository-specific authority.

## P12 — Statistics reliability — 2026-12-14
P0: controlled release transition before protection activation and separate approved hosted trial. P1: revalidate inventory and pair before publication; stop on API/rate-limit/schema failures. P1: investigate failure/restore reviewed pair if rollback or process termination leaves a mismatch. Preserve private data and no new services.


## P17 — V4.0 authoritative P16/P17 ledger — 2026-12-14 UTC

Live main 0cb2bce162ebb26be1c1987fe9f203e61e827386 remains unchanged; P16 12-category production baseline 45/100 remains authoritative. The legacy 25-control 52/78 scores are historical and not interchangeable. No points added for staged-only changes. Twelve P16 grouped findings remain open on live, 0 closed on live, 55 points outstanding. This is not a count of every historical subfinding. Final release NO-GO; no 100/100 claim.

| ID | Criterion | Missing | Acceptance action | Dependency |
|---|---|---|---|---|
| R01 | C01 | 3 | Correct account fields and publish the candidate's reconciled personal milestone; verify public read-back | OWNER / RELEASE |
| R02 | C02 | 2 | Release compact theme system; verify actual released profile at all seven widths in both themes | RELEASE |
| R03 | C03 | 4 | Publish tested H1, eight sections, RTL Arabic and descriptive links; confirm actual rendering | RELEASE |
| R04 | C04 | 3 | Release synchronized text equivalent; complete broader keyboard, zoom/reflow and applicable assistive-technology review | RELEASE / OWNER |
| R05 | C05 | 5 | Approve exact showcase scope and apply relevant descriptions, topics, homepages and social preview; verify read-back and pins | OWNER / RIGHTS |
| R06 | C06 | 8 | Approve scope and provenance; run applicable builds/tests in isolated nondeployment context; remedy confirmed findings | RIGHTS / ACCESS |
| R07 | C07 | 5 | Release verified profile documentation; validate setup, architecture and support of other approved projects | RELEASE / RIGHTS |
| R08 | C08 | 6 | Release approved cases and resource link; obtain role, code/asset rights and exact-revision engineering evidence for additional showcases | RELEASE / RIGHTS |
| R09 | C09 | 5 | Suspend legacy workflow, enforce protection, release reviewed workflow; run read-only main refresh and separately authorized review-branch trial; verify actual statistics | OWNER / RELEASE |
| R10 | C10 | 9 | Enable effective rules; verify enforcement, review scanning/account controls, rights/history and deployment scope privately; no external writes | OWNER / RIGHTS |
| R11 | C11 | 3 | Verify exact destinations in normal browser, professional identity, approved metadata and authorized cross-links; record search evidence without ranking promises | OWNER / EXTERNAL AUTH |
| R12 | C12 | 2 | Verify provenance and licensing decision; review Bidi PR #11; separately authorize any release; no adoption claims | OWNER / RIGHTS / RELEASE |

Total 55. Prioritize R09/R10, then controlled release and remaining ownership/access verification. No other repository code modified during continuation.

### Required owner and release gates (ordered)

1. Open repository Actions, select legacy Refresh public profile statistics, and disable the workflow before transition; verify no active production-writing refresh remains. Do not run it for testing.
2. Open Settings > Rules > Rulesets for main; enable the saved production protection only after reviewing its target, required pull request/review and validate check, no force pushes/deletions and minimal approved bypass policy. Verify effective enforcement through current API/UI, not saved configuration. If required review is unavailable, keep release blocked; do not bypass.
3. Approve exact combined diff of [PR #24](https://github.com/SinanZo/SinanZo/pull/24) against current main, including public content, disclosures and deployment boundary. Require exact final CI; no automatic merge, no deletion of historical branches. Only the owner-authorized reviewed PR route may publish. P12 #20 is selected; #21 alternative and all historical drafts preserved; do not merge the old stack again.
4. After approved release, verify actual main SHA, rendered signed-out profile and available authenticated/AT experience; explicitly approve protected hosted refresh/review-branch trial; verify current counts and all three snapshot files. Re-enable the reviewed workflow only after safe source is live and protection verified.
5. Account profile: use https://github.com/settings/profile to set geographic location Amman, Jordan and verify display name/company/website/approved social URL; do not replace photo. Repository About gear: apply proposed relevant description, homepage and curated topics from [discovery plan](../PROFESSIONAL_DISCOVERY.md); read back metadata, inspect social preview and owner-approved pins.
6. Approve exact other repository scope, rights/attribution and license decision privately, verify security settings/alerts/history and deployment mappings read-only. No external hosting/DNS changes. Resolve exact LinkedIn and SooqTafahom links in normal browser; external edits only under separate authority.
7. Independently recalculate the unchanged 100-point model from actual released evidence, including all unresolved engineering and accessibility checks. No final GO until all mandatory criteria pass.


## P18 — Security and confidentiality revalidation (2026-12-14)

R10: owner verifies effective default branch rules, restricted security settings and applicable alerts, account protections, deployment mapping and approved asset/history provenance privately. Verify exact candidate tests before any separately authorized release. Other repository settings and publication unchanged.


## P19 — CI/CD and statistics closure (2026-12-14)

R09: legacy refresh suspension and active strict production ruleset verified; retain both. Independent approval and remaining security gates must be resolved before explicit release authorization. Then verify read-only hosted main refresh and separately approved legitimate review-branch trial; no direct main writes. Candidate allowlist tests pending exact revision CI.


## P19-R01 — 2026-12-15

R09: validate authenticated read-only generation, retained snapshot on long rate limit, redirect refusal and compatible pinned checkout; explicit publication remains a separately authorized trial.


## P19-R02 — 2026-12-15

R09: verify R02 exact revision checks and authorized main read-only and manual review-branch trial; do not bypass or publish automatically.


## P18-R01 — 2026-12-15

R10: verify exact-revision tracked snapshot gate and fixture tests; review platform scanning, account settings, rights and history privately. Maintain active protection and disabled legacy workflow.
