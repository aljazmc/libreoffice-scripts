"""report.paginate() lets a figure, whose height is exact, use the
WRAP_RESERVE of a page.

Run: python3 -m unittest discover tests/py -p test_a_figure_may_use_the_wrap_reserve.py
"""
import unittest

from spacing import DESIGN
from typesetters import report


class AFigureMayUseTheWrapReserveTest(unittest.TestCase):

    def setUp(self):
        self.sheet = report.stylesheet(DESIGN)

    def paragraph(self, role, text="a few words"):
        block = report.Paragraph(role, report.runs(text))
        block.measure(self.sheet)
        return block

    def test_a_figure_may_use_the_wrap_reserve(self):
        body = self.paragraph("body")
        figure = report.Figure("<svg/>", 100, 120)
        figure.measure(self.sheet)
        room = body.height + figure.total
        pages, _ = report.paginate([body, figure], self.sheet, room)
        self.assertEqual(pages, 1)
        pages, _ = report.paginate([body, figure], self.sheet, room - 1)
        self.assertEqual(pages, 2)
