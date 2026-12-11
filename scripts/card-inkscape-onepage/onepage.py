"""Headless card of Inkscape, one page."""
import datetime
import os
import re
import xml.etree.ElementTree as ET

# --- content ------------------------------------------------------------------

# Inkscape without a window: its command line and actions, what to watch
# out for, the inkex API and the inkscape-scripts repository, from the
# Inkscape 1.4 documentation in ~/Projects/zzz/docs/inkscape and the README
# of github.com/aljazmc/inkscape-scripts. The typesetting keeps what fits
# into one page, the most important first.

SOFTWARE = {
    "name": "Inkscape",
    "version": "1.4",
    "author": "Aljaž Mlinarič",
    "repository": "https://github.com/aljazmc/inkscape-scripts",
    "github": "aljazmc",
}

RUNNING = {"title": "Running Inkscape headless", "chapters": [
    {"title": "Export from the command line", "weight": 0, "blocks": [
        ("text", "Inkscape 1.x opens no window when it is asked to export, "
                 "query or run actions; `-g` asks for one. The type of the "
                 "output comes from its extension."),
        ("code", "inkscape in.svg -o out.png\n"
                 "inkscape in.svg -o out.pdf -T\n"
                 "inkscape in.svg -d 300 -o hi.png\n"
                 "inkscape in.svg \\\n"
                 "  --export-type=png,pdf\n"
                 "inkscape --pipe -o a.pdf < in.svg"),
    ]},
    {"title": "Export options", "weight": 0.1, "blocks": [
        ("terms", [
            ("-o FILE", "output; `-` writes to stdout"),
            ("--export-type=T", "`svg`, `png`, `ps`, `eps`, `pdf`, `emf`, "
                                "`wmf`, `xaml`; several with commas"),
            ("-d DPI", "resolution of bitmaps, default 96"),
            ("-w / -h PX", "width or height in pixels, over the DPI"),
            ("-C / -D", "area: the page, or the whole drawing"),
            ("-a x0:y0:x1:y1", "area in user units"),
            ("-i ID -j", "export one object, and hide the others"),
            ("-l", "plain SVG, without Inkscape's attributes"),
            ("-T", "text to paths in PDF, PS, EPS and SVG"),
            ("-b COLOR -y 1", "background of bitmaps and its opacity"),
            ("--export-overwrite", "write over the input file"),
            ("--export-page=all", "pages of a multi-page document"),
            ("--export-extension=ID", "the exporter, when several write "
                                      "the same type"),
        ]),
    ]},
    {"title": "Queries", "weight": 0.3, "blocks": [
        ("code", "inkscape in.svg --query-all\n"
                 "inkscape in.svg -I logo -W -H"),
        ("text", "`--query-all` prints `id,x,y,width,height` of every "
                 "object; the answers are in px, with real font metrics."),
    ]},
    {"title": "Which Inkscape", "weight": 0.8, "blocks": [
        ("terms", [
            ("-V", "the version"),
            ("--user-data-directory", "your extensions"),
        ]),
    ]},
    {"title": "Actions", "weight": 0.2, "blocks": [
        ("text", "`--actions` runs the commands of the menus in order, "
                 "separated by `;`, arguments after `:`. They change the "
                 "document in memory: end with `export-do`."),
        ("code", "inkscape in.svg --actions=\"\\\n"
                 "select-all:all;object-to-path;\\\n"
                 "export-plain-svg;\\\n"
                 "export-filename:out.svg;\\\n"
                 "export-do\""),
        ("terms", [
            ("--action-list", "all 1000 actions with a line each"),
            ("--actions-file=F", "read the actions from a file"),
            ("--shell", "type actions at a prompt"),
            ("ID.noprefs", "run the extension ID with its last values, "
                           "without a dialog"),
        ]),
    ]},
    {"title": "Many exports, one process", "weight": 0.4, "blocks": [
        ("text", "Inkscape takes a second or two to start: export several "
                 "files with several `export-do` actions in one run."),
        ("code", "--actions=\"export-id:a;\\\n"
                 "export-filename:a.png;export-do;\\\n"
                 "export-id:b;\\\n"
                 "export-filename:b.png;export-do\""),
    ]},
    {"title": "Exit codes lie", "weight": 0.15, "blocks": [
        ("text", "Inkscape exits with 0 even when an export fails: check "
                 "that the file was written. Its `jpg`, `tiff` and `webp` "
                 "outputs fail from the command line, so render a PNG and "
                 "convert it, e.g. with Pillow."),
    ]},
    {"title": "In Docker", "weight": 0.6, "blocks": [
        ("code", "docker run --rm \\\n"
                 "  --user \"$(id -u):$(id -g)\" \\\n"
                 "  -v \"$PWD:/repo\" -w /repo \\\n"
                 "  aljazmc/inkscape-debian:1.4 \\\n"
                 "  inkscape in.svg -o out.png"),
    ]},
]}

