"""Narrow, offline safeguards for this repository's static SVGs and tracked paths."""
import re
import subprocess
import xml.etree.ElementTree as ET
from pathlib import PurePosixPath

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
