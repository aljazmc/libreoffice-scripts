"""The tests of card-vim-onepage."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'Vim 9.1 – Vim headless reference'
CREATOR = 'Aljaž Mlinarič'
# what the one page keeps
KEEPS = [
    'Running Vim headless',
    'The safe command line',
    'Options',
    'Output',
    'Exit status',
    'Run a script',
    'Where Ex mode starts',
    'Help offline',
    'In a pipe',
    'Keys in :normal',
    'Features and environment',
    'Pitfalls and good practices',
    ':s changes one match',
    'Vim regex is not PCRE',
    'The unnamed register',
    'Mappings in scripts',
    'Autocommands twice',
    'Case in :s',
    'Tabs and line ends',
    'Where is it set?',
    'Undo is a tree',
    'Vim or sed?',
    'Literal patterns',
    'One error stops :normal',
    'Searches wrap',
    'Changed buffers',
    'Checklist',
    'Vim script',
    'Legacy script',
    'Vim9 script',
    'Buffers',
    'Strings, lists, dicts',
    'Files and processes',
    'Commands and mappings',
    'Tests with asserts',
    'Scopes',
    'Events',
    'Recipes',
    'Many files',
    ':global',
    'Reindent',
    'Every line',
    'Sort and filter',
    'Format text',
    'Line ends and encodings',
    'Count matches',
    'Spaces',
    'Hex',
    'Across a project',
    'Words and numbers',
    'Reverse and join',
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
