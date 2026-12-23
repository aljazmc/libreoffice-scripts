"""The tests of job-hunting-ines-ui-artist-devlog-fourpages."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'Inês Duarte – Saudade Station · Devlog'
CREATOR = 'Inês Duarte'
# what the four pages keep
KEEPS = [
    'Week 1 · a train in 16 pixels',
    'Week 9 · the menu nobody could use',
    'Week 31 · the station clock',
    'Week 52 · nearly quitting',
    'Week 78 · a publisher',
    'Week 104 · launch',
    'Numbers',
    'Week 60 · a font from a logbook',
    'Week 88 · localisation pain',
    'Week 70 · Switch handheld',
    'Week 95 · the trailer',
    'Tools and pipeline',
    'What I would tell week 1',
    'Week 23 · colours of the coast',
    'Week 44 · cutting the dining car',
    'Week 99 · the first bug report in Japanese',
]
# what is left out to fit into four pages
LEAVES_OUT = [
    'After launch',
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
