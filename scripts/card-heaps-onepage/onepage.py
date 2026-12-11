"""Headless card of Heaps, one page."""
import datetime
import os
import re
import xml.etree.ElementTree as ET

# --- content ------------------------------------------------------------------

# Heaps without a display: building and running on HashLink headless,
# what goes wrong, the engine's API in short, and tested recipes, from the
# Heaps 2.1.0 documentation in ~/Projects/zzz/docs/heaps, tested in the
# aljazmc/heaps-buildforlinux image. The typesetting keeps what fits into
# one page, the most important first.

SOFTWARE = {
    "name": "Heaps",
    "version": "2.1.0",
    "author": "Aljaž Mlinarič",
    "github": "aljazmc",
}


def code(*lines):
    return ("code", "\n".join(lines))


RUNNING = {"title": "Running Heaps headless", "chapters": [
    {"title": "Build and run", "weight": 0, "blocks": [
        code("# common.hxml",
             "-cp src",
             "-lib format",
             "-lib heaps",
             "-lib hlsdl",
             "-lib hlopenal",
             "# compile.hxml",
             "common.hxml",
             "-hl bin/game.hl",
             "-main Main"),
        code("haxe compile.hxml",
             "SDL_VIDEODRIVER=offscreen \\",
             "  hl bin/game.hl"),
        ("text", "`offscreen` gives SDL an OpenGL context through EGL, "
                 "here Mesa llvmpipe, with no window. Without it, or "
                 "with `dummy`: \"Failed to create window\", exit 1. "
                 "A second `-hl` or `-main` after a full hxml is "
                 "\"Multiple targets\": keep the libraries in "
                 "`common.hxml`."),
    ]},
    {"title": "The image", "weight": 0.05, "blocks": [
        code("docker run --rm \\",
             "  -v \"$PWD:/home/heaps\" \\",
             "  aljazmc/heaps-buildforlinux \\",
             "  'haxe compile.hxml'"),
        ("text", "The entrypoint installs format, heaps, hlsdl, "
                 "hlopenal and utest into `./haxelib` on first use, "
                 "then runs the command given as one string. "
                 "Mount the project as `/home/heaps`. Where they are "
                 "missing it writes `compile.hxml` (without "
                 "`hlopenal`), `src/Main.hx` and `res/`: for another "
                 "layout pass `--entrypoint bash`."),
    ]},
    {"title": "Sound needs hlopenal", "weight": 0.05, "blocks": [
        ("text", "Without `-lib hlopenal` a HashLink build is silent: "
                 "Heaps falls back to an emulator with no output, "
                 "`play()` still returns channels, and nothing reports "
                 "an error. Headless, OpenAL logs \"Failed to open "
                 "playback device\" and goes on; `ALSOFT_DRIVERS=null` "
                 "is quiet."),
    ]},
    {"title": "Other targets", "weight": 0.1, "blocks": [
        ("terms", [
            ("-js game.js", "WebGL; drop hlsdl and hlopenal"),
            ("-hl out/main.c", "HL/C: a native binary via gcc"),
            ("-lib hldx", "DirectX on Windows instead of SDL"),
        ]),
        ("text", "The browser page needs `<canvas id=\"webgl\">` and "
                 "an http server; the app starts after `load`."),
    ]},
    {"title": "Frames run unthrottled", "weight": 0.1, "blocks": [
        ("text", "Offscreen there is no vsync: `hxd.Timer.dt` was "
                 "0.00013 s, thousands of frames a second. Tests "
                 "should count frames, and movement must use "
                 "`speed * dt`."),
    ]},
    {"title": "Exit status", "weight": 0.15, "blocks": [
        ("text", "`Sys.exit(n)` from `update`; an uncaught exception "
                 "exits 1 with its stack on stdout. A game never "
                 "quits by itself: wrap test runs in `timeout`."),
    ]},
    {"title": "One-file bundle", "weight": 0.2, "blocks": [
        code("bundle bin/game.hl",
             "makesh dist/game game \\",
             "  dist/game.sh"),
        ("text", "Two commands of the image. `bundle` gathers `hl`, "
                 "`libhl.so`, the `.hdll` files and the system "
                 "libraries with a launcher in `dist/game/`; `makesh` "
                 "packs that into one 4 MB script. It unpacks into a "
                 "temporary folder, runs the game and returns its "
                 "exit status."),
    ]},
    {"title": "Browser screenshots", "weight": 0.25, "blocks": [
        ("text", "Headless Firefox leaves WebGL out of screenshots and "
                 "takes them at `load`, before Heaps starts. Render "
                 "into a texture, put the pixels on a 2D canvas, show "
                 "it as an `<img>`, and hold the page's `load` with a "
                 "slow image."),
    ]},
    {"title": "Window size", "weight": 0.3, "blocks": [
        ("text", "Offscreen the window is 800×600. "
                 "`hxd.Window.getInstance().resize(1280, 720)` in "
                 "`init` changed it, and `onResize()` ran."),
    ]},
]}

