"""The tests of card-docker-onepage."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'Docker 29.9.2 – Docker headless reference'
CREATOR = 'Aljaž Mlinarič'
# what the one page keeps
KEEPS = [
    'Running containers headless',
    'A one-off job',
    'Options of run',
    'Exit codes',
    'Look inside',
    'Compose',
    'Build',
    'Versions here',
    'Networks',
    'Another host',
    'Who may run docker',
    'Pitfalls and good practices',
    'PID 1 and signals',
    'Secrets stay in layers',
    'Deleted files stay too',
    'The build cache',
    'localhost is the container',
    'Root-owned files',
    'Data dies with the container',
    'Ports are public',
    'Smaller traps',
    'Hardened runs',
    'Time zones',
    'Logs that fill the disk',
    'Checklist',
    'Dockerfile and Compose',
    'A multi-stage Dockerfile',
    'Instructions',
    'Format output',
    'compose.yaml',
    '.dockerignore',
    'Cache mounts',
    'Build options',
    'Recipes',
    'Wait until healthy',
    'Files in and out',
    'Move an image without a registry',
    'Clean up',
    'Run GUI apps headless',
    'A service that restarts',
    'A file out of an image',
    'Debug an image',
    'Compose more',
    'Database dump',
    'Logs of a project',
    'Update a service',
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
