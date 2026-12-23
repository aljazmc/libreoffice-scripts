"""The tests of card-ffmpeg-onepage."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'FFmpeg 7.1.5 – FFmpeg headless reference'
CREATOR = 'Aljaž Mlinarič'
# what the one page keeps
KEEPS = [
    'Running FFmpeg headless',
    'The shape of a command',
    'For scripts',
    'Exit status',
    'What is in a file',
    'What this build has',
    'Hardware encoding',
    'Choosing codecs',
    'Pipes',
    'Times and logs',
    'Pitfalls and good practices',
    'Cuts snap to keyframes',
    'Even sizes',
    'Loops eat stdin',
    'Joining',
    'Streams are chosen for you',
    'Quality options',
    'Containers',
    'HLS segments',
    'Good habits',
    'Not the same file',
    'Phone videos',
    'Subtitles in MP4',
    'Length mismatches',
    'Filters and ffprobe',
    'Filter graph syntax',
    'Video filters',
    'Audio filters',
    'ffprobe',
    'Test sources',
    'Stream specifiers',
    'Metadata',
    'Rate control',
    'Recipes',
    'For the web',
    'Audio',
    'Pictures',
    'A good GIF',
    'Watermark',
    'Faster',
    'HLS for streaming',
    'A whole folder',
    'New soundtrack',
    'Subtitles',
    'Side by side, compare',
    'Black borders',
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
