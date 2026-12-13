"""Offline consistency tests for the P05 acceptance record; not live assurance."""
import re
import unittest
from pathlib import Path

AUDIT = Path(__file__).resolve().parents[1] / "docs" / "audit"


def rows(filename, phase=False):
    content = (AUDIT / filename).read_text(encoding="utf-8")
    if phase:
        marker = "## Phase 05 — 2026-12-13" if phase is True else phase
        content = content.split(marker, 1)[1].split("\n## ", 1)[0]
    return [list(map(str.strip, line.strip("|").split("|")))
            for line in content.splitlines()
            if re.match(r"^\| [GIVESQD]\d \|", line)]


class AuditAcceptanceTests(unittest.TestCase):
    expected_earned = 68
    expected_remaining = 32
    phase_marker = True

    def setUp(self):
        self.criteria = rows("ACCEPTANCE_CRITERIA.md")
        self.ledger = rows("MASTER_SCORECARD.md", phase=self.phase_marker)
        self.closure = rows("FINAL_ACCEPTANCE.md", phase=self.phase_marker)

    def test_all_original_controls_and_weights(self):
        expected = {r[0]: int(r[1]) for r in self.criteria}
        actual = {r[0]: int(r[1]) for r in self.ledger}
        self.assertEqual(len(self.criteria), 25)
        self.assertEqual(len(self.ledger), 25)
        self.assertEqual(len(expected), 25)
        self.assertEqual(actual, expected)
        self.assertEqual(sum(actual.values()), 100)

    def test_status_arithmetic(self):
        allowed = {"PASS": 4, "PARTIAL": 2, "BLOCKED": 0,
                   "FAIL": 0, "NOT APPLICABLE": 0}
        for row in self.ledger:
            self.assertEqual(int(row[3]), allowed[row[2]], row[0])
        earned = sum(int(r[3]) for r in self.ledger)
        self.assertEqual(earned, self.expected_earned)
        self.assertEqual(sum(int(r[1]) - int(r[3]) for r in self.ledger), self.expected_remaining)

    def test_closure_covers_every_missing_point(self):
        needed = {r[0]: (int(r[1]) - int(r[3]), r[5])
                  for r in self.ledger if r[2] != "PASS"}
        actual = {r[0]: (int(r[1]), r[2]) for r in self.closure}
        self.assertEqual(len(self.closure), len(actual))
        self.assertEqual(actual, needed)
        self.assertEqual(sum(v[0] for v in actual.values()), self.expected_remaining)

    def test_evidence_and_blocker_references_exist(self):
        evidence = (AUDIT / "EVIDENCE_REGISTER.md").read_text(encoding="utf-8")
        blockers = (AUDIT / "BLOCKER_REGISTER.md").read_text(encoding="utf-8")
        for row in self.ledger:
            for ref in row[4].split(","):
                self.assertRegex(evidence, rf"(?:\| {ref} \||## {ref}\b)")
            if row[2] == "PASS":
                self.assertEqual(row[5], "-")
            else:
                self.assertIn(f"| {row[5]} |", blockers)


class V41AuditAcceptanceTests(AuditAcceptanceTests):
    expected_earned = 72
    expected_remaining = 28
    phase_marker = "## V4.1 — B03-R01 — 2026-12-13"


class V41DeploymentAcceptanceTests(AuditAcceptanceTests):
    expected_earned = 74
    expected_remaining = 26
    phase_marker = "## V4.1 — B04-R01 — 2026-12-13"


if __name__ == "__main__":
    unittest.main()
