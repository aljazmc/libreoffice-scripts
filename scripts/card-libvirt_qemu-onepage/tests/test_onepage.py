"""The tests of card-libvirt_qemu-onepage."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'libvirt 11.3.0 · QEMU 10.0.13 – libvirt and QEMU headless reference'
CREATOR = 'Aljaž Mlinarič'
# what the one page keeps
KEEPS = [
    'Running VMs headless',
    'The pieces',
    'Two connections',
    'Life of a domain',
    'Exit status',
    'No window',
    'Information',
    'The QEMU monitor',
    'Where things are',
    'This host',
    'Pitfalls and good practices',
    'shutdown only asks',
    'Overlays need -F',
    'Memory for the guest',
    'Session networking',
    'Permissions',
    'Pools appear by themselves',
    'The default network',
    'UEFI and snapshots',
    'Good habits',
    'Waiting for the guest',
    'Clean up in scripts',
    'Redefining',
    'Python prints errors too',
    'Domain XML and Python',
    'A domain',
    'More devices',
    'Python: libvirt',
    'More of the API',
    'Change a definition',
    'Events and stats',
    'Recipes',
    'Disk images',
    'Boot a kernel with QEMU',
    'An installed VM',
    'Snapshots and clones',
    'Storage pools',
    'SSH into a session VM',
    'Every VM, its state',
    'A disk to a running VM',
    "Back up a VM's disk",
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
