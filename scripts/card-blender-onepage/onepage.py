"""Headless card of Blender, one page."""
import datetime
import os
import re
import xml.etree.ElementTree as ET

# --- content ------------------------------------------------------------------

# Blender without a window: how to run it, what to watch out for, its
# Python API and the blender-scripts repository, from the Blender 5.2.3 LTS
# documentation in ~/Projects/zzz/docs/blender and the README of
# github.com/aljazmc/blender-scripts. The typesetting keeps what fits into
# one page, the most important first.

SOFTWARE = {
    "name": "Blender",
    "version": "5.2.3 LTS",
    "author": "Aljaž Mlinarič",
    "repository": "https://github.com/aljazmc/blender-scripts",
    "github": "aljazmc",
}

RUNNING = {"title": "Running Blender headless", "chapters": [
    {"title": "Background mode", "weight": 0, "blocks": [
        ("text", "Blender brings its own Python: the system `python3` "
                 "cannot import `bpy`. `-b` runs without a window, `-P` "
                 "runs a script, and Blender applies its options in the "
                 "order they are given."),
        ("code", "blender -b -P build.py\n"
                 "blender -b scene.blend -P edit.py\n"
                 "blender -b --factory-startup \\\n"
                 "    -P build.py\n"
                 "blender -b --python-expr \\\n"
                 "'import sys; print(sys.version)'"),
        ("text", "`--factory-startup` ignores the preferences and add-ons "
                 "of the user, so a run is the same on every machine."),
    ]},
    {"title": "Arguments for the script", "weight": 0.3, "blocks": [
        ("text", "Blender stops reading options at `--`; what follows is "
                 "left in `sys.argv` for the script."),
        ("code", "blender -b -P x.py -- --out a.png\n"
                 "import sys\n"
                 "i = sys.argv.index('--') + 1\n"
                 "args = sys.argv[i:]"),
    ]},
    {"title": "Render without Python", "weight": 0.2, "blocks": [
        ("code", "blender -b scene.blend -f 1\n"
                 "blender -b scene.blend -E CYCLES \\\n"
                 "  -o //frames/f_#### -F PNG \\\n"
                 "  -s 1 -e 48 -a"),
        ("text", "Options act in order: give `-f` or `-a` last, after the "
                 "output, the format and the engine."),
        ("terms", [
            ("-f N", "render frame N and save it; `1,5` and `2..8` too"),
            ("-a", "render the animation, `-s`/`-e`/`-j` start, end, step"),
            ("-o PATH", "output: `#` are frame digits, `//` the folder "
                        "of the .blend"),
            ("-F FMT", "`PNG`, `JPEG`, `OPEN_EXR`, `FFMPEG` …"),
            ("-E ENG", "`BLENDER_EEVEE`, `CYCLES`, `BLENDER_WORKBENCH`"),
            ("-S NAME", "the scene to render"),
            ("-t N", "threads, `0` for all cores"),
        ]),
        ("code", "blender -b s.blend -f 20 \\\n"
                 "  -- --cycles-device OPTIX"),
    ]},
    {"title": "Exit codes for CI", "weight": 0.1, "blocks": [
        ("text", "An exception in the script does not change Blender's "
                 "exit status: it prints the traceback and exits with 0. "
                 "`--python-exit-code 1` makes a failing script fail the "
                 "build."),
        ("code", "blender -b --factory-startup \\\n"
                 "  --python-exit-code 1 -P x.py"),
    ]},
    {"title": "No screen, no GPU", "weight": 0.4, "blocks": [
        ("text", "EEVEE needs OpenGL through EGL even without a display: "
                 "on Debian and Ubuntu install `libegl1` and "
                 "`libgl1-mesa-dri`, which renders in software. Without "
                 "them every render aborts with `Couldn't open "
                 "libEGL.so.1`, while exports to 3D formats still work."),
        ("text", "Without a GPU a 1920×1080 EEVEE frame takes about 40 s "
                 "on four cores: check a still before a video."),
    ]},
    {"title": "In Docker", "weight": 0.6, "blocks": [
        ("code", "docker run --rm \\\n"
                 "  --user \"$(id -u):$(id -g)\" \\\n"
                 "  -v \"$PWD:/repo\" -w /repo \\\n"
                 "  aljazmc/blender-debian \\\n"
                 "  blender -b -P build.py"),
    ]},
    {"title": "Modules for Blender's Python", "weight": 0.8, "blocks": [
        ("code", "/opt/blender/5.2/python/bin/\\\n"
                 "python3.13 -m pip install --user X"),
        ("text", "Blender from blender.org brings NumPy; a distribution's "
                 "Blender takes it from the system Python."),
    ]},
    {"title": "More options", "weight": 0.9, "blocks": [
        ("terms", [
            ("--log \"render,cycles\"", "log the categories that match"),
            ("--addons a,b", "enable add-ons for this run"),
            ("--python-text T", "run the text block T of the .blend"),
            ("-Y", "never run the scripts stored in a .blend"),
        ]),
    ]},
    {"title": "Which Blender", "weight": 0.95, "blocks": [
        ("text", "`blender --version` prints the version and the build; "
                 "a script reads `bpy.app.version`, e.g. `(5, 2, 3)`."),
    ]},
]}