PRACTICES = {"title": "Headless pitfalls and good practices", "chapters": [
    {"title": "Units", "weight": 0, "blocks": [
        ("text", "Coordinates are SVG user units, set by the `viewBox`. "
                 "`unittouu()` converts to the document unit of Document "
                 "Properties, which can be 2.6× off:"),
        ("code", "svg.viewport_to_unit('10mm')\n"
                 "svg.unit_to_viewport(uu, 'mm')"),
        ("text", "Never hard-code 3.7795 or 96."),
    ]},
    {"title": "Styles", "weight": 0.1, "blocks": [
        ("text", "`el.style` is only the `style` attribute: a shape that "
                 "is red through CSS or its group has no `fill` there. Read "
                 "with `el.specified_style()` or `cascaded_style()`, write "
                 "with `el.style['fill'] = …`."),
    ]},
    {"title": "Transforms", "weight": 0.2, "blocks": [
        ("text", "Assigning `.transform` replaces it: compose with `@`. "
                 "Measure in the parent's coordinates:"),
        ("code", "el.transform = el.transform @ \\\n"
                 "    Transform(rotate=10)\n"
                 "el.bounding_box(el.getparent()\n"
                 "    .composed_transform())"),
    ]},
    {"title": "Text has no metrics in inkex", "weight": 0.3, "blocks": [
        ("text", "inkex knows no fonts, so text boxes are guesses: ask "
                 "`inkscape --query-*`, which answers in px, and convert "
                 "with `viewport_to_unit('12px')`. Plain SVG keeps "
                 "`<text>` and font names: give files to others with "
                 "`--export-text-to-path`, or PDFs with embedded fonts."),
    ]},
    {"title": "Actions change memory only", "weight": 0.15, "blocks": [
        ("text", "`--actions` that end without `export-do` leave the file "
                 "unchanged; `export-overwrite;export-do` saves over the "
                 "input."),
    ]},
    {"title": "The export area", "weight": 0.25, "blocks": [
        ("text", "A PNG covers the page by default, cutting what lies "
                 "outside it: use `-D` for the drawing, or `-i ID -j` for "
                 "one object, and set `-d` or `-w` explicitly."),
    ]},
    {"title": "Colours with alpha", "weight": 0.5, "blocks": [
        ("text", "`inkex.Color` misreads `#rrggbbaa`: a half-transparent "
                 "colour turns pink or blue. Write `#rrggbb` with "
                 "`fill-opacity`, or `rgba(…)`."),
    ]},
    {"title": "Extensions", "weight": 0.35, "blocks": [
        ("bullets", [
            "stdout is the document: a `print()` breaks it with `Extra "
            "content at the end of the document`. Use `self.msg()` or "
            "`inkex.errormsg()`, which go to stderr.",
            "Stop with `raise inkex.AbortExtension('why')`.",
            "In headless `--actions` runs an extension gets the whole "
            "document, not the selection: run its script with `--id=…`.",
            "Inkscape runs extensions with `/usr/bin/python3`; set "
            "another in `preferences.xml`.",
        ]),
    ]},
    {"title": "Ids", "weight": 0.6, "blocks": [
        ("text", "inkex gives new elements random ids and renames "
                 "duplicates on insert: read `el.get_id()` after adding, "
                 "never assume a copy keeps its id."),
    ]},
    {"title": "Path maths", "weight": 0.55, "blocks": [
        ("text", "Never parse `d` yourself: `inkex.Path` has "
                 "`to_absolute()`, `transform(t)`, `bounding_box()`, "
                 "`reverse()`, `end_points`, and `to_superpath()` for the "
                 "nodes with their handles."),
    ]},
    {"title": "Missing modules", "weight": 0.45, "blocks": [
        ("text", "`No module named inkex`: add "
                 "`/usr/share/inkscape/extensions` to `PYTHONPATH`. inkex "
                 "needs lxml, NumPy and tinycss2; several exporters, such "
                 "as `tar` and `xaml`, are Python extensions that fail "
                 "without them."),
    ]},
    {"title": "Selection order", "weight": 0.65, "blocks": [
        ("text", "`self.svg.selection` keeps the order of selecting; "
                 "`selection.rendering_order()` gives the z-order. A "
                 "script run on its own gets a selection from `--id=…`, "
                 "once per object."),
    ]},
]}

