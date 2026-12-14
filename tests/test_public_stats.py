"""Offline fixtures; no network or credentials."""
import io
import json
import os
import sys
import tempfile
import unittest
from datetime import datetime, timezone, timedelta
from pathlib import Path
from unittest.mock import Mock
from urllib.error import HTTPError, URLError
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import update_public_stats as stats
TOKENS = json.loads((ROOT / "assets/design-tokens.json").read_text())
NOW = datetime(2026, 12, 14, tzinfo=timezone.utc)


def repo(identity=1, name="project", language="TypeScript", private=False,
         fork=False, owner="SinanZo"):
    return dict(id=identity, name=name, language=language, private=private,
                fork=fork, owner={"login": owner}, stargazers_count=999)


def page(data):
    return io.BytesIO(json.dumps(data).encode())


def http(code, headers=None):
    return HTTPError("https://api.github.com/", code, "fixture", headers or {}, None)


class PublicStatsTests(unittest.TestCase):
    def summary(self, records):
        return stats.summarize(stats.collect(lambda _: records))

    def test_filters_and_profile(self):
        result = self.summary([repo(), repo(2, "SINANZO", "Python"),
                               repo(3, private=True), repo(4, fork=True), repo(5, owner="Other")])
        self.assertEqual((result["total"], result["projects"], result["profile"]), (2, 1, 1))
        self.assertEqual(result["languages"], {"Python": 1, "TypeScript": 1})

    def test_ambiguous_schema(self):
        for key in ("private", "fork", "owner", "id", "name", "language"):
            record = repo()
            del record[key]
            with self.subTest(key=key), self.assertRaises(stats.StatsError):
                self.summary([record])
        with self.assertRaises(stats.StatsError):
            self.summary([repo(private=0)])

    def test_empty_and_null_language(self):
        self.assertEqual(self.summary([])["total"], 0)
        result = self.summary([repo(language=None)])
        self.assertEqual(result["unreported"], 1)
        self.assertEqual(result["top"], [])

    def test_pagination_and_exact_page(self):
        for tail in ([repo(101)], []):
            fetch = Mock(side_effect=[[repo(i) for i in range(1, 101)], tail])
            self.assertEqual(len(stats.collect(fetch)), 100 + len(tail))
            self.assertEqual(fetch.call_count, 2)

    def test_duplicate_ids(self):
        fetch = Mock(side_effect=[[repo(i) for i in range(1, 101)], [repo(1)]])
        with self.assertRaises(stats.StatsError):
            stats.collect(fetch)

    def test_malformed_page(self):
        for data in ({"message": "error"}, [1], [repo()] * 101):
            with self.assertRaises(stats.StatsError):
                stats.collect(lambda _: data)
        with self.assertRaises(stats.StatsError):
            stats.fetch_page(1, opener=Mock(return_value=io.BytesIO(b"not json")))

    def test_transient_retries(self):
        opener = Mock(side_effect=[http(503), URLError("fixture"), page([repo()])])
        sleeper = Mock()
        self.assertEqual(stats.fetch_page(1, opener, sleeper), [repo()])
        self.assertEqual([c.args[0] for c in sleeper.call_args_list], [1, 2])
        for call in opener.call_args_list:
            self.assertNotIn("Authorization", call.args[0].headers)

    def test_rate_limit_and_permanent_errors(self):
        opener, sleeper = Mock(side_effect=[http(429, {"Retry-After": "4"}), page([])]), Mock()
        self.assertEqual(stats.fetch_page(1, opener, sleeper, lambda: 100), [])
        sleeper.assert_called_once_with(4)
        for error in (http(401), http(403), http(404),
                      http(403, {"X-RateLimit-Remaining": "0", "X-RateLimit-Reset": "1000"}),
                      http(429, {"Retry-After": "invalid"})):
            opener, sleeper = Mock(side_effect=error), Mock()
            with self.assertRaises(stats.StatsError):
                stats.fetch_page(1, opener, sleeper, lambda: 100)
            opener.assert_called_once()
            sleeper.assert_not_called()

    def test_retry_exhaustion(self):
        opener, sleeper = Mock(side_effect=http(500)), Mock()
        with self.assertRaises(stats.StatsError):
            stats.fetch_page(1, opener, sleeper)
        self.assertEqual(opener.call_count, stats.MAX_ATTEMPTS)
        self.assertEqual(sleeper.call_count, stats.MAX_ATTEMPTS-1)

    def test_language_validation_and_sorting(self):
        for lang in ("", " ", 123, "\x00", "\u202e", "x" * 129):
            with self.assertRaises(stats.StatsError):
                self.summary([repo(language=lang)])
        result = self.summary([repo(1, language="Z"), repo(2, language="A"),
                               repo(3, language="Z"), repo(4, language=None)])
        self.assertEqual(result["top"], [("Z", 2), ("A", 1)])

    def test_safe_deterministic_theme_render(self):
        result = self.summary([repo(language="A&B < C"), repo(2, language="A" * 80)])
        cards = [stats.render(t, result, TOKENS, "2026-12-14") for t in ("dark", "light")]
        stats.validate_pair(*cards, TOKENS["limits"]["maxSvgBytes"])
        for theme, card in zip(("dark", "light"), cards):
            ET.fromstring(card)
            self.assertIn("A&amp;B &lt; C", card)
            self.assertIn("A" * 80, card)
            self.assertIn("…", card)
            self.assertNotIn("999", card)
            self.assertEqual(card, stats.render(theme, result, TOKENS, "2026-12-14"))

    def test_utc(self):
        self.assertEqual(stats.utc_date(datetime(2026, 12, 14, 1, tzinfo=timezone(timedelta(hours=3)))),
                         "2026-12-13")
        with self.assertRaises(stats.StatsError):
            stats.utc_date(datetime(2026, 12, 14))

    def test_failed_refresh_preserves_pair(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            directory = root / "assets/activity"
            directory.mkdir(parents=True)
            (root / "assets/design-tokens.json").write_text(json.dumps(TOKENS))
            stats.refresh(root, lambda _: [repo()], NOW)
            previous = [(directory / name).read_bytes() for name in stats.CARDS]
            with self.assertRaises(stats.StatsError):
                stats.refresh(root, lambda _: {"error": "fixture"}, NOW)
            self.assertEqual(previous, [(directory / name).read_bytes() for name in stats.CARDS])

    def test_second_replace_rolls_back(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            stats.publish_pair(directory, ("old dark", "old light"))
            def replace(src, dst):
                if dst.name == stats.CARDS[1]:
                    raise OSError("fixture")
                os.replace(src, dst)
            with self.assertRaises(OSError):
                stats.publish_pair(directory, ("new dark", "new light"), replace)
            self.assertEqual([(directory / n).read_text() for n in stats.CARDS], ["old dark", "old light"])

    def test_no_fabricated_metrics(self):
        card = stats.render("dark", self.summary([repo()]), TOKENS, "2026-12-14")
        for value in ("stars", "followers", "contributions", "999"):
            self.assertNotIn(value, card.lower())


if __name__ == "__main__":
    unittest.main()
