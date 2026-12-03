"""The width tables of job_hunting.py and report.py agree.

Run: python3 -m unittest discover tests/py -p test_font_tables_agree.py
"""
import unittest

from typesetters import job_hunting, report


class FontTablesAgreeTest(unittest.TestCase):

    def test_font_tables_agree(self):
        for font, widths in job_hunting.FONTS.items():
            with self.subTest(font=font):
                self.assertEqual(report.FONTS.get(font), widths,
                                 "job_hunting.py and report.py differ")
