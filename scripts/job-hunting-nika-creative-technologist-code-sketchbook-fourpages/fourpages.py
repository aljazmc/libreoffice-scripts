"""Code Sketchbook of Nika Zupan, four pages.

The whole sketchbook, including the ones that crashed.
"""
import os
import re
import xml.etree.ElementTree as ET

# --- content ------------------------------------------------------------------

# Code Sketchbook of Nika Zupan: who they are and everything the document
# could say. The typesetting keeps what fits into four pages, the most important
# first.

PERSONA = {
    "name": "Nika Zupan",
    "headline": "creative coder · generative systems, light and the "
                "occasional runaway particle",
    "contact": ["Ljubljana", "nika@zupan.example", "+386 31 555 904",
                "nikazupan.art"],
}


DOCUMENT = {
    "title": "Code Sketchbook",
    "subtitle": "small programs that draw, listen and misbehave · seeds "
                "included",
    "sections": [
        {"kind": "text", "weight": 0.2, "step": 4, "paragraphs": [
            "Every installation I have built began as a sketch of fewer "
            "than two hundred lines, written at night, usually to answer "
            "a single question. This is a selection of them, each with "
            "its question, its seed, what it taught me and where it went "
            "next. Some crashed. Those taught the most.",
        ]},
        {"heading": "light that listens", "kind": "entries", "weight": 0.5,
         "step": 1, "inner": 0.8, "entries": [
             {"title": "2015", "org": "Processing, Arduino",
              "fields": [
                  ("question", "can a lamp feel like it is paying "
                               "attention?"),
                  ("seed", "a microphone, an envelope follower and a "
                           "brightness curve that lags half a second "
                           "behind the voice."),
                  ("learned", "the lag is the personality; without it "
                              "the lamp felt like a VU meter."),
                  ("went", "my thesis, and every installation since has "
                           "a little lag somewhere."),
              ]},
         ]},
        {"heading": "river as wave", "kind": "entries", "weight": 1,
         "step": 1, "inner": 0.8, "entries": [
             {"title": "2023", "org": "p5.js, open hydrology data",
              "fields": [
                  ("question", "what does a river look like if you only "
                               "know its numbers?"),
                  ("seed", "hourly level and flow of the Ljubljanica, "
                           "mapped to the amplitude and speed of a "
                           "single sine wave."),
                  ("learned", "real data is boring for days and dramatic "
                              "for hours; I compressed quiet days and "
                              "kept the floods in real time."),
                  ("went", "Tidal, a 40-metre projection on the "
                           "embankment."),
              ]},
         ]},
        {"heading": "breath sync", "kind": "entries", "weight": 1.6,
         "step": 1, "inner": 0.8, "entries": [
             {"title": "2022", "org": "TouchDesigner, ESP32",
              "fields": [
                  ("question", "can strangers breathe together without "
                               "being told to?"),
                  ("seed", "chest bands streaming over Wi-Fi; a gold "
                           "colour when two breath curves stay within "
                           "ten percent of each other."),
                  ("learned", "people find each other within a minute, "
                              "and then laugh, which breaks the sync."),
                  ("went", "Breathing Room, Prix Ars Electronica "
                           "honorary mention."),
              ]},
         ]},
        {"heading": "idle process", "kind": "entries", "weight": 2.2,
         "step": 1, "inner": 0.8, "entries": [
             {"title": "2022", "org": "Python, a Raspberry Pi",
              "fields": [
                  ("question", "what did my computer do in the year I "
                               "did not work?"),
                  ("seed", "one frame a day of a slow reaction-diffusion "
                           "pattern, seeded by the date."),
                  ("learned", "doing very little, every day, adds up to "
                              "something; this was also therapy."),
                  ("went", "a solo show at Kapelica Gallery."),
              ]},
         ]},
        {"heading": "scatter", "kind": "entries", "weight": 2.8,
         "step": 1, "inner": 0.8, "entries": [
             {"title": "2024", "org": "three.js, depth camera",
              "fields": [
                  ("question", "how do you make children walk slowly?"),
                  ("seed", "boids that flee from feet and return only "
                           "when the floor has been still for five "
                           "seconds."),
                  ("learned", "reward stillness, not motion; the room "
                              "went quiet."),
                  ("went", "the aquarium floor in Piran."),
              ]},
         ]},
        {"heading": "pendulum wave", "kind": "entries", "weight": 3.0,
         "step": 1, "inner": 0.8, "min_pages": 2, "entries": [
             {"title": "2020", "org": "GLSL",
              "fields": [
                  ("question", "can a shader teach a physics lesson?"),
                  ("seed", "fifteen pendulums with lengths chosen so "
                           "that they realign every sixty seconds."),
                  ("learned", "patterns that return are deeply "
                              "satisfying; visitors waited for the "
                              "minute to end."),
                  ("went", "a loop for a school's science week, and an "
                           "idea for the museum."),
              ]},
         ]},
        {"heading": "slime router", "kind": "entries", "weight": 3.2,
         "step": 1, "inner": 0.8, "min_pages": 4, "entries": [
             {"title": "2021", "org": "Python, Physarum simulation",
              "fields": [
                  ("question", "would a slime mould design a better tram "
                               "network for Ljubljana?"),
                  ("seed", "food sources at the city's busiest stops and "
                           "an agent-based Physarum model."),
                  ("learned", "it rediscovered two existing lines and "
                              "proposed one the city once rejected; "
                              "planners were delighted."),
                  ("went", "a print series and a talk at Open Data "
                           "Day."),
              ]},
         ]},
        {"heading": "shadow choir", "kind": "entries", "weight": 3.3,
         "step": 1, "inner": 0.8, "min_pages": 4, "entries": [
             {"title": "2025", "org": "TouchDesigner, LiDAR",
              "fields": [
                  ("question", "can a crowd sing with its shadows?"),
                  ("seed", "eight beams of light across a hall; every "
                           "shadow that crosses a beam sings one note "
                           "of a chord."),
                  ("learned", "people form choirs with strangers within "
                              "minutes if the reward is immediate."),
                  ("went", "a prototype for the museum's light "
                           "exhibition, if you will have it."),
              ]},
         ]},
        {"heading": "crashes worth keeping", "kind": "bullets",
         "weight": 3.4, "step": 0.5, "items": [
             "**memory leak, 2019** · a particle system that never "
             "freed its dead; the facade show slowed to a crawl at 23:40 "
             "on opening night. Now every sketch has a particle budget.",
             "**infinite feedback, 2018** · a camera pointed at its own "
             "projection; beautiful for nine seconds, then white. Kept "
             "the nine seconds as a piece.",
             "**sunlight, 2021** · a projection that worked at dusk and "
             "vanished at 6 pm in June. I now check sunset times before "
             "anything else.",
             "**cleaner, 2025** · not a bug, a person, unplugging the "
             "aquarium floor to charge a phone. Added a sign and a "
             "socket.",
         ]},
        {"heading": "rules I sketch by", "kind": "bullets", "weight": 4,
         "step": 0.5, "min_pages": 2, "items": [
             "one question per sketch.",
             "under two hundred lines, or it is not a sketch.",
             "a seed you can write on a napkin.",
             "keep the version that crashed.",
             "show it to a child before showing it to a curator.",
         ]},
        {"heading": "sketches for a museum", "kind": "entries",
         "weight": 4.4, "step": 0.8, "inner": 0.5, "min_pages": 4,
         "entries": [
             {"title": "beam path", "text": [
                 "A camera traces a beam of light through lenses and "
                 "water as a glowing line that stays on the wall for a "
                 "minute. Refraction without wall text."]},
             {"title": "colour lies", "text": [
                 "A white wall lit by three LEDs; visitors move sliders "
                 "and discover that “white” is a negotiation between "
                 "red, green and blue, and between their eyes and the "
                 "room."]},
             {"title": "slow camera", "text": [
                 "A mirror that shows you as you were five seconds ago. "
                 "An exhibit about the speed of light, at a speed people "
                 "can feel."]},
             {"title": "shadow orchestra", "text": [
                 "Shadows of visitors play notes where they cross beams; "
                 "a lesson about light paths that children will not "
                 "realise is a lesson."]},
         ]},
        {"heading": "seeds", "kind": "tags", "weight": 4.8, "step": 0.2,
         "min_pages": 4, "items": [
             ("light that listens", "lag = 0.5 s"),
             ("river as wave", "amplitude = level / 40 cm"),
             ("breath sync", "gold if |a − b| < 10 %"),
             ("idle process", "seed = yyyymmdd"),
             ("scatter", "return after 5 s of stillness"),
             ("pendulum wave", "realign every 60 s"),
         ]},
        {"heading": "tools", "kind": "tags", "weight": 5, "step": 0.3,
         "min_pages": 2, "items": [
             ("sketching", "p5.js, Processing, TouchDesigner"),
             ("shipping", "three.js, Unreal, openFrameworks, C++"),
             ("sensing", "depth cameras, LiDAR, chest bands, river "
                         "gauges"),
         ]},
        {"heading": "how a sketch becomes a piece", "kind": "entries",
         "weight": 5.0, "step": 0.3, "inner": 0.05, "entries": [
             {"title": "1 · a question", "text": [
                 "One sentence, written at the top of the file. If I "
                 "cannot write it, I am not ready to code."]},
             {"title": "2 · two hundred lines", "text": [
                 "The smallest program that answers it, usually in one "
                 "night. Ugly is fine; slow is fine."]},
             {"title": "3 · a stranger", "text": [
                 "Someone who has never seen it tries it while I keep "
                 "quiet. If they do not understand in thirty seconds, "
                 "back to step 2."]},
             {"title": "4 · a soak test", "text": [
                 "72 hours running in the studio with logs. Most "
                 "sketches die here, and that is the point."]},
         ]},
    ],
}


