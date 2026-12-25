"""validate.py testleri: her test deponun geçici bir kopyasını bozar."""
import datetime as dt
import shutil
import tempfile
import unittest
from pathlib import Path

from validate import validate

ROOT = Path(__file__).resolve().parent.parent
TODAY = dt.date(2026, 6, 30)
ORG = "contexts/organization/ai-principles.md"
DOMAIN = "contexts/domains/ornek-birim/working-context.md"


class ValidateTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        for name in ("contexts", "schemas"):
            shutil.copytree(ROOT / name, self.root / name)
        shutil.copy(ROOT / "registry.yaml", self.root)

    def edit(self, path, old, new):
        file = self.root / path
        text = file.read_text(encoding="utf-8")
        self.assertIn(old, text)
        file.write_text(text.replace(old, new, 1), encoding="utf-8")

    def assert_error(self, expected):
        errors, _ = validate(self.root, TODAY)
        self.assertTrue(any(expected in e for e in errors), errors)

    def approve(self, path, date):
        self.edit(path, "status: draft", "status: approved\nlast_reviewed: " + date)

    def test_repository_is_valid(self):
        self.assertEqual(validate(self.root, TODAY)[0], [])

    def test_missing_owner(self):
        self.edit(ORG, "owner: selviyasar\n", "")
        self.assert_error("'owner' is a required property")

    def test_forbidden_classification(self):
        self.edit(ORG, "classification: public", "classification: internal")
        self.assert_error("bu depoda yasak")

    def test_unregistered_file(self):
        shutil.copy(self.root / ORG, self.root / "contexts/organization/extra.md")
        self.assert_error("kayıtlı değil")

    def test_missing_file(self):
        (self.root / ORG).unlink()
        self.assert_error("dosya bulunamadı")

    def test_wrong_scope(self):
        self.edit(DOMAIN, "scope: domain", "scope: project")
        self.assert_error("scope klasörle uyuşmuyor")

    def test_unknown_parent(self):
        self.edit(DOMAIN, "extends: [organization/ai-principles]", "extends: [organization/yok]")
        self.assert_error("extends geçerli bir kayıt göstermiyor")

    def test_parent_from_lower_level_and_cycle(self):
        self.edit(ORG, "status: draft", "status: draft\nextends: [domains/ornek-birim/working-context]")
        self.assert_error("daha alt seviyedeki")
        self.assert_error("döngü var")

    def test_approved_needs_review_date(self):
        self.edit(ORG, "status: draft", "status: approved")
        self.assert_error("'last_reviewed' is a required property")

    def test_approved_needs_approved_parent(self):
        self.approve(DOMAIN, "2026-06-01")
        self.assert_error("onaysız")

    def test_invalid_and_future_dates(self):
        self.approve(ORG, "2026-02-31")
        self.assert_error("geçerli bir tarih değil")
        self.edit(ORG, "2026-02-31", "2026-12-31")
        self.assert_error("gelecekte olamaz")

    def test_overdue_review_is_only_a_warning(self):
        self.approve(ORG, "2025-01-01")
        errors, warnings = validate(self.root, TODAY)
        self.assertEqual(errors, [])
        self.assertEqual(len(warnings), 1)


if __name__ == "__main__":
    unittest.main()
