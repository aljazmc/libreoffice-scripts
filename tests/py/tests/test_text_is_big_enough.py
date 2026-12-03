"""The text of every document is big enough to read on paper: 6 points or
more.

Read from the flat ODT, without LibreOffice, so it runs on CI too.

Run: python3 -m unittest discover tests/py -p test_text_is_big_enough.py
"""
import unittest

import documents
from readability import SIZE_MIN, text_runs


class TextIsBigEnoughTest(unittest.TestCase):

    def test_text_is_big_enough(self):
        for project in documents.each_project(self):
            with self.subTest(project=project):
                found = text_runs(project)
                small = sorted({(documents.points(size), text[:30]) for text, _, _, size in found
                                if size and documents.points(size) is not None
                                and documents.points(size) < SIZE_MIN})
                self.assertEqual(small, [], f"text below {SIZE_MIN} pt")
