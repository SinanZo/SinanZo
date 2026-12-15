"""Fail-closed release browser evidence gate; no network or credentials."""
import json
from pathlib import Path
import re
import sys

WIDTHS = (320, 375, 390, 768, 1024, 1440, 1920)
THEMES = ("light", "dark")
TARGETS = ("local-assets", "live-profile", "candidate-readme")
PAIRS = (("header-dark.svg", "header-light.svg"),
         ("jawareer.svg", "jawareer-light.svg"),
         ("sooqtafahom.svg", "sooqtafahom-light.svg"),
         ("profile-automation.svg", "profile-automation-light.svg"),
         ("public-stats.svg", "public-stats-light.svg"))


def check(report, directory, revision):
    if not re.fullmatch(r"[0-9a-f]{40}", revision):
        raise ValueError("Invalid expected revision")
    if report.get("revision") != revision or report.get("error") or not report.get("browser"):
        raise ValueError("Browser evidence missing or wrong revision")
    expected = {(target, width, theme) for target in TARGETS
                for width in WIDTHS for theme in THEMES}
    rows = report.get("rows", [])
    keys = [(r["target"], r["width"], r["theme"]) for r in rows]
    if len(keys) != len(expected) or set(keys) != expected:
        raise ValueError("Incomplete or duplicate browser matrix")
    for row in rows:
        target, width, theme = row["target"], row["width"], row["theme"]
        label = f"{target} {width} {theme}"
        m = row.get("metrics", {})
        if (row.get("status") != "OBSERVED" or not m.get("found")
                or m.get("actualTheme") != theme or m.get("viewport") != width
                or m.get("docScroll", width + 3) > width + 2
                or m.get("areaScroll", 1) > m.get("areaWidth", 0) + 2
                or m.get("missingNames") != 0 or m.get("brokenAnchors") != []):
            raise ValueError(f"Browser observations failed: {label}")
        if target == "candidate-readme":
            expected_url = f"https://github.com/SinanZo/SinanZo/blob/{revision}/README.md"
            if m.get("url") != expected_url or m.get("rtl") != 1 or m.get("headings", []).count(1) != 1:
                raise ValueError(f"Candidate revision or structure mismatch: {label}")
        if target != "local-assets" and not all(row.get("keyboard", {}).get(k) is True
                                                for k in ("focusable", "tabMoved")):
            raise ValueError(f"Public keyboard probe failed: {label}")
        images = m.get("images", [])
        pairs = PAIRS if target != "live-profile" else tuple(p for p in PAIRS if p[0] != "profile-automation.svg")
        # After release live uses five pairs; before release it has four.
        if target == "live-profile" and len(images) == len(PAIRS):
            pairs = PAIRS
        names = [p[0 if theme == "dark" else 1] for p in pairs]
        if ([i.get("src") for i in images] != names or
                any(not i.get("loaded") or not i.get("alt") or i.get("overflow") for i in images)):
            raise ValueError(f"Unexpected image loading or theme: {label}")
        for field in ("screenshot", "fullPage"):
            name = row.get(field)
            expected_name = f"{target}-{width}-{theme}" + ("-full" if field == "fullPage" else "") + ".png"
            if name != expected_name:
                raise ValueError(f"Missing screenshot reference: {label}")
            p = directory / name
            if not p.is_file() or p.is_symlink():
                raise ValueError(f"Missing screenshot file: {label}")
            with p.open("rb") as stream:
                if stream.read(8) != b"\x89PNG\r\n\x1a\n":
                    raise ValueError(f"Invalid screenshot file: {label}")
    expected_assets = {f for pair in PAIRS for f in pair}
    svgs = report.get("svg", [])
    if (len(svgs) != len(expected_assets) or
            {Path(x["asset"]).name for x in svgs} != expected_assets or
            any(not x.get("found") or x.get("clipped") != 0 or x.get("overlap") != 0 for x in svgs)):
        raise ValueError("SVG browser geometry evidence failed")
    return len(rows)


def main():
    path = Path(sys.argv[1])
    count = check(json.loads(path.read_text(encoding="utf-8")), path.parent, sys.argv[2])
    print(f"PASS: {count} browser cases, 84 screenshot files, exact revision, theme and public focus probes")
    print("External availability and complete accessibility conformance remain separate gates.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        raise SystemExit(1) from None
