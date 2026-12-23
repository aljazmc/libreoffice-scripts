"""The tests of job-hunting-kai-visualisation-artist-showreel-breakdown-twopages."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'Kai Berg – Showreel Breakdown'
CREATOR = 'Kai Berg'
# what the two pages keep
KEEPS = [
    'Kvarteret Plommon',
    "Farmor's kitchen",
    'The Ashen Ridge',
    'School daylight study',
    'Harbour level 88',
    'Timber kit',
    'Process for a new shot',
    'Technical notes',
    'Credits and help',
]
# what is left out to fit into two pages
LEAVES_OUT = [
    'Aarhus library study',
    'Night market',
    'What changed from games',
    'Malmö brutalism',
    'Cut from the reel',
    'Render times',
    'What I would do with more time',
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
