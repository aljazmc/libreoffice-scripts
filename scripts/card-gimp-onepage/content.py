"""GIMP without a window: batch mode, what to watch out for, its Python
API and the gimp-scripts repository, from the GIMP 3.0.4 documentation in
~/Projects/zzz/docs/gimp and the README of github.com/aljazmc/gimp-scripts.
The typesetting keeps what fits into one page, the most important
first."""
from pathlib import Path

SOFTWARE = {
    "name": "GIMP",
    "version": "3.0.4",
    "author": "Aljaž Mlinarič",
    "repository": "https://github.com/aljazmc/gimp-scripts",
    # the folder of the scripts that make this card: this content and the
    # design in onepage.py
    "source": "https://github.com/aljazmc/libreoffice-scripts/tree/main/"
              f"scripts/{Path(__file__).parent.name}",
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
