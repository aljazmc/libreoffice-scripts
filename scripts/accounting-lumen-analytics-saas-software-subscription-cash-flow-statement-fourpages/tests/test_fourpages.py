"""The tests of accounting-lumen-analytics-saas-software-subscription-cash-flow-statement-fourpages."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'Lumen Analytics – Statement of Cash Flows'
CREATOR = 'Lumen Analytics Inc., finance team'
# what the four pages keep
KEEPS = [
    'Statement',
    'From loss to cash',
    'Quarter by quarter',
    'Notes',
    'Cash conversion',
    'Monthly cash balance',
    'Accounting policies',
    'Cash by quarter',
    'Deferred revenue',
    'Reconciliation to the balance sheet',
    'Reading the statement',
    'Key figures',
    'Outlook',
    'Contacts',
]
# what is left out to fit into four pages
LEAVES_OUT = [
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


def test_fourpages(odt, project):
    """The document and who made it, and what its four pages keep and leave out."""
    assert odt.find(f"{OFFICE}meta/{DC}title").text == TITLE
    assert odt.find(f"{OFFICE}meta/{DC}creator").text == CREATOR
    found = text(odt)
    for item in KEEPS:
        assert re.sub(r"\s+", " ", item).casefold() in found, item
    for item in LEAVES_OUT:
        assert re.sub(r"\s+", " ", item).casefold() not in found, item
