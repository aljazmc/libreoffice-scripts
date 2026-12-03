"""The monospaced fonts of report.py are 0.6 em wide, bold as regular.

Run: python3 -m unittest discover tests/py -p test_monospaced_fonts.py
"""
import unittest

from typesetters import report


class MonospacedFontsTest(unittest.TestCase):

    def test_monospaced_fonts(self):
        for font in report.MONOSPACED:
            with self.subTest(font=font):
                regular, bold = report.FONTS[font]
                self.assertAlmostEqual(regular, 0.6, delta=0.01)
                self.assertEqual(regular, bold)
