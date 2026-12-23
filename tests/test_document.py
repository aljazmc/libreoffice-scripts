"""A universal test, for every project."""

OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
STYLE = "{urn:oasis:names:tc:opendocument:xmlns:style:1.0}"
TEXT = "{urn:oasis:names:tc:opendocument:xmlns:text:1.0}"
DC = "{http://purl.org/dc/elements/1.1/}"
VARIANTS = {"onepage": 1, "twopages": 2, "fourpages": 4}


def test_document(odt, project):
    """A flat ODF text document titled after the document and naming who
    made it, on one master page; every style it names is defined, and a
    document of more than one page numbers its pages in the footer."""
    assert odt.get(OFFICE + "mimetype") == "application/vnd.oasis.opendocument.text"
    title = odt.find(f"{OFFICE}meta/{DC}title").text
    assert title.endswith(project["DOCUMENT"]["title"]), title
    assert odt.find(f"{OFFICE}meta/{DC}creator").text
    assert len(list(odt.iter(STYLE + "master-page"))) == 1
    defined = {style.get(STYLE + "name") for style in odt.iter()
               if style.tag in (STYLE + "style", TEXT + "list-style")}
    for element in odt.find(OFFICE + "body").iter():
        for key, value in element.attrib.items():
            if key.endswith("}style-name"):
                assert value in defined, f"undefined style {value}"
    pages = VARIANTS[project["__file__"].rsplit("/", 1)[-1][:-3]]
    if pages > 1:
        footer = next(odt.iter(STYLE + "footer"))
        assert next(footer.iter(TEXT + "page-number"), None) is not None
