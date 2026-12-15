# Contributing to the profile

This repository maintains a bilingual professional profile and its public-statistics automation. Contributions should solve a real problem: accessibility, correctness, documentation, reproducibility, or defensive maintenance. This guide does not grant a software license or authorize reuse of third-party assets. Confirm applicable rights and maintainer approval before submitting material; other repositories have their own policies.

## Choose a useful change

- Report a broken profile link, misleading public statement, accessibility issue, or reproducible regression. Include expected and observed behavior, reproduction steps, and the affected revision.
- Improve offline tests or documentation when a reproducible gap is identified.
- For a security concern, follow [SECURITY.md](SECURITY.md); never post credentials, confidential data, or vulnerability details in public issues.
- For other projects, follow their own contribution instructions and obtain permission where required. Do not copy private code, client assets, or internal audit records.

## Prepare and verify

1. Discuss substantial changes with the maintainer first and identify the correct base branch. Work on a separate branch; do not overwrite existing work.
2. Keep each change focused, explain its user or engineering benefit, and add regression coverage where appropriate.
3. Use Python 3.10 or later and Git (see [setup](docs/SETUP.md)) and run the offline checks from the repository root:

   ```bash
   python3 scripts/validate_profile.py
   python3 -m unittest discover -s tests -v
   ```

4. For profile changes, inspect both light and dark themes and narrow/wide viewports. Automated source checks are not a substitute for rendered review. Avoid running the online refresh unless the change requires it and the maintainer approves.
5. Open a draft pull request with the problem, solution, test results, limitations, and any rights or security considerations. Request independent review when ready. No merge or production deployment is implied by passing tests.

See [engineering evidence](docs/ENGINEERING_PORTFOLIO.md) and [maintenance guidelines](docs/PROFILE_GUIDELINES.md).

## Collaboration and recognition

- Attribute only real human contributions, with each contributor's consent and correct GitHub-associated identity. GitHub documents [commit co-authorship](https://docs.github.com/en/pull-requests/committing-changes-to-your-project/creating-and-editing-commits/creating-a-commit-with-multiple-authors).
- Answer community questions only when you can provide useful, reproducible guidance. The discussion owner or maintainer determines whether an answer is accepted.
- Invite feedback on useful released work, not reciprocal stars or artificial activity. Do not split changes or bypass reviews to obtain badges.
- Native achievements are awarded by GitHub, not by this repository. Do not publish guessed badge tiers, owner-only contribution totals, or unsupported awards.
- Track contribution outcomes using public pull requests, reproducible checks, independently accepted answers, and actual repository adoption. The [profile reference](https://docs.github.com/en/account-and-profile/reference/profile-reference) explains GitHub profile features.

## Maintainer release checklist

- [ ] Real user or engineering benefit and reproducible evidence.
- [ ] Rights and privacy reviewed; no private data or unrelated repository changes.
- [ ] Offline checks and revision-specific CI reviewed.
- [ ] Independent review and applicable production release approval.
- [ ] Actual released revision and any relevant profile rendering checked.

The portfolio-wide release gates remain defined by [the original acceptance criteria](docs/audit/ACCEPTANCE_CRITERIA.md). This guide does not modify those criteria or authorize production release.

See also [testing](docs/TESTING.md), [support](SUPPORT.md) and [publication boundaries](docs/DEPLOYMENT.md). No license is granted by these instructions.
