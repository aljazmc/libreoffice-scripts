"""The tests of project-management-mobile-banking-app-relaunch-agile-software-okr-scorecard-fourpages."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'Pocket Bank App Relaunch – Q3 OKR Scorecard'
CREATOR = 'Priya Raman, Head of Product, Pocket Bank'
# what the four pages keep
KEEPS = [
    'O1 · Make everyday banking effortless',
    'O2 · Help customers grow their money',
    'O3 · Be there when it matters',
    'Confidence',
    'Key metrics',
    'Learnings',
    'Scores by squad',
    'Initiatives behind the key results',
    'Rhythm',
    'Draft for Q4',
    'Scoring',
    'Asks of leadership',
    'What the scores mean',
    'Risks to the last two weeks',
    'How we set OKRs',
    'Glossary',
    'Next steps',
]
# what is left out to fit into four pages
LEAVES_OUT = [
    'Squad notes',
    'Retro on the quarter',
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
