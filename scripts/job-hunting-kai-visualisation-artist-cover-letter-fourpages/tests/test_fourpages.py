"""The tests of job-hunting-kai-visualisation-artist-cover-letter-fourpages."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'Kai Berg – Cover Letter'
CREATOR = 'Kai Berg'
# what the four pages keep
KEEPS = [
    'What I bring from games',
    'What I have learned since',
    'Why Lys & Linje',
    'Light, honestly',
    'What I would like to learn',
    'About the gaps',
    'A first study',
    'How I work with architects',
    'Real-time for consultation',
    'Working in a team again',
    'Questions I would ask',
    'Practical details',
    'The image I learned most from',
    'What real-time changes for clients',
    'How I handle feedback',
    'What I will not miss from games',
    'Outside work',
]
# what is left out to fit into four pages
LEAVES_OUT = [
    'Software I am learning',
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
    """The document and who made it, and what its four pages keep and leave out."""
    assert odt.find(f"{OFFICE}meta/{DC}title").text == TITLE
    assert odt.find(f"{OFFICE}meta/{DC}creator").text == CREATOR
    found = text(odt)
    for item in KEEPS:
        assert re.sub(r"\s+", " ", item).casefold() in found, item
    for item in LEAVES_OUT:
        assert re.sub(r"\s+", " ", item).casefold() not in found, item