# --- typesetting --------------------------------------------------------------

# Typeset a job hunting document as a flat ODT document of exactly the
# given number of A4 pages.
#
# A document is the PERSONA and the DOCUMENT above: a header made
# of who the persona is, the sections of the document and, for letters, the
# sign-off. A document fills its pages by choosing what goes in: every
# paragraph, entry and line of a section has a priority, and the most
# important ones that fit into the estimated height of the pages are kept,
# in the order of the document. Line heights are fixed, so the height of a
# paragraph is its number of lines, estimated from the average width of the
# characters of its font, times its line height.
#
# The DESIGN of the document, given below, picks the fonts,
# the colors and the look of the page, the header, the headings and the
# bullets: see stylesheet() for what it can say.

NAMESPACES = {
    "office": "urn:oasis:names:tc:opendocument:xmlns:office:1.0",
    "style": "urn:oasis:names:tc:opendocument:xmlns:style:1.0",
    "text": "urn:oasis:names:tc:opendocument:xmlns:text:1.0",
    "table": "urn:oasis:names:tc:opendocument:xmlns:table:1.0",
    "fo": "urn:oasis:names:tc:opendocument:xmlns:xsl-fo-compatible:1.0",
    "svg": "urn:oasis:names:tc:opendocument:xmlns:svg-compatible:1.0",
    "dc": "http://purl.org/dc/elements/1.1/",
    "draw": "urn:oasis:names:tc:opendocument:xmlns:drawing:1.0",
}
MONOSPACED = {"DejaVu Sans Mono", "Liberation Mono", "Noto Sans Mono"}
FOOTER_HEIGHT = 12
# the size of the body text of every document, in points, unless its
# design names a body_size; the density changes the line height and the
# title, never the body text
BODY_SIZE = 10

