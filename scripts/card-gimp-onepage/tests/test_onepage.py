"""The tests of card-gimp-onepage."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'GIMP 3.2.4 – GIMP headless reference'
CREATOR = 'Aljaž Mlinarič'
# what the one page keeps
KEEPS = [
    'Running GIMP headless',
    'Batch mode',
    'Options',
    'Run a file',
    'Script-Fu',
    'A script for batch mode',
    'Exit status',
    'Speed',
    'Plug-ins',
    'In Docker',
    'Only inside GIMP',
    'Headless pitfalls and good practices',
    'Insert a layer before you paint',
    'The context is global',
    'Leftover selections',
    'Colours are linear',
    'Canvas or layer',
    'Non-destructive filters',
    'JPEG has no alpha',
    'Silent failures',
    'Fast pixels',
    'Memory in batch jobs',
    'From GIMP 2.10',
    'Undo groups',
    'Headless API: Gimp 3.0 (Python)',
    'The objects',
    'Image, layer, fill',
    'Selections',
    'Text',
    'GEGL filters',
    'Any PDB procedure',
    'Load, export, free',
    'Layer groups',
    'The gimp-scripts repository',
    'What it is',
    'Quick start',
    'Requirements',
    'Usage',
    'Formats',
    'How it works',
    'A project',
    'Troubleshooting',
    'One subject, three tools',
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
