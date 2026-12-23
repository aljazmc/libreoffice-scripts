"""The tests of project-management-summer-music-festival-event-production-production-budget-fourpages."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'Saltmarsh Sound Festival – Production Budget'
CREATOR = 'Rosa Lindqvist, Festival Director'
# what the four pages keep
KEEPS = [
    'Where the money goes',
    'By department',
    'From last year to this year',
    'Break-even',
    'Assumptions',
    'Scenarios',
    'Cash flow',
    'Savings we are testing',
    'Decisions for the board',
    'Artist fees by day',
    'Payment terms',
    'Income lines',
    'How the budget is controlled',
    'Glossary',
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
    """The document and who made it, and what its four pages keep."""
    assert odt.find(f"{OFFICE}meta/{DC}title").text == TITLE
    assert odt.find(f"{OFFICE}meta/{DC}creator").text == CREATOR
    found = text(odt)
    for item in KEEPS:
        assert re.sub(r"\s+", " ", item).casefold() in found, item