MARKUP = re.compile(r"(\*\*.+?\*\*|\*.+?\*)")

for prefix, uri in NAMESPACES.items():
    ET.register_namespace(prefix, uri)


def qualified(name):
    prefix, local = name.split(":")
    return f"{{{NAMESPACES[prefix]}}}{local}"


def element(parent, tag, **attributes):
    """Attribute names use "__" for ":" and "_" for "-", e.g.
    fo__font_size="10pt" sets fo:font-size."""
    return ET.SubElement(parent, qualified(tag),
                         {qualified(key.replace("__", ":").replace("_", "-")):
                          str(value) for key, value in attributes.items()})


def pt(value):
    return f"{value:g}pt"


def mix(start, end, t):
    """The color t of the way from start to end."""
    channels = [round(a + (b - a) * t) for a, b in
                zip(bytes.fromhex(start[1:]), bytes.fromhex(end[1:]))]
    return "#" + bytes(channels).hex()


def number(value, chart):
    """The value formatted with the format of the chart, e.g. "€{:,.1f}m"."""
    if isinstance(value, str):
        return value
    return chart.get("format", "{:,.0f}" if value == int(value)
                     else "{:,.1f}").format(value)


def header_align(design):
    """How the header of the design is aligned."""
    return ("center" if design.get("header", "rule") in ("centered", "frame")
            else "start")


def density(design):
    """How much the density of the design scales line heights and titles."""
    return {"compact": 0.95, "regular": 1, "airy": 1.05,
            "spacious": 1.1}[design.get("density", "regular")]


# a paragraph is a role and runs of text: (text, style), where the style is
# None, a text style, "tab" for a tab to the right tab stop or "indent" for
# the tab that ends a bullet

def runs(text, style=None):
    """**bold** in the text becomes strong and *italic* emphasis."""
    content = []
    for part in MARKUP.split(text):
        if part.startswith("**") and part.endswith("**"):
            content.append((part[2:-2], "strong"))
        elif part.startswith("*") and part.endswith("*") and len(part) > 2:
            content.append((part[1:-1], "emphasis"))
        elif part:
            content.append((part, style))
    return content


