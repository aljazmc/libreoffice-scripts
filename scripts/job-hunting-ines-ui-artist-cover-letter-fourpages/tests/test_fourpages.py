"""The tests of job-hunting-ines-ui-artist-cover-letter-fourpages."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'Inês Duarte – Cover Letter'
CREATOR = 'Inês Duarte'
# what the four pages keep
KEEPS = [
    'What I have made',
    'Why UI',
    'About my path',
    'Why Moonfish',
    'A small redesign',
    'What I still need to learn',
    'How I work',
    'Accessibility',
    'What I would bring besides pixels',
    'Questions for you',
    'Practical things',
    'The hardest screen I made',
    'Working with others',
    'What I would like to try at Moonfish',
    'Why now',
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
