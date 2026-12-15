# Issue register

V4.0 | 2026-12-13 | Phase 00 | Public-safe record

Public-safe observations only; detailed security or confidential evidence is not published. OPEN = unresolved; CANDIDATE = proposed fix not yet accepted.

| ID | Controls | Priority | Observation | Status | Closure evidence |
|---|---|---|---|---|---|
| ISS-01 | G1–G4 | P0 | V4 governance and traceability not established on baseline | VERIFIED ON BRANCH | Nine docs, 100-point arithmetic, isolated PR diff |
| ISS-02 | I3 | P1 | Bilingual focus stated; substantive bilingual content not established | OPEN | Verified Arabic/English content |
| ISS-03 | I4,V3 | P1 | Public visual/profile validation incomplete | OPEN | Theme/viewport and photo review |
| ISS-04 | E4,D2 | P1 | External links and public venture evidence not fully verified | OPEN | Link and claim evidence |
| ISS-05 | S2,S3,S4 | P0 | Restricted assurance and deployment verification incomplete | OPEN | Authorized private evidence and public-safe verdict |
| ISS-06 | Q3,D3 | P1 | Curated project technical evidence and showcase review incomplete | OPEN | Approved project evidence and metadata review |
| ISS-07 | D1 | P2 | Profile repository homepage/topics not established | OPEN | Verified relevant metadata |

See [blockers](BLOCKER_REGISTER.md) and [backlog](REMEDIATION_BACKLOG.md). Do not record restricted findings here.

## Phase 01 — 2026-12-13
| ID | Controls | Priority | P01 discovery / follow-up | Status |
|---|---|---|---|---|
| ISS-01 | G1–G4 | P0 | Final P00 CI passed; governance branch remains unmerged | VERIFIED ON BRANCH |
| ISS-02 | I3 | P1 | Explicit bilingual positioning does not establish bilingual content | OPEN |
| ISS-03 | I4,V3 | P1 | Account name/handle and image field present; actual image and viewport rendering unavailable | BLOCKED |
| ISS-04 | E4,D2 | P1 | Two venture destinations retrieved; remaining external destination verification incomplete | OPEN |
| ISS-05 | S2,S3,S4 | P0 | Restricted assurance not expanded in this phase | OPEN |
| ISS-06 | Q3,D3 | P1 | Eight public repositories inventoried; pins and approved showcase scope unavailable | OPEN |
| ISS-07 | D1 | P2 | Profile repository description present; homepage and topics absent | OPEN |
| ISS-08 | E4,D2 | P1 | Public founding/leadership chronology requires reconciliation; distinct milestones may explain differing years | OPEN |
| ISS-09 | D3,Q3 | P1 | Public inventory: one confirmed empty repository, metadata coverage gaps; assess relevance and publication rights before any showcase changes | OPEN |

ISS-08 and ISS-09 refine existing issue groups; no duplicate score deductions. No account or unrelated repository writes authorized by these findings.

## Phase 02 — 2026-12-13
| ID | Controls | P02 disposition |
|---|---|---|
| ISS-01 | G1–G4 | Original governance preserved; separate stacked draft PR #2 |
| ISS-02 | I3 | RESOLVED ON P02 CANDIDATE — substantive English/Arabic profile verified in source and CI |
| ISS-03 | I4,V3 | OPEN — actual photo and GitHub browser rendering not verified |
| ISS-04 | E4,D2 | PARTIALLY RESOLVED — venture descriptions qualified (E4 PASS); live link/identity verification remains open (D2 BLOCKED) |
| ISS-05 | S2,S3,S4 | OPEN — restricted assurance and deployment mapping unchanged |
| ISS-06 | Q3,D3 | OPEN — profile source evidence added; approved external showcase selection and pins remain unverified |
| ISS-07 | D1 | OPEN — homepage and topics proposed only; no settings changed |
| ISS-08 | E4,D2 | MITIGATED ON CANDIDATE — disputed public year labels removed; chronology itself remains unresolved |
| ISS-09 | Q3,D3 | OPEN — no unrelated repository changes |

No newly fabricated accomplishments, certifications or metrics. No score deductions duplicated.

