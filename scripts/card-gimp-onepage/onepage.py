"""Headless card of GIMP, one page."""
import datetime
import os
import re
import xml.etree.ElementTree as ET

# --- content ------------------------------------------------------------------

# GIMP without a window: batch mode, what to watch out for, its Python
# API and the gimp-scripts repository, from the GIMP 3.0.4 documentation in
# ~/Projects/zzz/docs/gimp and the README of github.com/aljazmc/gimp-scripts.
# The typesetting keeps what fits into one page, the most important
# first.

SOFTWARE = {
    "name": "GIMP",
    "version": "3.0.4",
    "author": "Aljaž Mlinarič",
    "repository": "https://github.com/aljazmc/gimp-scripts",
    "github": "aljazmc",
}

RUNNING = {"title": "Running GIMP headless", "chapters": [
    {"title": "Batch mode", "weight": 0, "blocks": [
        ("text", "`gimp-console-3.0` is GIMP without its user interface. "
                 "`-b` gives it code to run and `--batch-interpreter` the "
                 "language; `--quit` exits when the code is done."),
        ("code", "gimp-console-3.0 -i --quit \\\n"
                 "  --batch-interpreter=\\\n"
                 "    python-fu-eval \\\n"
                 "  -b 'from gi.repository import \\\n"
                 "    Gimp; print(Gimp.version())'"),
        ("text", "`-b -` reads the code from stdin, so a whole script can "
                 "be piped in:"),
        ("code", "gimp-console-3.0 -i -n -c \\\n"
                 "  --batch-interpreter=\\\n"
                 "    python-fu-eval \\\n"
                 "  -b - --quit < script.py"),
    ]},
    {"title": "Options", "weight": 0.1, "blocks": [
        ("terms", [
            ("-i", "no user interface"),
            ("-n", "a new instance: never hand the batch over to a GIMP "
                   "that is already running"),
            ("-d", "do not load brushes, gradients, patterns: faster"),
            ("-f", "do not load fonts: faster, but text layers fail"),
            ("-s", "no splash screen"),
            ("-c", "messages to the console instead of dialogs"),
            ("-b CODE", "batch code; repeat for more, `-` for stdin"),
            ("--quit", "exit after the batch"),
            ("--batch-interpreter=P", "`python-fu-eval` for Python, "
                                      "`plug-in-script-fu-eval` (the "
                                      "default) for Scheme"),
        ]),
    ]},
    {"title": "Run a file", "weight": 0.25, "blocks": [
        ("code", "gimp-console-3.0 -i --quit \\\n"
                 "  --batch-interpreter=\\\n"
                 "    python-fu-eval -b \\\n"
                 "  \"exec(open('x.py').read())\""),
    ]},
    {"title": "Script-Fu", "weight": 0.3, "blocks": [
        ("text", "Scheme calls the same procedures, with dashes: "
                 "`(gimp-image-new 100 100 RGB)`. Start with "
                 "`(script-fu-use-v3)`, which returns values instead of "
                 "lists and uses `#t`/`#f`."),
        ("code", "gimp-console-3.0 -i --quit -b \\\n"
                 "  '(load \"/path/script.scm\")'"),
    ]},
    {"title": "A script for batch mode", "weight": 0.2, "blocks": [
        ("code", "import os, gi\n"
                 "gi.require_version('Gimp', '3.0')\n"
                 "gi.require_version('Gegl', '0.4')\n"
                 "from gi.repository import (\n"
                 "    Gimp, Gegl, Gio)\n"
                 "src = os.environ['SRC']"),
        ("text", "Batch code gets no arguments: pass them in the "
                 "environment, as `SRC=in.png gimp-console-3.0 …`."),
    ]},
    {"title": "Exit status", "weight": 0.15, "blocks": [
        ("text", "An exception in `-b` code makes GIMP exit with 64, so "
                 "shell scripts notice. But failing GIMP calls return "
                 "False or None and only print a `GIMP-Error`: check "
                 "results and raise."),
    ]},
    {"title": "Speed", "weight": 0.4, "blocks": [
        ("text", "GIMP takes about two to four seconds to start: process "
                 "many files in one run, with `-d`, and `-f` when there is "
                 "no text."),
    ]},
    {"title": "Plug-ins", "weight": 0.5, "blocks": [
        ("text", "A plug-in is an executable `.py` in a folder of the same "
                 "name, e.g. `~/.config/GIMP/3.0/plug-ins/my-fx/my-fx.py`. "
                 "It registers a procedure in the PDB, so batch code can "
                 "call it like any other."),
    ]},
    {"title": "In Docker", "weight": 0.6, "blocks": [
        ("code", "docker run --rm \\\n"
                 "  --user \"$(id -u):$(id -g)\" \\\n"
                 "  -v \"$PWD:/repo\" -w /repo \\\n"
                 "  aljazmc/gimp-debian:3.0.4 \\\n"
                 "  gimp-console-3.0 -i …"),
    ]},
    {"title": "Only inside GIMP", "weight": 0.7, "blocks": [
        ("text", "A plain `python3 script.py` cannot reach GIMP: the code "
                 "must run inside it, in batch mode, the console or a "
                 "plug-in."),
    ]},
]}

