# Public statistics reliability — P12

Import-safe public unauthenticated GitHub REST metadata collection validates explicit visibility/fork flags, owner, ID, name and language. Private, fork and other-owner records are excluded. Duplicate public IDs, malformed data and pagination limits abort rather than publish partial counts. Pages of 100 continue until a short page including an empty terminating page.

The profile repository is identified by case-insensitive owner/name equality. Remaining owned non-forks are projects, including empty or archived public repositories. Primary-language counts include the profile; null is unreported. Counts are not byte shares or proficiency. Top three ties use lexicographic order. UTC collection date; no fabricated activity, follower, star or contribution totals.

Four attempts per page; exponential waits of 1/2/4 seconds, respecting Retry-After and rate-limit reset up to 30 seconds per wait. Permanent failures and excessive waits abort. Both SVGs render from the same summary and UTC date, are staged, and are replaced atomically per file. Caught replacement failures roll back prior replacements. A process interruption between replacements is not a cross-file transaction; CI checks theme parity before any reviewed Git publication. Last reviewed Git revision remains authoritative.

Run python3 -m unittest discover -s tests -v offline; python3 scripts/update_public_stats.py requires public network access. Validate with python3 scripts/validate_profile.py. Scheduled generation remains read-only and uploads validated cards; manual main dispatch can create a review branch, never push to main. The owner must review and merge. Live main stays unchanged until approved release.
