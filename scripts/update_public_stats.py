"""Public-only GitHub statistics; bounded retrieval and staged paired output."""
from collections import Counter
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from html import escape
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, HTTPRedirectHandler, build_opener
import json
import os
import re
import sys
import tempfile
import time
import unicodedata

from security_checks import SVG_NS, validate_static_svg

OWNER = "SinanZo"
ROOT = Path(__file__).resolve().parents[1]
PAGE_SIZE = 100
MAX_PAGES = 100
MAX_ATTEMPTS = 3
MAX_WAIT = 8
TOTAL_SECONDS = 150
MAX_RESPONSE_BYTES = 4 * 1024 * 1024
NAMES = ("public-stats.svg", "public-stats-light.svg")
SNAPSHOT_NAMES = NAMES + ("public-stats.md",)


class StatsError(RuntimeError):
    """Sanitized failure without raw API data."""


def retry_delay(headers, attempt, now):
    delay = 2 ** attempt
    try:
        retry = headers.get("Retry-After")
        if retry is not None:
            try:
                seconds = float(retry)
            except ValueError:
                seconds = parsedate_to_datetime(retry).timestamp() - now
            if not 0 <= seconds <= MAX_WAIT:
                raise ValueError("wait outside budget")
            delay = max(delay, seconds)
        if headers.get("X-RateLimit-Remaining") == "0":
            seconds = float(headers["X-RateLimit-Reset"]) - now
            if not -MAX_WAIT <= seconds <= MAX_WAIT:
                raise ValueError("reset outside budget")
            delay = max(delay, seconds)
    except (KeyError, ValueError, TypeError, OverflowError):
        raise StatsError("Rate-limit wait invalid or exceeds retry budget") from None
    return delay


