"""Publish only a generated-card review branch during explicit manual refresh."""
import json
import os
import sys
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CARDS = (
    "assets/activity/public-stats.svg",
    "assets/activity/public-stats-light.svg",
    "assets/activity/public-stats.md",
)


def git(root, *args, check=True):
    return subprocess.run(
        ["git", *args], cwd=root, check=check, capture_output=True,
        timeout=30,
    )


def verify_remote_main(root, expected):
    """Reject a missing, moved or unverifiable production base."""
    result = git(root, "ls-remote", "--exit-code", "--heads", "origin",
                 "refs/heads/main", check=False)
    if result.returncode != 0 or result.stdout.strip().split() != [
            expected, b"refs/heads/main"]:
        raise ValueError("Remote main changed or could not be verified; regenerate")


def verify_generated_changes(root=ROOT):
    """Allow only unstaged modifications to existing snapshot files."""
    status = git(root, "status", "--porcelain=v1", "-z", "--untracked-files=all").stdout
    entries = {item for item in status.split(b"\0") if item}
    allowed = {f" M {path}".encode() for path in CARDS}
    if not entries.issubset(allowed):
        raise ValueError("Unexpected worktree changes; snapshot not accepted")
    return entries


def import_snapshot(source, root=ROOT):
    """Validate same-run artifact bytes before touching any tracked file."""
    from update_public_stats import SNAPSHOT_NAMES, validate_cards, text_snapshot, publish_cards

    source = Path(source)
    if source.is_symlink() or not source.is_dir():
        raise ValueError("Invalid snapshot artifact directory")
    entries = list(source.iterdir())
    if {p.name for p in entries} != set(SNAPSHOT_NAMES):
        raise ValueError("Unexpected or missing snapshot artifact files")
    if any(p.is_symlink() or not p.is_file() or p.stat().st_size > 16384 for p in entries):
        raise ValueError("Invalid snapshot artifact file")
    cards = tuple((source / name).read_bytes() for name in SNAPSHOT_NAMES)
    tokens = json.loads((root / "assets/design-tokens.json").read_text(encoding="utf-8"))
    validate_cards(cards[:2], tokens)
    if text_snapshot(cards[0]) != cards[2]:
        raise ValueError("Snapshot text equivalent mismatch")
    directory = root / "assets/activity"
    if directory.is_symlink() or not directory.resolve().is_relative_to(root.resolve()):
        raise ValueError("Invalid snapshot destination")
    if verify_generated_changes(root):
        raise ValueError("Snapshot import requires unchanged tracked outputs")
    publish_cards(directory, cards, names=SNAPSHOT_NAMES)
    verify_generated_changes(root)


def publish(root=ROOT, env=None):
    env = os.environ if env is None else env
    if (env.get("GITHUB_EVENT_NAME") != "workflow_dispatch"
            or env.get("GITHUB_REF") != "refs/heads/main"):
        raise ValueError("Review-branch publication requires explicit main dispatch")
    run_id = env.get("GITHUB_RUN_ID", "")
    attempt = env.get("GITHUB_RUN_ATTEMPT", "")
    if not re.fullmatch(r"[1-9][0-9]*", run_id) or not re.fullmatch(r"[1-9][0-9]*", attempt):
        raise ValueError("Invalid workflow run identity")
    if git(root, "symbolic-ref", "--short", "HEAD").stdout.strip() != b"main":
        raise ValueError("Expected main checkout")
    expected = env.get("GITHUB_SHA", "")
    if not re.fullmatch(r"[0-9a-f]{40}", expected):
        raise ValueError("Invalid workflow checkout revision")
    expected = expected.encode("ascii")
    if git(root, "rev-parse", "HEAD").stdout.strip() != expected:
        raise ValueError("Checkout does not match workflow event revision")
    verify_remote_main(root, expected)
    branch = f"automation/profile-stats-{run_id}-{attempt}"
    ref = f"refs/heads/{branch}"
    entries = verify_generated_changes(root)
    if not entries:
        print("No card changes; no review branch created.")
        return None
    exists = git(root, "ls-remote", "--exit-code", "--heads", "origin", ref, check=False)
    if exists.returncode != 2:
        raise ValueError("Review branch already exists or remote could not be verified")
    git(root, "add", "--", *CARDS)
    git(root, "-c", "user.name=github-actions[bot]", "-c",
        "user.email=41898282+github-actions[bot]@users.noreply.github.com",
        "commit", "-m", "chore: propose refreshed public profile statistics")
    verify_remote_main(root, expected)
    git(root, "push", "origin", f"HEAD:{ref}")
    print(f"Review branch created: {branch}. Owner must open and review the PR.")
    return branch


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--import-snapshot":
        import_snapshot(Path(sys.argv[2]))
        print("PASS: validated same-run snapshot imported")
    elif len(sys.argv) != 1:
        raise SystemExit("Invalid publication helper arguments")
    elif os.environ.get("PROFILE_STATS_VERIFY_ONLY") == "1":
        verify_generated_changes()
        print("PASS: generated worktree allowlist")
    else:
        publish()
