"""The capitals scales of report.py name fonts of its width table, with a
plausible scale.

Run: python3 -m unittest discover tests/py -p test_capitals_name_known_fonts.py
"""
import unittest

from typesetters import report


class CapitalsNameKnownFontsTest(unittest.TestCase):

    def test_capitals_name_known_fonts(self):
        for font, scale in report.CAPITALS.items():
            with self.subTest(font=font):
                self.assertIn(font, report.FONTS)
                self.assertTrue(1 < scale < 1.6, scale)
