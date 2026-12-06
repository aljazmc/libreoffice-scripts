"""Blender without a window: how to run it, what to watch out for, its
Python API and the blender-scripts repository, from the Blender 5.2.3 LTS
documentation in ~/Projects/zzz/docs/blender and the README of
github.com/aljazmc/blender-scripts. The typesetting keeps what fits into
one page, the most important first."""
from pathlib import Path

SOFTWARE = {
    "name": "Blender",
    "version": "5.2.3 LTS",
    "author": "Aljaž Mlinarič",
    "repository": "https://github.com/aljazmc/blender-scripts",
    # the folder of the scripts that make this card: this content and the
    # design in onepage.py
    "source": "https://github.com/aljazmc/libreoffice-scripts/tree/main/"
              f"scripts/{Path(__file__).parent.name}",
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
