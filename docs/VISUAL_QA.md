# P13 accessibility and visual QA

P13 selects PR #20 (78ca04fdea96046817465f8d72892ec641c8bb7a) as the stronger P12 baseline: bounded overall retrieval, static SVG validation, callable validator and optimized-mode checks. PR #21 remains preserved and unmerged; never merge both alternative P12 drafts as independent increments.

WCAG 2.2 AA scope: non-text content (1.1.1), structure (1.3.1), contrast (1.4.3), images of text (1.4.5), resize/reflow (1.4.4/1.4.10), keyboard (2.1.1), link purpose (2.4.4), focus visible/not obscured (2.4.7/2.4.11), headings (2.4.6), target size (2.5.8), language (3.1.2). Source checks alone cannot certify these criteria. GitHub controls layout, navigation, focus styling, sanitization, native repository cards, avatar, authentication and contribution display; author controls README hierarchy, link wording, images, SVG paint and native text equivalents.

The dated statistics image previously contained counts not conveyed in its static alt text. P13 supplies a native Markdown equivalent generated with both SVG themes and validates exact equivalence; all three files are staged and reviewed together. Do not hardcode dynamic counts into README alt text. Arabic duplicate H3 label becomes native strong text within the existing RTL block.

Local asset inspection, candidate README rendering and live profile rendering are separate evidence classes. No authenticated session is available in a public runner. A blocked or untested viewport receives no visual acceptance credit. See https://www.w3.org/TR/WCAG22/ and https://www.w3.org/WAI/WCAG22/Understanding/reflow.html.

## Browser evidence procedure

Run `node scripts/visual_qa.mjs browser-evidence` from the exact checkout with Node 22+ and installed Chromium. Set `P13_LOCAL_ONLY=1` for the asset-only fixture. The read-only workflow collects 7 widths x 2 themes for local asset gallery, signed-out live profile and exact candidate commit README. Candidate blob layout differs from live profile. Screenshots and JSON record actual theme, images, overflow, anchors, a focus probe, resource timings and SVG getBBox clipping/overlap. Theme mismatch, absent content, navigation failure and actual findings are labeled separately. An error screenshot is not visual acceptance. Keyboard probe is not a complete traversal; timing is not a performance SLA. No authenticated session is available. No secrets or account settings are captured.

The evidence artifact also includes a git archive of the exact README and public assets, so the local fixture can be independently rendered if the hosted browser cannot start. Startup failure must retain diagnostic JSON, never masquerade as a screenshot.
