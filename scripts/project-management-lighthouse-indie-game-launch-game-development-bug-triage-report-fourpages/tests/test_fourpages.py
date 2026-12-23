"""The tests of project-management-lighthouse-indie-game-launch-game-development-bug-triage-report-fourpages."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'Keeper of the Last Light – Bug Triage Report'
CREATOR = 'Tomás Lindgren, Lead Programmer, Tidepool Games'
# what the four pages keep
KEEPS = [
    'Burn towards the release candidate',
    'Blockers',
    'By area',
    'Platforms',
    'Triage rules',
    'Ageing',
    'Certification',
    'Decisions this week',
    'Who fixes what',
    'Process',
    'Release candidate checklist',
    'Crashes',
    'Severity levels',
    'Where the bugs come from',
    'Risks to the date',
    'Fix rate',
]
# what is left out to fit into four pages
LEAVES_OUT = [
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
    """The document and who made it, and what its four pages keep and leave out."""
    assert odt.find(f"{OFFICE}meta/{DC}title").text == TITLE
    assert odt.find(f"{OFFICE}meta/{DC}creator").text == CREATOR
    found = text(odt)
    for item in KEEPS:
        assert re.sub(r"\s+", " ", item).casefold() in found, item
    for item in LEAVES_OUT:
        assert re.sub(r"\s+", " ", item).casefold() not in found, item
