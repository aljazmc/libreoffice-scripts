"""No document holds leftovers of the Python that wrote it (an unfilled
{placeholder}, None, nan) or of a template (TODO, lorem ipsum).

Text in the "code" style, the code blocks and inline code of the cards, is
left out: it is source code, where `{name}`, `None` or `TODO` are meant.

Read from the flat ODT, without LibreOffice, so it runs on CI too.

Run: python3 -m unittest discover tests/py -p test_no_leftovers.py
"""
import functools
import unittest

import documents
from documents import q
from readability import LEFTOVERS, TEXT, VALUES, text_runs

CODE = "code"


@functools.cache
def code_texts(project):
    """The texts, as runs() reads them, of the elements in the code style
    and of everything inside them."""
    found = set()

    def walk(element, inside):
        inside = inside or element.get(q("text:style-name")) == CODE
        if inside and element.tag in TEXT:
            own = (element.text or "") + "".join(child.tail or "" for child in element)
            found.add(own.strip())
        for child in element:
            walk(child, inside)

    walk(documents.parsed(project), False)
    return found


class NoLeftoversTest(unittest.TestCase):

    def test_no_leftovers(self):
        for project in documents.each_project(self):
            with self.subTest(project=project):
                code = code_texts(project)
                leftovers = sorted({text[:60] for text, _, _, _ in text_runs(project)
                                    if text not in code
                                    and (LEFTOVERS.search(text) or text in VALUES)})
                self.assertEqual(leftovers, [], "placeholders, unformatted values or notes")
