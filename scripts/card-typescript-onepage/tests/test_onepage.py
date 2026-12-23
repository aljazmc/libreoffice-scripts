"""The tests of card-typescript-onepage."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'TypeScript 7.0.2 – TypeScript headless reference'
CREATOR = 'Aljaž Mlinarič'
# what the one page keeps
KEEPS = [
    'Running tsc headless',
    'Set up',
    'TypeScript 7',
    'Commands',
    'Node runs .ts',
    'Errors by number',
    'The tsconfig of --init',
    'Check JavaScript too',
    'Strictness',
    'Gone in 7',
    'Pitfalls and good practices',
    'Types do not check data',
    'Types are erased',
    'Equal shapes, equal types',
    'any spreads',
    'Narrowing does not last',
    'Unsound corners',
    'Only at compile time',
    'Errors do not stop emit',
    'A fresh project',
    'Smaller surprises',
    'A missing await',
    'Optional is not undefined',
    'No run-time behaviour',
    'Checklist',
    'The type system',
    'Unions and narrowing',
    'Generics',
    'Utility types',
    'Imports of types',
    'Mapped and conditional',
    'satisfies, as const',
    'Guards and assertions',
    'Operators on types',
    'Recipes',
    'Enums without enum',
    'Branded IDs',
    'A result instead of throw',
    'Validate at the boundary',
    'Typed events',
    'A library',
    'Type tests',
    'A label for every case',
    'Filter out null',
    'Deeply read-only',
    'A typed fetch',
    'Scripts of a package',
]


def text(odt):
    """The text of the document, its spaces collapsed, in lower case,
    without the data of its pictures."""
    words = []
    for element in odt.find(OFFICE + "body").iter():
        if element.tag != OFFICE + "binary-data":
            words.append(element.text or "")
        words.append(element.tail or "")
    return re.sub(r"\s+", " ", " ".join(words)).casefold()


def test_onepage(odt, project):
    """The document and who made it, and what its one page keeps."""
    assert odt.find(f"{OFFICE}meta/{DC}title").text == TITLE
    assert odt.find(f"{OFFICE}meta/{DC}creator").text == CREATOR
    found = text(odt)
    for item in KEEPS:
        assert re.sub(r"\s+", " ", item).casefold() in found, item