PRACTICES = {"title": "Headless pitfalls and good practices", "chapters": [
    {"title": "Insert a layer before you paint", "weight": 0, "blocks": [
        ("text", "A new layer belongs to no image yet: `edit_fill()` "
                 "returns `False`. Insert it first:"),
        ("code", "image.insert_layer(layer, None, 0)"),
    ]},
    {"title": "The context is global", "weight": 0.1, "blocks": [
        ("text", "Colours, brush, font, opacity and line width are one "
                 "context for the whole session: later fills get a colour "
                 "set long before. Save and restore it:"),
        ("code", "Gimp.context_push()\n"
                 "try:\n"
                 "    Gimp.context_set_foreground(c)\n"
                 "    layer.edit_fill(\n"
                 "        Gimp.FillType.FOREGROUND)\n"
                 "finally:\n"
                 "    Gimp.context_pop()"),
    ]},
    {"title": "Leftover selections", "weight": 0.2, "blocks": [
        ("text", "A selection limits every fill and filter after it: only "
                 "part of the layer changes. Clear it with "
                 "`Gimp.Selection.none(image)`."),
    ]},
    {"title": "Colours are linear", "weight": 0.3, "blocks": [
        ("text", "`Gegl.Color.get_rgba()` returns linear light: `#808080` "
                 "reads 0.216. For sRGB bytes read a buffer in the format "
                 "`R'G'B'A u8`; the `'` means gamma-encoded. "
                 "`Gegl.Color.new()` knows hex, `rgb()` and a few names: "
                 "an unknown one such as `orange` gives transparent cyan."),
    ]},
    {"title": "Canvas or layer", "weight": 0.4, "blocks": [
        ("text", "`image.resize()` changes the canvas only, leaving an "
                 "empty border: scale with `image.scale()`, or follow with "
                 "`layer.resize_to_image_size()`."),
    ]},
    {"title": "Non-destructive filters", "weight": 0.35, "blocks": [
        ("text", "`append_filter()` keeps a filter live: an export shows "
                 "it, but `get_pixel()` and buffers do not. "
                 "`merge_filter(f)` or `merge_filters()` applies it."),
    ]},
    {"title": "JPEG has no alpha", "weight": 0.5, "blocks": [
        ("text", "Transparent areas come out in the background colour of "
                 "the context, often black: set it, or flatten the image "
                 "yourself before the export."),
    ]},
    {"title": "Silent failures", "weight": 0.15, "blocks": [
        ("text", "Calls return False or None and print a warning "
                 "instead of raising, and the script goes on. Check what "
                 "matters:"),
        ("code", "if not layer.edit_fill(fill):\n"
                 "    raise RuntimeError('fill')"),
    ]},
    {"title": "Fast pixels", "weight": 0.45, "blocks": [
        ("text", "`get_pixel()` in a loop is slow: read and write a whole "
                 "rectangle through a `Gegl.Buffer`, about 100× faster."),
        ("code", "buf = layer.get_buffer()\n"
                 "rect = Gegl.Rectangle.new(\n"
                 "    0, 0, 64, 64)\n"
                 "raw = buf.get(rect, 1.0,\n"
                 "  \"R'G'B'A u8\",\n"
                 "  Gegl.AbyssPolicy.CLAMP)\n"
                 "data = bytearray(raw)\n"
                 "buf.set(rect, \"R'G'B'A u8\",\n"
                 "        bytes(data))\n"
                 "buf.flush()\n"
                 "layer.update(0, 0, 64, 64)"),
    ]},
    {"title": "Memory in batch jobs", "weight": 0.6, "blocks": [
        ("text", "Call `image.delete()` on every image you load or make, "
                 "or a long batch fills the memory."),
    ]},
    {"title": "From GIMP 2.10", "weight": 0.55, "blocks": [
        ("bullets", [
            "No `from gimpfu import *` and no `pdb.` globals: "
            "`Gimp.get_pdb()` and objects with methods.",
            "Vectors are now `Gimp.Path`; files are `Gio.File`s.",
            "Filters are GEGL operations through "
            "`Gimp.DrawableFilter`.",
            "Script-Fu: `(script-fu-use-v3)`, vectors of drawables.",
        ]),
    ]},
    {"title": "Undo groups", "weight": 0.8, "blocks": [
        ("text", "For the GUI: `undo_group_start()`, `undo_group_end()`."),
    ]},
]}