PRACTICES = {"title": "Headless pitfalls and good practices", "chapters": [
    {"title": "Operators need a context", "weight": 0, "blocks": [
        ("text", "`poll() failed, context is incorrect`: in `-b` there is "
                 "no 3D view and no selection. Use the data API, or give "
                 "the operator its context:"),
        ("code", "with bpy.context.temp_override(\n"
                 "        active_object=ob,\n"
                 "        selected_objects=[ob]):\n"
                 "    bpy.ops.object.shade_smooth()"),
    ]},
    {"title": "bpy.data, not bpy.ops", "weight": 0.1, "blocks": [
        ("text", "Every `bpy.ops` call updates the whole scene; creating "
                 "data directly is about 350× faster in a loop."),
        ("code", "me = bpy.data.meshes.new('M')\n"
                 "me.from_pydata(verts, [], faces)\n"
                 "ob = bpy.data.objects.new('O', me)\n"
                 "coll = bpy.context.collection\n"
                 "coll.objects.link(ob)"),
    ]},
    {"title": "Names change, references do not", "weight": 0.2, "blocks": [
        ("text", "Names are unique per type: a second `Box` becomes "
                 "`Box.001`. Keep the object `new()` returns. After "
                 "removing data, undo or loading a file, look it up again: "
                 "an old reference raises `ReferenceError`."),
    ]},
    {"title": "Copies share their data", "weight": 0.4, "blocks": [
        ("text", "`ob.copy()` shares `ob.data`: editing one mesh changes "
                 "both. Copy the data too when they must differ:"),
        ("code", "twin = ob.copy()\n"
                 "twin.data = ob.data.copy()"),
    ]},
    {"title": "Users, orphans, fake users", "weight": 0.5, "blocks": [
        ("text", "Data without users is not saved, and `objects.remove()` "
                 "leaves the mesh and materials behind: purge the orphans. "
                 "`use_fake_user` keeps an asset without users."),
        ("code", "bpy.data.objects.remove(ob)\n"
                 "bpy.data.orphans_purge(\n"
                 "    do_recursive=True)"),
    ]},
    {"title": "Colours", "weight": 0.9, "blocks": [
        ("text", "Colours are scene-linear RGBA floats, not sRGB."),
    ]},
    {"title": "Evaluate before you read", "weight": 0.3, "blocks": [
        ("terms", [
            ("scene.frame_set(N)", "evaluates the animation; setting "
                                   "`frame_current` does not"),
            ("view_layer.update()", "before reading `matrix_world` after "
                                    "a change"),
            ("ob.evaluated_get(dg)", "the mesh with its modifiers; "
                                     "`ob.data` is the base mesh"),
        ]),
        ("code", "dg = bpy.context\\\n"
                 "    .evaluated_depsgraph_get()\n"
                 "ev = ob.evaluated_get(dg)\n"
                 "me = ev.to_mesh()\n"
                 "ev.to_mesh_clear()  # when done"),
    ]},
    {"title": "Paths, units and angles", "weight": 0.6, "blocks": [
        ("bullets", [
            "`//` is the folder of the saved .blend; an unsaved file has "
            "none. Use absolute paths in batch jobs, or "
            "`bpy.path.abspath()`.",
            "Lengths are metres; angles are radians: "
            "`math.radians(45)`.",
        ]),
    ]},
    {"title": "Big meshes with NumPy", "weight": 0.7, "blocks": [
        ("text", "`me.vertices.foreach_get('co', a)` and `foreach_set` "
                 "with a NumPy float32 array of 3 × N values move all "
                 "vertices at once, about ten times faster than a loop; "
                 "call `me.update()` after a set."),
    ]},
    {"title": "Broken by 4.x and 5.x", "weight": 0.45, "blocks": [
        ("bullets", [
            "Actions are layered: `action.fcurves` is gone, use the "
            "channelbag of `bpy_extras.anim_utils`.",
            "Geometry Nodes inputs: `getattr(mod.properties.inputs, "
            "'Socket_0').value`, not `mod['Socket_0']`.",
            "EEVEE is `BLENDER_EEVEE` again, not `BLENDER_EEVEE_NEXT`.",
            "OBJ, PLY, STL: `bpy.ops.wm.obj_export` and friends.",
            "`Material.use_nodes` is deprecated: materials always have "
            "a node tree.",
            "Principled BSDF: `Emission Color`, `Coat Weight`, "
            "`Specular IOR Level` …",
        ]),
    ]},
]}

