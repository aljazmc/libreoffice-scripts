"""The tests of card-inkscape-onepage."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'Inkscape 1.4.2 – Inkscape headless reference'
CREATOR = 'Aljaž Mlinarič'
# what the one page keeps
KEEPS = [
    'Running Inkscape headless',
    'Export from the command line',
    'Export options',
    'Queries',
    'Which Inkscape',
    'Actions',
    'Many exports, one process',
    'Exit codes lie',
    'In Docker',
    'Headless pitfalls and good practices',
    'Units',
    'Styles',
    'Transforms',
    'Text has no metrics in inkex',
    'Actions change memory only',
    'The export area',
    'Colours with alpha',
    'Extensions',
    'Ids',
    'Path maths',
    'Missing modules',
    'Selection order',
    'Headless API: inkex',
    'Three ways to script',
    'A document',
    'Layers and shapes',
    'Find and change',
    'Paths, transforms, colours',
    'An effect extension',
    'Text and units',
    'Inkscape from Python',
    'The inkscape-scripts repository',
    'What it is',
    'Quick start',
    'Requirements',
    'Usage',
    'Formats',
    'How it works',
    'A project',
    'Troubleshooting',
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
