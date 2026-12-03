"""Every font of the width tables is installed, by fontconfig. Skipped where
fc-list is missing and on CI, whose runners do not have the fonts.

Run: python3 -m unittest discover tests/py -p test_every_font_is_installed.py
"""
import os
import shutil
import unittest

from project_fonts import postscript_names
from typesetters import report


class EveryFontIsInstalledTest(unittest.TestCase):

    def test_every_font_is_installed(self):
        if not shutil.which("fc-list"):
            self.skipTest("fc-list (fontconfig) is not installed")
        if os.environ.get("CI"):
            self.skipTest("the CI runners do not have the fonts")
        for font in report.FONTS:
            with self.subTest(font=font):
                self.assertTrue(postscript_names(font),
                                f"{font} is not installed")
