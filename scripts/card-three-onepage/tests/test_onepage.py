"""The tests of card-three-onepage."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'three.js r187 – three.js headless reference'
CREATOR = 'Aljaž Mlinarič'
# what the one page keeps
KEEPS = [
    'Running three.js headless',
    'Everything but pixels',
    'Imports',
    'Pixels in a headless browser',
    'Bundle for Node',
    'glTF in Node',
    'r187 in short',
    'A browser scene',
    'The shims for glTF',
    'A screenshot',
    'Pitfalls and good practices',
    'Radians',
    'Vectors change in place',
    'Stale matrices and bounds',
    'One parent',
    'Shared materials',
    'Colours',
    'Cameras',
    'Euler angles',
    'Memory',
    'Light and shadow',
    'Node Buffers into loaders',
    'Good habits',
    'Headless API',
    'Maths',
    'Scene graph',
    'Geometry',
    'Raycasting',
    'Curves and shapes',
    'Animation',
    'Instancing',
    'Materials',
    'Recipes',
    'Export OBJ and STL',
    'Export glTF',
    'Load a model',
    'Measure a model',
    'Free a mesh',
    'Frame the camera',
    'Points along a path',
    'Merge into one mesh',
    'Turn about an axis',
    'A line through points',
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
