"""Every font the DESIGN of a project names is in the width table of its
typesetter, which estimates line wrapping from each font's average character
width: a font it does not know breaks the page count. One test a project,
test_design_<project>, so -k picks projects and a failure names the
document. Needs nothing but Python.

Run: python3 -m unittest discover tests/py -p test_design_fonts_have_widths.py
     python3 -m unittest discover tests/py -p test_design_fonts_have_widths.py -k cv-onepage
"""
import unittest

from pages import projects
from project_fonts import FONT_KEYS, design


class DesignFontsHaveWidthsTest(unittest.TestCase):

    def check(self, folder):
        settings, fonts = design(folder)
        for key in FONT_KEYS:
            if key in settings:
                self.assertIn(settings[key], fonts,
                              f"{key} {settings[key]!r} has no width in "
                              f"its typesetter")


def add_tests():
    for folder in projects():
        def test(self, folder=folder):
            self.check(folder)

        test.__doc__ = f"{folder.name}: design"
        setattr(DesignFontsHaveWidthsTest, f"test_design_{folder.name}", test)


add_tests()