API = {"title": "Headless API: Gimp 3.0 (Python)", "chapters": [
    {"title": "The objects", "weight": 0, "blocks": [
        ("terms", [
            ("Gimp.Image", "an image: `Gimp.Image.new()`, "
                           "`Gimp.file_load()`"),
            ("Gimp.Layer", "pixels, with `TextLayer` and `GroupLayer`"),
            ("Gimp.Path", "vector paths"),
            ("Gimp.Selection", "functions on the selection of an image"),
            ("Gimp.context_*", "colours, brush, font, line width"),
            ("Gegl.Color", "colours, linear floats from 0 to 1"),
            ("Gimp.get_pdb()", "every procedure: core, plug-ins, "
                               "files, Script-Fu"),
            ("Gimp.RunMode", "`NONINTERACTIVE` in scripts"),
        ]),
    ]},
    {"title": "Image, layer, fill", "weight": 0.1, "blocks": [
        ("code", "img = Gimp.Image.new(640, 400,\n"
                 "    Gimp.ImageBaseType.RGB)\n"
                 "layer = Gimp.Layer.new(img, 'Bg',\n"
                 "    640, 400,\n"
                 "    Gimp.ImageType.RGBA_IMAGE,\n"
                 "    100.0, Gimp.LayerMode.NORMAL)\n"
                 "img.insert_layer(layer, None, 0)\n"
                 "Gimp.context_set_foreground(\n"
                 "    Gegl.Color.new('#2b5797'))\n"
                 "layer.edit_fill(\n"
                 "    Gimp.FillType.FOREGROUND)"),
    ]},
    {"title": "Selections", "weight": 0.3, "blocks": [
        ("code", "img.select_ellipse(\n"
                 "    Gimp.ChannelOps.REPLACE,\n"
                 "    220, 100, 200, 200)\n"
                 "layer.edit_stroke_selection()\n"
                 "Gimp.Selection.none(img)"),
    ]},
    {"title": "Text", "weight": 0.5, "blocks": [
        ("code", "font = Gimp.Font.get_by_name(\n"
                 "    'Sans-serif')\n"
                 "t = Gimp.TextLayer.new(img, 'Hi',\n"
                 "    font, 36.0, Gimp.Unit.pixel())\n"
                 "img.insert_layer(t, None, 0)\n"
                 "t.set_offsets(30, 330)"),
    ]},
    {"title": "GEGL filters", "weight": 0.2, "blocks": [
        ("code", "f = Gimp.DrawableFilter.new(layer,\n"
                 "    'gegl:gaussian-blur', 'Blur')\n"
                 "cfg = f.get_config()\n"
                 "cfg.set_property('std-dev-x', 8.0)\n"
                 "cfg.set_property('std-dev-y', 8.0)\n"
                 "f.update()\n"
                 "layer.merge_filter(f)"),
        ("text", "205 operations, with their properties, are in the GEGL "
                 "reference. Colour tools are methods, e.g. "
                 "`layer.brightness_contrast(0.1, 0.2)`."),
    ]},
    {"title": "Any PDB procedure", "weight": 0.15, "blocks": [
        ("code", "pdb = Gimp.get_pdb()\n"
                 "proc = pdb.lookup_procedure(\n"
                 "    'gimp-drawable-desaturate')\n"
                 "cfg = proc.create_config()\n"
                 "prop = cfg.set_property\n"
                 "prop('drawable', layer)\n"
                 "prop('desaturate-mode',\n"
                 "    Gimp.DesaturateMode.LUMINANCE)\n"
                 "result = proc.run(cfg)\n"
                 "ok = result.index(0) == \\\n"
                 "    Gimp.PDBStatusType.SUCCESS"),
        ("text", "Lists of drawables: "
                 "`cfg.set_core_object_array('drawables', [l])`."),
    ]},
    {"title": "Load, export, free", "weight": 0.1, "blocks": [
        ("code", "RUN = Gimp.RunMode.NONINTERACTIVE\n"
                 "f = Gio.File.new_for_path('a.png')\n"
                 "img = Gimp.file_load(RUN, f)\n"
                 "img.scale(320, 200)\n"
                 "img.flatten()\n"
                 "o = Gio.File.new_for_path('b.png')\n"
                 "Gimp.file_save(RUN, img, o, None)\n"
                 "img.delete()"),
        ("text", "Options such as JPEG quality: run the `file-jpeg-export` "
                 "procedure with `quality=0.85`."),
    ]},
    {"title": "Layer groups", "weight": 0.7, "blocks": [
        ("code", "g = Gimp.GroupLayer.new(img, 'G')\n"
                 "img.insert_layer(g, None, 0)\n"
                 "img.reorder_item(layer, g, 0)"),
    ]},
]}

