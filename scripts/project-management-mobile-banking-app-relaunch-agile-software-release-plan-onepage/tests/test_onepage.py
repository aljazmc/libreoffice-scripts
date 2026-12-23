"""The tests of project-management-mobile-banking-app-relaunch-agile-software-release-plan-onepage."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'Pocket Bank App Relaunch – Release Plan 5.0'
CREATOR = 'Daniel Osei, Release Manager, Pocket Bank'
# what the one page keeps
KEEPS = [
    'Rollout',
    'Release train',
    'Go criteria for each stage',
    'Stage by stage',
    'Contacts',
]
# what is left out to fit into one page
LEAVES_OUT = [
    'Feature flags',
    'Rollout health',
    'Rollback',
    'Test results',
    'Platform split',
    'Who decides',
    'Communications',
    'Known issues',
    'Support readiness',
    'Release notes',
    'Monitoring',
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


def test_onepage(odt, project):
    """The document and who made it, and what its one page keeps and leave out."""
    assert odt.find(f"{OFFICE}meta/{DC}title").text == TITLE
    assert odt.find(f"{OFFICE}meta/{DC}creator").text == CREATOR
    found = text(odt)
    for item in KEEPS:
        assert re.sub(r"\s+", " ", item).casefold() in found, item
    for item in LEAVES_OUT:
        assert re.sub(r"\s+", " ", item).casefold() not in found, item
