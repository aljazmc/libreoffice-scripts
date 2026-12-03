"""report.paginate() leaves out the space before a paragraph that starts a
page, as Writer does.

Run: python3 -m unittest discover tests/py -p test_no_space_before_at_the_top_of_a_page.py
"""
import unittest

from spacing import DESIGN
from typesetters import report


class NoSpaceBeforeAtTheTopOfAPageTest(unittest.TestCase):

    def setUp(self):
        self.sheet = report.stylesheet(DESIGN)

    def paragraph(self, role, text="a few words"):
        block = report.Paragraph(role, report.runs(text))
        block.measure(self.sheet)
        return block

    def test_no_space_before_at_the_top_of_a_page(self):
        heading = self.paragraph("heading")
        self.assertGreater(heading.before, 0)
        _, used = report.paginate([heading], self.sheet, 500)
        self.assertAlmostEqual(used, heading.height - heading.before)