class NoRedirect(HTTPRedirectHandler):
    """Never forward credentials or follow unexpected API redirects."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def request_page(page, deadline, opener=None, sleeper=None, clock=None, wall=None, *, token=None):
    opener = opener or build_opener(NoRedirect()).open
    sleeper = sleeper or time.sleep
    clock = clock or time.monotonic
    wall = wall or time.time
    url = (f"https://api.github.com/users/{OWNER}/repos?type=owner"
           f"&sort=full_name&direction=asc&per_page={PAGE_SIZE}&page={page}")
    request = Request(url, headers={"Accept": "application/vnd.github+json",
                                    "User-Agent": "SinanZo-public-profile",
                                    "X-GitHub-Api-Version": "2022-11-28"})
    if token:
        # Non-redirectable header; fixed HTTPS public-user endpoint only.
        request.add_unredirected_header("Authorization", "Bearer " + token)
    for attempt in range(1, MAX_ATTEMPTS + 1):
        remaining = deadline - clock()
        if remaining <= 0:
            raise StatsError("Public API time budget exhausted")
        try:
            with opener(request, timeout=min(15, remaining)) as response:
                if hasattr(response, "geturl") and response.geturl() != url:
                    raise StatsError("Unexpected public API redirect")
                raw = response.read(MAX_RESPONSE_BYTES + 1)
                headers = getattr(response, "headers", {})
            if clock() >= deadline:
                raise StatsError("Public API time budget exhausted")
            if len(raw) > MAX_RESPONSE_BYTES:
                raise StatsError("Public API response exceeds size limit")
            try:
                batch = json.loads(raw)
            except (ValueError, UnicodeError):
                raise StatsError("Invalid public API JSON") from None
            if not isinstance(batch, list) or len(batch) > PAGE_SIZE or any(
                    not isinstance(record, dict) for record in batch):
                raise StatsError("Expected a bounded repository list")
            return batch, headers
        except HTTPError as error:
            status = error.code
            headers = error.headers or {}
            error.close()
            transient = status in (408, 429, 500, 502, 503, 504) or (
                status == 403 and (headers.get("X-RateLimit-Remaining") == "0"
                                   or headers.get("Retry-After") is not None))
            if not transient or attempt == MAX_ATTEMPTS:
                raise StatsError(f"Public API HTTP {status}; snapshot retained") from None
            delay = retry_delay(headers, attempt, wall())
        except (URLError, TimeoutError, ConnectionError, OSError):
            if attempt == MAX_ATTEMPTS:
                raise StatsError("Public API transport failure; snapshot retained") from None
            delay = 2 ** attempt
        if clock() + delay >= deadline:
            raise StatsError("Public API retry budget exhausted")
        sleeper(delay)
    raise StatsError("Public API retry budget exhausted")


def public_records(records):
    """Only retain verified eligible identity and primary language."""
    result, ids, names = [], set(), set()
    for record in records:
        if not isinstance(record, dict):
            raise StatsError("Invalid repository record")
        owner = record.get("owner")
        if (record.get("private") is not False or record.get("fork") is not False
                or record.get("visibility", "public") != "public"
                or not isinstance(owner, dict) or not isinstance(owner.get("login"), str)
                or owner["login"].casefold() != OWNER.casefold()):
            continue
        ident, name = record.get("id"), record.get("name")
        if type(ident) is not int or ident <= 0 or not isinstance(name, str) or not re.fullmatch(
                r"[A-Za-z0-9_.-]{1,100}", name):
            raise StatsError("Invalid eligible repository identity")
        if ident in ids or name.casefold() in names:
            raise StatsError("Duplicate repository identity; inventory may have changed")
        if "language" not in record:
            raise StatsError("Missing primary language field")
        language = record["language"]
        if language is not None and (not isinstance(language, str) or len(language) > 128
                or any(unicodedata.category(ch) in ("Cc", "Cs", "Cf")
                       or (ord(ch) & 0xFFFF) in (0xFFFE, 0xFFFF) for ch in language)):
            raise StatsError("Invalid public language metadata")
        ids.add(ident)
        names.add(name.casefold())
        result.append((name.casefold() == OWNER.casefold(), language or None))
    return result


def fetch_repositories(opener=None, sleeper=None, clock=None, wall=None, *, token=None):
    clock = clock or time.monotonic
    wall = wall or time.time
    deadline = clock() + TOTAL_SECONDS
    records = []
    for page in range(1, MAX_PAGES + 1):
        batch, headers = request_page(page, deadline, opener, sleeper, clock, wall, token=token)
        records.extend(batch)
        has_next = bool(re.search(r'rel\s*=\s*"next"', headers.get("Link", "")))
        if len(batch) < PAGE_SIZE and not has_next:
            return public_records(records)
        if not batch:
            raise StatsError("Empty page advertises additional results")
        if headers.get("X-RateLimit-Remaining") == "0":
            delay = retry_delay(headers, 0, wall())
            if clock() + delay >= deadline:
                raise StatsError("Public API retry budget exhausted")
            (sleeper or time.sleep)(delay)
    raise StatsError("Pagination limit exceeded; refusing partial statistics")


def summarize(records):
    languages = Counter(language for _, language in records if language)
    profile = sum(is_profile for is_profile, _ in records)
    return {"total": len(records), "profile": profile, "projects": len(records) - profile,
            "languages": len(languages),
            "top": sorted(languages.items(), key=lambda item: (-item[1], item[0]))[:3],
            "unreported": sum(language is None for _, language in records)}


def short_label(name, count):
    suffix = f": {count}"
    limit = max(1, 14 - len(suffix))
    return (name if len(name) <= limit else name[:limit - 1] + "…") + suffix


def render(summary, tokens, theme, timestamp):
    if timestamp.tzinfo is None or timestamp.utcoffset() is None:
        raise StatsError("Snapshot timestamp must be timezone-aware")
    updated = timestamp.astimezone(timezone.utc).strftime("%Y-%m-%d")
    c = tokens["themes"][theme]
    height = tokens["dimensions"]["activity"]
    width = tokens["canvasWidth"]
    if (width, height) != (640, 256) or tokens["fontFamily"] != "Arial, Helvetica, sans-serif":
        raise StatsError("Unsupported statistics design geometry")
    if any(not isinstance(c[k], str) or not re.fullmatch(r"#[0-9a-fA-F]{6}", c[k])
           for k in ("background", "border", "primary", "secondary", "muted", "accent")):
        raise StatsError("Invalid statistics palette")
    total, profile, projects = (summary[k] for k in ("total", "profile", "projects"))
    top = summary["top"]
    lang_text = "  ·  ".join(f"{name}: {count}" for name, count in top) or "Not reported"
    description = (f"{total} public non-fork repositories. Profile: {profile}; other repositories: "
                   f"{projects} (including any empty or archived repositories). Primary languages: "
                   f"{lang_text}. Top reported languages; {summary['unreported']} unreported. "
                   f"Snapshot {updated} UTC.")
    lines = [(28, 32, 18, "accent", True, "PUBLIC REPOSITORIES"),
             (28, 78, 38, "primary", True, str(total)),
             (28, 108, 22, "secondary", False, "Public repos"),
             (330, 78, 38, "primary", True, str(summary["languages"])),
             (330, 108, 22, "secondary", False, "Languages")]
    labels = [short_label(name, count) for name, count in top] or ["Not reported"]
    lines.extend((28, 147 + i * 28, 20, "secondary", False, label)
                 for i, label in enumerate(labels))
    lines.extend([(330, 147, 20, "secondary", False, f"Profile: {profile}"),
                  (330, 175, 20, "secondary", False, f"Other: {projects}"),
                  (330, 203, 20, "secondary", False, f"Unknown: {summary['unreported']}"),
                  (28, 237, 17, "muted", False, f"GitHub REST API · {updated} UTC")])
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
""".encode("utf-8")


