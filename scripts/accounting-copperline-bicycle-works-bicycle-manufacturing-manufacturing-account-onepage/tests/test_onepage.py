"""The tests of accounting-copperline-bicycle-works-bicycle-manufacturing-manufacturing-account-onepage."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'Copperline Bicycle Works – Manufacturing Account'
CREATOR = 'Copperline Bicycle Works Ltd, finance'
# what the one page keeps
KEEPS = [
    'Manufacturing account',
    'Trading and profit and loss',
    'Overheads',
    'Factory overheads',
]
# what is left out to fit into one page
LEAVES_OUT = [
    'From steel to profit',
    'Cost of a bicycle',
    'Notes',
    'Three years',
    'Models made',
    'Basis',
    'Stocks',
    'Year in review',
    'Cost of production by element',
    'Accounting policies',
    'Looking ahead',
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
    """The document and who made it, and what its one page keeps and leave out."""
    assert odt.find(f"{OFFICE}meta/{DC}title").text == TITLE
    assert odt.find(f"{OFFICE}meta/{DC}creator").text == CREATOR
    found = text(odt)
    for item in KEEPS:
        assert re.sub(r"\s+", " ", item).casefold() in found, item
    for item in LEAVES_OUT:
        assert re.sub(r"\s+", " ", item).casefold() not in found, item
