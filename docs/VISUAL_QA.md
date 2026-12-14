# P13 accessibility and visual QA

P13 selects PR #20 (78ca04fdea96046817465f8d72892ec641c8bb7a) as the stronger P12 baseline: bounded overall retrieval, static SVG validation, callable validator and optimized-mode checks. PR #21 remains preserved and unmerged; never merge both alternative P12 drafts as independent increments.

WCAG 2.2 AA scope: non-text content (1.1.1), structure (1.3.1), contrast (1.4.3), images of text (1.4.5), resize/reflow (1.4.4/1.4.10), keyboard (2.1.1), link purpose (2.4.4), focus visible/not obscured (2.4.7/2.4.11), headings (2.4.6), target size (2.5.8), language (3.1.2). Source checks alone cannot certify these criteria. GitHub controls layout, navigation, focus styling, sanitization, native repository cards, avatar, authentication and contribution display; author controls README hierarchy, link wording, images, SVG paint and native text equivalents.

The dated statistics image previously contained counts not conveyed in its static alt text. P13 supplies a native Markdown equivalent generated with both SVG themes and validates exact equivalence; all three files are staged and reviewed together. Do not hardcode dynamic counts into README alt text. Arabic duplicate H3 label becomes native strong text within the existing RTL block.

Local asset inspection, candidate README rendering and live profile rendering are separate evidence classes. No authenticated session is available in a public runner. A blocked or untested viewport receives no visual acceptance credit. See https://www.w3.org/TR/WCAG22/ and https://www.w3.org/WAI/WCAG22/Understanding/reflow.html.

## Browser evidence procedure

Run `node scripts/visual_qa.mjs browser-evidence` from the exact checkout with Node 22+ and installed Chromium. Set `P13_LOCAL_ONLY=1` for the asset-only fixture. The read-only workflow collects 7 widths x 2 themes for local asset gallery, signed-out live profile and exact candidate commit README. Candidate blob layout differs from live profile. Screenshots and JSON record actual theme, images, overflow, anchors, a focus probe, resource timings and SVG getBBox clipping/overlap. Theme mismatch, absent content, navigation failure and actual findings are labeled separately. An error screenshot is not visual acceptance. Keyboard probe is not a complete traversal; timing is not a performance SLA. No authenticated session is available. No secrets or account settings are captured.

The evidence artifact also includes a git archive of the exact README and public assets, so the local fixture can be independently rendered if the hosted browser cannot start. Startup failure must retain diagnostic JSON, never masquerade as a screenshot.

## Executed browser results — 2026-12-14 UTC

Tested implementation revision: 7e090e9120ac0dd097067bb92ef0fcd015ae610e. [Browser run 49235867440](https://github.com/SinanZo/SinanZo/actions/runs/49235867440), [artifact 16726997905](https://github.com/SinanZo/SinanZo/actions/runs/49235867440/artifacts/16726997905), Chrome 158.0.8127.88. Downloaded ZIP inspected: 42 viewport/theme cases, 84 PNGs (viewport and full page), JSON observations and exact public candidate source archive. All 14 signed-out live, 14 exact candidate README and 14 local gallery cases recorded OBSERVED. The first browser attempt failed to initialize (run 49235669534); the corrected rerun provides the evidence, not the failed attempt. No authenticated browser session was available.

| Check | Observed result |
|---|---|
| Viewports | 320, 375, 390, 768, 1024, 1440 and 1920 CSS px in both themes, all three targets |
| Images | Live 56/56, candidate 70/70, local gallery 70/70 image observations loaded; alt text present and selected theme filenames matched |
| Reflow | No document horizontal overflow beyond viewport or author area overflow beyond recorded tolerance; candidate fenced commands had contained scrolling in six narrow cases |
| SVG geometry | Ten candidate SVGs, zero clipped or overlapping text bounding boxes |
| Contrast | Independently recomputed from archived exact SVG source: minimum 5.364:1 light and 5.602:1 dark; all 48 SVG text elements exceed 4.5:1 |
| Keyboard | Live and candidate focus probe succeeded in 28/28 cases; solid focus outline observed. Not full keyboard traversal, screen-reader or focus-obscuration certification |
| Structure | Candidate single H1, ordered section headings, RTL region retained in rendered HTML; no missing link names or broken fragment IDs detected |
| Assets | Ten raw SVGs total 9,634 bytes; observed image resource duration up to 282 ms candidate and 319 ms live, not controlled cold-cache or network benchmark |
| External endpoints | Jawareer.info, Jawareer.com and GitHub endpoints returned HTTP 200; SooqTafahom unverified (transport error), LinkedIn HTTP 999 (automated access restriction); neither unverified result proves outage |

Screenshot review: native candidate text and linked textual statistics equivalent remain usable at 320 px; decorative SVG microtext scales down. GitHub's live mobile navigation has its own horizontal scroll; the candidate blob-view file tree may obscure content around 1024 px. These are platform UI observations, not custom CSS defects. The old live statistics graphic still lacks the candidate's native dated text equivalent. The public photo and displayed name/username were visually observed; the public location field contains company/brand wording rather than the geographic location, an account metadata inconsistency requiring owner correction. Existing photograph preserved. Repository cards are GitHub-native; their public appearance was observed, not an approval of pins, repository rights or all card interactions.

Quality run logs: [push 49235867422](https://github.com/SinanZo/SinanZo/actions/runs/49235867422) and [PR 49235876496](https://github.com/SinanZo/SinanZo/actions/runs/49235876496), each 88 tests OK and validator success including optimized-mode validation, 31 local references, 5 theme pairs. Candidate V3 passes the original narrow/wide both-theme author-content usability check, with essential information available as native text; final live profile after approved release remains a separate gate. I4 fails due observed metadata inconsistency, not unavailable photo. This is bounded Chromium evidence, not WCAG 2.2 AA certification, authenticated inspection, actual touch/assistive-technology test, all external-link verification, or proof of deployment. Artifact retention is finite; preserve the downloaded archive privately.
