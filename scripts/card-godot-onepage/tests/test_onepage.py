"""The tests of card-godot-onepage."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'Godot 4.8 – Godot headless reference'
CREATOR = 'Aljaž Mlinarič'
# what the one page keeps
KEEPS = [
    'Running Godot headless',
    'Three ways to run',
    'Options',
    'Exit status',
    'In Docker',
    'Paths',
    'Headless CI',
    'Headless draws nothing',
    'Pixels without a screen',
    'Pitfalls and good practices',
    '-s needs a SceneTree',
    'JSON numbers are floats',
    'What to commit',
    'Exports',
    'C# scripts',
    'Floats and delta',
    'Type it',
    'Order of callbacks',
    'Across languages',
    'Deterministic tests',
    'Arrays are shared',
    'queue_free waits',
    'Signals connect once',
    'Numbers',
    'GDScript and C#',
    'The tree',
    'GDScript and C# side by side',
    'Useful calls',
    'Typed GDScript',
    'Match',
    'Process modes',
    'Finding nodes',
    'Recipes',
    'A tool script',
    'Write and read a file',
    'A minimal project',
    'Export for Linux',
    'A test in CI',
    'Capture a frame',
    'Simulated input',
    'Save settings',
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