API = {"title": "Headless API: inkex", "chapters": [
    {"title": "Three ways to script", "weight": 0, "blocks": [
        ("terms", [
            ("inkex", "a library on lxml: read, build and change SVG in "
                      "any Python script"),
            ("extensions", "`.inx` and `.py`: Inkscape passes the document "
                           "and reads the result from stdout"),
            ("--actions", "the menus of Inkscape, no Python needed"),
        ]),
    ]},
    {"title": "A document", "weight": 0.1, "blocks": [
        ("code", "import sys\n"
                 "sys.path.insert(0, '/usr/share/'\n"
                 "    'inkscape/extensions')\n"
                 "import inkex\n"
                 "doc = inkex.load_svg('in.svg')\n"
                 "svg = doc.getroot()\n"
                 "doc.write('out.svg')"),
        ("text", "`svg` is the `<svg>` root: `.defs`, `.namedview`, "
                 "`.getElementById()`, `.viewbox_width`."),
    ]},
    {"title": "Layers and shapes", "weight": 0.2, "blocks": [
        ("code", "from inkex import (Layer, Circle,\n"
                 "    Rectangle, PathElement)\n"
                 "layer = svg.add(Layer.new('L1'))\n"
                 "r = layer.add(Rectangle.new(\n"
                 "    left=20, top=20,\n"
                 "    width=80, height=50))\n"
                 "r.style = {'fill': '#2b5797'}\n"
                 "c = layer.add(Circle.new(\n"
                 "    center=(150, 45), radius=25))\n"
                 "p = layer.add(PathElement.new(\n"
                 "    path='M 0,0 L 50,0 25,40 Z'))"),
        ("text", "Also `Ellipse`, `TextElement`, `Group`, `Image`, `Use`, "
                 "gradients, filters, clips and masks."),
    ]},
    {"title": "Find and change", "weight": 0.3, "blocks": [
        ("code", "for el in svg.descendants()\\\n"
                 "        .filter(inkex.Rectangle):\n"
                 "    el.style['stroke'] = 'black'\n"
                 "svg.xpath('//svg:circle')"),
    ]},
    {"title": "Paths, transforms, colours", "weight": 0.4, "blocks": [
        ("code", "path = inkex.Path('M 0 0 L 10 10')\n"
                 "path.to_absolute().bounding_box()\n"
                 "t = inkex.Transform(\n"
                 "    translate=(10, 0), rotate=45)\n"
                 "t.apply_to_point((0, 0))\n"
                 "inkex.Color('red').interpolate(\n"
                 "    inkex.Color('blue'), 0.5)"),
    ]},
    {"title": "An effect extension", "weight": 0.2, "blocks": [
        ("code", "class Fill(inkex.EffectExtension):\n"
                 "  def add_arguments(self, pars):\n"
                 "    pars.add_argument('--color',\n"
                 "        default='red')\n"
                 "  def effect(self):\n"
                 "    for el in self.svg.selection:\n"
                 "      el.style['fill'] = \\\n"
                 "          self.options.color\n"
                 "if __name__ == '__main__':\n"
                 "    Fill().run()"),
        ("text", "The `.inx` names it, its `<param>`s and its menu; "
                 "`GenerateExtension`, `InputExtension` and "
                 "`OutputExtension` work alike. Run one without Inkscape:"),
        ("code", "python3 fill.py --color=blue \\\n"
                 "  --id=r1 in.svg --output=out.svg"),
    ]},
    {"title": "Text and units", "weight": 0.5, "blocks": [
        ("code", "t = layer.add(inkex.TextElement(\n"
                 "    x='20', y='280'))\n"
                 "t.text = 'Hello'\n"
                 "t.style = {'font-size': '12px'}\n"
                 "svg.viewport_to_unit('5mm')\n"
                 "inkex.units.convert_unit('1in',\n"
                 "                         'px')"),
    ]},
    {"title": "Inkscape from Python", "weight": 0.3, "blocks": [
        ("code", "from inkex.command import inkscape\n"
                 "inkscape('in.svg',\n"
                 "  export_filename='out.png',\n"
                 "  export_dpi=300)"),
        ("text", "`inkscape_command(svg, actions=…)` runs actions on an "
                 "element and returns the new SVG as text."),
    ]},
]}

