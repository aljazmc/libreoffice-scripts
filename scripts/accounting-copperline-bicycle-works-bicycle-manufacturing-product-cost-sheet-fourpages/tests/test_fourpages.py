"""The tests of accounting-copperline-bicycle-works-bicycle-manufacturing-product-cost-sheet-fourpages."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'Copperline Bicycle Works – Product Cost Sheet'
CREATOR = 'Copperline Bicycle Works Ltd, production and finance'
# what the four pages keep
KEEPS = [
    'Cost summary',
    'What the bike is made of',
    'Bill of materials',
    'Routing',
    'Price points',
    'Labour by operation',
    'Other sizes and builds',
    'Cost changes since rev 3',
    'Approved',
    'Standard against actual',
    'Notes',
    'Where the parts come from',
    'How the standard is set',
    'Variances to watch',
]
# what is left out to fit into four pages
LEAVES_OUT = [
    'Assumptions',
    'Who uses this sheet',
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
