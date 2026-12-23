"""The tests of accounting-tidewear-outdoor-apparel-ecommerce-brand-credit-note-onepage."""

import re

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
TITLE = 'Tidewear – Credit Note CN-3317'
CREATOR = 'Tidewear Outdoor Ltd, customer accounts'
# what the one page keeps
KEEPS = [
    'Credited items',
    'Batch SL-0727',
    'Goods returned',
    'Contact',
    'Why this credit was issued',
]
# what is left out to fit into one page
LEAVES_OUT = [
    'Returns inspection',
    'Account after this credit',
    'What happens to the goods',
    'Accounting entries',
    'Returns policy for stockists',
    'Stockist returns this season',
    'Peak & Paddle account',
    'What to do with this credit note',
    'Replacement stock',
    'Quality follow-up',
    'Glossary',
    'Returning goods',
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
    """The document and who made it, and what its one page keeps and leave out."""
    assert odt.find(f"{OFFICE}meta/{DC}title").text == TITLE
    assert odt.find(f"{OFFICE}meta/{DC}creator").text == CREATOR
    found = text(odt)
    for item in KEEPS:
        assert re.sub(r"\s+", " ", item).casefold() in found, item
    for item in LEAVES_OUT:
        assert re.sub(r"\s+", " ", item).casefold() not in found, item
