"""The tests of card-bash-onepage."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'GNU Bash 5.2.37 – Bash headless reference'
CREATOR = 'Aljaž Mlinarič'
# what the one page keeps
KEEPS = [
    'Running bash scripts',
    'The header',
    'Run and debug',
    'set and shopt',
    'Exit status',
    'Options of a script',
    'Without a terminal',
    'Jobs in the background',
    'Help offline',
    'Signals and cleanup',
    'Pitfalls and good practices',
    'Quote every expansion',
    'Globs, not ls',
    'A pipe runs in a subshell',
    'set -e is a safety net',
    'Pipelines',
    '[ and [[',
    'Leading zeros',
    'read, $@ and echo',
    'a && b || c is not if',
    'Dangerous paths',
    'sudo and redirection',
    'Numbers in [[ ]]',
    'Decimals and the locale',
    '$( ) eats newlines',
    'The bash language',
    'Parameter expansion',
    'Arrays',
    'Tests',
    'Redirection',
    'Functions',
    'printf',
    'Loops',
    'Regexes and arithmetic',
    'Recipes',
    'Temporary files',
    'Line by line',
    'Any file name',
    "The script's folder",
    'Retry',
    'One copy at a time',
    'Build a command',
    'Logs and time',
    'Ask',
    'Write a file',
    'Rename many files',
    'Parallel, four at a time',
    'Needs and defaults',
    'Wait for something',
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
