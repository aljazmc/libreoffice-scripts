"""The tests of card-firefox-onepage."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'Firefox 153.7.0esr – Firefox headless reference'
CREATOR = 'Aljaž Mlinarič'
# what the one page keeps
KEEPS = [
    'Running Firefox headless',
    'A screenshot',
    'Options',
    'Always a fresh profile',
    'Three ways to drive it',
    'Headless is not a sandbox',
    'Test pages from a script',
    'Prefs for tests',
    'Leftover browsers',
    'This installation',
    'Start for BiDi',
    'Pitfalls and good practices',
    'Silent failures',
    'Missing in this Firefox',
    'A click is not a gesture',
    'Origins',
    'Timers',
    'Script results are JSON',
    'Waiting',
    'Sandboxed scripts',
    'One client per browser',
    'Sanitised values',
    'Release resources',
    'Autoplay',
    'Headless API: Marionette',
    'The protocol',
    'Pages and scripts',
    'Elements',
    'Output',
    'WebDriver BiDi',
    'Windows and frames',
    'Print options',
    'Errors',
    'Recipes',
    'A client in Python',
    'Start, use, quit',
    'Run JavaScript',
    'A PDF and a screenshot',
    'Wait for the page',
    'Serve test pages',
    'Fill a form',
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
