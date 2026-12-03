"""The typesetter of every project estimates that it fills the number of
pages its name promises: onepage, twopages, fourpages or eightpages. One
test a project, test_estimate_<project>, so -k picks projects and a failure
names the document. It needs no LibreOffice and takes a fraction of a
second a project, so it runs in CI.

Run: python3 -m unittest discover tests/py -p test_estimate_fills_the_pages.py
     python3 -m unittest discover tests/py -p test_estimate_fills_the_pages.py -k cv-onepage
"""
import unittest

from pages import WORDS, estimate, projects, promised


class EstimateFillsThePagesTest(unittest.TestCase):

    def check(self, folder):
        pages, result = promised(folder), estimate(folder)
        if isinstance(result, tuple):
            # simulated pages: the count and how full the last one is
            count, last = result
            self.assertEqual(count, pages,
                             f"estimated {count} pages, the name promises "
                             f"{pages}")
            self.assertGreater(last, 0, "the last page is empty")
        else:
            # a share of all pages: it must reach the last page without
            # running past it
            self.assertGreater(result, (pages - 1) / pages,
                               f"fills {result:.2f} of {pages} pages, "
                               f"the last page stays empty")
            self.assertLessEqual(result, 1,
                                 f"fills {result:.2f} of {pages} pages, "
                                 f"more than fit")


def add_tests():
    for folder in projects():
        def test(self, folder=folder):
            self.check(folder)

        test.__doc__ = f"{folder.name} fits on {WORDS[promised(folder)]}"
        setattr(EstimateFillsThePagesTest, f"test_estimate_{folder.name}", test)


add_tests()
