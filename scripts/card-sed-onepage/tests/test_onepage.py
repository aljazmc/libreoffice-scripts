"""The tests of card-sed-onepage."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'GNU sed 4.9 – GNU sed headless reference'
CREATOR = 'Aljaž Mlinarič'
# what the one page keeps
KEEPS = [
    'Running sed',
    'How sed works',
    'Options',
    'Addresses',
    'In place, safely',
    'Script files',
    'Exit codes',
    'GNU, BusyBox, BSD',
    'Several files',
    'Environment',
    'Pitfalls and good practices',
    'BRE treats + ? | ( ) literally',
    '.* is greedy',
    'A dot is any character',
    'Slashes and & in values',
    'Quote the script',
    'Lines, not text',
    'p prints twice',
    'Ranges',
    'Letters and locales',
    'Portable scripts',
    'The right tool',
    'The last line',
    'A newline in the replacement',
    'The empty regex',
    'The sed language',
    'Commands',
    'Substitution',
    'BRE and ERE',
    'Hold space',
    'Branches',
    'Several lines',
    'Append, insert, change',
    'Syntax rules',
    'Line numbers and files',
    'Recipes',
    'Print a part',
    'Trim and clean',
    'Set a config value',
    'Take a value out',
    'Many files',
    'Number and join',
    'Change case',
    'Insert a file',
    'Every n-th line',
    'Between markers',
    'Blank lines',
    'Colours and versions',
    'The third match',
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
