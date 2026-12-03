"""The README names the license of every font of the width tables.

Run: python3 -m unittest discover tests/py -p test_readme_names_every_font_license.py
"""
import unittest

from project_fonts import LICENSED, README
from typesetters import report


class ReadmeNamesEveryFontLicenseTest(unittest.TestCase):

    def test_readme_names_every_font_license(self):
        # the license section wraps its lines; compare words, not lines
        text = " ".join(README.read_text().split())
        for font in report.FONTS:
            with self.subTest(font=font):
                name = next((v for k, v in LICENSED.items()
                             if font.startswith(k)), None)
                self.assertIsNotNone(name, "no license known for this font")
                self.assertTrue(name in text,
                                f"the README names no license for {name}")
