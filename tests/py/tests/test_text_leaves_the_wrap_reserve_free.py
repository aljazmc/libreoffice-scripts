"""report.paginate() keeps WRAP_RESERVE of a page free of text, for a wrong
guess of its line breaks.

Run: python3 -m unittest discover tests/py -p test_text_leaves_the_wrap_reserve_free.py
"""
import unittest

from spacing import DESIGN
from typesetters import report


class TextLeavesTheWrapReserveFreeTest(unittest.TestCase):

    def setUp(self):
        self.sheet = report.stylesheet(DESIGN)

    def paragraph(self, role, text="a few words"):
        block = report.Paragraph(role, report.runs(text))
        block.measure(self.sheet)
        return block

    def test_text_leaves_the_wrap_reserve_free(self):
        body = self.paragraph("body")
        room = 3 * body.height + report.WRAP_RESERVE - 1
        pages, _ = report.paginate([body] * 3, self.sheet, room)
        self.assertEqual(pages, 2)
        pages, _ = report.paginate([body] * 3, self.sheet, room + 1)
        self.assertEqual(pages, 1)
