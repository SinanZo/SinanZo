# Testing and evidence

Run these exact commands from the reviewed repository root, using Python 3.10+ and Git:

```sh
python3 scripts/validate_profile.py
python3 -m unittest discover -s tests -v
```

They match the [quality workflow](../.github/workflows/profile-quality.yml). No package installation, real credentials, external service or application server is needed for the offline suite.

## Coverage

- Public inventory filtering, malformed responses, pagination, language escaping and paired statistics generation.
- Profile navigation, local image references, theme mapping, meaningful image alternatives and Arabic source checks.
- Static SVG safety, design token contrast, source geometry and size budgets.
- Protected-publication guard behavior against temporary local Git remotes.
- Governance arithmetic, workflow permissions, contribution/evidence boundaries and maintained documentation links.

Use the exact commit and its [workflow history](https://github.com/SinanZo/SinanZo/actions) when recording results. A passing source check is not a live GitHub visual, security or accessibility certification. Do not equate test count with coverage percentage.

Actual visitor rendering in both themes, mobile/tablet/desktop usability, public external destinations and hosted publication under effective protection are separate manual acceptance steps. Follow the [accessibility guidelines](ACCESSIBILITY_GUIDELINES.md) and [security policy](../SECURITY.md). The optional online generator is not an offline test or release authorization.

The P11 quality workflow also checks exact checkout revision, Python version and syntax compilation; the full suite runs on generated output in the proposed refresh workflow. See [CI/CD assurance](CI_CD.md).

P12: see [Statistics reliability](STATISTICS_RELIABILITY.md) for schema, retry, pagination, UTC, rendering and rollback coverage.