REPOSITORY = {"title": "The inkscape-scripts repository", "chapters": [
    {"title": "What it is", "weight": 0, "blocks": [
        ("text", "Drawings written as code: a project returns an SVG "
                 "document built with Python's `xml.etree.ElementTree`, "
                 "with Inkscape layers, gradients and glow filters, and "
                 "Inkscape exports it to 24 formats. "
                 "github.com/aljazmc/inkscape-scripts"),
    ]},
    {"title": "Quick start", "weight": 0.1, "blocks": [
        ("code", "git clone https://github.com/\\\n"
                 "  aljazmc/inkscape-scripts.git\n"
                 "cd inkscape-scripts\n"
                 "./project.sh \\\n"
                 "  cyberpunk-butterfly00 pdf"),
        ("text", "The PDF is written to "
                 "`build/cyberpunk-butterfly00.pdf`."),
    ]},
    {"title": "Requirements", "weight": 0.3, "blocks": [
        ("bullets", [
            "Inkscape 1.4 as `inkscape` on the `PATH`, with NumPy, lxml, "
            "cssselect and Scour for its exporters.",
            "Python 3 with Pillow.",
            "Or only Docker: the image `aljazmc/inkscape-debian:1.4`.",
        ]),
    ]},
    {"title": "Usage", "weight": 0.2, "blocks": [
        ("terms", [
            ("new P", "make a project from the template"),
            ("P FMT", "build one format of a project"),
            ("P all", "build every format"),
            ("all FMT", "build every project"),
            ("P FMT clean", "remove one output"),
            ("P clean", "remove all outputs of a project"),
            ("clean", "remove `build/` and `svg/`"),
        ]),
        ("text", "Each is an argument list of `./project.sh`, which runs "
                 "from any directory. Outputs go to `build/P.FMT`; `gsvg` "
                 "(plain SVG) to `build/P.svg`, `svg` (Inkscape SVG) to "
                 "`svg/P.svg`. Existing outputs are skipped: clean them to "
                 "rebuild."),
    ]},
    {"title": "Formats", "weight": 0.4, "blocks": [
        ("terms", [
            ("Images", "`png` `jpg` `tiff` `webp`"),
            ("Print", "`pdf` `eps` `ps`, text as paths"),
            ("SVG", "`svg` `gsvg` `svgz` `zip` `tar`"),
            ("Office, web", "`odg` `emf` `wmf` `xaml` `fxg` `html`"),
            ("CAD, code", "`dxf` `hpgl` `tex` `pov`"),
            ("Other", "`sif` (Synfig), `gpl` (GIMP palette)"),
        ]),
        ("text", "`png` is 96 dpi, so 1920×1080 stays 1920×1080; `jpg`, "
                 "`tiff` and `webp` are converted from it with Pillow."),
    ]},
    {"title": "How it works", "weight": 0.3, "blocks": [
        ("code", "project.sh\n"
                 " └ python3 scripts/exportFMT.py\n"
                 "    └ common.py load_project()\n"
                 "       └ P/name.py: name() -> SVG\n"
                 "          └ inkscape --pipe\n"
                 "            --export-filename=…"),
        ("text", "`common.py` checks that the file was written, as "
                 "Inkscape's exit code does not."),
    ]},
    {"title": "A project", "weight": 0.5, "blocks": [
        ("text", "A folder `scripts/<theme>-<name>/` with `<name>.py`, "
                 "whose `<name>()` returns the SVG as a string. "
                 "`./project.sh new example-shape00` starts one that builds "
                 "right away. The butterfly is also in gimp-scripts and "
                 "blender-scripts, with the same coordinates."),
    ]},
    {"title": "Troubleshooting", "weight": 0.7, "blocks": [
        ("terms", [
            ("Skipping …", "the output exists: clean it first"),
            ("No module 'PIL'", "install Pillow for that `python3`"),
            ("No module 'lxml'", "install Inkscape's recommended "
                                 "packages"),
            ("tiny DXF, HPGL", "they have no page, open them scaled"),
        ]),
    ]},
    {"title": "Tests", "weight": 0.8, "blocks": [
        ("code", "python3 -m unittest discover \\\n"
                 "  tests/py\n"
                 "for t in $(find tests/sh \\\n"
                 "    -name 'test_*.sh'); do\n"
                 "  bash \"$t\"\n"
                 "done"),
    ]},
    {"title": "Also used by", "weight": 0.9, "blocks": [
        ("text", "threejs-landscapes draws a neon map of Ptuj from "
                 "OpenStreetMap with the same layout, in "
                 "`packages/ptuj/inkscape-scripts`."),
    ]},
]}

DOCUMENT = {
    "title": "Inkscape headless reference",
    "quarters": [RUNNING, PRACTICES, API, REPOSITORY],
}


# --- typesetting --------------------------------------------------------------

# Typeset a one-page card of a program as a flat ODT document: the
# typesetter of the cards.
#
# A card is the SOFTWARE of the content above (its name, version, author, the
# author's GitHub username and, for some, the repository of its scripts) and
# the DOCUMENT: a title and four quarters. A header puts the program and its
# version on the line of the title, and under it the author's GitHub
# username, a link to their profile, and the day the card was made. Below it
# the page is cut in quarters, once across and once down, and every quarter is a
# reference of its own, in two or three columns, as the DESIGN says.
#
# The page is one table of twelve narrow columns, so the quarters can have
# different numbers of columns: a quarter is six of them, a column of a
# quarter three (two columns) or two (three columns). Writer never flows text
# from one cell into the next, so the typesetter puts every paragraph into its
# column itself. Body text is 6 pt and chapter titles 8 pt bold, at fixed line
# heights; line wrapping is estimated from the width of the characters (exact
# for the monospaced code), and every chapter, paragraph, code block and list
# item has a priority: when a quarter holds more than fits, the least
# important items are left out, never shrunk.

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

# the average advance of a character of English prose, spaces included, in
# ems, of the regular and the bold face
FONTS = {
    "Lato": (0.438, 0.443),
    "Liberation Sans": (0.442, 0.478),
    "Liberation Serif": (0.406, 0.431),
    "TeX Gyre Pagella": (0.443, 0.459),
    "TeX Gyre Heros": (0.441, 0.477),
    "TeX Gyre Termes": (0.404, 0.429),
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
    "C059": (0.469, 0.526),
    "P052": (0.448, 0.461),
    "Tuffy": (0.426, 0.458),
    "Nimbus Sans": (0.447, 0.482),
    "URW Gothic": (0.490, 0.495),
    "URW Bookman": (0.498, 0.532),
}
MONOSPACED = {"DejaVu Sans Mono", "Liberation Mono", "Noto Sans Mono"}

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


XLINK = "http://www.w3.org/1999/xlink"
ET.register_namespace("xlink", XLINK)

# A4 in points
PAGE_WIDTH, PAGE_HEIGHT = 595.28, 841.89
MARGIN_X = 22
MARGIN_Y = 20
TEXT_WIDTH = PAGE_WIDTH - 2 * MARGIN_X
TEXT_HEIGHT = PAGE_HEIGHT - 2 * MARGIN_Y

# the grid: twelve columns, six to a quarter
UNITS = 12
UNIT = TEXT_WIDTH / UNITS
SPANS = {2: 3, 3: 2}  # columns of a quarter -> units of a column
PAD = 4  # left and right padding of every cell
RULE = 0.5  # the line between the left and the right quarters

