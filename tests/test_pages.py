"""Verify the published site contains curriculum, not private learner files."""

import json
import tempfile
import unittest
from pathlib import Path

from build_pages import build
from academy.curriculum import CLASSES


class PagesBuildTests(unittest.TestCase):
    def test_static_site_is_subpath_safe_and_excludes_databases(self):
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary) / "site"
            build(output)
            html = (output / "index.html").read_text(encoding="utf-8")
            self.assertIn("SkillForge for Data Engineering", html)
            self.assertIn('src="js/pages-api.js"', html)
            self.assertNotIn('src="/', html)
            self.assertNotIn('href="/', html)
            self.assertFalse(list(output.rglob("*.db")))
            data = json.loads((output / "curriculum.json").read_text(encoding="utf-8"))
            self.assertEqual(len(CLASSES), len(data["classes"]))
            self.assertTrue(data["schema"])
            self.assertNotIn("progress", data)
