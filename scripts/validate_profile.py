"""Validate README local references, theme parity and safe SVG structure."""
import re
from html.parser import HTMLParser
import xml.etree.ElementTree as ET
from pathlib import Path
from security_checks import validate_static_svg

ROOT = Path(__file__).resolve().parents[1]
def require(condition, message):
    if not condition:
        raise ValueError(str(message))


readme = (ROOT / "README.md").read_text(encoding="utf-8")
refs = set(re.findall(r'(?:src|srcset)="\./([^"]+)"', readme))
refs.update(re.findall(r'\]\(\./([^\s)]+)\)', readme))
require(refs, "No local references detected")
for ref in refs:
    target = (ROOT / ref).resolve()
    require(target.is_relative_to(ROOT) and target.is_file(), f"Broken local reference: {ref}")
for path in sorted((ROOT / "assets").rglob("*.svg")):
    root = validate_static_svg(path.read_bytes())
    require(root.tag == "{http://www.w3.org/2000/svg}svg", path)
    require(root.get("viewBox") and root.get("role") == "img", path)
    require(root.find("{http://www.w3.org/2000/svg}title") is not None, path)
    for node in root.iter():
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
    a, b = (ET.parse(ROOT / "assets" / p).getroot() for p in (dark, light))
    require(a.get("viewBox") == b.get("viewBox"), dark)
    require(list(a.itertext()) == list(b.itertext()), dark)
    require(f"assets/{dark}" in refs and f"assets/{light}" in refs, dark)
require("img.shields.io" not in readme, "Unnecessary external image dependency")
require(readme.count("prefers-color-scheme: light") == len(pairs), "Missing light theme")
require("stars" not in (ROOT / "assets/activity/public-stats.svg").read_text().lower(), "Profile validation failed")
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

parser = ProfileHTML()
parser.feed(readme)
require(len(parser.images) == len(pairs), "Expected one fallback per theme pair")
require(all(img.get("alt", "").strip() for img in parser.images), "Missing descriptive image alt text")
require(len(parser.sources) == len(pairs) * 2, "Missing theme image source")
for (dark, light), img, dark_source, light_source in zip(
    pairs, parser.images, parser.sources[::2], parser.sources[1::2]
):
    require(img.get("src") == f"./assets/{dark}", "Incorrect image fallback")
    require(dark_source.get("media") == "(prefers-color-scheme: dark)", "Profile validation failed")
    require(light_source.get("media") == "(prefers-color-scheme: light)", "Profile validation failed")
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
for asset in (ROOT / "assets/banners").glob("*.svg"):
    require("EST. 2016" not in asset.read_text(encoding="utf-8"), "Unreconciled founding-year claim")
for asset in (ROOT / "assets/projects").glob("jawareer*.svg"):
    require("FOUNDED 2016" not in asset.read_text(encoding="utf-8"), "Unreconciled founding-year claim")
require("Founder since 2016" not in readme, "Unreconciled founding-year claim")
print(f"PASS: {len(refs)} local references, {len(pairs)} theme pairs, SVG structure, image alternatives, heading anchors and Arabic source checks")