PRACTICES = {"title": "Pitfalls and good practices", "chapters": [
    {"title": "The screen cannot be read", "weight": 0, "blocks": [
        ("text", "`captureRenderBuffer` threw \"Can't capture main "
                 "render buffer in GL\". Render the scenes into a "
                 "texture and read that; see the recipe."),
    ]},
    {"title": "Colours with alpha", "weight": 0.05, "blocks": [
        ("text", "`Vector4.setColor(c)` reads alpha from the top "
                 "byte: `0xFF7A3D` is fully transparent and breaks the "
                 "material, white on HL, black on WebGL. Write "
                 "`0xFFFF7A3D`. `Tile.fromColor(0xFF7A3D)` is fine: it "
                 "captured as FFFF7A3D."),
    ]},
    {"title": "h2d.Flow in 2.1.0", "weight": 0.05, "blocks": [
        ("text", "haxelib heaps 2.1.0 has debug code in "
                 "`Flow.reflow()`: anything using `h2d.Flow` fails "
                 "with \"Unknown identifier : dom\". Add `-lib domkit`."),
    ]},
    {"title": "HL/C builds", "weight": 0.1, "blocks": [
        ("text", "At `-O2` without `-fno-strict-aliasing` the binary "
                 "runs but draws a blank frame. Link `-luv`, or "
                 "\"undefined reference to uv_default_loop\". Ship "
                 "`libhl.so` and the `.hdll` files with it."),
    ]},
    {"title": "3D needs normals", "weight": 0.1, "blocks": [
        ("text", "Lighting needs `prim.addNormals()`, after "
                 "`unindex()` for hard edges. Heaps is Z-up, angles "
                 "in radians. Since 2.0 `h3d.Vector` has 3 "
                 "components; colours are `Vector4`."),
    ]},
    {"title": "Resources", "weight": 0.15, "blocks": [
        ("text", "`hxd.Res` needs a `res/` folder at compile time, "
                 "even an empty one, or `-D resourcesPath=…`: without "
                 "it the build fails with \"Resource directory not "
                 "found in classpath 'res'\". `Pixels.toPNG()` does "
                 "not work on JS."),
    ]},
    {"title": "Good habits", "weight": 0.2, "blocks": [
        ("bullets", [
            "`material.shadows = false` where none are needed",
            "`TileGroup`, `SpriteBatch`, `MeshBatch` for many objects",
            "`dispose()` textures and primitives made at run time",
            "the last constructor argument is the parent; "
            "`remove()` detaches",
        ]),
    ]},
    {"title": "Sound files", "weight": 0.1, "blocks": [
        ("terms", [
            ("WAV", "8 or 16-bit PCM; a 24-bit file failed: \"only "
                    "PCM (uncompressed) WAV files are supported\""),
            ("Ogg", "Vorbis only, not Opus"),
            ("MP3", "left out on HashLink without "
                    "`-D heaps_enable_hl_mp3`, with no error"),
            ("FLAC, MIDI", "not at all: render them with FluidSynth"),
            ("x.ogg and x.wav", "only the Ogg is in `hxd.Res`"),
        ]),
        ("text", "OpenAL places only mono sounds in 3D."),
    ]},
    {"title": "Art from Inkscape", "weight": 0.15, "blocks": [
        ("text", "An `.svg` in `res/` fails the build: Heaps converts "
                 "it with `msdfgen.exe`, exit 127. Keep sources out of "
                 "`res/`, or write `{\"fs.convert\": {\"svg\": "
                 "\"remove\"}}` to `res/props.json`. TTF fonts work "
                 "only on JS: use BMFont `.fnt`."),
    ]},
    {"title": "Saves", "weight": 0.15, "blocks": [
        ("text", "`hxd.Save` writes `<name>.sav` into the working "
                 "folder, and a `makesh` bundle runs in a temporary "
                 "one, deleted on exit. Save under "
                 "`~/.local/share/<game>/`."),
    ]},
    {"title": "Models from Blender", "weight": 0.2, "blocks": [
        ("bullets", [
            "export FBX with `axis_up='Z'`, `axis_forward='Y'`: "
            "Heaps does not turn a Y-up scene",
            "`bake_anim_simplify_factor=0`, or \"null * 0.5\"",
            "apply shape keys; join meshes that share an armature",
            "give fully smooth meshes custom normals",
        ]),
        ("text", "FBX converts at compile time: its errors are build "
                 "errors."),
    ]},
    {"title": "Atlas tiles bleed", "weight": 0.3, "blocks": [
        ("text", "Leave 2 px or more between sprites of an atlas. For "
                 "pixel art set `bitmap.smooth = false` and keep "
                 "positions whole."),
    ]},
]}

