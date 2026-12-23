"""The tests of card-heaps-onepage."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'Heaps 2.1.0 – Heaps headless reference'
CREATOR = 'Aljaž Mlinarič'
# what the one page keeps
KEEPS = [
    'Running Heaps headless',
    'Build and run',
    'The image',
    'Sound needs hlopenal',
    'Other targets',
    'Frames run unthrottled',
    'Exit status',
    'One-file bundle',
    'Browser screenshots',
    'Window size',
    'Pitfalls and good practices',
    'The screen cannot be read',
    'Colours with alpha',
    'h2d.Flow in 2.1.0',
    'HL/C builds',
    '3D needs normals',
    'Resources',
    'Good habits',
    'Sound files',
    'Art from Inkscape',
    'Saves',
    'Models from Blender',
    'Atlas tiles bleed',
    'The engine in short',
    'An app',
    'Packages',
    '2D',
    'Input',
    '3D',
    'Resources',
    'Sound',
    'Time and window',
    'Save and load',
    'Recipes',
    'A screenshot',
    'A click from a test',
    'A test run',
    'In CI',
    'Native binary',
    'A 2D shader',
    'Pause',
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
