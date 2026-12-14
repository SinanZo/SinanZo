"""Public-only repository inventory; import-safe, standard library only."""
from collections import Counter
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from html import escape
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
import json
import os
import tempfile
import time
import unicodedata
import xml.etree.ElementTree as ET

OWNER = "SinanZo"
ROOT = Path(__file__).resolve().parents[1]
CARDS = ("public-stats.svg", "public-stats-light.svg")
PAGE_SIZE = 100
MAX_PAGES = 100
MAX_ATTEMPTS = 4


class StatsError(RuntimeError):
    pass


def retry_delay(error, attempt, now):
    delay = 2 ** attempt
    if isinstance(error, HTTPError):
        headers = error.headers or {}
        retry = headers.get("Retry-After")
        remaining = headers.get("X-RateLimit-Remaining")
        reset = headers.get("X-RateLimit-Reset")
        if error.code not in (429, 500, 502, 503, 504) and not (
            error.code == 403 and (retry is not None or remaining == "0")
        ):
            return None
        try:
            if retry is not None:
                try:
                    requested = int(retry)
                except ValueError:
                    requested = parsedate_to_datetime(retry).timestamp() - now
                delay = max(delay, requested)
            if remaining == "0":
                if reset is None and retry is None:
                    return None
                if reset is not None:
                    delay = max(delay, int(reset) - now + 1)
        except (ValueError, TypeError, OverflowError):
            return None
    return delay if 0 <= delay <= 30 else None


def fetch_page(page, opener=urlopen, sleeper=time.sleep, clock=time.time):
    url = (f"https://api.github.com/users/{OWNER}/repos?type=owner"
           f"&sort=created&direction=asc&per_page={PAGE_SIZE}&page={page}")
    request = Request(url, headers={"Accept": "application/vnd.github+json",
                                   "User-Agent": "SinanZo-public-profile",
                                   "X-GitHub-Api-Version": "2022-11-28"})
    for attempt in range(MAX_ATTEMPTS):
        try:
            with opener(request, timeout=20) as response:
                payload = response.read(4 * 1024 * 1024 + 1)
            if len(payload) > 4 * 1024 * 1024:
                raise StatsError("Repository page exceeds size limit")
            try:
                batch = json.loads(payload)
            except (ValueError, UnicodeError):
                raise StatsError("Invalid repository JSON") from None
            if not isinstance(batch, list) or len(batch) > PAGE_SIZE:
                raise StatsError("Expected bounded repository list")
            return batch
        except (HTTPError, URLError, TimeoutError, ConnectionError) as error:
            delay = retry_delay(error, attempt, clock())
            if attempt == MAX_ATTEMPTS - 1 or delay is None:
                status = f"HTTP {error.code}" if isinstance(error, HTTPError) else "transport error"
                raise StatsError(f"Public API unavailable: {status}") from None
            sleeper(delay)
    raise StatsError("Retry limit exceeded")


def validated_repo(record):
    if not isinstance(record, dict):
        raise StatsError("Invalid repository record")
    private, fork, owner = record.get("private"), record.get("fork"), record.get("owner")
    if type(private) is not bool or type(fork) is not bool or not isinstance(owner, dict):
        raise StatsError("Ambiguous repository visibility or owner")
    login = owner.get("login")
    if not isinstance(login, str) or not login:
        raise StatsError("Invalid repository owner")
    if private or fork or login.casefold() != OWNER.casefold():
        return None
    if record.get("visibility", "public") != "public":
        raise StatsError("Conflicting repository visibility")
    identity, name = record.get("id"), record.get("name")
    if type(identity) is not int or identity <= 0 or not isinstance(name, str) or not name:
        raise StatsError("Missing repository identity")
    if "language" not in record:
        raise StatsError("Missing primary language field")
    language = record["language"]
    if language is not None and (
        not isinstance(language, str) or not language.strip() or len(language) > 128
        or any(unicodedata.category(ch) in {"Cc", "Cf", "Cs", "Cn"} for ch in language)
    ):
        raise StatsError("Invalid public language metadata")
    return identity, name.casefold() == OWNER.casefold(), language


def collect(fetch=fetch_page):
    seen, repos = set(), []
    for page in range(1, MAX_PAGES + 1):
        batch = fetch(page)
        if not isinstance(batch, list) or len(batch) > PAGE_SIZE:
            raise StatsError("Expected bounded repository list")
        for record in batch:
            item = validated_repo(record)
            if item is None:
                continue
            if item[0] in seen:
                raise StatsError("Duplicate repository ID; refusing unstable inventory")
            seen.add(item[0])
            repos.append(item)
        if len(batch) < PAGE_SIZE:
            return repos
    raise StatsError("Pagination limit exceeded; refusing partial statistics")


