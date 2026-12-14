"""Validate the authoritative P16/P17 production ledger without altering historical tests."""
import re
from pathlib import Path
import unittest

AUDIT = Path(__file__).resolve().parents[1] / "docs" / "audit"
MARKER = "## P17 — V4.0 authoritative P16/P17 ledger"

def section(name):
    return (AUDIT / name).read_text(encoding="utf-8").split(MARKER, 1)[1]

def rows(name, pattern):
    return [list(map(str.strip, line.strip("|").split("|")))
            for line in section(name).splitlines() if re.match(pattern, line)]

class P17GovernanceTests(unittest.TestCase):
    def test_weights_and_verified_baseline(self):
        ledger = rows("MASTER_SCORECARD.md", r"^\| C\d{2} \|")
        criteria = rows("ACCEPTANCE_CRITERIA.md", r"^\| C\d{2} \|")
        weights = [8,10,8,8,8,12,8,8,8,12,5,5]
        self.assertEqual([int(r[2]) for r in ledger], weights)
        self.assertEqual([int(r[2]) for r in criteria], weights)
        self.assertEqual([r[0] for r in ledger], [f"C{i:02}" for i in range(1,13)])
        self.assertEqual(sum(int(r[3]) for r in ledger),45)
        self.assertEqual(sum(weights),100)

    def test_every_lost_point_has_issue_and_backlog(self):
        ledger = rows("MASTER_SCORECARD.md", r"^\| C\d{2} \|")
        backlog = rows("REMEDIATION_BACKLOG.md", r"^\| R\d{2} \|")
        issues = rows("ISSUE_REGISTER.md", r"^\| R\d{2} \|")
        expected = {r[8]:(r[0],int(r[2])-int(r[3])) for r in ledger}
        self.assertEqual({r[0]:(r[1],int(r[2])) for r in backlog},expected)
        self.assertEqual({r[0]:r[1] for r in issues},{k:v[0] for k,v in expected.items()})
        self.assertEqual(sum(int(r[2]) for r in backlog),55)
        self.assertTrue(all(r[4]=="OPEN" for r in issues))

    def test_release_gate_and_nine_records_present(self):
        for name in ("MASTER_AUDIT.md","MASTER_SCORECARD.md","ISSUE_REGISTER.md",
                     "REMEDIATION_BACKLOG.md","EVIDENCE_REGISTER.md","CHANGE_LOG.md",
                     "ACCEPTANCE_CRITERIA.md","BLOCKER_REGISTER.md","FINAL_ACCEPTANCE.md"):
            self.assertTrue(section(name).strip(),name)
        self.assertIn("NO-GO",section("FINAL_ACCEPTANCE.md"))
        self.assertIn("45/100",section("FINAL_ACCEPTANCE.md"))
        self.assertIn("0 closed on live",section("ISSUE_REGISTER.md"))