## Phase 03 — 2026-12-13
| ID | Controls | P03 disposition |
|---|---|---|
| ISS-01 | G1–G4 | P00–P02 preserved; separate stacked draft PR #3 |
| ISS-02 | I3 | Prior P02 candidate resolution preserved |
| ISS-03 | I4,V3 | OPEN — actual visual verification remains unavailable |
| ISS-04, ISS-08 | E4,D2 | Qualified descriptions preserved; links and chronology still open |
| ISS-05 | S2,S3,S4 | OPEN — restricted assurance and external deployment mapping |
| ISS-06, ISS-09 | Q3,D3 | PARTIAL PROGRESS — all eight public repository inventories checked, provisional selection and profile demonstration prepared; owner-approved showcase selection, rights, pins and technical acceptance remain incomplete |
| ISS-07 | D1 | OPEN — metadata proposal only |
| ISS-10 | S2,Q3,D3 | OPEN — public project security/hygiene and licensing review requires private follow-up before showcase; no sensitive findings published |

No duplicate score deductions; public records intentionally omit project-specific sensitive findings, file paths and client associations.

## Phase 04 — 2026-12-13
| ID | Controls | P04 disposition |
|---|---|---|
| ISS-01 | G1–G4 | Prior PRs preserved; dedicated stacked draft PR #4 |
| ISS-05 | S2,S3,S4 | PARTIAL PROGRESS — safe source safeguards implemented; platform/account protections and deployment mapping remain unverified |
| ISS-10 | S2,Q3,D3 | OPEN — restricted follow-up and publication rights for additional projects remain outside this implementation |
| ISS-11 | S1,S2,Q2 | MITIGATED ON CANDIDATE — static asset guard, public-data input checks, filename hygiene, private-reporting policy and main-ref refresh guard added and tested |

All earlier non-security issues retain their prior dispositions. No sensitive security findings, secret material or restricted settings details are published; no external repository remediation performed. ISS-11 strengthens already-passing source controls without creating extra points.

## Phase 05 — 2026-12-13
| ID | Controls | P05 disposition |
|---|---|---|
| ISS-01 | G1–G4 | Prior phase history and PRs preserved; authoritative ledger and consistency tests added on P05 candidate |
| ISS-07 | D1 | OPEN — fresh metadata confirms description exists; homepage/topics proposal not applied; explicit blocker B06 now tracks this dependency |
| ISS-12 | G3 | MITIGATED ON CANDIDATE — historical delta tables were not a single current ledger; all 25 statuses and closure mappings now consolidated without changing the rubric |

Other issue dispositions unchanged. Final acceptance withheld. No restricted observations disclosed.

## V4.1 — B03-R01 — 2026-12-13
| ID | Controls | V4.1 disposition |
|---|---|---|
| ISS-05 | S2,S3,S4 | S2 verified PASS based on sanitized owner-side evidence; S3 and S4 remain unresolved |
| ISS-13 | S1,S3,Q2 | Protected-refresh candidate implemented: read-only generation, explicit review-branch publication and local Git regression evidence; hosted operation and enforcement not yet verified |
| ISS-01 | G1–G4 | Existing contribution PR #6 reconciled; separate stacked PR #7 preserves prior heads |

Other issues unchanged. No restricted security details published.

## V4.1 — B04-R01 — 2026-12-13
| ID | Controls | V4.1 B04 disposition |
|---|---|---|
| ISS-05 | S2,S3,S4 | S2 and S4 PASS; S3 remains open pending approved release and effective protection evidence |
| ISS-13 | S1,S3,Q2 | Protected-refresh candidate preserved; hosted operation remains unverified |
| ISS-01 | G1–G4 | PRs #1–#7 preserved; dedicated B04 closure branch and controlled release plan |

B04 closure is scoped to owner-confirmed relevant hosting accounts. Other issues unchanged. No sensitive deployment details published.

