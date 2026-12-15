# Case study 02 — Accessible bilingual visual engineering

**Scope and status:** a second technical workstream within the same approved public profile repository; not a separate product or an external client case study. The reviewed candidate is not yet released.

## Problem statement and objectives

A bilingual executive portfolio needs consistent visual hierarchy across themes while keeping the information understandable when graphics are unavailable or scaled down. Objectives: compact, lightweight local graphics; meaningful alternative text; equivalent information across themes; native English/Arabic descriptions and reproducible source-level quality checks.

## Architecture and technology choices

The [design tokens](../../../assets/design-tokens.json) specify two palettes, shared component dimensions, typography and size/contrast limits. Native Markdown and HTML provide substantive text, ordered navigation and Arabic RTL source. Five paired SVG components cover the hero, two venture cards, an engineering case-study card and dated public statistics. The [generator](../../../scripts/update_public_stats.py) reads the same tokens for dynamic cards. A narrow [static SVG validator](../../../scripts/security_checks.py) rejects unsafe XML capabilities. No unofficial logos, external image-service dependency or runtime browser scripting is needed for these assets.

## Implementation approach and engineering challenges

- Preserve the red, dark and neutral visual identity with a 640-unit canvas, compact hero and concise labels.
- Keep geometry, visible text, title and description equivalent across each light/dark pair.
- Use explicit foreground/background colors and a 4.5:1 minimum text-contrast target.
- Use local safe SVG and a 4 KiB per-file budget; maintain native prose, descriptive links and image alternatives.
- Use conservative source geometry checks rather than pretending character-count bounds establish actual glyph widths; test real browser rendering separately.

The P06 implementation corrected an overly long hero subtitle after the initial CI flagged a source-bound issue. Full professional positioning remained in native text; the tests were not weakened.

## Security and scalability strategy

Static assets reduce the need for external image providers. The safe-SVG allowlist, token-based styling, asset budget and deterministic theme parity checks are reusable for future reviewed changes. This is a maintainability and size-budget strategy, not a measured page-speed or traffic-capacity result. New images and disclosures require rights review and static safety checks.

## Accessibility and testing

Source checks cover SVG title/description, accessible naming, image alternatives, paired geometry/text, colors and contrast, size limits, heading anchors and Arabic markup. Actual GitHub keyboard navigation, assistive technology behavior and narrow/wide rendering remain manual acceptance gates. No WCAG certification is claimed.

At [P06 commit 8142ff31](https://github.com/SinanZo/SinanZo/commit/8142ff31b673ec02223318d6ebd7844127adabf8), the [final push CI](https://github.com/SinanZo/SinanZo/actions/runs/49179759481) and [final PR CI](https://github.com/SinanZo/SinanZo/actions/runs/49179764821) passed 60 tests each. The [P09 revision](https://github.com/SinanZo/SinanZo/commit/438c71f53cf55a5c441b2faf9f3e5ac6c50adc83) retained the assets; the [P09 PR CI](https://github.com/SinanZo/SinanZo/actions/runs/49217154477) passed 64 tests.

## Verified outcomes

| Metric | Reviewed P09 asset snapshot |
|---|---:|
| Local SVG files | 10 |
| Matching theme pairs | 5 |
| Combined raw SVG bytes | 9,004 |
| Largest raw SVG file | 1,256 bytes |
| Text-contrast target | At least 4.5:1 |

The measured values describe repository files, not compressed transfer size, live rendering or visitor behavior. P06 source contrast and local-browser asset checks were performed separately from GitHub rendering; no current GitHub screenshot or current viewport acceptance is claimed here.

## Approved asset previews and limitations

[Dark hero](../../../assets/banners/header-dark.svg) · [Light hero](../../../assets/banners/header-light.svg) · [Case-study card](../../../assets/projects/profile-automation.svg). These are the reviewed portfolio's own SVGs, not photographs or GitHub interface screenshots. Actual GitHub profile screenshots remain pending public-safe visual review. No client screenshots, trademarks represented as official logos, or private material are included.

## Public source and attribution

[Repository](https://github.com/SinanZo/SinanZo) · [Design system](../../DESIGN_SYSTEM.md) · [Accessibility guidelines](../../ACCESSIBILITY_GUIDELINES.md) · [Design tests](../../../tests/test_design_system.py). The case concerns this approved portfolio's maintained design system, not a claim of sole authorship or a grant of rights beyond the existing repository state.

## Related engineering evidence

Return to the [engineering portfolio index](../../ENGINEERING_PORTFOLIO.md) or [SinanZo profile](../../../README.md). Both case studies document the same approved profile repository, not commercial deployment or rights to other projects.

## Subsequent actual browser evidence

The [P13 visual QA report](../../VISUAL_QA.md) supersedes the earlier pending browser note: signed-out GitHub and candidate README observed at seven widths in both themes. P16 independently reran the profile matrix ([run](https://github.com/SinanZo/SinanZo/actions/runs/49299426119)). Historical asset byte figures above remain revision-specific. Authenticated, assistive-technology and post-release verification remain open.
