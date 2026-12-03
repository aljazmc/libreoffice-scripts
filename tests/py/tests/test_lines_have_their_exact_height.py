"""A paragraph of report.py is as tall as its lines and its space before
and after.

Run: python3 -m unittest discover tests/py -p test_lines_have_their_exact_height.py
"""
import unittest

from spacing import DESIGN, words
from typesetters import report


class LinesHaveTheirExactHeightTest(unittest.TestCase):

    def setUp(self):
        self.sheet = report.stylesheet(DESIGN)

    def paragraph(self, role, text="a few words"):
        block = report.Paragraph(role, report.runs(text))
        block.measure(self.sheet)
        return block

    def test_lines_have_their_exact_height(self):
        body = self.paragraph("body", words(120))
        spec = self.sheet["body"]
        self.assertGreater(body.count, 2)
        self.assertAlmostEqual(body.height, spec["before"] + spec["after"]
                               + body.count * spec["line"])