# sizes and fixed line heights, in points
BODY_SIZE, BODY_LINE = 6, 7.2
CODE_LINE = 7
CHAPTER_SIZE, CHAPTER_LINE = 8, 9.6
QUARTER_SIZE, QUARTER_LINE = 9, 11
TITLE_SIZE, TITLE_LINE = 15, 18
SOFTWARE_SIZE = 11  # the program and its version, on the title's line
META_SIZE, META_LINE = 7, 9

# vertical spacing
TITLE_AFTER = 2
META_PAD, META_BORDER = 3, 1
QUARTER_GAP = 6  # above the title of each quarter
QUARTER_PAD = 2  # inside the band of the title
CONTENT_TOP = 3  # between the band and the first chapter
CHAPTER_BEFORE, CHAPTER_AFTER = 3, 1
TEXT_AFTER, ITEM_AFTER = 2, 1
CODE_PAD, CODE_AFTER = 1, 2.5
HANG = 6  # the indent of the lines after the first of an item
# the empty paragraph Writer keeps after the table, and what stays free on
# the page in case the estimate of a line break is wrong
END_LINE = 2
SAFETY = 4
# what stays free at the foot of every column, for the same reason
RESERVE = 3
# proportional text is estimated a little narrower than its cell
NARROW = 0.96

MARKUP = re.compile(r"(\*\*.+?\*\*|`.+?`)")


# text: runs of (text, style), where the style is None, "strong" or "code"

def runs(text):
    """**bold** becomes strong and `code` code."""
    content = []
    for part in MARKUP.split(text):
        if part.startswith("**") and part.endswith("**"):
            content.append((part[2:-2], "strong"))
        elif part.startswith("`") and part.endswith("`"):
            content.append((part[1:-1], "code"))
        elif part:
            content.append((part, None))
    return content


def em(design, style, bold=False, size=BODY_SIZE):
    """The width of a character of the style in points."""
    if style == "code":
        return FONTS[design["code_font"]][0] * size
    regular, heavy = FONTS[design["font"]]
    return (heavy if bold or style == "strong" else regular) * size


def count_lines(content, width, design, hang=0, bold=False, size=BODY_SIZE):
    """How many lines the runs take in the width, the lines after the first
    indented by hang. Words wrap at spaces; a word longer than a line
    breaks where the line ends, as Writer breaks it."""
    lines, x, room = 1, 0.0, width
    for text, style in content:
        char = em(design, style, bold, size)
        scale = 1 if style == "code" or design["font"] in MONOSPACED \
            else 1 / NARROW
        for index, word in enumerate(text.split(" ")):
            space = char * scale if index else 0
            wide = len(word) * char * scale
            if x and x + space + wide > room:
                lines, x, room = lines + 1, 0.0, width - hang
                space = 0
            while wide > room:
                # a word wider than the line breaks at its end
                wide -= room
                lines, room = lines + 1, width - hang
            x += space + wide
    return lines


def code_lines(text, width, design):
    """The lines of a code block: every line of the text, wrapped at its
    spaces where it is wider than the block."""
    chars = max(1, int(width / em(design, "code")))
    total = 0
    for line in text.split("\n"):
        count, used = 1, 0
        for index, word in enumerate(line.split(" ")):
            add = len(word) + (1 if index else 0)
            if used and used + add > chars:
                count, used = count + 1, len(word)
            else:
                used += add
            while used > chars:
                count, used = count + 1, used - chars
        total += count
    return total


# the items of a quarter

class Item:
    """A chapter title, a paragraph, a code block or one entry of a list,
    with its priority (lower is more important) and its height in the
    column."""

    def __init__(self, kind, content, weight, chapter):
        self.kind, self.content = kind, content
        self.weight, self.chapter = weight, chapter
        self.height = 0.0

    def measure(self, width, design):
        if self.kind == "chapter":
            lines = count_lines([(self.content, None)], width, design,
                                bold=True, size=CHAPTER_SIZE)
            self.height = CHAPTER_BEFORE + lines * CHAPTER_LINE \
                + CHAPTER_AFTER
        elif self.kind == "code":
            lines = code_lines(self.content, width - 2 * CODE_PAD - 2,
                               design)
            self.height = 2 * CODE_PAD + lines * CODE_LINE + CODE_AFTER
        elif self.kind == "text":
            lines = count_lines(runs(self.content), width, design)
            self.height = lines * BODY_LINE + TEXT_AFTER
        else:
            lines = count_lines(self.runs(), width, design, HANG)
            self.height = lines * BODY_LINE + ITEM_AFTER
        return self

    def runs(self):
        if self.kind == "term":
            term, text = self.content
            return [(term, "code"), (" ", None), *runs(text)]
        if self.kind == "bullet":
            return [("•", None), (" ", None), *runs(self.content)]
        return runs(self.content)


def quarter_items(quarter):
    """The items of a quarter in reading order. A chapter's items follow
    its title, each step less important than the one before."""
    items = []
    for number, chapter in enumerate(quarter["chapters"]):
        weight = chapter.get("weight", number)
        step = chapter.get("step", 0.1)
        items.append(Item("chapter", chapter["title"], weight, number))
        for index, block in enumerate(chapter["blocks"]):
            kind, value = block
            base = weight + step * (index + 1)
            if kind in ("terms", "bullets"):
                for inner, entry in enumerate(value):
                    items.append(Item(kind[:-1], entry,
                                      base + step / 10 * inner, number))
            else:
                items.append(Item(kind, value, base, number))
    return items


