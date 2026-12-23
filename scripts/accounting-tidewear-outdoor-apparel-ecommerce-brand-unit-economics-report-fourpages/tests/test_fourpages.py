"""The tests of accounting-tidewear-outdoor-apparel-ecommerce-brand-unit-economics-report-fourpages."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'Tidewear – Unit Economics'
CREATOR = 'Ella Pengelly, head of e-commerce'
# what the four pages keep
KEEPS = [
    'One order',
    'The order in detail',
    'A customer over five years',
    'By channel',
    'Cohorts',
    'By product',
    'Levers',
    'Definitions',
    'Order value',
    'What a returned item costs',
    'Trend',
    'How the numbers are worked out',
    'Targets for next year',
    'Risks',
]
# what is left out to fit into four pages
LEAVES_OUT = [
    'What we will test',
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
