"""Every style, page layout and font a document names is defined in it:
LibreOffice quietly falls back to its default for a missing one.

Read from the flat ODT, without LibreOffice, so it runs on CI too.

Run: python3 -m unittest discover tests/py -p test_names_only_defined_styles_and_fonts.py
"""
import unittest

import documents
from document_checks import DEFINITIONS, REFERENCES
from documents import q


class NamesOnlyDefinedStylesAndFontsTest(unittest.TestCase):

    def test_names_only_defined_styles_and_fonts(self):
        # LibreOffice quietly falls back to its default for a missing one
        for project in documents.each_project(self):
            with self.subTest(project=project):
                root = documents.parsed(project)
                defined = {kind: {e.get(q("style:name")) for tag in tags for e in root.iter(tag)}
                           for kind, tags in DEFINITIONS.items()}
                missing = set()
                for element in root.iter():
                    for attribute, kind in REFERENCES.items():
                        name = element.get(attribute)
                        if name and name not in defined[kind]:
                            missing.add(f"{kind} {name}")
                self.assertEqual(sorted(missing), [], "named but not defined")
