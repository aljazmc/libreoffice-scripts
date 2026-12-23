"""The tests of card-javascript-onepage."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'JavaScript ES2026 · Node 26 – JavaScript headless reference'
CREATOR = 'Aljaž Mlinarič'
# what the one page keeps
KEEPS = [
    'Running JavaScript without a browser',
    'Node in Docker',
    'One-liners',
    'Modules',
    'Input, arguments, exit',
    'What Node 26 has',
    'Print objects',
    'Debug',
    'Headless browsers',
    'Watch, env, tests',
    'Pitfalls and good practices',
    'sort() compares strings',
    'Floating point',
    'Copies are shallow',
    'async in forEach',
    'Lost this',
    'map(parseInt)',
    'Equality and types',
    'Dates',
    'Unawaited promises',
    'Strings are UTF-16',
    'JSON loses types',
    'Smaller traps',
    'Good habits',
    'The modern language',
    'Arrays',
    'Objects, Maps, Sets',
    'Iterator helpers',
    'Async',
    'Temporal',
    'Intl',
    'Classes and errors',
    'using',
    'Recipes',
    'Count and group',
    'Unique and sorted',
    'Chunks',
    'Fetch with a timeout',
    'Files',
    'Sleep and retry',
    'Characters, not code units',
    'Some at a time',
    'Days and money',
    'Escape HTML',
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
