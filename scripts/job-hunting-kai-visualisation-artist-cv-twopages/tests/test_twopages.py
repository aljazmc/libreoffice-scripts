"""The tests of job-hunting-kai-visualisation-artist-cv-twopages."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'Kai Berg – Curriculum Vitae'
CREATOR = 'Kai Berg'
# what the two pages keep
KEEPS = [
    'Profile',
    'Experience',
    'Tools',
    'Education',
    'Shipped Titles',
    'Languages',
    'Recognition',
    'Interests',
    'More Projects',
    'Workflow',
]
# what is left out to fit into two pages
LEAVES_OUT = [
    'Selected Spaces',
    'Teaching',
    'Personal Projects',
    'Certificates',
    'References',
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


def test_twopages(odt, project):
    """The document and who made it, and what its two pages keep and leave out."""
    assert odt.find(f"{OFFICE}meta/{DC}title").text == TITLE
    assert odt.find(f"{OFFICE}meta/{DC}creator").text == CREATOR
    found = text(odt)
    for item in KEEPS:
        assert re.sub(r"\s+", " ", item).casefold() in found, item
    for item in LEAVES_OUT:
        assert re.sub(r"\s+", " ", item).casefold() not in found, item
