"""Validate README local references, theme parity and safe SVG structure."""
import re
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
readme = (ROOT / "README.md").read_text(encoding="utf-8")
refs = set(re.findall(r'(?:src|srcset)="\./([^"]+)"', readme))
refs.update(re.findall(r'\]\(\./([^\s)]+)\)', readme))
assert refs, "No local references detected"
for ref in refs:
    target = (ROOT / ref).resolve()
    assert target.is_relative_to(ROOT) and target.is_file(), f"Broken local reference: {ref}"
for path in sorted((ROOT / "assets").rglob("*.svg")):
    root = ET.parse(path).getroot()
    assert root.tag == "{http://www.w3.org/2000/svg}svg", path
    assert root.get("viewBox") and root.get("role") == "img", path
    assert root.find("{http://www.w3.org/2000/svg}title") is not None, path
    for node in root.iter():
        assert node.tag.split("}")[-1] not in {"script", "foreignObject"}, path
        assert not any(k.lower().startswith("on") for k in node.attrib), path
        assert not any(k.split("}")[-1] in {"href", "src"} and not v.startswith("#")
                       for k, v in node.attrib.items()), path
pairs = [
    ("banners/header-dark.svg", "banners/header-light.svg"),
    ("projects/jawareer.svg", "projects/jawareer-light.svg"),
    ("projects/sooqtafahom.svg", "projects/sooqtafahom-light.svg"),
    ("activity/public-stats.svg", "activity/public-stats-light.svg"),
]
for dark, light in pairs:
    a, b = (ET.parse(ROOT / "assets" / p).getroot() for p in (dark, light))
    assert a.get("viewBox") == b.get("viewBox"), dark
    assert list(a.itertext()) == list(b.itertext()), dark
    assert f"assets/{dark}" in refs and f"assets/{light}" in refs, dark
assert "img.shields.io" not in readme, "Unnecessary external image dependency"
assert readme.count("prefers-color-scheme: light") == 4, "Missing light theme"
assert "stars" not in (ROOT / "assets/activity/public-stats.svg").read_text().lower()
print(f"PASS: {len(refs)} local references, {len(pairs)} theme pairs, all SVG structure checks")
