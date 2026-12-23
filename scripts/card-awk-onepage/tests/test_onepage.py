"""The tests of card-awk-onepage."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'AWK POSIX · gawk 5.2.1 · mawk 1.3.4 – AWK headless reference'
CREATOR = 'Aljaž Mlinarič'
# what the one page keeps
KEEPS = [
    'Running awk',
    'How awk works',
    'Options',
    'Which awk',
    'Values from the shell',
    'Separators',
    'Exit status',
    'A program file',
    'Built-in variables',
    'Speed',
    'Pitfalls and good practices',
    'for-in has no order',
    'Strings and numbers',
    'OFS does nothing',
    "-F' ' is not -F'[ ]'",
    'No shell variables inside',
    'Regex strings are parsed twice',
    'getline and close',
    'Windows files',
    'Numbers and locales',
    'gawk only',
    'Robust scripts',
    'Redirection and concatenation',
    'The decimal comma',
    'Unset variables',
    'The awk language',
    'Patterns',
    'Fields',
    'Arrays',
    'Strings',
    'Output',
    'Input',
    'Control flow',
    'Functions',
    'Maths',
    'printf formats',
    'Special files',
    'Recipes',
    'Sums and averages',
    'Count by key',
    'Unique lines, in order',
    'Join two files',
    'Columns',
    'Logs',
    'Lines and ranges',
    'Paragraphs',
    'Columns by name',
    'Reverse and transpose',
    'Split a file',
    'Shares of a total',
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
