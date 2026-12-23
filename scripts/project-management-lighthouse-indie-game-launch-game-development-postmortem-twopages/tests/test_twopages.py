"""The tests of project-management-lighthouse-indie-game-launch-game-development-postmortem-twopages."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'Keeper of the Last Light – Postmortem'
CREATOR = 'Mira Okonkwo, Producer, Tidepool Games'
# what the two pages keep
KEEPS = [
    'What went right, what went wrong',
    'Sales',
    'Lessons',
    'Timeline',
    'Plan against actual',
    'Reviews',
    'Team',
    'Players',
    'Numbers at three months',
]
# what is left out to fit into two pages
LEAVES_OUT = [
    'Where the time went',
    'What we do next',
    'Thanks',
    'Updates after launch',
    'What we would tell another small studio',
    'Method',
    'Money',
    'Thanks to',
    'Distribution',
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
