"""The tests of accounting-lumen-analytics-saas-software-subscription-rd-tax-credit-claim-fourpages."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'Lumen Analytics – R&D Tax Credit Claim'
CREATOR = 'Lumen Analytics Ltd (UK subsidiary), with Fenwick Tax LLP'
# what the four pages keep
KEEPS = [
    'A · Qualifying expenditure',
    'B · Credit calculation',
    'C · Declaration',
    'D · Projects',
    'E · Costs by category',
    'F · How staff time was apportioned',
    'G · Technical narrative',
    'H · Claims history',
    'I · Checks before filing',
    'J · Monthly qualifying cost',
    'K · Records kept',
    "L · Adviser's note",
    'M · Effect on cash',
    'N · Costs left out',
    'O · Timetable',
    'P · Glossary',
    "Q · Next year's claim",
]
# what is left out to fit into four pages
LEAVES_OUT = [
    'R · Contacts',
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
