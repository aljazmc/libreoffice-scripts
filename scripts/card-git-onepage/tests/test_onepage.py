"""The tests of card-git-onepage."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'Git 2.47.3 – Git headless reference'
CREATOR = 'Aljaž Mlinarič'
# what the one page keeps
KEEPS = [
    'Running Git headless',
    'No prompts, no editors',
    'A clean environment',
    'Exit codes',
    'Clones for CI',
    'Hooks',
    'Credentials',
    'Help offline',
    'Dubious ownership',
    'SSH and tracing',
    'Submodules and sparse trees',
    'Pitfalls and good practices',
    'Parse plumbing, not porcelain',
    'Names with spaces',
    'Do not rewrite shared history',
    'Lost commits',
    '.gitignore and tracked files',
    'Detached HEAD',
    'Big binaries',
    'Line endings',
    'Rebase needs a clean tree',
    'Good habits',
    'Conflicts',
    'Stale remote branches',
    'Hidden local changes',
    'Renames that change case',
    'Plumbing for scripts',
    'Where am I',
    'Revisions',
    'Log formats',
    'Objects',
    'Changes',
    'Refs and tags',
    'Work trees',
    'Status, line by line',
    'Search',
    'Remotes',
    'Attributes',
    'Recipes',
    'Fail when files changed',
    'Find the bad commit',
    'Squash without an editor',
    'Release archive',
    'Every changed file',
    'Who changed this line',
    'Clean up',
    'Version and changelog',
    'Undo, keep the changes',
    'Patches by mail or file',
    'A folder into its own repo',
    'Most changed files',
    'Put work aside',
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
