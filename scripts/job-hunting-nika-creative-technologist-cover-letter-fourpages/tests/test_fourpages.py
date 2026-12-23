"""The tests of job-hunting-nika-creative-technologist-cover-letter-fourpages."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'Nika Zupan – Cover Letter'
CREATOR = 'Nika Zupan'
# what the four pages keep
KEEPS = [
    'What I make',
    'Why a science museum',
    'About the gaps',
    'How I build things that last',
    'A first idea',
    'Working with educators',
    'The first year',
    'Accessibility',
    'Why now',
    'Questions I would ask you',
    'What I ask',
    'An installation that failed',
    'Science, made visible',
    'Working with your workshop',
    'Outside work',
    'Something to try',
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


def test_fourpages(odt, project):
    """The document and who made it, and what its four pages keep."""
    assert odt.find(f"{OFFICE}meta/{DC}title").text == TITLE
    assert odt.find(f"{OFFICE}meta/{DC}creator").text == CREATOR
    found = text(odt)
    for item in KEEPS:
        assert re.sub(r"\s+", " ", item).casefold() in found, item
