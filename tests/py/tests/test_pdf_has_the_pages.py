"""build/<project>.pdf, the document Writer really produced, has the number
of pages the project's name promises. One test a project,
test_pdf_<project>, so -k picks projects and a failure names the document.
Skipped when the PDF has not been built, or is older than the project's
scripts.

Run: python3 -m unittest discover tests/py -p test_pdf_has_the_pages.py
     python3 -m unittest discover tests/py -p test_pdf_has_the_pages.py -k cv-onepage
"""
import unittest

from pages import BUILD, WORDS, newest_source, pdf_pages, projects, promised


class PdfHasThePagesTest(unittest.TestCase):

    def check(self, folder):
        pdf = BUILD / f"{folder.name}.pdf"
        if not pdf.exists():
            self.skipTest(f"build/{pdf.name} is not built")
        if pdf.stat().st_mtime < newest_source(folder):
            self.skipTest(f"build/{pdf.name} is older than its scripts")
        count, pages = pdf_pages(pdf), promised(folder)
        self.assertEqual(count, pages,
                         f"build/{pdf.name} has {count} pages, the name "
                         f"promises {pages}")


def add_tests():
    for folder in projects():
        def test(self, folder=folder):
            self.check(folder)

        test.__doc__ = f"{folder.name} fits on {WORDS[promised(folder)]}"
        setattr(PdfHasThePagesTest, f"test_pdf_{folder.name}", test)


add_tests()
