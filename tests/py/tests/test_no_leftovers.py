"""No document holds leftovers of the Python that wrote it (an unfilled
{placeholder}, None, nan) or of a template (TODO, lorem ipsum).

Read from the flat ODT, without LibreOffice, so it runs on CI too.

Run: python3 -m unittest discover tests/py -p test_no_leftovers.py
"""
import unittest

import documents
from readability import LEFTOVERS, VALUES, text_runs


class NoLeftoversTest(unittest.TestCase):

    def test_no_leftovers(self):
        for project in documents.each_project(self):
            with self.subTest(project=project):
                found = text_runs(project)
                leftovers = sorted({text[:60] for text, _, _, _ in found
                                    if LEFTOVERS.search(text) or text in VALUES})
                self.assertEqual(leftovers, [], "placeholders, unformatted values or notes")