## P03 — Privacy, confidentiality and IP revalidation — 2026-12-13
| ID | Severity | Controls | Evidence | Finding | Cause / limitation | Recommended action | Acceptance evidence | Status |
|---|---|---|---|---|---|---|---|---|
| PVI-01 | High | Q3,D3 | PV02,PV03 | Publication rights for additional project code and commercial material are not established. | Public visibility is not authorization. | Owner and rights holder approve precise showcase scope; retain private repositories. | Written scope, rights and license evidence for selected material. | BLOCKED |
| PVI-02 | Critical | S2,Q3 | PV03,PV04 | Content and history confidentiality clearance remains incomplete. | Metadata screening cannot establish content safety. | Authorized private review with redacted results only; if a credential is confirmed, owner approves response and rotation before any history change. | Sanitized evidence and approved disposition; no credential values. | BLOCKED |
| PVI-03 | High | Q3,D3 | PV04,PV05 | Historical metadata and discussion privacy require review. | Existing public history may contain identifying or commercially sensitive information. | Review privately; configure future commit privacy only with approval; do not rewrite history. | Owner-approved disposition and future privacy practice. | OPEN |
| PVI-04 | High | Q3,D3 | PV02,PV03 | Asset, screenshot and document rights/contents not individually cleared. | Binary content and third-party rights require manual inspection. | Review ownership, licenses, consent, screenshot redactions and metadata privately. | Approved asset provenance and disclosure decision per item. | BLOCKED |
| PVI-05 | High | I4,V3,D3 | PV06 | Signed-out versus signed-in rendering and contribution visibility unavailable. | No independent browser inspection. | Owner provides sanitized public and authenticated views without private identities or data. | Rendered views and privacy settings evidence. | BLOCKED |
| PVI-06 | Medium | G1,G3,Q3,D3 | PV07 | Need explicit classification and release gate for future material. | Existing public guidelines lack standalone classification workflow. | Add disclosure policy and synthetic case-study template; review before publishing. | Four classes, approval gates and safe template present and readable. | CANDIDATE IMPLEMENTED |

PVI IDs supplement prior RBA/PSI/ISS records without duplicate score deductions. Public records contain only safe categories, not sensitive findings, names, values or file paths. No claim of confirmed compromise or infringement.

## P04 — Executive profile and branding revalidation — 2026-12-13
| ID | Severity | Controls | Evidence | Finding / limitation | Acceptance | Status |
|---|---|---|---|---|---|---|
| BRI-01 | Medium | I4 | BR01,BR03 | Personal profile fields and public photo rendering not accessible for full verification | Owner applies approved fields and provides public rendering | BLOCKED |
| BRI-02 | High | D2 | BR02,BR04 | Direct external destinations partly inaccessible; chronology distinction owner-approved | Verify exact links and identity consistency without company founding claims | BLOCKED |
| BRI-03 | Medium | D1 | BR05 | Primary repository homepage/topics not applied | Approved metadata read-back | OPEN |

No duplicate deductions; earlier B01/B02/B06 remain applicable.

## P05 — Executive engineering README revalidation — 2026-12-13
| ID | Severity | Controls | Evidence | Finding / action | Status |
|---|---|---|---|---|---|
| RDI-01 | Medium | I1,I2,V1,V2 | RD01,RD03 | Reordered README and compact matched header; case study precedes technical inventory | Implemented candidate |
| RDI-02 | High | E3 | RD02 | RBA-05 candidate inventory reconciled from current public metadata; live remains stale | Candidate resolved; live open |
| RDI-03 | High | V3 | RD03,RD04 | Actual visitor rendering at mobile/tablet/desktop and both themes remains separate from offline checks | BLOCKED pending browser evidence |

Existing rights, metadata, link and release blockers remain; no unapproved projects promoted.

## P06 — Premium visual system — 2026-12-14
| ID | Severity | Controls | Finding | Status |
|---|---|---|---|---|
| VDI-01 | Medium | V1,V2 | Inconsistent palette and small text; unify tokens, hierarchy and five theme pairs | Candidate implemented |
| VDI-02 | Medium | E1,E2,E3 | Future stats refresh must maintain visual layout and safe dynamic labels | Candidate implemented |
| VDI-03 | High | V3 | Actual GitHub viewport, zoom and assistive technology verification not established | BLOCKED |

No duplicate score deductions. Existing B01 and other blockers remain.

## P07 — Public repository engineering review — 2026-12-14
| ID | Priority | Scope | Finding / acceptance requirement | Status |
|---|---|---|---|---|
| ERI-01 | High | Q3,D3 | Individual source audits indicate varied implementation maturity; obtain project-specific rights and showcase authorization before promotion | OPEN |
| ERI-02 | High | Q3 | Exact-revision application testing, dependency and deployment assurance incomplete across public inventory; retain detailed findings privately | OPEN |
| ERI-03 | Medium | G3 | Keep technical scorecards separate from the original portfolio rubric; label historical CI and unavailable execution accurately | Candidate implemented |