API = {"title": "Headless API: bpy", "chapters": [
    {"title": "The modules", "weight": 0, "blocks": [
        ("terms", [
            ("bpy.data", "every data-block of the file: `objects`, "
                         "`meshes`, `materials` …; `.new()`, `.remove()`"),
            ("bpy.context", "the current state: `scene`, `view_layer`, "
                            "`active_object`, `collection`"),
            ("bpy.ops", "operators, the actions of menus and buttons"),
            ("bpy.types", "the classes: subclass `Operator`, `Panel`, "
                          "`PropertyGroup`"),
            ("bpy.app", "version, `handlers`, `timers`"),
            ("mathutils", "`Vector`, `Matrix`, `Euler`, `Quaternion`, "
                          "`BVHTree`, `KDTree`"),
        ]),
    ]},
    {"title": "An empty scene", "weight": 0.1, "blocks": [
        ("code", "import bpy\n"
                 "bpy.ops.wm.read_factory_settings(\n"
                 "    use_empty=True)\n"
                 "scene = bpy.context.scene"),
    ]},
    {"title": "Objects and transforms", "weight": 0.2, "blocks": [
        ("text", "An object holds the transform, modifiers and "
                 "constraints, and points to its data: a mesh, curve, "
                 "light or camera, which objects can share."),
        ("code", "from math import radians\n"
                 "from mathutils import Vector\n"
                 "ob.location = (0, 2, 1)\n"
                 "ob.rotation_euler.z = radians(45)\n"
                 "ob.scale = (1, 1, 0.5)\n"
                 "corner = Vector((1, 1, 1))\n"
                 "world = ob.matrix_world @ corner"),
    ]},
    {"title": "Materials", "weight": 0.3, "blocks": [
        ("code", "mat = bpy.data.materials.new('M')\n"
                 "nodes = mat.node_tree.nodes\n"
                 "bsdf = nodes['Principled BSDF']\n"
                 "c = bsdf.inputs['Base Color']\n"
                 "c.default_value = (.8, .1, .1, 1)\n"
                 "ob.data.materials.append(mat)"),
    ]},
    {"title": "Selection without a UI", "weight": 0.8, "blocks": [
        ("text", "`ob.select_set(True)`; "
                 "`view_layer.objects.active = ob`."),
    ]},
    {"title": "Modifiers and bmesh", "weight": 0.4, "blocks": [
        ("code", "mod = ob.modifiers.new('Bevel',\n"
                 "                       'BEVEL')\n"
                 "mod.width, mod.segments = 0.1, 3\n"
                 "import bmesh\n"
                 "bm = bmesh.new()\n"
                 "bm.from_mesh(ob.data)\n"
                 "bmesh.ops.subdivide_edges(bm,\n"
                 "    edges=bm.edges[:], cuts=4)\n"
                 "bm.to_mesh(ob.data)\n"
                 "bm.free()"),
    ]},
    {"title": "Keyframes", "weight": 0.35, "blocks": [
        ("code", "ob.location.z = 3\n"
                 "ob.keyframe_insert('location',\n"
                 "    index=2, frame=12)"),
        ("text", "The F-curves are in the channelbag of the action's slot "
                 "(see 2)."),
    ]},
    {"title": "Render", "weight": 0.2, "blocks": [
        ("code", "r = scene.render\n"
                 "r.engine = 'BLENDER_EEVEE'\n"
                 "r.resolution_x = 1920\n"
                 "r.resolution_y = 1080\n"
                 "img = r.image_settings\n"
                 "img.file_format = 'PNG'\n"
                 "r.filepath = '/tmp/out.png'\n"
                 "bpy.ops.render.render(\n"
                 "    write_still=True)"),
    ]},
    {"title": "Save, export, append", "weight": 0.3, "blocks": [
        ("code", "bpy.ops.wm.save_as_mainfile(\n"
                 "    filepath=path, copy=True)\n"
                 "bpy.ops.wm.obj_export(filepath=p)\n"
                 "bpy.ops.export_scene.gltf(\n"
                 "    filepath=p,\n"
                 "    export_format='GLB')\n"
                 "lib = bpy.data.libraries\n"
                 "with lib.load(path) as (src, dst):\n"
                 "    dst.materials = ['Marble']"),
    ]},
    {"title": "Handlers and timers", "weight": 0.7, "blocks": [
        ("text", "Handlers such as `frame_change_post` run in `-b` too; "
                 "timers need the event loop."),
    ]},
]}

