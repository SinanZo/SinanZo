# Security policy

## Scope

This policy covers the public profile repository and its documented automation. Other projects have their own ownership and disclosure requirements. This repository does not claim a security certification, a completed penetration test or account-wide assurance.

## Reporting

Use GitHub private vulnerability reporting if it is available for this repository. Otherwise contact the maintainer privately through an established, verified contact channel. Do not post credentials, exploit details, personal information or sensitive findings in public issues, pull requests or comments. Share only the minimum information necessary for remediation. Do not test third-party systems without authorization.

## Maintenance

- Keep the normal quality workflow read-only and pin external actions to reviewed commit SHAs.
- Keep scheduled statistics generation read-only. Restrict explicit manual review-branch publication to the intended main checkout and generated files; never push directly to main or bypass its protections. No personal token is required for the public data request.
- Validate static assets and run the offline regression suite before review. Avoid committing local environment files or credential material.
- The tracked-filename heuristic is supplemented by a bounded UTF-8 tracked-index blob scan for selected high-confidence credential signatures. The required quality job rejects unsupported index modes, binary content and budget overflow; it reports only aggregate status, never matched values or paths. It does not inspect history, untracked files or other repositories and is not a substitute for platform secret scanning or independent disclosure review. The source tests do not verify platform alerts, account protections, branch rules, external hosting or deployment mappings.
- Do not change permissions, branch protection, production integrations or external systems without the appropriate approval. Verify deployment mappings and revision-specific checks before a production-linked merge.

See [maintenance guidance](docs/PROFILE_GUIDELINES.md) and [engineering evidence](docs/ENGINEERING_PORTFOLIO.md).

See [support boundaries](SUPPORT.md) and [publication guidance](docs/DEPLOYMENT.md). No new public contact details or credentials are required for local validation.
