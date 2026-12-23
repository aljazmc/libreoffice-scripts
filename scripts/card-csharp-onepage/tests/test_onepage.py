"""The tests of card-csharp-onepage."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'C# 14 · .NET 10 – C# headless reference'
CREATOR = 'Aljaž Mlinarič'
# what the one page keeps
KEEPS = [
    'Running C# headless',
    'One file, no project',
    'In Docker',
    'The dotnet CLI',
    'Exit status',
    'A minimal project',
    'Pipes and processes',
    'Signals',
    'Pitfalls and good practices',
    'Culture breaks numbers',
    'Reflection JSON is off',
    'Warnings hide in builds',
    'Nullable only warns',
    'Strings',
    'Async',
    'Values and references',
    'Time in containers',
    'Harmless noise',
    'Integers wrap',
    'LINQ runs again',
    'Collections',
    'HTTP status is not an error',
    'The language in short',
    'Records and patterns',
    'Collections and LINQ',
    'Null and strings',
    'Async',
    'What is new',
    'Classes, short',
    'Extension members',
    'Recipes',
    'Tests with xUnit',
    'JSON without reflection',
    'One file to ship',
    'A generated regex',
    'Run a program',
    'Files',
    'Fetch over HTTP',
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