def semantic_tree(node):
    return (node.tag, {k: v for k, v in node.attrib.items() if k not in ("fill", "stroke")},
            node.text, tuple(semantic_tree(child) for child in node))


def validate_cards(cards, tokens):
    roots = []
    for data in cards:
        if len(data) > min(4096, tokens["limits"]["maxSvgBytes"]):
            raise StatsError("Statistics card exceeds asset budget")
        root = validate_static_svg(data)
        if (root.get("role"), root.get("aria-labelledby"), root.get("viewBox")) != (
                "img", "title desc", "0 0 640 256"):
            raise StatsError("Invalid statistics accessibility or geometry markup")
        for tag in ("title", "desc"):
            node = root.find(SVG_NS + tag)
            if node is None or node.get("id") != tag or not (node.text or "").strip():
                raise StatsError("Missing statistics accessible text")
        for node in root.iter(SVG_NS + "text"):
            x, y, size = (float(node.get(key)) for key in ("x", "y", "font-size"))
            if not (6 <= x and y - size >= 6 and y + size * .25 <= 250
                    and x + size * len(node.text or "") <= 634):
                raise StatsError("Statistics text exceeds source geometry budget")
        roots.append(root)
    if len(roots) != 2 or semantic_tree(roots[0]) != semantic_tree(roots[1]):
        raise StatsError("Statistics theme parity failed")


def text_snapshot(card):
    """Native Markdown equivalent of the complete dated SVG description."""
    description = validate_static_svg(card).find(SVG_NS + "desc").text
    # Encode punctuation as character references to prevent Markdown syntax,
    # raw HTML, or link injection by upstream language labels.
    safe = "".join(ch if ch.isalnum() or ch in " .:;·" else f"&#{ord(ch)};" for ch in description)
    return ("# Public repository inventory\n\n" + safe +
            "\n\nCounts are repositories, not contributions, byte shares or proficiency.\n").encode("utf-8")


def publish_cards(directory, cards, replace=None, names=NAMES):
    """Stage all outputs; atomic rename per file with ordinary failure rollback."""
    replace = replace or os.replace
    directory.mkdir(parents=True, exist_ok=True)
    targets = [directory / name for name in names]
    if len(cards) != len(targets):
        raise StatsError("Snapshot output count mismatch")
    if any(p.is_symlink() or (p.exists() and not p.is_file()) for p in targets):
        raise StatsError("Invalid statistics asset target")
    original = [p.read_bytes() if p.exists() else None for p in targets]
    with tempfile.TemporaryDirectory(prefix=".stats-", dir=directory) as tmp:
        staging = Path(tmp)
        for i, data in enumerate(cards):
            (staging / f"new-{i}").write_bytes(data)
            if original[i] is not None:
                (staging / f"old-{i}").write_bytes(original[i])
        changed = []
        try:
            for i, target in enumerate(targets):
                replace(staging / f"new-{i}", target)
                changed.append(i)
        except OSError:
            try:
                for i in reversed(changed):
                    if original[i] is None:
                        targets[i].unlink()
                    else:
                        replace(staging / f"old-{i}", targets[i])
            except OSError:
                raise StatsError("Statistics rollback failed; restore reviewed snapshot before publication") from None
            raise StatsError("Statistics write failed; previous files restored") from None


def refresh(root=ROOT, *, records=None, timestamp=None, opener=None, sleeper=None, replace=None, token=None):
    if records is None:
        records = fetch_repositories(opener=opener, sleeper=sleeper, token=token)
    summary = summarize(records)
    timestamp = timestamp or datetime.now(timezone.utc)
    tokens = json.loads((root / "assets/design-tokens.json").read_text(encoding="utf-8"))
    cards = tuple(render(summary, tokens, theme, timestamp) for theme in ("dark", "light"))
    validate_cards(cards, tokens)
    directory = (root / "assets/activity").resolve()
    if not directory.is_relative_to(root.resolve()):
        raise StatsError("Statistics output escapes repository")
    publish_cards(directory, cards + (text_snapshot(cards[0]),), replace=replace, names=SNAPSHOT_NAMES)
    return summary


def main():
    try:
        summary = refresh(token=os.environ.get("PROFILE_STATS_API_TOKEN"))
    except StatsError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1
    except (OSError, ValueError, TypeError, KeyError) as error:
        print(f"ERROR: statistics generation failed ({type(error).__name__}); inspect reviewed files", file=sys.stderr)
        return 1
    print(f"PASS: {summary['total']} public repositories; three snapshot outputs validated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