def roman(number):
    numerals = [(10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
    result = ""
    for value, numeral in numerals:
        while number >= value:
            result, number = result + numeral, number - value
    return result


def write_paragraph(parent, role, content):
    paragraph = element(parent, "text:p", text__style_name=role)
    last = None
    for part, style in content:
        if style in ("tab", "indent"):
            last = element(paragraph, "text:tab")
        elif style:
            last = element(paragraph, "text:span", text__style_name=style)
            last.text = part
        elif last is None:
            paragraph.text = (paragraph.text or "") + part
        else:
            last.tail = (last.tail or "") + part
    return paragraph


def document_root(title, creator):
    """The root of a flat ODT text document with its title and creator."""
    root = ET.Element(qualified("office:document"))
    root.set(qualified("office:version"), "1.3")
    root.set(qualified("office:mimetype"),
             "application/vnd.oasis.opendocument.text")
    meta = element(root, "office:meta")
    element(meta, "dc:title").text = title
    element(meta, "dc:creator").text = creator
    return root


def default_styles(root, sheet, design):
    """The font faces of the styles of the sheet and the default paragraph
    style; returns the office:styles for the other styles."""
    faces = element(root, "office:font-face-decls")
    for font in sorted({spec["font"] for spec in sheet.values()}):
        element(faces, "style:font-face", style__name=font,
                svg__font_family=f"'{font}'")
    styles = element(root, "office:styles")
    default = element(styles, "style:default-style",
                      style__family="paragraph")
    element(default, "style:text-properties", style__font_name=design["font"],
            fo__language="en", fo__country="GB", fo__hyphenate="false")
    return styles


def page_layout(automatic, design, size, margins, spacing):
    """The layout of the pages: their size (width, height), their margins
    (top, bottom, sides) and the footer, spacing points under the text."""
    width, height = size
    top, bottom, side = margins
    layout = element(automatic, "style:page-layout", style__name="page")
    # LibreOffice paints the page from its fill, the background is for others
    page = ({"fo__background_color": design["page"], "draw__fill": "solid",
             "draw__fill_color": design["page"]} if design.get("page") else {})
    element(layout, "style:page-layout-properties",
            fo__page_width=pt(width), fo__page_height=pt(height),
            fo__margin_top=pt(top), fo__margin_bottom=pt(bottom),
            fo__margin_left=pt(side), fo__margin_right=pt(side),
            style__print_orientation=design.get("orientation", "portrait"),
            **page)
    element(element(layout, "style:footer-style"),
            "style:header-footer-properties",
            fo__min_height=pt(FOOTER_HEIGHT), fo__margin_top=pt(spacing))


def master_footer(root, text, pages):
    """The master page with its footer: the text, and the page number and
    count when there is more than one page."""
    master = element(element(root, "office:master-styles"),
                     "style:master-page", style__name="Standard",
                     style__page_layout_name="page")
    footer = element(element(master, "style:footer"), "text:p",
                     text__style_name="footer")
    footer.text = text
    if pages > 1:
        footer.text += " · "
        number = element(footer, "text:page-number",
                         text__select_page="current")
        number.text = "1"
        number.tail = " / "
        element(footer, "text:page-count").text = str(pages)


# the average advance of a character of English prose, spaces included, in
# ems, of the regular and the bold face
FONTS = {
    "Lato": (0.438, 0.443),
    "Liberation Sans": (0.442, 0.478),
    "Liberation Serif": (0.406, 0.431),
    "TeX Gyre Pagella": (0.443, 0.459),
    "TeX Gyre Heros": (0.441, 0.477),
    "DejaVu Sans": (0.504, 0.571),
    "DejaVu Serif": (0.514, 0.568),
    "Quicksand": (0.457, 0.482),
    "TeX Gyre Adventor": (0.476, 0.477),
    "TeX Gyre Bonum": (0.493, 0.529),
    "TeX Gyre Schola": (0.465, 0.522),
    "TeX Gyre Heros Cn": (0.361, 0.391),
    "Liberation Sans Narrow": (0.362, 0.392),
    "DejaVu Sans Mono": (0.602, 0.602),
    "Liberation Mono": (0.600, 0.600),
    "Noto Sans Mono": (0.600, 0.600),
}

# A4 in points
PAGE_WIDTH = 595.28
PAGE_HEIGHT = 841.89
MARGIN_X = 56.7
MARGIN_TOP = 48
MARGIN_BOTTOM = 36
FOOTER_SPACING = 12
TEXT_HEIGHT = (PAGE_HEIGHT - MARGIN_TOP - MARGIN_BOTTOM - FOOTER_HEIGHT
               - FOOTER_SPACING)

# the height lost on each page break to paragraphs kept together, and the
# share of the pages kept free for the errors of the estimate
BREAK_LOSS = 40
SAFETY = 0.04


# styles

def text_width(design):
    return PAGE_WIDTH - 2 * design.get("margin", MARGIN_X)


def stylesheet(kind, design):
    """The paragraph styles of a document of the kind ("cv", "letter" or
    "doc"), by role. Sizes, line heights, spacing and paddings are in
    points; paddings are (top, bottom, left, right).

    The design names the accent, ink (text), muted and page (background)
    colors, the body font and heading_font, the body_size (BODY_SIZE
    points by default; the other sizes are derived from it), the density
    (the line height and the size of the name), the side margin, the
    header ("rule", "band", "bar", "centered" or "frame", with the name
    display times larger and in name_case "upper" or "lower"), the heading
    ("rule", "bar", "tint", "box", "slab", "center" or "plain", in
    heading_case "upper" or "lower"), and the body_align.
    """
    body = design["font"]
    width = text_width(design)
    size = design.get("body_size", BODY_SIZE)
    # letters are set with more air between the lines
    leading = {"cv": 1.35, "letter": 1.45, "doc": 1.4}[kind]
    line = round(size * leading * density(design) * 2) / 2
    ink = design.get("ink", "#1f2328")
    muted = design.get("muted", "#4b5563")

    sheet = {}

    def add(role, **spec):
        sheet[role] = {"font": body, "size": size, "line": line,
                       "before": 0, "after": 0, "color": ink,
                       "width": width, **spec}

    header_styles(add, kind, design, line)
    heading_style(add, design, line)
    text_roles(add, design, line)
    if kind == "letter":
        letter_styles(sheet, add, design, line)
    elif kind == "doc":
        doc_styles(sheet, add, design, line)

    add("footer", size=7.5, line=FOOTER_HEIGHT, color=muted, align="center")
    if design.get("body_align"):
        sheet["field"]["align"] = design["body_align"]

    # entries without lines of their own end without keeping with the next
    for role in ("entry", "meta"):
        sheet[role + "-end"] = {**sheet[role], "keep": False}
    return sheet


def header_styles(add, kind, design, line):
    """The styles of the name, the headline and the contact line, in the
    look of the header of the design."""
    accent = design["accent"]
    muted = design.get("muted", "#4b5563")
    heading_font = design.get("heading_font", design["font"])
    header = design.get("header", "rule")
    size = design.get("body_size", BODY_SIZE)
    align = header_align(design)
    name_size = {"cv": 26, "letter": 21, "doc": 13}[kind] * density(design)
    if kind != "doc":
        name_size *= design.get("display", 1)
    name = dict(font=heading_font, size=name_size, line=name_size * 1.2,
                bold=True, color=accent, align=align,
                case=design.get("name_case"))
    headline = dict(font=heading_font, size=size + 2, line=line + 3,
                    color=muted, align=align)
    contact = dict(size=size - 0.5, line=line, before=4, after=8,
                   color=muted, align=align)
    if header == "band":
        name.update(color="#ffffff", background=accent, pad=(14, 0, 14, 14))
        headline.update(color=mix(accent, "#ffffff", 0.8),
                        background=accent, pad=(2, 12, 14, 14))
        contact.update(before=8)
    elif header == "bar":
        bar = (4, accent)
        name.update(border_left=bar, pad=(2, 0, 12, 0))
        headline.update(border_left=bar, pad=(0, 0, 12, 0))
        contact.update(border_left=bar, pad=(0, 2, 12, 0), before=0,
                       after=10)
    elif header == "frame":
        name.update(box=(2, accent), pad=(8, 8, 10, 10), after=6)
        contact.update(border=accent, pad=(0, 6, 0, 0))
    else:
        contact.update(border=accent, pad=(0, 6, 0, 0))
    add("name", **name)
    add("headline", **headline)
    add("contact", **contact)


def heading_style(add, design, line):
    """The style of the headings of the sections, in the look of the
    heading of the design."""
    accent = design["accent"]
    page = design.get("page", "#ffffff")
    heading_font = design.get("heading_font", design["font"])
    heading = design.get("heading", "rule")
    size = design.get("body_size", BODY_SIZE)
    common = dict(font=heading_font, size=size + 1.5, line=line + 2,
                  before=14, after=6, bold=True, color=accent, keep=True,
                  case=design.get("heading_case"))
    if heading == "box":
        add("heading", **common, box=(1.25, accent), pad=(2, 2, 6, 6))
    elif heading == "slab":
        add("heading", **{**common, "color": page}, background=accent,
            pad=(3, 3, 6, 6))
    elif heading == "center":
        add("heading", **common, caps=True, align="center")
    elif heading == "rule":
        add("heading", **common, caps=True, border=accent, pad=(0, 2, 0, 0))
    elif heading == "bar":
        add("heading", **common, border_left=(3.5, accent),
            pad=(1, 1, 7, 0))
    elif heading == "tint":
        add("heading", **common, caps=True,
            background=mix(accent, "#ffffff", 0.86), pad=(3, 3, 6, 6))
    else:
        add("heading", **{**common, "size": size + 3, "line": line + 5})


def text_roles(add, design, line):
    """The styles of the text of the sections: entries, body, bullets,
    dividers, tags and mottos."""
    accent = design["accent"]
    muted = design.get("muted", "#4b5563")
    heading_font = design.get("heading_font", design["font"])
    size = design.get("body_size", BODY_SIZE)
    add("entry", size=size + 0.5, line=line + 0.5, before=8, bold=True,
        keep=True, tab=True)
    add("meta", size=size - 0.5, line=line - 0.5, after=2, italic=True,
        color=muted, keep=True)
    add("body", after=4, align=design.get("body_align", "justify"))
    hang = design.get("bullet_width", 14)
    add("bullet", after=2, left=hang + 2, first=-hang, hang=True)
    add("divider", font=heading_font, before=10, after=0, color=accent,
        align="center", keep=True)
    add("tag", after=3)
    add("field", after=3, align="justify")
    add("motto", font=heading_font, size=size + 1, line=line + 3,
        before=4, after=6, italic=True, color=accent,
        background=mix(accent, "#ffffff", 0.92), pad=(6, 6, 10, 10),
        align="center")


def letter_styles(sheet, add, design, line):
    """The date, the address, the subject, the salutation and the sign-off
    of a letter, with more room around its paragraphs and headings."""
    accent = design["accent"]
    heading_font = design.get("heading_font", design["font"])
    sheet["body"].update(after=9)
    sheet["heading"].update(caps=False, before=10, after=5)
    add("date", before=14, after=10, align="end")
    add("address", line=line - 1.5)
    add("subject", before=16, after=12, bold=True, color=accent)
    add("salutation", after=9)
    add("signoff", before=6)
    add("signature", font=heading_font, before=30, bold=True, color=accent)


def doc_styles(sheet, add, design, line):
    """The title and the subtitle of a document, with larger headings and
    entries."""
    accent = design["accent"]
    muted = design.get("muted", "#4b5563")
    heading_font = design.get("heading_font", design["font"])
    size = design.get("body_size", BODY_SIZE)
    scale = density(design)
    align = header_align(design)
    add("title", font=heading_font, size=24 * scale, line=30 * scale,
        before=4, bold=True, color=accent, align=align)
    add("subtitle", font=heading_font, size=size + 2, line=line + 4,
        after=6, italic=True, color=muted, align=align)
    sheet["heading"].update(size=sheet["heading"]["size"] + 1.5,
                            line=sheet["heading"]["line"] + 3, before=18)
    sheet["entry"].update(size=size + 1, line=line + 1, before=10)


def paragraph_style(parent, name, spec):
    style = element(parent, "style:style", style__name=name,
                    style__family="paragraph")
    paragraph = {"fo__line_height": pt(spec["line"]),
                 "fo__margin_top": pt(spec["before"]),
                 "fo__margin_bottom": pt(spec["after"]),
                 "fo__margin_left": pt(spec.get("left", 0)),
                 "fo__text_indent": pt(spec.get("first", 0)),
                 "fo__text_align": spec.get("align", "start"),
                 "fo__widows": 2, "fo__orphans": 2}
    if spec.get("keep"):
        paragraph["fo__keep_with_next"] = "always"
    if spec.get("border"):
        paragraph["fo__border_bottom"] = f"0.75pt solid {spec['border']}"
    if spec.get("border_left"):
        width, color = spec["border_left"]
        paragraph["fo__border_left"] = f"{pt(width)} solid {color}"
    if spec.get("box"):
        width, color = spec["box"]
        paragraph["fo__border"] = f"{pt(width)} solid {color}"
    if spec.get("background"):
        paragraph["fo__background_color"] = spec["background"]
    if spec.get("pad"):
        top, bottom, left, right = spec["pad"]
        paragraph.update(fo__padding_top=pt(top),
                         fo__padding_bottom=pt(bottom),
                         fo__padding_left=pt(left),
                         fo__padding_right=pt(right))
    properties = element(style, "style:paragraph-properties", **paragraph)
    # a right tab for dates, or a tab at the indent that ends a bullet,
    # however wide the bullet is
    if spec.get("tab"):
        element(element(properties, "style:tab-stops"), "style:tab-stop",
                style__type="right",
                style__position=pt(spec["width"] - spec.get("left", 0)))
    elif spec.get("hang"):
        element(element(properties, "style:tab-stops"), "style:tab-stop",
                style__type="left", style__position="0pt")

    text = {"style__font_name": spec["font"],
            "fo__font_size": pt(spec["size"]),
            "fo__font_weight": "bold" if spec.get("bold") else "normal",
            "fo__font_style": "italic" if spec.get("italic") else "normal",
            "fo__color": spec["color"]}
    if spec.get("caps"):
        text.update(fo__text_transform="uppercase",
                    fo__letter_spacing="0.8pt")
    if spec.get("case"):
        text["fo__text_transform"] = {"upper": "uppercase",
                                      "lower": "lowercase"}[spec["case"]]
    element(style, "style:text-properties", **text)


def text_styles(parent, design):
    for name, properties in (
            ("strong", {"fo__font_weight": "bold"}),
            ("emphasis", {"fo__font_style": "italic"}),
            ("accent", {"fo__color": design["accent"],
                        "fo__font_weight": "bold"}),
            ("muted", {"fo__color": design.get("muted", "#4b5563"),
                       "fo__font_weight": "normal"})):
        style = element(parent, "style:style", style__name=name,
                        style__family="text")
        element(style, "style:text-properties", **properties)


# a paragraph is a role and runs of text: (text, style), where the style is
# None, a text style, "tab" for a tab to the right tab stop or "indent" for
# the tab that ends a bullet


def lines(spec, content):
    """Wrap the words of the runs into the width of the paragraph."""
    regular, bold = FONTS[spec["font"]]
    top, bottom, left, right = spec.get("pad") or (0, 0, 0, 0)
    border = spec["border_left"][0] if spec.get("border_left") else 0
    if spec.get("box"):
        border = 2 * spec["box"][0]
    width = spec["width"] - spec.get("left", 0) - left - right - border
    upper = spec.get("caps") or spec.get("case") == "upper"
    scale = 1.22 if upper and spec["font"] not in MONOSPACED else 1
    if spec.get("caps"):
        scale += 0.8 / spec["size"] / regular
    count, x = 1, 0.0
    for text, style in content:
        if style in ("tab", "indent"):
            x += 24 if style == "tab" else 0
            continue
        bolder = spec.get("bold") or style in ("strong", "accent")
        em = (bold if bolder else regular) * spec["size"] * scale
        for index, word in enumerate(text.split(" ")):
            advance = (index > 0) * em + len(word) * em
            if x and x + advance > width:
                count, x = count + 1, len(word) * em
            else:
                x += advance
    return count


def height(spec, content):
    top, bottom, *_ = spec.get("pad") or (0, 0)
    border = 0.75 if spec.get("border") else 0
    if spec.get("box"):
        border = 2 * spec["box"][0]
    return (spec["before"] + spec["after"] + top + bottom + border
            + lines(spec, content) * spec["line"])


# content

class Item:
    """Paragraphs that go in together, after their parent. Items without a
    priority go in only with their children."""

    def __init__(self, blocks, priority=None, parent=None):
        self.blocks = blocks
        self.priority = priority
        self.parent = parent
        self.children = []
        if parent:
            parent.children.append(self)

    def walk(self):
        yield self
        for child in self.children:
            yield from child.walk()

    def chain(self):
        item = self
        while item:
            yield item
            item = item.parent


def bullet(text, design):
    return ("bullet", [(design.get("bullet", "•"), "accent"), ("", "indent")]
            + runs(text))


def entry_blocks(entry, design):
    title = runs(entry["title"])
    if entry.get("org"):
        title += ([(design.get("separator", " · "), "muted")]
                  + runs(entry["org"], "muted"))
    meta = entry.get("meta")
    # narrow pages have no room for dates on the right of the title
    if entry.get("dates") and design.get("dates_below"):
        meta = entry["dates"] + (f" · {meta}" if meta else "")
    elif entry.get("dates"):
        title += [("", "tab")] + runs(entry["dates"], "muted")
    blocks = [("entry", title)]
    if meta:
        blocks.append(("meta", runs(meta)))
    return blocks


def section_items(section, number, design, headings):
    """The section as a tree of items. Its weight is the priority of its
    first paragraph, entry or line, its step is how much less important
    each next one is, and inner is how much less important each next line
    of an entry is. The stories of entries start at the priority story."""
    weight = section.get("weight", 1)
    step = section.get("step", 1)
    blocks = []
    if section.get("heading") and headings:
        title = section["heading"]
        if design.get("numbered"):
            title = f"{number:02d} · {title}"
        if design.get("mark"):
            title = f"{design['mark']} {title}"
        # e.g. "$ cat ~/{slug}.txt", "[{number}] {title}" or "{roman}."
        if design.get("heading_format"):
            slug = re.sub(r"[^a-z0-9]+", "-", section["heading"].lower())
            title = design["heading_format"].format(
                title=section["heading"], number=number, slug=slug.strip("-"),
                roman=roman(number))
        blocks = [("heading", runs(title))]
        if design.get("divider"):
            blocks.insert(0, ("divider", runs(design["divider"])))
    root = Item(blocks)

    if section["kind"] == "text":
        for index, paragraph in enumerate(section["paragraphs"]):
            Item([("body", runs(paragraph))], weight + index * step, root)
    elif section["kind"] == "motto":
        Item([("motto", runs(section["text"]))], weight, root)
    elif section["kind"] == "bullets":
        for index, text in enumerate(section["items"]):
            Item([bullet(text, design)], weight + index * step, root)
    elif section["kind"] == "tags":
        for index, (label, value) in enumerate(section["items"]):
            Item([("tag", [(label + ": ", "accent")] + runs(value))],
                 weight + index * step, root)
    elif section["kind"] == "entries":
        inner = section.get("inner", 1)
        for index, entry in enumerate(section["entries"]):
            base = weight + index * step
            parent = Item(entry_blocks(entry, design), base - inner / 2,
                          root)
            children = ([("body", runs(text)) for text in entry.get("text", [])]
                        + [("field", [(label + ": ", "accent")] + runs(value))
                           for label, value in entry.get("fields", [])]
                        + [bullet(text, design)
                           for text in entry.get("items", [])])
            for line, block in enumerate(children):
                Item([block], base + line * inner, parent)
            # the story of an entry is told only once everything else fits
            for line, text in enumerate(entry.get("story", [])):
                Item([("body", runs(text))],
                     section.get("story", weight + 6) + index * step + line,
                     parent)
    else:
        raise ValueError(f"unknown section kind: {section['kind']}")
    return root


def kind_of(document):
    return ("letter" if "recipient" in document
            else "cv" if document.get("cv") else "doc")


def header_blocks(persona, document, kind, design):
    contact = design.get("contact_join", " · ").join(persona["contact"])
    if kind == "doc":
        return [("title", runs(document["title"])),
                ("subtitle", runs(document["subtitle"])),
                ("contact", [(persona["name"], "strong"), (" · ", None)]
                 + runs(persona["headline"] + " · " + contact))]
    name = design.get("name_format", "{name}").format(name=persona["name"])
    blocks = [("name", runs(name)),
              ("headline", runs(persona["headline"])),
              ("contact", runs(contact))]
    if kind == "letter":
        blocks += [("date", runs(document["date"]))]
        blocks += [("address", runs(line)) for line in document["recipient"]]
        blocks += [("subject", runs(document["subject"])),
                   ("salutation", runs(document["salutation"]))]
    return blocks


def footer_blocks(persona, document, kind):
    if kind != "letter":
        return []
    return [("signoff", runs(document.get("signoff", "Kind regards,"))),
            ("signature", runs(persona["name"]))]


def budget(pages):
    return pages * TEXT_HEIGHT * (1 - SAFETY) - (pages - 1) * BREAK_LOSS


def compose(persona, document, design, pages):
    """The styles and the paragraphs of the document, and its estimated
    height. Letters get their headings from headings_from pages on."""
    kind = kind_of(document)
    sheet = stylesheet(kind, design)
    headings = kind != "letter" or pages >= document.get("headings_from", 2)

    def cost(blocks):
        return sum(height(sheet[role], content) for role, content in blocks)

    top = header_blocks(persona, document, kind, design)
    bottom = footer_blocks(persona, document, kind)
    used = cost(top) + cost(bottom)

    sections = [section for section in document["sections"]
                if section.get("min_pages", 1) <= pages
                <= section.get("max_pages", 4)]
    roots, number = [], 0
    for section in sections:
        number += bool(section.get("heading"))
        roots.append(section_items(section, number, design, headings))

    items = [item for root in roots for item in root.walk()]
    chosen = set()
    for item in sorted((item for item in items if item.priority is not None),
                       key=lambda item: item.priority):
        missing = [link for link in item.chain() if link not in chosen]
        extra = cost([block for link in missing for block in link.blocks])
        if used + extra <= budget(pages):
            chosen.update(missing)
            used += extra

    blocks = top + [block for item in items if item in chosen
                    for block in item.blocks] + bottom
    for index, (role, content) in enumerate(blocks):
        following = blocks[index + 1][0] if index + 1 < len(blocks) else None
        if role in ("entry", "meta") and following not in (
                "meta", "body", "field", "bullet"):
            blocks[index] = (role + "-end", content)
    return sheet, blocks, used


def typeset(persona, document, design, pages):
    """The flat ODT document of the pages."""
    sheet, blocks, _ = compose(persona, document, design, pages)
    title = document["title"]
    root = document_root(f"{persona['name']} – {title}", persona["name"])
    styles = default_styles(root, sheet, design)
    for role, spec in sheet.items():
        paragraph_style(styles, role, spec)
    text_styles(styles, design)

    automatic = element(root, "office:automatic-styles")
    page_layout(automatic, {**design, "orientation": "portrait"},
                (PAGE_WIDTH, PAGE_HEIGHT),
                (MARGIN_TOP, MARGIN_BOTTOM, design.get("margin", MARGIN_X)),
                FOOTER_SPACING)
    master_footer(root, design.get("footer", f"{persona['name']} · {title}"),
                  pages)

    body = element(element(root, "office:body"), "office:text")
    for role, content in blocks:
        write_paragraph(body, role, content)
    return ET.tostring(root, encoding="unicode", xml_declaration=True)


# --- design -------------------------------------------------------------------

DESIGN = {
    "accent": "#ff6ec7",
    "ink": "#d1fae5",
    "muted": "#f9a8d4",
    "page": "#0b0f0c",
    "font": "DejaVu Sans Mono",
    "header": "frame",
    "name_case": "lower",
    "heading": "slab",
    "heading_case": "lower",
    "bullet": ">>",
    "bullet_width": 18,
    "separator": " @ ",
    "contact_join": "  //  ",
    "body_align": "start",
    "margin": 50,
    "heading_format": "> sketch_{number:02d}: {slug}",
    "footer": "nika@ljubljana:~/sketches$ ls -la · Fictional example",
    "divider": "∿∿∿∿∿∿∿∿∿∿∿∿∿∿∿∿∿∿",
}


def fourpages():
    return typeset(PERSONA, DOCUMENT, DESIGN, 4)


def load_project(target):
    """Typeset the document and return it with the output path (without
    extension) inside the root-level target directory, named after the
    project's folder; the exporters and saveodf.py call it."""
    project_dir = os.path.dirname(os.path.abspath(__file__))
    target_dir = os.path.join(os.path.dirname(os.path.dirname(project_dir)), target)
    os.makedirs(target_dir, exist_ok=True)
    return fourpages(), os.path.join(target_dir, os.path.basename(project_dir))


if __name__ == "__main__":
    print(fourpages())
