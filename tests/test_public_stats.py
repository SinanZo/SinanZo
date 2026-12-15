"""Offline tests for public profile statistics; no network, credentials or dependencies."""
import io
import json
import itertools
import os
import sys
from datetime import datetime, timezone, timedelta
from urllib.error import HTTPError, URLError
from unittest.mock import Mock
import shutil
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import update_public_stats as stats
from publish_stats_branch import import_snapshot

IDS = itertools.count(1)
STAMP = datetime(2026, 12, 14, 6, 58, tzinfo=timezone.utc)


def response(page, headers=None):
    result = io.BytesIO(json.dumps(page).encode())
    result.headers = headers or {}
    return result


def http(code, headers=None):
    return HTTPError("https://api.github.com/", code, "fixture", headers or {}, io.BytesIO(b"PRIVATE-ERROR-BODY"))

def repository(language="TypeScript", private=False, fork=False, owner="SinanZo", name=None):
    ident = next(IDS)
    return {"id": ident, "name": name or f"fixture-{ident}", "language": language, "private": private, "fork": fork,
            "owner": {"login": owner}, "stargazers_count": 99}

class PublicStatsTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root / "assets").mkdir()
        shutil.copyfile(ROOT / "assets/design-tokens.json", self.root / "assets/design-tokens.json")
        self.tokens = json.loads((self.root / "assets/design-tokens.json").read_text())
        self.directory = self.root / "assets/activity"

    def generate(self, pages):
        opener = Mock(side_effect=[response(page) for page in pages])
        stats.refresh(self.root, opener=opener, timestamp=STAMP, sleeper=Mock())
        self.assertEqual(opener.call_count, len(pages))
        for call in opener.call_args_list:
            self.assertNotIn("Authorization", call.args[0].headers)
        dark, light = ((self.directory / name).read_text() for name in stats.NAMES)
        for card in (dark, light):
            ET.fromstring(card)
            self.assertNotIn("stars", card.lower())
        self.assertIn("#111827", dark)
        self.assertIn("#F6F8FA", light)
        return dark, light

    def test_filters_private_forks_and_other_owners(self):
        dark, light = self.generate([[repository(), repository("Python"),
                                      repository("SECRET", private=True),
                                      repository("FORK", fork=True),
                                      repository("OTHER", owner="Elsewhere")]])
        for card in (dark, light):
            self.assertIn("2 public non-fork repositories", card)
            self.assertIn("Python: 1", card)
            self.assertNotIn("SECRET", card)
            self.assertNotIn("FORK:", card)
            self.assertNotIn("OTHER", card)

    def test_missing_or_ambiguous_visibility_fields_are_excluded(self):
        missing_fork = repository("UNVERIFIED")
        del missing_fork["fork"]
        malformed_owner = repository("UNVERIFIED")
        malformed_owner["owner"] = None
        ambiguous = repository("UNVERIFIED")
        ambiguous["private"] = 0
        dark, light = self.generate([[repository(), missing_fork, malformed_owner, ambiguous]])
        for card in (dark, light):
            self.assertIn("1 public non-fork repositories", card)
            self.assertNotIn("UNVERIFIED", card)

    def test_theme_recolor_preserves_language_text(self):
        dark, light = self.generate([[repository("#111827")]])
        for card in (dark, light):
            self.assertIn("#111827: 1", card)

    def test_empty_result(self):
        dark, _ = self.generate([[]])
        self.assertIn("0 public non-fork repositories", dark)
        self.assertIn("Not reported", dark)

    def test_pagination(self):
        dark, _ = self.generate([[repository() for _ in range(100)], [repository("Python")]])
        self.assertIn("101 public non-fork repositories", dark)
        self.assertIn("TypeScript: 100", dark)

    def test_xml_escaping(self):
        dark, _ = self.generate([[repository("A&B < C")]])
        self.assertIn("A&amp;B &lt; C", dark)

    def test_long_language_label_preserves_full_description(self):
        name = "A" * 80
        dark, light = self.generate([[repository(name)]])
        for card in (dark, light):
            root = ET.fromstring(card)
            ns = "{http://www.w3.org/2000/svg}"
            self.assertIn(name, root.find(ns + "desc").text)
            self.assertTrue(any("…" in node.text for node in root.iter(ns + "text")))

    def test_invalid_response_does_not_write(self):
        with self.assertRaises(stats.StatsError):
            stats.refresh(self.root, opener=Mock(return_value=response({"error": "rate limit"})))
        self.assertFalse(self.directory.exists())

    def test_nonpublic_visibility_is_excluded(self):
        records = stats.public_records([repository("Python"), {**repository("SECRET"), "visibility": "internal"}])
        self.assertEqual(stats.summarize(records)["total"], 1)
        self.assertNotIn("SECRET", str(records))

    def test_response_that_exhausts_deadline_is_rejected(self):
        clock = iter((0, 151))
        with self.assertRaisesRegex(stats.StatsError, "time budget exhausted"):
            stats.request_page(1, 150, opener=Mock(return_value=response([])), clock=lambda: next(clock))

    def test_profile_and_other_repository_counts(self):
        records = stats.public_records([repository("Python", name="sINANzO"), repository(None)])
        s = stats.summarize(records)
        self.assertEqual((s["total"], s["profile"], s["projects"], s["unreported"]), (2, 1, 1, 1))
        self.assertEqual(s["top"], [("Python", 1)])

    def test_duplicate_identity_fails(self):
        record = repository()
        with self.assertRaises(stats.StatsError):
            stats.public_records([record, record])
        with self.assertRaises(stats.StatsError):
            stats.public_records([repository(name="one"), repository(name="ONE")])

    def test_schema_and_language_failures(self):
        for change in ({"id": True}, {"name": None}, {"language": 5}, {"language": "\x00"},
                       {"language": "\u202e"}, {"language": "\ud800"}, {"language": "\U0001fffe"},
                       {"language": "x" * 129}):
            with self.subTest(change=change), self.assertRaises(stats.StatsError):
                stats.public_records([{**repository(), **change}])
        record = repository()
        del record["language"]
        with self.assertRaises(stats.StatsError):
            stats.public_records([record])

    def test_transient_http_and_transport_retry(self):
        opener = Mock(side_effect=[http(503), URLError("fixture"), response([repository()])])
        sleeper = Mock()
        self.assertEqual(len(stats.fetch_repositories(opener=opener, sleeper=sleeper)), 1)
        self.assertEqual([c.args[0] for c in sleeper.call_args_list], [2, 4])

    def test_optional_token_stays_on_fixed_public_endpoint(self):
        token = "synthetic-test-token"
        opener = Mock(return_value=response([repository()]))
        self.assertEqual(len(stats.fetch_repositories(opener=opener, token=token)), 1)
        req = opener.call_args.args[0]
        self.assertEqual(req.full_url.split("?")[0], "https://api.github.com/users/SinanZo/repos")
        self.assertEqual(req.unredirected_hdrs["Authorization"], "Bearer " + token)
        self.assertNotIn("Authorization", req.headers)

    def test_redirects_are_rejected_without_following(self):
        self.assertIsNone(stats.NoRedirect().redirect_request(
            None, None, 302, "", {}, "https://example.invalid/"))
        opener = Mock(side_effect=http(302, {"Location": "https://example.invalid/"}))
        with self.assertRaisesRegex(stats.StatsError, "HTTP 302"):
            stats.fetch_repositories(opener=opener, token="synthetic-test-token")
        self.assertEqual(opener.call_count, 1)

    def test_authenticated_rate_limit_retains_all_snapshot_outputs(self):
        self.generate([[repository()]])
        before = [(self.directory / n).read_bytes() for n in stats.SNAPSHOT_NAMES]
        with self.assertRaises(stats.StatsError) as err:
            stats.refresh(self.root, opener=Mock(side_effect=http(429, {"Retry-After": "3600"})),
                          token="synthetic-test-token", sleeper=Mock())
        self.assertNotIn("synthetic-test-token", str(err.exception))
        self.assertEqual(before, [(self.directory / n).read_bytes() for n in stats.SNAPSHOT_NAMES])

    def test_import_same_run_snapshot_validates_and_copies_all_three(self):
        self.generate([[repository()]])
        source = self.directory
        destination = self.root / "checkout"
        (destination / "assets/activity").mkdir(parents=True)
        shutil.copyfile(self.root / "assets/design-tokens.json", destination / "assets/design-tokens.json")
        with patch("publish_stats_branch.verify_generated_changes", return_value=set()):
            import_snapshot(source, destination)
            for name in stats.SNAPSHOT_NAMES:
                self.assertEqual((source / name).read_bytes(),
                                 (destination / "assets/activity" / name).read_bytes())
            before = [(destination / "assets/activity" / n).read_bytes() for n in stats.SNAPSHOT_NAMES]
            (source / "public-stats.md").write_text("mismatch", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "text equivalent mismatch"):
                import_snapshot(source, destination)
            self.assertEqual(before, [(destination / "assets/activity" / n).read_bytes()
                                      for n in stats.SNAPSHOT_NAMES])
            (source / "unexpected.txt").write_text("fixture", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Unexpected or missing"):
                import_snapshot(source, destination)

    def test_import_rejects_symlink_and_unexpected_worktree(self):
        self.generate([[repository()]])
        source = self.directory
        link = self.root / "link"
        link.symlink_to(source, target_is_directory=True)
        with self.assertRaisesRegex(ValueError, "Invalid snapshot artifact directory"):
            import_snapshot(link, self.root)
        with patch("publish_stats_branch.verify_generated_changes", return_value={b" M fixture"}):
            with self.assertRaisesRegex(ValueError, "unchanged tracked outputs"):
                import_snapshot(source, self.root)

    def test_rate_limit_wait_and_long_reset(self):
        opener = Mock(side_effect=[http(429, {"Retry-After": "5"}), response([])])
        sleeper = Mock()
        self.assertEqual(stats.fetch_repositories(opener=opener, sleeper=sleeper), [])
        sleeper.assert_called_once_with(5)
        opener = Mock(side_effect=http(403, {"X-RateLimit-Remaining": "0", "X-RateLimit-Reset": "9999"}))
        with self.assertRaises(stats.StatsError):
            stats.fetch_repositories(opener=opener, sleeper=Mock(), wall=lambda: 100)
        self.assertEqual(opener.call_count, 1)

    def test_permanent_error_and_retry_exhaustion_are_sanitized(self):
        for status, expected in ((404, 1), (403, 1), (503, 3)):
            opener = Mock(side_effect=lambda *a, **k: (_ for _ in ()).throw(http(status)))
            with self.assertRaises(stats.StatsError) as error:
                stats.fetch_repositories(opener=opener, sleeper=Mock())
            self.assertEqual(opener.call_count, expected)
            self.assertNotIn("PRIVATE-ERROR-BODY", str(error.exception))

    def test_link_pagination_and_page_limit(self):
        opener = Mock(side_effect=[response([repository()], {"Link": '<ignored>; rel="next"'}),
                                   response([repository()])])
        self.assertEqual(len(stats.fetch_repositories(opener=opener)), 2)
        with patch.object(stats, "MAX_PAGES", 1), self.assertRaises(stats.StatsError):
            stats.fetch_repositories(opener=Mock(return_value=response([repository() for _ in range(100)])))

    def test_invalid_json_and_response_size(self):
        for raw in (b"{", b"[1]", b"[" + b" " * (stats.MAX_RESPONSE_BYTES + 1)):
            with self.subTest(size=len(raw)), self.assertRaises(stats.StatsError):
                stats.fetch_repositories(opener=Mock(return_value=io.BytesIO(raw)))

    def test_deterministic_utc_and_safe_xml(self):
        records = stats.public_records([repository("Python"), repository("<script>&")])
        a = stats.summarize(records)
        b = stats.summarize(list(reversed(records)))
        first = stats.render(a, self.tokens, "dark", STAMP)
        second = stats.render(b, self.tokens, "dark", STAMP.astimezone(timezone(timedelta(hours=-8))))
        self.assertEqual(first, second)
        self.assertIn(b"2026-12-14 UTC", first)
        self.assertNotIn(b"<script>", first)
        stats.validate_cards((first, stats.render(a, self.tokens, "light", STAMP)), self.tokens)

    def test_failed_fetch_preserves_previous_pair(self):
        self.generate([[repository()]])
        prior = [(self.directory / n).read_bytes() for n in stats.NAMES]
        with self.assertRaises(stats.StatsError):
            stats.refresh(self.root, opener=Mock(side_effect=http(404)))
        self.assertEqual(prior, [(self.directory / n).read_bytes() for n in stats.NAMES])

    def test_second_replace_failure_rolls_back(self):
        self.generate([[repository()]])
        prior = [(self.directory / n).read_bytes() for n in stats.NAMES]
        def replace(src, dst):
            if src.name == "new-1":
                raise OSError("fixture")
            os.replace(src, dst)
        with self.assertRaises(stats.StatsError):
            stats.refresh(self.root, records=stats.public_records([repository("Python")]),
                          timestamp=STAMP, replace=replace)
        self.assertEqual(prior, [(self.directory / n).read_bytes() for n in stats.NAMES])
        self.assertEqual(sorted(p.name for p in self.directory.iterdir()), sorted(stats.SNAPSHOT_NAMES))

    def test_native_text_snapshot_matches_and_escapes(self):
        self.generate([[repository("<script>& [link](https://example.invalid)")]])
        dark = (self.directory / stats.NAMES[0]).read_bytes()
        text = (self.directory / "public-stats.md").read_bytes()
        self.assertEqual(text, stats.text_snapshot(dark))
        self.assertNotIn(b"<script>", text)
        self.assertNotIn(b"[link](", text)
        self.assertIn(b"2026", text)

    def test_third_replace_failure_restores_all_outputs(self):
        self.generate([[repository()]])
        prior = [(self.directory / n).read_bytes() for n in stats.SNAPSHOT_NAMES]
        def replace(src, dst):
            if src.name == "new-2":
                raise OSError("fixture")
            os.replace(src, dst)
        with self.assertRaises(stats.StatsError):
            stats.refresh(self.root, records=stats.public_records([repository("Python")]),
                          timestamp=STAMP, replace=replace)
        self.assertEqual(prior, [(self.directory / n).read_bytes() for n in stats.SNAPSHOT_NAMES])

    def test_invalid_pair_and_palette_rejected_before_writes(self):
        records = stats.summarize(stats.public_records([repository()]))
        dark = stats.render(records, self.tokens, "dark", STAMP)
        light = stats.render(records, self.tokens, "light", STAMP)
        with self.assertRaises(stats.StatsError):
            stats.validate_cards((dark, light.replace(b"Public repos", b"Wrong count")), self.tokens)
        self.tokens["themes"]["light"]["accent"] = '" onload="bad'
        with self.assertRaises(stats.StatsError):
            stats.render(records, self.tokens, "light", STAMP)

    def test_verified_snapshot_renderer_fixture(self):
        # Reproduce the P12 observed aggregate without naming other repositories.
        records = [(True, "Python"), (False, "Python"), (False, None)]
        records += [(False, "JavaScript")] * 3 + [(False, "TypeScript")] * 3
        summary = stats.summarize(records)
        self.assertEqual(summary, {"total": 9, "profile": 1, "projects": 8,
                                   "languages": 3, "top": [("JavaScript", 3),
                                   ("TypeScript", 3), ("Python", 2)], "unreported": 1})
        cards = tuple(stats.render(summary, self.tokens, theme, STAMP) for theme in ("dark", "light"))
        stats.validate_cards(cards, self.tokens)
        # Compare the exact checked-in pair when it identifies this same dated
        # aggregate; future successful refreshes may legitimately change it.
        actual = tuple((ROOT / "assets/activity" / n).read_bytes() for n in stats.NAMES)
        if ET.fromstring(actual[0]).find(stats.SVG_NS + "desc").text == ET.fromstring(cards[0]).find(stats.SVG_NS + "desc").text:
            self.assertEqual(actual, cards)


if __name__ == "__main__":
    unittest.main()
