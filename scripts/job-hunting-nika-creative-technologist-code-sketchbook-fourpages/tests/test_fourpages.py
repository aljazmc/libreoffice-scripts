"""The tests of job-hunting-nika-creative-technologist-code-sketchbook-fourpages."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'Nika Zupan – Code Sketchbook'
CREATOR = 'Nika Zupan'
# what the four pages keep
KEEPS = [
    'light that listens',
    'river as wave',
    'breath sync',
    'idle process',
    'scatter',
    'seeds',
    'tools',
]
# what is left out to fit into four pages
LEAVES_OUT = [
    'pendulum wave',
    'slime router',
    'shadow choir',
    'crashes worth keeping',
    'rules I sketch by',
    'sketches for a museum',
    'how a sketch becomes a piece',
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
