"""report.paginate() leaves out the space before a paragraph that it moves
to a new page.

Run: python3 -m unittest discover tests/py -p test_a_paragraph_moved_to_a_new_page_loses_its_space_before.py
"""
import unittest

from spacing import DESIGN
from typesetters import report


class AParagraphMovedToANewPageLosesItsSpaceBeforeTest(unittest.TestCase):

    def setUp(self):
        self.sheet = report.stylesheet(DESIGN)

    def paragraph(self, role, text="a few words"):
        block = report.Paragraph(role, report.runs(text))
        block.measure(self.sheet)
        return block

    def test_a_paragraph_moved_to_a_new_page_loses_its_space_before(self):
        body, heading = self.paragraph("body"), self.paragraph("heading")
        room = body.height + report.WRAP_RESERVE + heading.height - 1
        marks = []
        pages, used = report.paginate([body, heading], self.sheet, room,
                                      marks)
        self.assertEqual(pages, 2)
        self.assertAlmostEqual(used, heading.height - heading.before)
        self.assertEqual(marks[1][0], 2)
