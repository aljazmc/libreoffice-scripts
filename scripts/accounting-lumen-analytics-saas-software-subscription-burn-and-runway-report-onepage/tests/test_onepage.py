"""The tests of accounting-lumen-analytics-saas-software-subscription-burn-and-runway-report-onepage."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'Lumen Analytics – Burn and Runway'
CREATOR = 'Tomás Lind, CFO'
# what the one page keeps
KEEPS = [
    'Revenue, costs and burn',
    'Monthly plan',
    'Plan assumptions',
]
# what is left out to fit into one page
LEAVES_OUT = [
    'Where the money goes',
    'Runway scenarios',
    'Levers',
    'Efficiency',
    'Board decisions',
    'Definitions',
    'Hiring plan',
    'Burn by team',
    'What would shorten the runway',
    'When to raise',
    'Reporting to the board',
    'Sources',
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
