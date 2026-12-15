# Accessibility and rendering verification — P06

- Keep one native H1, ordered section headings, descriptive navigation and meaningful image alternatives. Do not encode essential narrative solely in images.
- All five SVG pairs must have matching dimensions, geometry, title/description and visible text; use semantic `role="img"` and valid `aria-labelledby` IDs. Use at least 4.5:1 text contrast against each solid card background, including accent and muted text. Decorative borders are not meaningful UI controls.
- Use the local safe-SVG allowlist and 4 KiB budget. Keep images in a single vertical column. Do not rely on tiny SVG text or color for meaning; the native descriptions and source/evidence links remain available. Statistics are dated; link to the live inventory and native contribution graph.
- The SVG source geometry check uses a conservative one-em-per-codepoint bound for these concise labels; it is not a font engine. Long dynamic language labels are shortened visually, with full top-language names retained in the description.
- Arabic and English source remains substantive; verify actual direction and link reading order in GitHub. Do not add private contact data.

## Owner/browser acceptance matrix

Inspect the reviewed branch on GitHub, not just a local raster preview. Use the exact candidate commit. Record sanitized screenshots and findings for both light and dark at 390 px mobile, 768 px tablet, and 1440 px desktop. At 320 px check narrow reading and zoom. Verify no overflow, clipping, unreadable essential text, broken images, wrong theme, inaccessible links or unexpected horizontal scrolling. Inspect signed-in and signed-out profile views separately after authorized release; keyboard navigation, focus, link purpose and screen-reader announcements require manual checking. Never expose private settings or contribution data.

Automated tests cover source-level semantics, geometry approximation, token contrast, safe XML, reference resolution and theme parity. Browser verification is pending unless separately recorded with actual screenshots. Local asset screenshots alone cannot establish GitHub browser acceptance or I4/V3.

## P13 matrix

Test 320, 375, 390, 768, 1024, 1440 and 1920 CSS px in light and dark. Native dated statistics text is available from the README and generated with the SVGs. The local asset gallery is not the live GitHub profile. See [P13 visual QA](VISUAL_QA.md).
