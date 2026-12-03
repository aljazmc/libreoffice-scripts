"""The page of every document is A4 or Letter, either way up, with margins
that leave room for the text.

Read from the flat ODT, without LibreOffice, so it runs on CI too.

Run: python3 -m unittest discover tests/py -p test_page_is_a4_or_letter_with_room_for_text.py
"""
import unittest

import documents
from document_checks import PAGES, TEXT_WIDTH_MIN


class PageIsA4OrLetterWithRoomForTextTest(unittest.TestCase):

    def test_page_is_a4_or_letter_with_room_for_text(self):
        for project in documents.each_project(self):
            with self.subTest(project=project):
                root = documents.parsed(project)
                width, height, left, right, top, bottom = documents.page(root)
                # portrait or landscape
                self.assertTrue(any(abs(width - w) < 1 and abs(height - h) < 1
                                    for page in PAGES.values() for w, h in (page, page[::-1])),
                                f"a page of {width:.1f}x{height:.1f} pt, not A4 or Letter")
                for name, margin in (("left", left), ("right", right), ("top", top), ("bottom", bottom)):
                    self.assertTrue(margin is not None and margin >= 0, f"the {name} margin")
                self.assertGreater(width - left - right, TEXT_WIDTH_MIN * width,
                                   "the margins leave too little room for the text")
