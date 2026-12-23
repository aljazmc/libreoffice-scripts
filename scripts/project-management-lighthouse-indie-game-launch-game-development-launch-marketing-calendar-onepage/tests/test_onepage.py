"""The tests of project-management-lighthouse-indie-game-launch-game-development-launch-marketing-calendar-onepage."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'Keeper of the Last Light – Launch Marketing Calendar'
CREATOR = 'Lena Fischer, Community and Marketing, Tidepool Games'
# what the one page keeps
KEEPS = [
    'Wishlists',
    'Beats',
    'Channels',
    'Budget',
]
# what is left out to fit into one page
LEAVES_OUT = [
    'What we expect at launch',
    'Message',
    'Creators',
    'Launch week',
    'Risks',
    'After launch',
    'Wishlists by source',
    'Press',
    'Store page',
    'Assets',
    'Measures',
    'Working with the publisher',
    'Contacts',
    'Rules for posts',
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
