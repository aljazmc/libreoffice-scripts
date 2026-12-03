"""Every width in the tables of the typesetters is a plausible average
advance of prose, in ems, and bold is no narrower than regular.

Run: python3 -m unittest discover tests/py -p test_font_widths_are_plausible.py
"""
import unittest

from typesetters import report


class FontWidthsArePlausibleTest(unittest.TestCase):

    def test_font_widths_are_plausible(self):
        for font, (regular, bold) in report.FONTS.items():
            with self.subTest(font=font):
                # average advances of prose, in ems
                self.assertTrue(0.3 < regular < 0.7, regular)
                self.assertTrue(0.3 < bold < 0.7, bold)
                self.assertGreaterEqual(bold, regular)
