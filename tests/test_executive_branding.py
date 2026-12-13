"""Offline branding consistency checks; no account or network claims."""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ExecutiveBrandingTests(unittest.TestCase):
    def test_bio_fits_documented_limit(self):
        doc = (ROOT / "docs/portfolio/EXECUTIVE_PROFILE.md").read_text(encoding="utf-8")
        bio = next(line.split(" | ", 1)[1].rsplit(" |", 1)[0]
                   for line in doc.splitlines() if line.startswith("| Biography |"))
        self.assertLessEqual(len(bio), 160)
        self.assertIn("Founder & CEO of Jawareer", bio)
        self.assertIn("Full-Stack Engineering, AI, SaaS", bio)

    def test_owner_milestone_is_bilingual_and_not_founding_claim(self):
        source = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("My entrepreneurial journey began in 2016.", source)
        self.assertIn("بدأت رحلتي في ريادة الأعمال عام 2016.", source)
        self.assertNotIn("Founder since 2016", source)

    def test_contact_priority_and_identity_preserved(self):
        source = (ROOT / "README.md").read_text(encoding="utf-8")
        contact = source.split("## 08 — Collaboration & Contact", 1)[1].split("### Arabic profile", 1)[0]
        links = ("[Contact Jawareer](https://jawareer.info)",
                 "[Connect on LinkedIn](https://www.linkedin.com/in/sinan-zuaiter/)",
                 "[Engineering portfolio](./docs/ENGINEERING_PORTFOLIO.md)")
        self.assertEqual(sorted(contact.index(link) for link in links),
                         [contact.index(link) for link in links])
        self.assertNotIn("mailto:", contact)
        self.assertIn("Sinan Zuaiter", source)


if __name__ == "__main__":
    unittest.main()
