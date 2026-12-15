"""Validate README local references, theme parity and safe SVG structure."""
import re
from html.parser import HTMLParser
import xml.etree.ElementTree as ET
from pathlib import Path
from security_checks import validate_static_svg
from update_public_stats import NAMES, semantic_tree, validate_cards, StatsError, text_snapshot
import json
import sys


class ValidationError(ValueError):
    pass


def require(condition, message="Profile source validation failed"):
    if not condition:
        raise ValidationError(str(message))


ROOT = Path(__file__).resolve().parents[1]


class ProfileHTML(HTMLParser):
    """Check source-level accessibility without claiming browser rendering."""

    def __init__(self):
        super().__init__()
        self.images = []
        self.sources = []
        self.arabic_blocks = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "img":
            self.images.append(attrs)
        elif tag == "source":
            self.sources.append(attrs)
        elif tag == "div" and attrs.get("dir") == "rtl" and attrs.get("lang") == "ar":
            self.arabic_blocks += 1



def validate(root=ROOT):
    readme = (root / "README.md").read_text(encoding="utf-8")
    refs = set(re.findall(r'(?:src|srcset)="\./([^"]+)"', readme))
    refs.update(re.findall(r'\]\(\./([^\s)]+)\)', readme))
    require(refs, "No local references detected")
    for ref in refs:
        target = (root / ref).resolve()
        require(target.is_relative_to(root.resolve()) and target.is_file(), f"Broken local reference: {ref}")
    for path in sorted((root / "assets").rglob("*.svg")):
        svg_root = validate_static_svg(path.read_bytes())
        require(svg_root.tag == "{http://www.w3.org/2000/svg}svg", path)
        require(svg_root.get("viewBox") and svg_root.get("role") == "img", path)
        require(svg_root.find("{http://www.w3.org/2000/svg}title") is not None, path)
        for node in svg_root.iter():
            require(node.tag.split("}")[-1] not in {"script", "foreignObject"}, path)
            require(not any(k.lower().startswith("on") for k in node.attrib), path)
            require(not any(k.split("}")[-1] in {"href", "src"} and not v.startswith("#") for k, v in node.attrib.items()), path)
    pairs = [
        ("banners/header-dark.svg", "banners/header-light.svg"),
        ("projects/jawareer.svg", "projects/jawareer-light.svg"),
        ("projects/sooqtafahom.svg", "projects/sooqtafahom-light.svg"),
        ("projects/profile-automation.svg", "projects/profile-automation-light.svg"),
        ("activity/public-stats.svg", "activity/public-stats-light.svg"),
    ]
    for dark, light in pairs:
        a, b = (ET.parse(root / "assets" / p).getroot() for p in (dark, light))
        require(a.get("viewBox") == b.get("viewBox"), dark)
        require(semantic_tree(a) == semantic_tree(b), f"Theme parity failed: {dark}")
        require(f"assets/{dark}" in refs and f"assets/{light}" in refs, dark)
    require("img.shields.io" not in readme, "Unnecessary external image dependency")
    require(readme.count("prefers-color-scheme: light") == len(pairs), "Missing light theme")
    for name in NAMES:
        require("stars" not in (root / "assets/activity" / name).read_text().lower(), "Unexpected popularity metric")
    tokens = json.loads((root / "assets/design-tokens.json").read_text(encoding="utf-8"))
    cards = tuple((root / "assets/activity" / n).read_bytes() for n in NAMES)
    validate_cards(cards, tokens)
    require((root / "assets/activity/public-stats.md").read_bytes() == text_snapshot(cards[0]), "Native statistics text does not match SVG snapshot")
    parser = ProfileHTML()
    parser.feed(readme)
    require(len(parser.images) == len(pairs), "Expected one fallback per theme pair")
    require(all(img.get("alt", "").strip() for img in parser.images), "Missing descriptive image alt text")
    require(len(parser.sources) == len(pairs) * 2, "Missing theme image source")
    for (dark, light), img, dark_source, light_source in zip(
        pairs, parser.images, parser.sources[::2], parser.sources[1::2]
    ):
        require(img.get("src") == f"./assets/{dark}", "Incorrect image fallback")
        require(dark_source.get("media") == "(prefers-color-scheme: dark)")
        require(light_source.get("media") == "(prefers-color-scheme: light)")
        require(dark_source.get("srcset") == f"./assets/{dark}", "Incorrect dark image")
        require(light_source.get("srcset") == f"./assets/{light}", "Incorrect light image")

    headings = re.findall(r"^#{1,6} (.+)$", readme, flags=re.M)
    require(sum(line.startswith("# ") for line in readme.splitlines()) == 1, "Expected one text H1")
    anchors = {re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-") for heading in headings}
    for anchor in re.findall(r"\]\(#([^\s)]+)\)", readme):
        require(anchor in anchors, f"Missing local heading anchor: {anchor}")
    require(parser.arabic_blocks == 1, "Missing Arabic RTL source block")
    arabic = readme.split('<div dir="rtl" lang="ar">', 1)[1].split("</div>", 1)[0]
    require(len(re.findall(r"[\u0621-\u064a]+", arabic)) >= 80, "Arabic profile content is too brief")
    for required in ("جوارير", "الذكاء الاصطناعي", "التحول الرقمي", "سوق تفاهم"):
        require(required in arabic, f"Missing Arabic positioning: {required}")
    for asset in (root / "assets/banners").glob("*.svg"):
        require("EST. 2016" not in asset.read_text(encoding="utf-8"), "Unreconciled founding-year claim")
    for asset in (root / "assets/projects").glob("jawareer*.svg"):
        require("FOUNDED 2016" not in asset.read_text(encoding="utf-8"), "Unreconciled founding-year claim")
    require("Founder since 2016" not in readme, "Unreconciled founding-year claim")
    print(f"PASS: {len(refs)} local references, {len(pairs)} theme pairs, SVG structure, image alternatives, heading anchors and Arabic source checks")


if __name__ == "__main__":
    try:
        validate()
    except (ValueError, OSError, ET.ParseError, StatsError, KeyError, TypeError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        raise SystemExit(1) from None
