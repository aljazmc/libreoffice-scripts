"""The tests of card-blender-onepage."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'Blender 5.2.4 LTS – Blender headless reference'
CREATOR = 'Aljaž Mlinarič'
# what the one page keeps
KEEPS = [
    'Running Blender headless',
    'Background mode',
    'Arguments for the script',
    'Render without Python',
    'Exit codes for CI',
    'No screen, no GPU',
    'In Docker',
    "Modules for Blender's Python",
    'More options',
    'Which Blender',
    'Headless pitfalls and good practices',
    'Operators need a context',
    'bpy.data, not bpy.ops',
    'Names change, references do not',
    'Copies share their data',
    'Users, orphans, fake users',
    'Colours',
    'Evaluate before you read',
    'Paths, units and angles',
    'Big meshes with NumPy',
    'Broken by 4.x and 5.x',
    'Headless API: bpy',
    'The modules',
    'An empty scene',
    'Objects and transforms',
    'Materials',
    'Selection without a UI',
    'Modifiers and bmesh',
    'Keyframes',
    'Render',
    'Save, export, append',
    'Handlers and timers',
    'The blender-scripts repository',
    'What it is',
    'Quick start',
    'Requirements',
    'Usage',
    'Formats',
    'Previews',
    'How it works',
    'A project',
    'Troubleshooting',
    'Gallery',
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