REPOSITORY = {"title": "The blender-scripts repository", "chapters": [
    {"title": "What it is", "weight": 0, "blocks": [
        ("text", "Animated 3D scenes written as code: Python scripts build "
                 "every object, material, light, camera and keyframe "
                 "through `bpy`, and `project.sh` renders and exports them "
                 "to 32 formats. github.com/aljazmc/blender-scripts"),
    ]},
    {"title": "Quick start", "weight": 0.1, "blocks": [
        ("code", "git clone https://github.com/\\\n"
                 "  aljazmc/blender-scripts.git\n"
                 "cd blender-scripts\n"
                 "./project.sh \\\n"
                 "  cyberpunk-butterfly00 mp4"),
        ("text", "The video is written to "
                 "`build/cyberpunk-butterfly00.mp4`."),
    ]},
    {"title": "Requirements", "weight": 0.3, "blocks": [
        ("bullets", [
            "Blender, any 5.2 release, as `blender` on the `PATH`; the "
            "scenes use EEVEE.",
            "NumPy for `fbx`, `glb` and `gltf` (in Blender from "
            "blender.org).",
            "FFmpeg for `gif`, `webp` and `avif`, checked on every run.",
            "Or only Docker: the image `aljazmc/blender-debian`.",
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
            ("clean", "remove `build/` and `blend/`"),
        ]),
        ("text", "Each is an argument list of `./project.sh`. Outputs go "
                 "to `build/P.FMT`, a `blend` to `blend/P.blend`; existing "
                 "outputs are skipped, so clean them to rebuild."),
    ]},
    {"title": "Formats", "weight": 0.4, "blocks": [
        ("terms", [
            ("Stills", "`png` `png100` `jpg` `webp` `avif` `bmp` `tif` "
                       "`tga` `jp2` `exr` `hdr` `dpx` `cin` `rgb`"),
            ("Videos", "`mp4` `mkv` `webm` `mov` `avi` `ogv` `flv` `mpg` "
                       "`vob` `dv` `gif`"),
            ("3D", "`glb` `gltf` `fbx` `obj` `ply` `stl`, and `blend`"),
        ]),
        ("text", "Stills are one 1920×1080 frame, videos the whole "
                 "animation; `glb` and `gltf` bake the colours so any "
                 "glTF viewer shows them."),
    ]},
    {"title": "Previews", "weight": 0.6, "blocks": [
        ("code", "PREVIEW=1 ./project.sh \\\n"
                 "  cyberpunk-butterfly00 mp4"),
        ("text", "Half the resolution and every fourth frame, written to "
                 "`build/preview/`."),
    ]},
    {"title": "How it works", "weight": 0.3, "blocks": [
        ("code", "project.sh\n"
                 " └ blender -b --python-exit-code 1\n"
                 "     -P scripts/exportFMT.py -- P\n"
                 "    └ common.py load_project()\n"
                 "       └ P/name.py: name()\n"
                 "          └ render or exporter"),
    ]},
    {"title": "A project", "weight": 0.5, "blocks": [
        ("text", "A folder `scripts/<theme>-<name>/` with `<name>.py`, "
                 "whose `<name>()` builds the whole scene in the empty "
                 "startup file. `./project.sh new example-shape00` starts "
                 "one that builds right away; an optional "
                 "`gltf_ready(scene)` prepares it for glTF."),
    ]},
    {"title": "Troubleshooting", "weight": 0.7, "blocks": [
        ("terms", [
            ("Skipping …", "the output exists: clean it first"),
            ("libEGL.so.1", "install `libegl1` and `libgl1-mesa-dri`"),
            ("No module 'numpy'", "install `python3-numpy` or use "
                                  "blender.org's Blender"),
            ("enum not found", "Blender older than 5.2"),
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
    {"title": "Gallery", "weight": 0.9, "blocks": [
        ("text", "`cyberpunk-butterfly01` to `09` fly the same flight, "
                 "each with one effect of its own."),
    ]},
]}

DOCUMENT = {
    "title": "Blender headless reference",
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

DESIGN = {"accent": "#b4520a",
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
