"""The tests of card-fluidsynth-onepage."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'FluidSynth 2.6.3 – FluidSynth headless reference'
CREATOR = 'Aljaž Mlinarič'
# what the one page keeps
KEEPS = [
    'Running FluidSynth headless',
    'Render a MIDI file',
    'Options',
    'Options first',
    'Then encode with FFmpeg',
    'Quiet logs',
    'The shell',
    'Live playback',
    'In Docker',
    'Every setting',
    'Headless pitfalls and good practices',
    'Settings come first',
    'Polyphony counts voices',
    'Bank, then program',
    'Velocity 0 is a note-off',
    'Hashes of renders',
    'Levels',
    'ctypes',
    'The player offline',
    'MIDI details',
    'Reproducible',
    'Loudness targets',
    'Measure',
    'FFmpeg and MIDI',
    'From 1.x',
    'Drum kits',
    'Headless API: libfluidsynth from Python',
    'The objects',
    'Load the library',
    'A synth',
    'MIDI messages',
    'Notes into NumPy',
    'A MIDI file',
    'Clean up',
    'Sequencer',
    'The fluidsynth-scripts repository',
    'What it is',
    'Quick start',
    'Requirements',
    'Usage',
    'Formats',
    'How it works',
    'A project',
    'Troubleshooting',
    'The notation',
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
