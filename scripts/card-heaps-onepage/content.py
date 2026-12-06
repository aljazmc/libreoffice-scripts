"""Heaps without a display: building and running on HashLink headless,
what goes wrong, the engine's API in short, and tested recipes, from the
Heaps 2.1.0 documentation in ~/Projects/zzz/docs/heaps, tested in the
aljazmc/heaps-buildforlinux image. The typesetting keeps what fits into
one page, the most important first."""
from pathlib import Path

SOFTWARE = {
    "name": "Heaps",
    "version": "2.1.0",
    "author": "Aljaž Mlinarič",
    # the folder of the scripts that make this card: this content and the
    # design in onepage.py
    "source": "https://github.com/aljazmc/libreoffice-scripts/tree/main/"
              f"scripts/{Path(__file__).parent.name}",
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
