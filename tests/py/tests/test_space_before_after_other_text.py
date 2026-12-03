"""report.paginate() keeps the space before a paragraph after other text.

Run: python3 -m unittest discover tests/py -p test_space_before_after_other_text.py
"""
import unittest

from spacing import DESIGN
from typesetters import report


class SpaceBeforeAfterOtherTextTest(unittest.TestCase):

    def setUp(self):
        self.sheet = report.stylesheet(DESIGN)

    def paragraph(self, role, text="a few words"):
        block = report.Paragraph(role, report.runs(text))
        block.measure(self.sheet)
        return block

    def test_space_before_after_other_text(self):
        body, heading = self.paragraph("body"), self.paragraph("heading")
        _, used = report.paginate([body, heading], self.sheet, 500)
        self.assertAlmostEqual(used, body.height + heading.height)
