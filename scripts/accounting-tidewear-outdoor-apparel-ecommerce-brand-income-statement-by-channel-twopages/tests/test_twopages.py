"""The tests of accounting-tidewear-outdoor-apparel-ecommerce-brand-income-statement-by-channel-twopages."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'Tidewear – Income Statement by Channel'
CREATOR = 'Tidewear Outdoor Ltd, finance'
# what the two pages keep
KEEPS = [
    'Statement',
    'Channels side by side',
    'Margins',
    'Commentary',
    'Shared costs',
    'Channels in brief',
    'Shared costs',
]
# what is left out to fit into two pages
LEAVES_OUT = [
    'Revenue by quarter',
    'Year on year',
    'How costs are assigned',
    'Contribution per order',
    'Board questions',
    'Plans for next year',
    'Glossary',
    'Approval',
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
