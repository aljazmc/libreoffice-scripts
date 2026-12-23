"""The tests of card-python3-onepage."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'Python 3.13.5 – Python headless reference'
CREATOR = 'Aljaž Mlinarič'
# what the one page keeps
KEEPS = [
    'Running Python headless',
    'Scripts and modules',
    'Options',
    'Environment',
    'Exit status',
    'Packages',
    "A script's skeleton",
    'Debug',
    'Help offline',
    'Another Python in Docker',
    'Input and signals',
    'Tests',
    'Pitfalls and good practices',
    'Mutable defaults',
    'Late binding',
    'Copies',
    'is and ==',
    'Numbers',
    'Encodings',
    'Time zones',
    'Quiet failures',
    'Threads, processes, asyncio',
    'Shell injection',
    'Good practices',
    'Checklist',
    'Headless standard library',
    'Files and paths',
    'Commands',
    'Data formats',
    'Command-line tools',
    'Time',
    'Collections and tools',
    'In parallel',
    'Logging',
    'asyncio',
    'Recipes',
    'Count and group',
    'CSV to JSON',
    'Match a structure',
    'SQLite',
    'Safe writes',
    'Batches and pairs',
    'Temporary folders',
    'A quick plot to a file',
    'Retry with back-off',
    'Hash files',
    'Settings and tools',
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