No confidential details, sensitive paths, third-party project identifiers or raw alert records added.

## P08 — Repository metadata and discoverability — 2026-12-14
| ID | Priority | Controls | Finding / acceptance requirement | Status |
|---|---|---|---|---|
| MDI-01 | Medium | D1 | Primary profile description is relevant; missing homepage and curated topics require owner application and API read-back | BLOCKED |
| MDI-02 | High | D2,D3 | Other project destinations, development status claims, licensing and publication rights require bounded verification before promotion | OPEN |
| MDI-03 | Medium | D3,V3 | Custom repository social preview and actual pins not exposed by connector | BLOCKED |

Project-specific review and before/proposed values delivered separately. No third-party sensitive findings published.

## P09 — Professional repository documentation — 2026-12-14
| ID | Priority | Finding | Acceptance | Status |
|---|---|---|---|---|
| DOCI-01 | Medium | Developer documentation distributed across prior guides | Clear setup, architecture, testing, support and candidate publication boundaries; local references and commands checked | Candidate implemented |
| DOCI-02 | High | Other project documentation updates require approved scope and ownership review | Exact rights-cleared project list and source-verified instructions | BLOCKED |
| DOCI-03 | Medium | Actual production installation/rendering and external destinations not proven by offline docs tests | Revision-matched execution and approved live verification | OPEN |

## P10 — Engineering portfolio and flagship evidence — 2026-12-14
| ID | Priority | Controls | Finding / acceptance requirement | Status |
|---|---|---|---|---|
| PEI-01 | Medium | E4,Q3 | Approved profile evidence now organized into two distinct technical case studies with bounded claims | Candidate implemented |
| PEI-02 | High | Q3,D3 | Additional repository rights, original contribution, technical readiness and selected showcase scope require approval | BLOCKED |
| PEI-03 | Medium | D3,V3 | Actual pins, metadata and publication-cleared GitHub screenshots unavailable | BLOCKED |

No project-specific sensitive findings disclosed. Reference project ideas are not implementations.

## P11 — CI/CD and GitHub Actions assurance — 2026-12-14
| ID | Priority | Controls | Finding / acceptance requirement | Status |
|---|---|---|---|---|
| CII-01 | Medium | Q1,Q2 | Exact revision, Python floor, syntax and scoped concurrency quality checks | Candidate implemented |
| CII-02 | High | S1,Q1 | Full generated-output regression gate, refresh path coverage and failure reporting | Candidate implemented; hosted trial pending |
| CII-03 | Critical | S3,Q1 | Live legacy refresh still direct-main; configured ruleset disabled | OPEN; separate controlled release approval required |
| CII-04 | Medium | Q2 | Runner image and Python patch not pinned; no unnecessary runtime package or paid checks | Documented limitation |

No other repository security findings published.

## P12 — Statistics reliability — 2026-12-14
| ID | Priority | Controls | Finding / acceptance | Status |
|---|---|---|---|---|
| STI-01 | High | E1,E2,E3 | Unbounded failure behavior, duplicate inventory and missing profile distinction | Candidate implemented |
| STI-02 | High | V1,V2,E2 | Sequential unvalidated writes and assertion-only validator | Candidate implemented; per-file atomic rollback, crash limitation documented |
| STI-03 | Critical | S3,Q1 | Legacy direct-main refresh and inactive ruleset | OPEN; controlled release and hosted trial required |


## P17 — V4.0 authoritative P16/P17 ledger — 2026-12-14 UTC

Live main 0cb2bce162ebb26be1c1987fe9f203e61e827386 remains unchanged; P16 12-category production baseline 45/100 remains authoritative. The legacy 25-control 52/78 scores are historical and not interchangeable. No points added for staged-only changes. Twelve P16 grouped findings remain open on live, 0 closed on live, 55 points outstanding. This is not a count of every historical subfinding. Final release NO-GO; no 100/100 claim.

