"""A project builds the same document every time; one project in ten,
spread over the themes, to keep the run short.

Read from the flat ODT, without LibreOffice, so it runs on CI too.

Run: python3 -m unittest discover tests/py -p test_builds_the_same_document_every_time.py
"""
import unittest

import documents


class BuildsTheSameDocumentEveryTimeTest(unittest.TestCase):

    def test_builds_the_same_document_every_time(self):
        # one project in ten, spread over the themes, to keep the run short
        for project in documents.each_project(self)[::10]:
            with self.subTest(project=project):
                self.assertEqual(documents.build(project), documents.document(project),
                                 "a second build gave another document")
