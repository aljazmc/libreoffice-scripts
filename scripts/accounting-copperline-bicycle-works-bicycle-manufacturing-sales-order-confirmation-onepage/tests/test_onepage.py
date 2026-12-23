"""The tests of accounting-copperline-bicycle-works-bicycle-manufacturing-sales-order-confirmation-onepage."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'Copperline Bicycle Works – Sales Order Confirmation'
CREATOR = 'Copperline Bicycle Works Ltd, sales office'
# what the one page keeps
KEEPS = [
    'Order',
    'Payments',
    'What happens next',
]
# what is left out to fit into one page
LEAVES_OUT = [
    'Build slots',
    'Specifications',
    'Order mix',
    'Terms of sale',
    'Your account',
    'Dealer support',
    'Your orders with us',
    'Retail prices',
    'Delivery plan',
    'Accepted',
    'Lead times',
    'Warranty',
    'Returns and damage',
    'Contacts',
    'Point of sale',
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
