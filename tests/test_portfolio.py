import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"


class TestPortfolio(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.html = (SITE / "index.html").read_text(
            encoding="utf-8"
        )
        cls.readme = (ROOT / "README.md").read_text(
            encoding="utf-8"
        )

    def test_index_exists(self):
        self.assertTrue((SITE / "index.html").is_file())

    def test_firebase_config_empty(self):
        self.assertIn("window.FB_CFG={};", self.html)

    def test_owner_email_empty(self):
        self.assertIn('window.OWNER_EMAIL="";', self.html)

    def test_demo_generator_exists(self):
        self.assertIn("gerarExemplo()", self.html)

    def test_demo_avatar_exists(self):
        self.assertTrue(
            (SITE / "img/avatar-demo.svg").is_file()
        )

    def test_original_avatars_removed(self):
        for name in ("avatar.jpg", "avatar2.jpg"):
            with self.subTest(name=name):
                self.assertFalse((SITE / "img" / name).exists())
                self.assertNotIn(name, self.html)

    def test_private_document_removed(self):
        self.assertFalse(
            (ROOT / "COMO-PUBLICAR.txt").exists()
        )

    def test_manifest_valid_json(self):
        manifest = SITE / "manifest.webmanifest"
        data = json.loads(
            manifest.read_text(encoding="utf-8")
        )
        self.assertIsInstance(data, dict)

    def test_readme_screenshots(self):
        images = re.findall(
            r'!\[.*?\]\((docs/screenshots/[^)]+)\)',
            self.readme
        )

        self.assertEqual(len(images), 6)
        self.assertEqual(len(set(images)), 6)

        for image in images:
            with self.subTest(image=image):
                self.assertTrue((ROOT / image).is_file())

    def test_architecture_documentation(self):
        self.assertTrue(
            (ROOT / "docs/ARCHITECTURE.md").is_file()
        )
        self.assertIn(
            "(docs/ARCHITECTURE.md)",
            self.readme
        )


if __name__ == "__main__":
    unittest.main()