def flow(items, columns, room):
    """Put the items into the columns, top to bottom and left to right; a
    chapter title stays with the item after it. Returns the columns, or
    None when they do not fit."""
    placed = [[] for _ in range(columns)]
    used = [0.0] * columns
    column = 0
    index = 0
    while index < len(items):
        group = [items[index]]
        if items[index].kind == "chapter" and index + 1 < len(items) \
                and items[index + 1].chapter == items[index].chapter:
            group.append(items[index + 1])
        height = sum(item.height for item in group)
        while used[column] + height > room:
            column += 1
            if column == columns:
                return None
        placed[column].extend(group)
        used[column] += height
        index += len(group)
    return placed


def choose(items, columns, room):
    """The most important items that fit into the columns, in their order,
    and the items left out."""
    kept = list(items)
    left_out = []
    while True:
        # a chapter title without any of its items is left out too
        chapters = {item.chapter for item in kept if item.kind != "chapter"}
        orphans = [item for item in kept
                   if item.kind == "chapter" and item.chapter not in chapters]
        for item in orphans:
            kept.remove(item)
            left_out.append(item)
        placed = flow(kept, columns, room)
        if placed is not None:
            break
        drop = max((item for item in kept if item.kind != "chapter"),
                   key=lambda item: item.weight)
        kept.remove(drop)
        left_out.append(drop)
    # leaving out a big item can make room for a smaller one left out
    # before it: take back what fits, the most important first
    for item in sorted(left_out, key=lambda item: item.weight):
        if item.kind == "chapter" or item not in left_out:
            continue
        title = next(other for other in items if other.kind == "chapter"
                     and other.chapter == item.chapter)
        back = {item} | ({title} if title in left_out else set())
        trial = [other for other in items if other in kept or other in back]
        trial_placed = flow(trial, columns, room)
        if trial_placed is not None:
            kept, placed = trial, trial_placed
            left_out = [other for other in left_out if other not in back]
    return placed, left_out


# the page

def header_height(software, document, design):
    # the author and the date share one line, at its two ends
    return TITLE_LINE + TITLE_AFTER + META_LINE + META_PAD + META_BORDER


def created():
    """The day the card is made, e.g. 6 December 2026."""
    today = datetime.date.today()
    return f"{today.day} {today:%B %Y}"


def quarter_band():
    return QUARTER_GAP + 2 * QUARTER_PAD + QUARTER_LINE


def content_height(software, document, design):
    """The height of the content row of a quarter: half of what the header,
    the bands and the end of the page leave."""
    free = (TEXT_HEIGHT - header_height(software, document, design)
            - 2 * quarter_band() - END_LINE - SAFETY)
    return free / 2


def column_width(columns, last):
    """The width of the text of a column of a quarter of the columns; the
    last column of a left quarter has the rule on its right."""
    return SPANS[columns] * UNIT - 2 * PAD - (RULE if last else 0)


def compose(software, document, design):
    """The quarters as their columns of items, the items left out of each
    and the share of the room the items fill."""
    height = content_height(software, document, design)
    room = height - CONTENT_TOP - RESERVE
    layout, missing, used, total = [], [], 0.0, 0.0
    for position, quarter in enumerate(document["quarters"]):
        columns = design["columns"][position]
        left = position % 2 == 0
        items = quarter_items(quarter)
        widths = [column_width(columns, left and index == columns - 1)
                  for index in range(columns)]
        # the narrowest column decides where a paragraph wraps
        for item in items:
            item.measure(min(widths), design)
        placed, left_out = choose(items, columns, room)
        layout.append(placed)
        missing.append(left_out)
        used += sum(item.height for column in placed for item in column)
        total += room * columns
    return layout, missing, used / total, height


