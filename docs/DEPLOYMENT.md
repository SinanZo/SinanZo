# Profile publication and deployment boundaries

The profile is static: GitHub displays the matching public repository's default-branch README. There is no application build artifact, web server or application hosting configuration to deploy. The candidate remains unreleased until separately approved.

## Reviewed publication

Work on a dedicated reviewed branch. Run the [offline checks](TESTING.md), inspect the exact changes, verify privacy and rights, and obtain applicable owner approval. Passing CI is not authority to merge. The existing stacked candidate requires a revalidated controlled-release plan, including the transition from the old statistics refresh and actual effective protection.

The proposed [refresh workflow](../.github/workflows/update-profile.yml) separates read-only generation from an explicit guarded review-branch publication job. The owner reviews generated cards and their exact CI before any approved publication. Do not invoke the publication helper locally, supply fake workflow identities, push directly to main or introduce bypass credentials. The normal hosted protected-refresh trial has not been accepted yet.

After authorized release, independently inspect the actual default-branch revision, rendered profile, current external destinations and relevant deployment mappings. Stop on unexpected changes or failed checks. A corrective change should use an approved revert or repair PR; never rewrite production history.

This public guide intentionally omits operational credentials, private endpoints, internal infrastructure and account-specific administrative details. See [maintenance guidance](PROFILE_GUIDELINES.md) and [security policy](../SECURITY.md). No deployment or settings changes are authorized by this guide.

See [CI/CD assurance](CI_CD.md) for event-revision checks, post-generation regression gates and review-branch failure handling. The hosted refresh remains unexecuted on this candidate.
