"""The text of every document stands out from what it is printed on: a
contrast of at least 2:1, as WCAG 2 measures it, which only catches text
that can't be read at all, such as ink on ink.

Read from the flat ODT, without LibreOffice, so it runs on CI too.

Run: python3 -m unittest discover tests/py -p test_text_stands_out_from_its_background.py
"""
import unittest

import documents
from readability import CONTRAST_MIN, contrast, text_runs


class TextStandsOutFromItsBackgroundTest(unittest.TestCase):

    def test_text_stands_out_from_its_background(self):
        for project in documents.each_project(self):
            with self.subTest(project=project):
                found = text_runs(project)
                worst = min(((contrast(color, background), text, color, background)
                             for text, color, background, _ in found), default=None)
                self.assertIsNotNone(worst, "no text")
                ratio, text, color, background = worst
                self.assertGreaterEqual(ratio, CONTRAST_MIN,
                                        f"{text[:40]!r}: {color} on {background}, "
                                        f"contrast {ratio:.2f}:1")
