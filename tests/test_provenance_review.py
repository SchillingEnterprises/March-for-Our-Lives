"""Guardrails for the provenance/redistribution review register (issue #22)."""

from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
REGISTER = ROOT / "docs" / "PROVENANCE-REVIEW.md"

PRESERVED_ASSETS = (
    "src/db/Congress.db",
    "src/db/temp/mass_shootings.db",
    "src/db/store/MSA/Stanford_MSA_Data_Dictionary (V.5).pdf",
    "src/db/store/Abbreviations.sql",
    "src/images/.png/Grades.png",
)


class ProvenanceReviewTests(unittest.TestCase):
    def setUp(self):
        self.register = REGISTER.read_text(encoding="utf-8")

    def test_register_covers_every_preserved_asset(self):
        for asset in PRESERVED_ASSETS:
            self.assertIn(asset, self.register)

    def test_register_keeps_review_open_until_owner_signoff(self):
        self.assertIn("owner/reviewer action required", self.register)
        self.assertIn("does not clear any asset for", self.register)
        self.assertIn("treat public redistribution as", self.register)

    def test_readme_links_the_register_and_keeps_caveats(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("docs/PROVENANCE-REVIEW.md", readme)
        self.assertIn("have not been independently validated", readme)


if __name__ == "__main__":
    unittest.main()
