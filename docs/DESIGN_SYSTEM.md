# Executive visual design system — V1.0

Scope: local public portfolio assets in the P06 candidate, not an official corporate logo system. Preserve the existing profile photograph and approved identity. Source of truth: [design tokens](../assets/design-tokens.json).

| Component | Canvas | Purpose |
|---|---:|---|
| Hero | 640 × 120 | Compact identity, single red accent |
| Venture cards (two pairs) | 640 × 144 | Plain typographic names and product direction |
| Case-study pair | 640 × 144 | Approved profile automation evidence |
| Activity pair | 640 × 256 | Dated public repository counts and top reported languages |

Palette: dark background #111827, text #F8FAFC, secondary #CBD5E1, muted #94A3B8, accent #FF5261; light background #F6F8FA, text #172033, secondary #475569, muted #57606A, accent #C81D32. Borders are decorative; do not rely on color to convey status. Each theme has identical geometry, content, title and description. All cards are local static SVG, no scripts, external fonts, embedded images, badges or remote logo services. Venture names use ordinary typography; these are not company logo assets.

Typography: Arial/Helvetica/sans-serif; visible text is concise and left aligned; essential name and metric sizes 32–38 SVG units, supporting labels 17–25. All substantive product descriptions and engineering evidence remain native Markdown. Avoid wide tables and repetitive badges. Space sections using standard Markdown headings and paragraphs rather than custom HTML layout. At narrow widths text scales down; SVG labels are supplemental, not a replacement for native text.

Asset budget: 4 KiB per SVG. Validate XML and allowlist, explicit foreground/background contrast at least 4.5:1, theme geometry and text equality, conservative source text bounds and README links. Actual glyph widths, responsive GitHub rendering, focus and screen-reader behavior remain separate verification gates.

The public statistics generator reads tokens and produces both variants with the same dimensions and semantic description. It preserves full top-language labels in the SVG description, shortens unusually long visible labels to fit, and excludes private repositories and forks. Never use contribution counts inferred from repository counts.

See [accessibility guidelines](ACCESSIBILITY_GUIDELINES.md). Run `python3 scripts/validate_profile.py` and `python3 -m unittest discover -s tests -v`. No new runtime packages, hosted workflow dispatch, production change or unauthorized asset publication.
