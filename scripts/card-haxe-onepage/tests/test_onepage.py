"""The tests of card-haxe-onepage."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'Haxe 4.3.6 – Haxe headless reference'
CREATOR = 'Aljaž Mlinarič'
# what the one page keeps
KEEPS = [
    'Running Haxe headless',
    'Compile, run',
    'Targets',
    'Flags',
    'Exit status',
    'In Docker',
    'Libraries',
    'Native with HL/C',
    'Check without building',
    'Compile server',
    'Pitfalls and good practices',
    'Targets differ',
    'Numbers',
    'JSON is unchecked',
    'Modules',
    'Regular expressions',
    'Dynamic',
    'Output',
    'Equality',
    'Null on static targets',
    'Shell commands',
    'Dead code elimination',
    'Printing floats',
    'The language in short',
    'Basics',
    'Enums and switch',
    'Types',
    'Conditional code',
    'A compile-time value',
    'Standard library',
    'Abstracts and properties',
    'Recipes',
    'Files and JSON',
    'Run a program',
    'Tests with utest',
    'A clean main',
    'Several builds',
    'Lambda and lists',
    'Hashes and dates',
    'Read stdin',
    'Threads',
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