API = {"title": "The engine in short", "chapters": [
    {"title": "An app", "weight": 0, "blocks": [
        code("class Main extends hxd.App {",
             "  override function init() {",
             "    var t = new h2d.Text(",
             "      hxd.res.DefaultFont.get(),",
             "      s2d);",
             "    t.text = \"Heaps\";",
             "  }",
             "  override function update(",
             "      dt:Float) {}",
             "  static function main()",
             "    new Main();",
             "}"),
        ("text", "`init()` once the engine is ready, then every "
                 "frame `update(dt)` and rendering: `s3d` first, "
                 "`s2d` on top."),
    ]},
    {"title": "Packages", "weight": 0.05, "blocks": [
        ("terms", [
            ("h2d", "2D: Bitmap, Text, Graphics, Anim, Interactive, "
                    "Flow, Camera, filters"),
            ("h3d", "3D: Mesh, prim.*, mat.*, lights, Camera, "
                    "particles, skinning, colliders"),
            ("hxd", "system: App, Window, Key, Res, Pixels, snd, "
                    "Timer"),
            ("hxsl", "shaders in Haxe syntax"),
        ]),
    ]},
    {"title": "2D", "weight": 0.1, "blocks": [
        ("terms", [
            ("Tile.fromColor(c, w, h)", "a coloured tile"),
            ("new h2d.Bitmap(tile, p)", "draw a tile"),
            ("h2d.Graphics", "`beginFill`, `drawRect`, "
                             "`drawCircle`"),
            ("h2d.Anim(frames, fps, p)", "a frame animation"),
            ("obj.x, .rotation", "also `.alpha`, `setScale`"),
            ("obj.filter", "`new h2d.filter.Blur(4)`"),
        ]),
    ]},
    {"title": "Input", "weight": 0.2, "blocks": [
        ("terms", [
            ("hxd.Key.isDown(k)", "held; `isPressed` this frame"),
            ("h2d.Interactive(w, h, p)", "`.onClick`, `.onOver`"),
            ("s2d.mouseX", "and `mouseY`"),
            ("h3d.scene.Interactive", "`(mesh.getCollider(), s3d)`"),
        ]),
    ]},
    {"title": "3D", "weight": 0.15, "blocks": [
        code("var p = new h3d.prim.Cube(",
             "  1, 1, 1, true);",
             "p.unindex(); p.addNormals();",
             "var m = new h3d.scene.Mesh(",
             "  p, s3d);",
             "m.material.color",
             "  .setColor(0xFFFF7A3D);",
             "new h3d.scene.fwd.DirLight(",
             "  new h3d.Vector(1, 2, -3), s3d);",
             "s3d.camera.pos.set(4, 4, 3);"),
    ]},
    {"title": "Resources", "weight": 0.25, "blocks": [
        code("hxd.Res.initEmbed();  // in main",
             "hxd.Res.hero.toTile();",
             "hxd.Res.music.play(true);",
             "hxd.Res.level.entry.getText();"),
        ("text", "Files under `res/` become typed fields."),
    ]},
    {"title": "Sound", "weight": 0.3, "blocks": [
        ("terms", [
            ("Res.sfx.play()", "a `Channel`; `play(true)` loops"),
            ("ch.volume", "0–1; `fadeTo(v, s)`, `stop()`"),
            ("Manager.get()", "`masterVolume`, `listener`"),
            ("listener.syncCamera(c)", "each frame, for 3D sound"),
        ]),
    ]},
    {"title": "Time and window", "weight": 0.3, "blocks": [
        ("terms", [
            ("hxd.Timer.dt", "seconds since the last frame"),
            ("Timer.frameCount", "frames so far"),
            ("Timer.wantedFPS", "60; `maxDeltaTime` 0.5 s"),
            ("window.resize(w, h)", "then `onResize()`"),
            ("window.title", "also `vsync`, `displayMode`"),
        ]),
    ]},
    {"title": "Save and load", "weight": 0.2, "blocks": [
        code("hxd.Save.save({level: 3},",
             "  \"savegame\", true);",
             "var d = hxd.Save.load({level: 1},",
             "  \"savegame\", true);"),
        ("text", "`true` adds a checksum: a damaged file loaded as "
                 "the default, level 1."),
    ]},
]}

