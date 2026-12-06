"""Inkscape without a window: its command line and actions, what to watch
out for, the inkex API and the inkscape-scripts repository, from the
Inkscape 1.4 documentation in ~/Projects/zzz/docs/inkscape and the README
of github.com/aljazmc/inkscape-scripts. The typesetting keeps what fits
into one page, the most important first."""
from pathlib import Path

SOFTWARE = {
    "name": "Inkscape",
    "version": "1.4",
    "author": "Aljaž Mlinarič",
    "repository": "https://github.com/aljazmc/inkscape-scripts",
    # the folder of the scripts that make this card: this content and the
    # design in onepage.py
    "source": "https://github.com/aljazmc/libreoffice-scripts/tree/main/"
              f"scripts/{Path(__file__).parent.name}",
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
