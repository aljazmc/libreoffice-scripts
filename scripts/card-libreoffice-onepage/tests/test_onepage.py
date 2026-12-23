"""The tests of card-libreoffice-onepage."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'LibreOffice 26.8.3.1 – LibreOffice headless reference'
CREATOR = 'Aljaž Mlinarič'
# what the one page keeps
KEEPS = [
    'Running LibreOffice headless',
    'Convert documents',
    'A profile of its own',
    'Exit 0 is no proof',
    'Filter options',
    'Options',
    'Run a macro',
    'The process',
    'In Docker',
    'Does it run?',
    'Headless pitfalls and good practices',
    'URLs, not paths',
    'Properties are PropertyValues',
    'Name the filter',
    'Paragraphs',
    'Calc cells',
    'Close what you open',
    'Speed',
    'Hidden documents',
    'Out parameters',
    'Look inside objects',
    'Measures and colours',
    'Shapes',
    'Headless API: PyUNO',
    'Connect',
    'Concepts',
    'Impress',
    'Writer',
    'Calc',
    'Store',
    'Search and replace',
    'The libreoffice-scripts repository',
    'What it is',
    'Quick start',
    'Requirements',
    'Usage',
    'Formats',
    'How it works',
    'A project',
    'Families',
    'Gallery',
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