RECIPES = {"title": "Recipes", "chapters": [
    {"title": "A screenshot", "weight": 0, "blocks": [
        code("var tex = new h3d.mat.Texture(",
             "  engine.width, engine.height,",
             "  [Target]);",
             "engine.pushTarget(tex);",
             "engine.clear(0xFF000000 |",
             "  engine.backgroundColor, 1, 0);",
             "s2d.render(engine);",
             "engine.popTarget();",
             "sys.io.File.saveBytes(\"shot.png\",",
             "  tex.capturePixels().toPNG());"),
        ("text", "Saved an 800×600 PNG. For 3D give the texture a "
                 "`depthBuffer` and render `s3d` first."),
    ]},
    {"title": "A click from a test", "weight": 0.05, "blocks": [
        code("var w = hxd.Window.getInstance();",
             "var kinds:Array<hxd.Event",
             "  .EventKind> = [EMove, EPush,",
             "  ERelease];",
             "for (k in kinds)",
             "  w.event(new hxd.Event(k, x, y));"),
        ("text", "The same path as a real mouse: `onClick` ran. "
                 "Without the typed array: \"Unknown identifier : "
                 "EPush\"."),
    ]},
    {"title": "A test run", "weight": 0.1, "blocks": [
        code("override function update(dt) {",
             "  if (++frame == 30) {",
             "    check();      // read pixels",
             "    Sys.exit(failed ? 1 : 0);",
             "  }",
             "}"),
        code("SDL_VIDEODRIVER=offscreen \\",
             "  ALSOFT_DRIVERS=null \\",
             "  timeout 60 hl bin/game.hl"),
    ]},
    {"title": "In CI", "weight": 0.2, "blocks": [
        code("docker run --rm \\",
             "  -v \"$PWD:/home/heaps\" \\",
             "  -e SDL_VIDEODRIVER=offscreen \\",
             "  -e ALSOFT_DRIVERS=null \\",
             "  aljazmc/heaps-buildforlinux \\",
             "  'haxe compile.hxml &&",
             "   timeout 60 hl bin/game.hl'"),
        ("text", "The game's exit status is the job's."),
    ]},
    {"title": "Native binary", "weight": 0.15, "blocks": [
        code("haxe common.hxml -main Main \\",
             "  -hl bin/c/main.c",
             "gcc -O2 -fno-strict-aliasing \\",
             "  -std=c11 -o bin/game \\",
             "  bin/c/main.c -Ibin/c \\",
             "  -I/usr/src/hashlink/src -lhl \\",
             "  -l:sdl.hdll -l:fmt.hdll \\",
             "  -l:ui.hdll -l:uv.hdll \\",
             "  -l:openal.hdll -luv -lm",
             "LD_LIBRARY_PATH=/usr/local/lib \\",
             "  ./bin/game"),
        ("text", "A 6 MB binary; gcc took about a minute. The "
                 "`.hdll` files are not in the linker's cache: "
                 "without the path, exit 127."),
    ]},
    {"title": "A 2D shader", "weight": 0.25, "blocks": [
        code("class Wave extends hxsl.Shader {",
             "  static var SRC = {",
             "    @:import h3d.shader.Base2d;",
             "    @param var tint : Vec3;",
             "    function fragment() {",
             "      var w = 0.5 + 0.5 *",
             "        sin(calculatedUV.x * 20.",
             "          + time);",
             "      pixelColor.rgb = mix(",
             "        pixelColor.rgb, tint, w);",
             "    }",
             "  };",
             "}",
             "bmp.addShader(new Wave());"),
        ("text", "HXSL is Haxe syntax, compiled to GLSL or HLSL and "
                 "joined with the built-in shaders."),
    ]},
    {"title": "Pause", "weight": 0.3, "blocks": [
        code("override function update(dt) {",
             "  if (Key.isPressed(Key.ESCAPE))",
             "    paused = !paused;",
             "  if (paused) return;",
             "  world.update(dt * timeScale);",
             "}"),
        ("text", "Ease `timeScale` to 0 for a soft pause, to 0.25 for "
                 "slow motion; pause on `EFocusLost` too."),
    ]},
]}

DOCUMENT = {
    "title": "Heaps headless reference",
    "quarters": [RUNNING, PRACTICES, API, RECIPES],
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

DESIGN = {"accent": "#6d3b8f",
          "font": "Lato",
          "code_font": "DejaVu Sans Mono",
          # the columns of the quarters: running, practices, API, recipes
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