def summarize(repos):
    profile = sum(is_profile for _, is_profile, _ in repos)
    if profile > 1:
        raise StatsError("Multiple profile repository identities")
    languages = Counter(lang for _, _, lang in repos if lang is not None)
    return dict(total=len(repos), profile=profile, projects=len(repos)-profile,
                languages=languages, unreported=len(repos)-sum(languages.values()),
                top=sorted(languages.items(), key=lambda item: (-item[1], item[0]))[:3])


def utc_date(now=None):
    now = datetime.now(timezone.utc) if now is None else now
    if now.tzinfo is None or now.utcoffset() is None:
        raise StatsError("Timezone-aware timestamp required")
    return now.astimezone(timezone.utc).strftime("%Y-%m-%d")


def short_label(name, count):
    # Limit visual labels, preserving full names/counts in the accessible description.
    suffix = f": {count}"
    limit = max(1, 23 - len(suffix))
    return (name if len(name) <= limit else name[:limit - 1] + "…") + suffix


def render(theme, stats, tokens, updated):
    top = stats["top"]
    lang_text = "  ·  ".join(f"{name}: {count}" for name, count in top) or "Not reported"
    description = (f'{stats["total"]} public non-fork repositories. '
                   f'{stats["projects"]} projects; {stats["profile"]} profile. '
                   f'Primary languages (all repositories): {lang_text}. '
                   f'Top reported languages; {stats["unreported"]} unreported.')
    c = tokens["themes"][theme]
    height = tokens["dimensions"]["activity"]
    width = tokens["canvasWidth"]
    lines = [(28, 32, 18, "accent", True, "PUBLIC REPOSITORIES"),
             (28, 78, 38, "primary", True, str(stats["total"])),
             (28, 108, 14, "secondary", False, f'{stats["projects"]} projects · {stats["profile"]} profile'),
             (330, 78, 38, "primary", True, str(len(stats["languages"]))),
             (330, 108, 20, "secondary", False, "Primary langs")]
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



def validate_pair(dark, light, limit):
    roots = []
    for card in (dark, light):
        if len(card.encode("utf-8")) > limit:
            raise StatsError("Generated card exceeds design size limit")
        if "<!DOCTYPE" in card or "<?" in card:
            raise StatsError("Unsafe generated XML")
        roots.append(ET.fromstring(card))
    def geometry(node):
        return (node.tag, {k: v for k, v in node.attrib.items() if k not in ("fill", "stroke")},
                node.text, tuple(geometry(child) for child in node))
    if geometry(roots[0]) != geometry(roots[1]):
        raise StatsError("Generated theme mismatch")


def publish_pair(directory, cards, replace=os.replace):
    """Stage both files; atomic individual replacements with rollback on caught errors."""
    directory.mkdir(parents=True, exist_ok=True)
    targets = [directory / name for name in CARDS]
    if any(target.is_symlink() for target in targets):
        raise StatsError("Refusing symlink card target")
    previous = [target.read_bytes() if target.exists() else None for target in targets]
    with tempfile.TemporaryDirectory(prefix=".stats-", dir=directory) as temp:
        staged = Path(temp)
        for index, card in enumerate(cards):
            (staged / str(index)).write_bytes(card.encode("utf-8"))
        for index, data in enumerate(previous):
            if data is not None:
                (staged / f"old-{index}").write_bytes(data)
        changed = []
        try:
            for index, target in enumerate(targets):
                replace(staged / str(index), target)
                changed.append(index)
        except OSError:
            for index in reversed(changed):
                if previous[index] is None:
                    targets[index].unlink()
                else:
                    os.replace(staged / f"old-{index}", targets[index])
            raise


def refresh(root=ROOT, fetch=fetch_page, now=None):
    stats = summarize(collect(fetch))
    tokens = json.loads((root / "assets/design-tokens.json").read_text(encoding="utf-8"))
    cards = tuple(render(theme, stats, tokens, utc_date(now)) for theme in ("dark", "light"))
    validate_pair(*cards, tokens["limits"]["maxSvgBytes"])
    publish_pair(root / "assets/activity", cards)
    return stats


if __name__ == "__main__":
    try:
        result = refresh()
        print(f'PASS: {result["total"]} public non-fork repositories; '
              f'{result["projects"]} projects; {result["profile"]} profile')
    except (StatsError, OSError, ValueError, ET.ParseError) as error:
        raise SystemExit(f"Statistics refresh failed: {error}") from None