def stylesheet(styles, design):
    """The paragraph and text styles of the card."""
    accent = design["accent"]
    ink = design.get("ink", "#1f2328")
    muted = design.get("muted", "#5b6470")
    font, code = design["font"], design["code_font"]

    def paragraph(name, size, line, font_name=font, bold=False, color=ink,
                  **properties):
        style = element(styles, "style:style", style__name=name,
                        style__family="paragraph")
        element(style, "style:paragraph-properties",
                fo__line_height=pt(line), fo__orphans=1, fo__widows=1,
                **{"fo__margin_top": "0pt", "fo__margin_bottom": "0pt",
                   "fo__margin_left": "0pt", "fo__text_indent": "0pt",
                   **properties})
        element(style, "style:text-properties", style__font_name=font_name,
                fo__font_size=pt(size), fo__color=color,
                fo__font_weight="bold" if bold else "normal",
                style__font_weight_complex="bold" if bold else "normal")

    paragraph("title", TITLE_SIZE, TITLE_LINE, bold=True, color=accent,
              fo__margin_bottom=pt(TITLE_AFTER))
    # the program and its version, at the right end of the title's line
    title = styles[-1].find(qualified("style:paragraph-properties"))
    element(element(title, "style:tab-stops"), "style:tab-stop",
            style__type="right", style__position=pt(TEXT_WIDTH))
    paragraph("meta", META_SIZE, META_LINE, color=muted,
              fo__padding_bottom=pt(META_PAD),
              fo__border_bottom=f"{pt(META_BORDER)} solid {accent}")
    # the date at the end of the author's line
    meta = styles[-1].find(qualified("style:paragraph-properties"))
    element(element(meta, "style:tab-stops"), "style:tab-stop",
            style__type="right", style__position=pt(TEXT_WIDTH))

    paragraph("quarter", QUARTER_SIZE, QUARTER_LINE, bold=True,
              color="#ffffff", fo__background_color=accent,
              fo__padding_top=pt(QUARTER_PAD),
              fo__padding_bottom=pt(QUARTER_PAD), fo__padding_left="3pt")
    paragraph("chapter", CHAPTER_SIZE, CHAPTER_LINE, bold=True, color=accent,
              fo__margin_top=pt(CHAPTER_BEFORE),
              fo__margin_bottom=pt(CHAPTER_AFTER))
    paragraph("text", BODY_SIZE, BODY_LINE, fo__margin_bottom=pt(TEXT_AFTER))
    paragraph("item", BODY_SIZE, BODY_LINE, fo__margin_bottom=pt(ITEM_AFTER),
              fo__margin_left=pt(HANG), fo__text_indent=pt(-HANG))
    paragraph("code", BODY_SIZE, CODE_LINE, font_name=code,
              fo__margin_bottom=pt(CODE_AFTER),
              fo__background_color=mix(accent, "#ffffff", 0.92),
              fo__padding_top=pt(CODE_PAD), fo__padding_bottom=pt(CODE_PAD),
              fo__padding_left=pt(CODE_PAD + 1),
              fo__padding_right=pt(CODE_PAD + 1))
    paragraph("end", END_LINE, END_LINE)

    for name, properties in (
            ("strong", {"fo__font_weight": "bold", "fo__color": ink}),
            ("label", {"fo__font_weight": "bold", "fo__color": accent}),
            ("code", {"style__font_name": code,
                      "fo__color": mix(accent, ink, 0.5)}),
            ("link", {"fo__color": accent}),
            ("software", {"fo__font_size": pt(SOFTWARE_SIZE),
                          "fo__color": ink})):
        style = element(styles, "style:style", style__name=name,
                        style__family="text")
        element(style, "style:text-properties", **properties)


def write_runs(paragraph, content):
    last = None
    for text, style in content:
        if style:
            last = element(paragraph, "text:span", text__style_name=style)
            last.text = text
        elif last is None:
            paragraph.text = (paragraph.text or "") + text
        else:
            last.tail = (last.tail or "") + text
    return paragraph


def write_code(cell, text):
    """A code block: its lines, with their spaces kept, in one paragraph."""
    paragraph = element(cell, "text:p", text__style_name="code")
    last = None

    def add(part):
        nonlocal last
        if last is None:
            paragraph.text = (paragraph.text or "") + part
        else:
            last.tail = (last.tail or "") + part

    for number, line in enumerate(text.split("\n")):
        if number:
            last = element(paragraph, "text:line-break")
        for index, piece in enumerate(re.split(r"( {2,})", line)):
            if index % 2:
                # a run of spaces: one space and the rest as text:s
                add(" ")
                last = element(paragraph, "text:s", text__c=len(piece) - 1)
            elif piece:
                add(piece)


def write_item(cell, item):
    if item.kind == "chapter":
        element(cell, "text:p", text__style_name="chapter").text = \
            item.content
    elif item.kind == "code":
        write_code(cell, item.content)
    elif item.kind == "text":
        write_runs(element(cell, "text:p", text__style_name="text"),
                   runs(item.content))
    else:
        write_runs(element(cell, "text:p", text__style_name="item"),
                   item.runs())


def page_styles(root, automatic):
    layout = element(automatic, "style:page-layout", style__name="page")
    element(layout, "style:page-layout-properties",
            fo__page_width=pt(PAGE_WIDTH), fo__page_height=pt(PAGE_HEIGHT),
            fo__margin_top=pt(MARGIN_Y), fo__margin_bottom=pt(MARGIN_Y),
            fo__margin_left=pt(MARGIN_X), fo__margin_right=pt(MARGIN_X),
            style__print_orientation="portrait")
    return element(element(root, "office:master-styles"), "style:master-page",
                   style__name="Standard", style__page_layout_name="page")


