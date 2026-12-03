"""Every project builds a text document with a title, which becomes the
PDF's title, and a language, for hyphenation and screen readers.

Read from the flat ODT, without LibreOffice, so it runs on CI too.

Run: python3 -m unittest discover tests/py -p test_is_a_text_document_with_a_title_and_a_language.py
"""
import unittest

import documents
from documents import q


class IsATextDocumentWithATitleAndALanguageTest(unittest.TestCase):

    def test_is_a_text_document_with_a_title_and_a_language(self):
        # the title becomes the PDF's title, and the language its hyphenation
        # and what a screen reader speaks
        for project in documents.each_project(self):
            with self.subTest(project=project):
                root = documents.parsed(project)
                self.assertEqual(root.get(q("office:mimetype")),
                                 "application/vnd.oasis.opendocument.text")
                title = root.find(f"{q('office:meta')}/{q('dc:title')}")
                self.assertTrue(title is not None and (title.text or "").strip(), "no title")
                languages = {e.get(q("fo:language")) for e in root.iter() if e.get(q("fo:language"))}
                self.assertTrue(languages - {"zxx", "none"}, "no language set")
