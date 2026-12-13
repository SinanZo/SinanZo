"""Build a public-only GitHub repository statistics card (standard library only)."""
from datetime import datetime, timezone
from html import escape
from pathlib import Path
from urllib.request import Request, urlopen
import json
from collections import Counter

OWNER = "SinanZo"
ROOT = Path(__file__).resolve().parents[1]
repos = []
for page in range(1, 101):
    url = f"https://api.github.com/users/{OWNER}/repos?type=owner&per_page=100&page={page}"
    request = Request(url, headers={"Accept": "application/vnd.github+json",
                                    "User-Agent": "SinanZo-public-profile",
                                    "X-GitHub-Api-Version": "2022-11-28"})
    with urlopen(request, timeout=30) as response:
        batch = json.load(response)
    if not isinstance(batch, list) or any(not isinstance(r, dict) for r in batch):
        raise RuntimeError("Expected a repository list")
    for record in batch:
        owner = record.get("owner")
        if (record.get("private") is not False or record.get("fork") is not False
                or not isinstance(owner, dict)
                or not isinstance(owner.get("login"), str)
                or owner["login"].lower() != OWNER.lower()):
            continue
        language = record.get("language")
        if language is not None and (not isinstance(language, str)
                or any(ord(ch) < 32 or 0xD800 <= ord(ch) <= 0xDFFF
                       or ord(ch) in (0xFFFE, 0xFFFF) for ch in language)):
            raise RuntimeError("Invalid public language metadata")
        repos.append(record)
    if len(batch) < 100:
        break
else:
    raise RuntimeError("Pagination limit exceeded; refusing partial statistics")

languages = Counter(r["language"] for r in repos if r.get("language"))
top = sorted(languages.items(), key=lambda item: (-item[1], item[0]))[:3]
lang_text = escape("  ·  ".join(f"{name}: {count}" for name, count in top) or "Not reported")
updated = datetime.now(timezone.utc).strftime("%Y-%m-%d")
svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="920" height="180" viewBox="0 0 920 180" role="img" aria-labelledby="title desc">
<title id="title">Public GitHub repository statistics</title><desc id="desc">{len(repos)} public non-fork repositories. Primary languages: {lang_text}.</desc>
<rect x="1" y="1" width="918" height="178" rx="14" fill="#111827" stroke="#344256"/>
<g font-family="Arial, Helvetica, sans-serif">
<text x="26" y="30" fill="#FF5261" font-size="13" font-weight="bold" letter-spacing="1.8">PUBLIC GITHUB ACTIVITY</text>
<text x="27" y="77" fill="#F8FAFC" font-size="32" font-weight="bold">{len(repos)}</text>
<text x="27" y="99" fill="#CBD5E1" font-size="13">Public non-fork repositories</text>
<text x="310" y="77" fill="#F8FAFC" font-size="32" font-weight="bold">{len(languages)}</text>
<text x="310" y="99" fill="#CBD5E1" font-size="13">Reported primary languages</text>
<text x="26" y="133" fill="#CBD5E1" font-size="16">Primary languages by repository: {lang_text}</text>
<text x="26" y="159" fill="#94A3B8" font-size="12">Source: GitHub public REST API · Snapshot {updated} UTC</text>
</g></svg>
"""
target = ROOT / "assets" / "activity" / "public-stats.svg"
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(svg, encoding="utf-8")
palette = {"#111827": "#F6F8FA", "#344256": "#D0D7DE",
           "#F8FAFC": "#172033", "#CBD5E1": "#475569",
           "#94A3B8": "#57606A", "#FF5261": "#C81D32"}
light = svg
for dark, color in palette.items():
    for attribute in ("fill", "stroke"):
        light = light.replace(f'{attribute}="{dark}"', f'{attribute}="{color}"')
target.with_name("public-stats-light.svg").write_text(light, encoding="utf-8")

