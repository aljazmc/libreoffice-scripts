"""Projects whose name starts with "aljazmc" describe a real person, and
those starting with "card" real programs: they do not carry the
"Fictional example" notice.

Run: python3 -m unittest discover tests/py -p test_real_documents_are_not_marked_fictional.py
"""
import unittest

from fiction import NOTICE, REAL
from pages import projects
from project_fonts import design


class RealDocumentsAreNotMarkedFictionalTest(unittest.TestCase):

    def test_real_documents_are_not_marked_fictional(self):
        for folder in projects():
            if not folder.name.startswith(REAL):
                continue
            with self.subTest(project=folder.name):
                footer = design(folder)[0].get("footer", "")
                self.assertNotIn(NOTICE, footer.lower())
