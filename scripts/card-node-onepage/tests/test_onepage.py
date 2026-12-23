"""The tests of card-node-onepage."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'Node.js 26.15.0 – Node.js headless reference'
CREATOR = 'Aljaž Mlinarič'
# what the one page keeps
KEEPS = [
    'Running Node headless',
    'In Docker',
    'Options',
    'TypeScript directly',
    'Modules',
    'Package managers',
    'Exit codes',
    'Permissions',
    'Environment variables',
    'Profile and trace',
    'Pitfalls and good practices',
    'Do not block the loop',
    'Unhandled rejections',
    'process.exit() loses work',
    'Paths next to the script',
    'Shell injection',
    'error events',
    'Back-pressure',
    'Buffers share memory',
    'Check, then act',
    'It never exits',
    'Install scripts wait',
    'Env values are strings',
    'No timeout by default',
    'CommonJS and ESM',
    'Checklist',
    'Headless API: node: modules',
    'Files',
    'Child processes',
    'Streams',
    'HTTP',
    'SQLite',
    'More built-ins',
    'Workers',
    'process',
    'Recipes',
    'Graceful shutdown',
    'Safe file updates',
    'Lines of a big file',
    'Tests with fake time',
    'A command-line tool',
    'Hash and IDs',
    'Run a command, see its output',
    'POST JSON',
    'JSON from stdin',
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