REPOSITORY = {"title": "The gimp-scripts repository", "chapters": [
    {"title": "What it is", "weight": 0, "blocks": [
        ("text", "Images written as code: a project returns a layered "
                 "`Gimp.Image`, painted with layers, paths, gradients, "
                 "selections and GEGL filters, and GIMP exports it to 49 "
                 "formats and its own `xcf`. "
                 "github.com/aljazmc/gimp-scripts"),
    ]},
    {"title": "Quick start", "weight": 0.1, "blocks": [
        ("code", "git clone https://github.com/\\\n"
                 "  aljazmc/gimp-scripts.git\n"
                 "cd gimp-scripts\n"
                 "./project.sh \\\n"
                 "  cyberpunk-butterfly00 png"),
        ("text", "The image is written to "
                 "`build/cyberpunk-butterfly00.png`."),
    ]},
    {"title": "Requirements", "weight": 0.3, "blocks": [
        ("bullets", [
            "GIMP 3.0 or 3.2, not 2: `gimp-console-3.0` on the `PATH`, or "
            "another name in `GIMP`, e.g. `GIMP=gimp-console-3.2`.",
            "For `avif` and `heif` on Debian and Ubuntu: "
            "`libheif-plugin-aomenc`, `libheif-plugin-x265`.",
            "Or only Docker: the image `aljazmc/gimp-debian:3.0.4`.",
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
            ("clean", "remove `build/` and `xcf/`"),
        ]),
        ("text", "Each is an argument list of `./project.sh`, which runs "
                 "from any directory. Outputs go to `build/P.FMT`, `xcf` "
                 "to `xcf/P.xcf`. Existing outputs are skipped: clean them "
                 "to rebuild."),
    ]},
    {"title": "Formats", "weight": 0.4, "blocks": [
        ("terms", [
            ("Images", "`png` `jpg` `webp` `avif` `heif` `jxl` `qoi` `gif` "
                       "`bmp` `tif` `tga` `exr` `hdr` and 10 more"),
            ("Bitmaps", "`pbm` `pgm` `ppm` `pnm` `pam` `xbm` `xpm`"),
            ("Documents", "`pdf` `ps` `eps`"),
            ("Layered", "`psd` `ora` `xcf`"),
            ("Icons …", "`ico` `icns` `cur` `ani` `xmc` `gbr` `gih` `pat`"),
            ("Other", "`fli` `cel` `data` `h` `html` `txt`"),
        ]),
        ("text", "Images are flattened, except in `xcf`, `psd` and `ora`; "
                 "icons and brushes are cropped to a square of 256×256."),
    ]},
    {"title": "How it works", "weight": 0.3, "blocks": [
        ("code", "project.sh\n"
                 " └ gimp-console-3.0 -i -d -f -s -n\n"
                 "   -c --batch-interpreter=\n"
                 "   python-fu-eval -b - --quit\n"
                 "   < scripts/exportFMT.py\n"
                 "    └ common.py load_project()\n"
                 "       └ P/name.py: name()\n"
                 "          └ file-FMT-export"),
        ("text", "`PROJECT` and `PYTHONPATH=scripts` reach the batch code "
                 "through the environment."),
    ]},
    {"title": "A project", "weight": 0.5, "blocks": [
        ("text", "A folder `scripts/<theme>-<name>/` with `<name>.py`, "
                 "whose `<name>()` returns a `Gimp.Image`. "
                 "`./project.sh new example-shape00` starts one that "
                 "builds right away."),
    ]},
    {"title": "Troubleshooting", "weight": 0.7, "blocks": [
        ("terms", [
            ("Skipping …", "the output exists: clean it first"),
            ("'NoneType' … create_config", "no export procedure: the "
                                           "encoder is missing"),
            ("all takes minutes", "every format starts GIMP anew, about "
                                  "four seconds"),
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
    {"title": "One subject, three tools", "weight": 0.9, "blocks": [
        ("text", "The butterfly is also an SVG drawing in inkscape-scripts "
                 "and an animated 3D scene in blender-scripts, with the "
                 "same coordinates: paths are stroked onto layers here, "
                 "and the glow is a blurred copy underneath."),
    ]},
]}

DOCUMENT = {
    "title": "GIMP headless reference",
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

DESIGN = {"accent": "#6b5a3a",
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
