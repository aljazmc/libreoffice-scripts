"""The tests of accounting-copperline-bicycle-works-bicycle-manufacturing-year-end-close-checklist-fourpages."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'Copperline Bicycle Works – Year-End Close Checklist'
CREATOR = 'Copperline Bicycle Works Ltd, finance'
# what the four pages keep
KEEPS = [
    'Checklist',
    'Progress',
    'Timetable',
    'Owners',
    'Issues found so far',
    'Sign-off',
    'Close days over the years',
    'Audit request list',
    'Lessons from last year',
    'Tasks by working day',
    'Open items by owner',
    'Key balances to review',
    'Rules for the close',
    'Contacts',
    'Status key',
    'After the close',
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
