"""Narrow, offline safeguards for this repository's static SVGs and tracked paths."""
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path, PurePosixPath

SVG_NS = "{http://www.w3.org/2000/svg}"
ELEMENTS = {"svg", "title", "desc", "defs", "pattern", "g", "rect", "circle", "path", "text"}
ATTRIBUTES = {
    "aria-labelledby", "cx", "cy", "d", "fill", "font-family", "font-size",
    "font-weight", "height", "id", "letter-spacing", "patternUnits", "r",
    "role", "rx", "stroke", "stroke-linecap", "stroke-linejoin", "stroke-opacity",
    "stroke-width", "text-anchor", "viewBox", "width", "x", "y",
}
PAINT = re.compile(r"(?:none|#[0-9a-fA-F]{3,8}|url\(#[A-Za-z_][\w.-]*\))\Z")
MAX_SVG_BYTES = 256 * 1024


def validate_static_svg(data):
    """Reject unexpected XML, elements and attributes before publishing an asset."""
    if len(data) > MAX_SVG_BYTES:
        raise ValueError("SVG exceeds static asset size limit")
    # Only UTF-8 static assets; no DTDs, entities, PIs or external references.
    text = data.decode("utf-8")
    if re.search(r"<!\s*(?:DOCTYPE|ENTITY)|<\?", text, re.I):
        raise ValueError("SVG contains unsupported XML directives")
    root = ET.fromstring(text)
    if root.tag != SVG_NS + "svg":
        raise ValueError("Expected SVG root")
    for node in root.iter():
        if not node.tag.startswith(SVG_NS) or node.tag[len(SVG_NS):] not in ELEMENTS:
            raise ValueError("Unexpected SVG element")
        for key, value in node.attrib.items():
            if key not in ATTRIBUTES:
                raise ValueError("Unexpected SVG attribute")
            if key in {"fill", "stroke"} and not PAINT.fullmatch(value):
                raise ValueError("Unsupported SVG paint reference")
            if key not in {"fill", "stroke"} and re.search(r"url\s*\(", value, re.I):
                raise ValueError("Unsupported SVG reference")
    return root


def sensitive_filename(path):
    """Path-only hygiene heuristic; not a secret scanner."""
    name = PurePosixPath(path).name.lower()
    if name in {".env.example", ".env.sample", ".env.template"}:
        return False
    return (
        name == ".env" or name.startswith(".env.")
        or name.endswith((".pem", ".p12", ".pfx", ".key", ".jks", ".keystore", ".ppk", ".kdbx"))
        or name in {"id_rsa", "id_ed25519", "id_dsa", "id_ecdsa", "credentials.json", "secrets.json"}
    )


def tracked_sensitive_count(root):
    """Read tracked names only, never file contents or report individual paths."""
    result = subprocess.run(
        ["git", "ls-files", "-z"], cwd=root, capture_output=True, check=True,
        timeout=15,
    )
    return sum(sensitive_filename(p.decode("utf-8", errors="surrogateescape"))
               for p in result.stdout.split(b"\0") if p)


def tracked_symlink_count(root):
    """Reject tracked symlinks in this static portfolio; report only a count."""
    result = subprocess.run(
        ["git", "ls-files", "--stage", "-z"], cwd=root, capture_output=True,
        check=True, timeout=15,
    )
    return sum(entry.startswith(b"120000 ") for entry in result.stdout.split(b"\0"))


# Narrow high-confidence signatures, not a general secret scanner. Split literal
# prefixes from their patterns so the scanner source is not itself a match.
CREDENTIAL_PATTERNS = (
    re.compile(rb"\bgh[pousr]_" + rb"[A-Za-z0-9]{36,255}\b"),
    re.compile(rb"\bgithub_pat_" + rb"[A-Za-z0-9_]{40,255}\b"),
    re.compile(rb"\b(?:AKIA|ASIA)" + rb"[A-Z0-9]{16}\b"),
    re.compile(rb"-----BEGIN " + rb"(?:[A-Z0-9]+ )*PRIVATE KEY-----"),
)
MAX_TRACKED_FILES = 256
MAX_TRACKED_BLOB_BYTES = 1024 * 1024
MAX_TRACKED_TOTAL_BYTES = 16 * 1024 * 1024


def git_output(root, *args):
    return subprocess.run(
        ["git", *args], cwd=root, capture_output=True, check=True, timeout=15,
    ).stdout


def scan_tracked_snapshot(root):
    """Check staged Git blobs, not untracked files or remote/history content.

    Fail closed on unknown file modes, nontext assets and size limits.
    Return aggregate counts only; never emit matched text or file paths.
    """
    entries = [entry for entry in git_output(root, "ls-files", "--stage", "-z").split(b"\0") if entry]
    if not entries or len(entries) > MAX_TRACKED_FILES:
        raise ValueError("Tracked snapshot outside file-count budget")
    total, findings = 0, 0
    for entry in entries:
        meta, separator, path = entry.partition(b"\t")
        fields = meta.split()
        if (not separator or not path or len(fields) != 3
                or fields[0] not in (b"100644", b"100755") or fields[2] != b"0"
                or not re.fullmatch(rb"[0-9a-f]{40,64}", fields[1])):
            raise ValueError("Unsupported tracked index entry")
        if sensitive_filename(path.decode("utf-8", errors="surrogateescape")):
            findings += 1
        oid = fields[1].decode("ascii")
        size = int(git_output(root, "cat-file", "-s", oid))
        total += size
        if size < 0 or size > MAX_TRACKED_BLOB_BYTES or total > MAX_TRACKED_TOTAL_BYTES:
            raise ValueError("Tracked snapshot outside content-size budget")
        data = git_output(root, "cat-file", "blob", oid)
        if len(data) != size or b"\0" in data:
            raise ValueError("Unsupported tracked blob content")
        try:
            data.decode("utf-8")
        except UnicodeError:
            raise ValueError("Unsupported tracked blob encoding") from None
        if any(pattern.search(data) for pattern in CREDENTIAL_PATTERNS):
            findings += 1
    return len(entries), findings


def main():
    try:
        count, findings = scan_tracked_snapshot(Path(__file__).resolve().parents[1])
    except (ValueError, OSError, subprocess.SubprocessError):
        print("ERROR: tracked snapshot security gate incomplete; inspect privately", file=sys.stderr)
        return 1
    if findings:
        print("ERROR: tracked snapshot security indicators detected; inspect privately", file=sys.stderr)
        return 1
    print(f"PASS: {count} tracked text files; no supported credential or filename indicators")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
