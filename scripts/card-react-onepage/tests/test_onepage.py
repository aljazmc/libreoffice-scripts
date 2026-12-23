"""The tests of card-react-onepage."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'React 19.3.1 – React headless reference'
CREATOR = 'Aljaž Mlinarič'
# what the one page keeps
KEEPS = [
    'Running React headless',
    'Render in Node',
    'To HTML',
    'Static pages',
    'A new app',
    'Tests in jsdom',
    'React 19 in short',
    'Stream to a response',
    'Pitfalls and good practices',
    'State is a snapshot',
    'Do not mutate',
    'Keys',
    'Effects that run too often',
    'Stale closures',
    'You might not need an effect',
    'Races',
    'Small traps',
    'StrictMode',
    'Context is not a store',
    'Good practices',
    'Checklist',
    'Headless API and hooks',
    'Server and static',
    'Hydration',
    'State hooks',
    'Effects and refs',
    'Speed and data',
    'A component',
    'Error boundaries',
    'Portals and refs',
    'Form status',
    'Recipes',
    'A page with data',
    'A form with an action',
    'A list from state',
    'Context',
    'A custom hook',
    'Write static HTML files',
    'A reducer',
    'Search while typing',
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
    """The document and who made it, and what its one page keeps."""
    assert odt.find(f"{OFFICE}meta/{DC}title").text == TITLE
    assert odt.find(f"{OFFICE}meta/{DC}creator").text == CREATOR
    found = text(odt)
    for item in KEEPS:
        assert re.sub(r"\s+", " ", item).casefold() in found, item
