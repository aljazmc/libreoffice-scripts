"""build/<project>.pdf embeds the body and the heading font of the project's
DESIGN, and not a replacement: a font LibreOffice cannot find is replaced by
another with other widths. One test a project, test_pdf_fonts_<project>, so
-k picks projects and a failure names the document. Skipped when the PDF is
not built or older than the project's scripts, and without pdffonts
(poppler-utils) and fc-list.

Run: python3 -m unittest discover tests/py -p test_pdf_embeds_the_fonts.py
     python3 -m unittest discover tests/py -p test_pdf_embeds_the_fonts.py -k cv-onepage
"""
import shutil
import unittest

from pages import BUILD, newest_source, projects
from project_fonts import design, embedded, postscript_names


class PdfEmbedsTheFontsTest(unittest.TestCase):

    def check(self, folder):
        pdf = BUILD / f"{folder.name}.pdf"
        if not shutil.which("pdffonts") or not shutil.which("fc-list"):
            self.skipTest("needs pdffonts (poppler-utils) and fc-list")
        if not pdf.exists():
            self.skipTest(f"build/{pdf.name} is not built")
        if pdf.stat().st_mtime < newest_source(folder):
            self.skipTest(f"build/{pdf.name} is older than its scripts")
        settings, _ = design(folder)
        names = embedded(pdf)
        for key in ("font", "heading_font"):
            if key not in settings:
                continue
            font = settings[key]
            wanted = postscript_names(font)
            self.assertTrue(wanted, f"{font} is not installed")
            self.assertTrue(names & wanted,
                            f"{key} {font!r} is not in build/{pdf.name}, "
                            f"which embeds {', '.join(sorted(names))}; "
                            f"rebuild it where the font is installed")


def add_tests():
    for folder in projects():
        def test(self, folder=folder):
            self.check(folder)

        test.__doc__ = f"{folder.name}: pdf fonts"
        setattr(PdfEmbedsTheFontsTest, f"test_pdf_fonts_{folder.name}", test)


add_tests()
