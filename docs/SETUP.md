# Local setup and development

These instructions apply to the reviewed candidate checkout. The default branch may still contain the previous implementation. Select the exact approved revision before comparing results.

## Prerequisites

- Python 3.10 or later, available as `python3` in the commands below.
- Git with support for `git init -b` (the temporary-repository integration tests configure their own local fixture identity; no preconfigured personal Git identity is needed to run them).
- A normal shell and a writable local checkout.

Clone the public repository if you do not already have it:

```sh
git clone https://github.com/SinanZo/SinanZo.git
cd SinanZo
```

Use Git to select the intended reviewed branch or commit. No runtime package installation, virtual environment, database, API key, or application environment file is required. On Windows, use `python` instead of `python3` if that is the installed Python 3.10+ executable.

## Offline checks

From the repository root:

```sh
python3 scripts/validate_profile.py
python3 -m unittest discover -s tests -v
```

The test suite uses temporary directories and, for publication tests, isolated local Git repositories/remotes. It does not require real GitHub write credentials. The validator reads repository files and does not build or deploy an application.

## Configuration and build

Use [design tokens](../assets/design-tokens.json) for visual styling and [maintenance guidance](PROFILE_GUIDELINES.md) for profile content. There is no application build command: GitHub renders the README and local SVG files. Do not install invented dependencies or create an unnecessary environment file.

Optional networked refresh, only on an approved local working branch:

```sh
python3 scripts/update_public_stats.py
python3 scripts/validate_profile.py
git diff -- assets/activity/public-stats.svg assets/activity/public-stats-light.svg
```

This writes the two dated local SVG cards and requires access to the public GitHub API. It may fail because of networking or rate limits. Do not treat a failed refresh as a new verified snapshot, and do not publish directly to main. See [testing](TESTING.md) and [deployment](DEPLOYMENT.md).
