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
lang_text = "  ·  ".join(f"{name}: {count}" for name, count in top) or "Not reported"
updated = datetime.now(timezone.utc).strftime("%Y-%m-%d")
tokens = json.loads((ROOT / "assets/design-tokens.json").read_text(encoding="utf-8"))
unreported = sum(not r.get("language") for r in repos)
description = f"{len(repos)} public non-fork repositories. Primary languages: {lang_text}. Top reported languages; {unreported} unreported."


def short_label(name, count):
    # Limit visual labels, preserving full names/counts in the accessible description.
    suffix = f": {count}"
    limit = max(1, 23 - len(suffix))
    return (name if len(name) <= limit else name[:limit - 1] + "…") + suffix


def render(theme):
    c = tokens["themes"][theme]
    height = tokens["dimensions"]["activity"]
    width = tokens["canvasWidth"]
    lines = [(28, 32, 18, "accent", True, "PUBLIC REPOSITORIES"),
             (28, 78, 38, "primary", True, str(len(repos))),
             (28, 108, 22, "secondary", False, "Public repos"),
             (330, 78, 38, "primary", True, str(len(languages))),
             (330, 108, 22, "secondary", False, "Languages")]
    labels = [short_label(name, count) for name, count in top] or ["Not reported"]
    lines.extend((28, 147 + i * 28, 24, "secondary", False, label)
                 for i, label in enumerate(labels))
    lines.append((28, 237, 17, "muted", False, f"GitHub REST API · {updated} UTC"))
    texts = []
    for x, y, size, role, bold, label in lines:
        weight = ' font-weight="bold"' if bold else ""
        texts.append(f'<text x="{x}" y="{y}" font-size="{size}"{weight} fill="{c[role]}">{escape(label, quote=False)}</text>')
    body = "\n".join(texts)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">
<title id="title">Public GitHub repository statistics</title><desc id="desc">{escape(description, quote=False)}</desc>
<rect x="1" y="1" width="{width-2}" height="{height-2}" rx="12" fill="{c['background']}" stroke="{c['border']}"/><rect x="12" y="14" width="5" height="{height-28}" rx="2" fill="{c['accent']}"/>
<g font-family="{tokens['fontFamily']}">
{body}
</g></svg>
"""


target = ROOT / "assets" / "activity" / "public-stats.svg"
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(render("dark"), encoding="utf-8")
target.with_name("public-stats-light.svg").write_text(render("light"), encoding="utf-8")