| ID | Criterion | Severity | Root cause / finding | Production state | Required closure |
|---|---|---|---|---|---|
| R01 | C01 | High | Public geographic metadata mismatch; unsupported founding claim | OPEN | Correct account fields and publish the candidate's reconciled personal milestone; verify public read-back |
| R02 | C02 | Medium | Legacy small-text readability and compact layout | OPEN | Release compact theme system; verify actual released profile at all seven widths in both themes |
| R03 | C03 | Medium | Legacy README lacks native H1 and substantive Arabic profile | OPEN | Publish tested H1, eight sections, RTL Arabic and descriptive links; confirm actual rendering |
| R04 | C04 | High | Graphic-only live statistics; limited keyboard and AT coverage | OPEN | Release synchronized text equivalent; complete broader keyboard, zoom/reflow and applicable assistive-technology review |
| R05 | C05 | Medium | Three missing descriptions; eight without topics; metadata/pins incomplete | OPEN | Approve exact showcase scope and apply relevant descriptions, topics, homepages and social preview; verify read-back and pins |
| R06 | C06 | High | Exact-revision tests/builds incomplete for other projects | OPEN | Approve scope and provenance; run applicable builds/tests in isolated nondeployment context; remedy confirmed findings |
| R07 | C07 | Medium | Reviewed developer and governance docs absent on main | OPEN | Release verified profile documentation; validate setup, architecture and support of other approved projects |
| R08 | C08 | High | Profile cases staged; rights and reproducibility of other showcases incomplete | OPEN | Release approved cases and resource link; obtain role, code/asset rights and exact-revision engineering evidence for additional showcases |
| R09 | C09 | Critical | Legacy direct-main publication and stale public snapshot | OPEN | Suspend legacy workflow, enforce protection, release reviewed workflow; run read-only main refresh and separately authorized review-branch trial; verify actual statistics |
| R10 | C10 | Critical | Inactive production protections; incomplete independent clearance | OPEN | Enable effective rules; verify enforcement, review scanning/account controls, rights/history and deployment scope privately; no external writes |
| R11 | C11 | Medium | Two external destinations unverified; indexing and reciprocal links not established | OPEN | Verify exact destinations in normal browser, professional identity, approved metadata and authorized cross-links; record search evidence without ranking promises |
| R12 | C12 | Medium | Profile license undecided; P15 resource link staged and utility candidate unreleased | OPEN | Verify provenance and licensing decision; review Bidi PR #11; separately authorize any release; no adoption claims |

Continuation: two candidate-level defects addressed: P17-S01 stale checkout/remote-main publication base; P17-V01 incomplete public rendering could pass collector-only job. Both regression-tested in 99-test suite; actual stricter browser workflow status in evidence register. No duplicate score deductions.


## P17 continuation — revision reconciliation (2026-12-14)

P17-V02 (candidate evidence gap): visual workflow path filter omitted docs/audit changes, so governance-only candidate revisions skipped exact-SHA browser collection. Add docs/audit/** to trigger paths; hosted browser verification pending on resulting revision. R09/R10 remain open; no production points awarded.


## P18 — Security and confidentiality revalidation (2026-12-14)

R10 remains OPEN. Effective protection and restricted security/provenance evidence remain incomplete. Candidate tracked-file hygiene strengthened; no claim of a completed content or history scan. No sensitive findings or raw evidence published.


## P19 — CI/CD and statistics closure (2026-12-14)

P19-A01: read-only generation could upload artifacts after unrelated worktree changes; previous allowlist existed only in manual publication. Shared fail-closed worktree gate now applied to both paths. R09 remains OPEN pending authorized release and hosted main/review-branch evidence.


## P19-R01 — 2026-12-15

R09: latest prior trial 49417901209 failed at API retry budget. Scoped read-only authentication, redirect refusal and regression tests implemented on candidate; exact-revision CI pending. R10 remains open.


## P19-R02 — 2026-12-15

R09: R01 rate-limit mitigation verified on hosted read-only candidate. R02 removes the second anonymous retrieval in explicit publish mode and validates same-run artifact import; production trial remains open.


## P18-R01 — 2026-12-15

P18-R01: add required, bounded indexed-text scan for selected high-confidence credential indicators, file modes and content budgets. Redacted aggregate status only; history, platform alerts and other repositories remain unverified.