def grid_styles(automatic, design, height):
    """The table of the quarters: its twelve columns, the rows of the
    bands and of the content, and the cells."""
    rule = f"{pt(RULE)} solid {mix(design.get('muted', '#5b6470'), '#ffffff', 0.5)}"
    table = element(automatic, "style:style", style__name="Grid",
                    style__family="table")
    element(table, "style:table-properties", style__width=pt(TEXT_WIDTH),
            table__align="margins", fo__margin_top="0pt",
            fo__margin_bottom="0pt", style__may_break_between_rows="false")
    column = element(automatic, "style:style", style__name="Grid.unit",
                     style__family="table-column")
    element(column, "style:table-column-properties",
            style__column_width=pt(UNIT))
    row = element(automatic, "style:style", style__name="Grid.content",
                  style__family="table-row")
    element(row, "style:table-row-properties",
            style__min_row_height=pt(height), fo__keep_together="always")

    def cell(name, top, border=None):
        style = element(automatic, "style:style", style__name=name,
                        style__family="table-cell")
        properties = {"fo__padding_top": pt(top), "fo__padding_bottom": "0pt",
                      "fo__padding_left": pt(PAD),
                      "fo__padding_right": pt(PAD), "fo__border": "none"}
        if border:
            properties["fo__border_right"] = border
        element(style, "style:table-cell-properties",
                style__vertical_align="top", **properties)

    cell("Grid.band", QUARTER_GAP)
    cell("Grid.text", CONTENT_TOP)
    cell("Grid.ruled", CONTENT_TOP, rule)


def write_grid(body, document, design, layout):
    table = element(body, "table:table", table__name="Quarters",
                    table__style_name="Grid")
    element(table, "table:table-column", table__style_name="Grid.unit",
            table__number_columns_repeated=UNITS)
    quarters = document["quarters"]
    for top in (0, 2):
        band = element(table, "table:table-row")
        for position in (top, top + 1):
            cell = element(band, "table:table-cell",
                           table__style_name="Grid.band",
                           table__number_columns_spanned=UNITS // 2,
                           office__value_type="string")
            number = position + 1
            element(cell, "text:p", text__style_name="quarter").text = \
                f"{number}  {quarters[position]['title']}"
            for _ in range(UNITS // 2 - 1):
                element(band, "table:covered-table-cell")
        content = element(table, "table:table-row",
                          table__style_name="Grid.content")
        for position in (top, top + 1):
            columns = layout[position]
            span = SPANS[len(columns)]
            for index, items in enumerate(columns):
                ruled = position % 2 == 0 and index == len(columns) - 1
                cell = element(content, "table:table-cell",
                               table__style_name="Grid.ruled" if ruled
                               else "Grid.text",
                               table__number_columns_spanned=span,
                               office__value_type="string")
                for item in items:
                    write_item(cell, item)
                if not items:
                    element(cell, "text:p", text__style_name="end")
                for _ in range(span - 1):
                    element(content, "table:covered-table-cell")


def typeset(software, document, design, pages=1):
    """The flat ODT document of the card. A card is one page."""
    if pages != 1:
        raise ValueError("a card is one page")
    layout, _, _, height = compose(software, document, design)
    name = f"{software['name']} {software['version']}"
    root = document_root(f"{name} – {document['title']}",
                         software["author"])
    faces = element(root, "office:font-face-decls")
    for font in sorted({design["font"], design["code_font"]}):
        element(faces, "style:font-face", style__name=font,
                svg__font_family=f"'{font}'")
    styles = element(root, "office:styles")
    default = element(styles, "style:default-style",
                      style__family="paragraph")
    element(default, "style:text-properties", style__font_name=design["font"],
            fo__language="en", fo__country="GB", fo__hyphenate="false")
    stylesheet(styles, design)
    automatic = element(root, "office:automatic-styles")
    grid_styles(automatic, design, height)
    page_styles(root, automatic)

    body = element(element(root, "office:body"), "office:text")
    title = element(body, "text:p", text__style_name="title")
    title.text = document["title"]
    element(title, "text:tab")
    element(title, "text:span", text__style_name="software").text = \
        f"{software['name']} {software['version']}"
    meta = element(body, "text:p", text__style_name="meta")
    write_runs(meta, [("Author: ", "label")])
    # the author's GitHub username, a link to their profile
    link = element(meta, "text:a")
    link.set(f"{{{XLINK}}}type", "simple")
    link.set(f"{{{XLINK}}}href", f"https://github.com/{software['github']}")
    element(link, "text:span", text__style_name="link").text = \
        software["github"]
    element(meta, "text:tab")
    write_runs(meta, [("Created: ", "label"), (created(), None)])
    write_grid(body, document, design, layout)
    element(body, "text:p", text__style_name="end")
    return ET.tostring(root, encoding="unicode", xml_declaration=True)


def left_out(software, document, design):
    """What each quarter leaves out, to see what does not fit."""
    _, missing, _, _ = compose(software, document, design)
    return [[(item.kind, item.content) for item in items]
            for items in missing]


# --- design -------------------------------------------------------------------

DESIGN = {"accent": "#1d5a8c",
          "font": "Lato",
          "code_font": "DejaVu Sans Mono",
          # the columns of the quarters: running, practices, API, repository
          "columns": (2, 2, 2, 2)}


def onepage():
    return typeset(SOFTWARE, DOCUMENT, DESIGN, 1)


def load_project(target):
    """Typeset the document and return it with the output path (without
    extension) inside the root-level target directory, named after the
    project's folder; the exporters and saveodf.py call it."""
    project_dir = os.path.dirname(os.path.abspath(__file__))
    target_dir = os.path.join(os.path.dirname(os.path.dirname(project_dir)), target)
    os.makedirs(target_dir, exist_ok=True)
    return onepage(), os.path.join(target_dir, os.path.basename(project_dir))


if __name__ == "__main__":
    print(onepage())
