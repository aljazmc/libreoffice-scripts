"""What the test_* files about the flat ODT document check it against: the
page sizes, the room for the text, and which attributes name a style, a
page layout or a font."""
from documents import q

# A4 and US Letter, in points, portrait (landscape turns them)
PAGES = {"A4": (595.28, 841.89), "Letter": (612.0, 792.0)}
# a narrower text area than this is a margin gone wrong
TEXT_WIDTH_MIN = 0.5  # of the page width
# rounding of widths written in points, which LibreOffice tolerates
SLACK = 0.5  # points
# attributes that name a style, a page layout or a font, and what they name
REFERENCES = {
    q("text:style-name"): "style", q("table:style-name"): "style",
    q("draw:style-name"): "style", q("draw:text-style-name"): "style",
    q("style:parent-style-name"): "style", q("style:next-style-name"): "style",
    q("table:default-cell-style-name"): "style", q("style:master-page-name"): "master",
    q("style:page-layout-name"): "layout", q("style:font-name"): "font",
}
DEFINITIONS = {"style": (q("style:style"), q("text:list-style")),
               "master": (q("style:master-page"),),
               "layout": (q("style:page-layout"),),
               "font": (q("style:font-face"),)}
