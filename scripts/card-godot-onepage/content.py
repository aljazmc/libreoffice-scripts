"""Godot without a window: headless runs, scripts and exports, what goes
wrong, the GDScript and C# API, and tested recipes, from the Godot 4.7.2
documentation in ~/Projects/zzz/docs/godot, tested with Godot 4.7.2 in the
aljazmc/godot-buildforlinux image. The typesetting keeps what fits into one
page, the most important first."""
from pathlib import Path

SOFTWARE = {
    "name": "Godot",
    "version": "4.7.2",
    "author": "Aljaž Mlinarič",
    # the folder of the scripts that make this card: this content and the
    # design in onepage.py
    "source": "https://github.com/aljazmc/libreoffice-scripts/tree/main/"
              f"scripts/{Path(__file__).parent.name}",
}


def code(*lines):
    return ("code", "\n".join(lines))


RUNNING = {"title": "Running Godot headless", "chapters": [
    {"title": "Three ways to run", "weight": 0, "blocks": [
        code("godot --headless -s tool.gd",
             "godot --headless --path game \\",
             "  --quit-after 600",
             "godot --headless --path game \\",
             "  --export-release \"Linux\" \\",
             "  out/game.x86_64"),
        ("text", "A script, a project for 600 frames, an export. "
                 "`--headless` means no window and no audio."),
    ]},
    {"title": "Options", "weight": 0.05, "blocks": [
        ("terms", [
            ("--path DIR", "the project folder"),
            ("-s FILE.gd", "run a SceneTree or MainLoop script"),
            ("--import", "import assets into `.godot/`, then quit"),
            ("--quit, --quit-after N", "after one or N frames"),
            ("--check-only -s f.gd", "parse without running"),
            ("--fixed-fps 60", "same steps whatever the speed"),
            ("--write-movie f.avi", "render frames to a video"),
            ("--verbose", "more log; `--quiet` less"),
            ("-- args", "for `OS.get_cmdline_user_args()`"),
        ]),
    ]},
    {"title": "Exit status", "weight": 0.1, "blocks": [
        ("text", "`get_tree().quit(3)` exits with 3; parse errors, a "
                 "missing preset and a script without SceneTree exit "
                 "1. A script error at **run time** prints to stderr, "
                 "stops that function, and the game runs on: still "
                 "exit 0."),
    ]},
    {"title": "In Docker", "weight": 0.1, "blocks": [
        code("docker run --rm \\",
             "  --user \"$(id -u):$(id -g)\" \\",
             "  -e HOME=/tmp \\",
             "  -v \"$PWD:/w\" -w /w \\",
             "  aljazmc/godot-buildforlinux \\",
             "  godot --headless --import"),
        ("text", "The image has the export templates; `user://` lies "
                 "under its `XDG_DATA_HOME`, `/usr/local/share`."),
    ]},
    {"title": "Paths", "weight": 0.15, "blocks": [
        ("terms", [
            ("res://", "the project; read-only in exports"),
            ("user://", "saves, settings, logs; writable"),
            ("globalize_path()", "`ProjectSettings` gives the real "
                                 "path"),
        ]),
        ("text", "Without a project `user://` is "
                 "`app_userdata/[unnamed project]`."),
    ]},
    {"title": "Headless CI", "weight": 0.2, "blocks": [
        ("bullets", [
            "`--import` once: a fresh checkout has no `.godot/`.",
            "Wrap every run in `timeout`: a game never quits by "
            "itself.",
            "grep stderr for `SCRIPT ERROR`, since the exit code "
            "stays 0.",
        ]),
    ]},
    {"title": "Headless draws nothing", "weight": 0.05, "blocks": [
        ("text", "`--headless` uses a dummy renderer and audio driver. "
                 "Logic, physics, import and export work; pixels do "
                 "not. Here a capture script:"),
        ("bullets", [
            "waited for `RenderingServer.frame_post_draw` forever: "
            "it never fires, `timeout` ended it with 124;",
            "got `null` from `get_texture().get_image()`;",
            "`--write-movie` crashed with exit 132 and left an empty "
            "file.",
        ]),
    ]},
    {"title": "Pixels without a screen", "weight": 0.1, "blocks": [
        code("xvfb-run -a -s \\",
             "  \"-screen 0 1280x720x24\" \\",
             "  godot --display-driver x11 \\",
             "  --rendering-driver opengl3 \\",
             "  --audio-driver Dummy \\",
             "  --path . -s tests/shot.gd"),
        ("text", "OpenGL on Mesa llvmpipe: the screenshot had the right "
                 "teal, the window was 1152×648, and `--write-movie` "
                 "gave MJPEG video with PCM sound. Without "
                 "`--audio-driver Dummy` every log carries "
                 "`ERR_CANT_OPEN` from ALSA."),
    ]},
]}

PRACTICES = {"title": "Pitfalls and good practices", "chapters": [
    {"title": "-s needs a SceneTree", "weight": 0, "blocks": [
        ("text", "A script run with `-s` must extend `SceneTree` or "
                 "`MainLoop`: \"Can't load the script as it doesn't "
                 "inherit from SceneTree or MainLoop\", exit 1. Work "
                 "in `_init()` and end with `quit()`. The tree runs only "
                 "after `await process_frame`: before it "
                 "`get_nodes_in_group` found nothing."),
    ]},
    {"title": "JSON numbers are floats", "weight": 0.05, "blocks": [
        ("text", "`JSON.parse_string('{\"n\": 3}')` gives `n` as 3.0, "
                 "a float: `int(d[\"n\"])` where an int is needed."),
    ]},
    {"title": "What to commit", "weight": 0.05, "blocks": [
        ("text", "Not `.godot/`, the import cache. Do commit `*.import` "
                 "next to assets and the `*.uid` files Godot 4.4+ "
                 "writes next to scripts: `main.gd.uid` appeared "
                 "after one import."),
    ]},
    {"title": "Exports", "weight": 0.1, "blocks": [
        ("text", "`--export-release` needs `export_presets.cfg` at the "
                 "root (\"This project doesn't have an "
                 "export_presets.cfg file\") and templates of the same "
                 "version. The preset name is matched exactly."),
    ]},
    {"title": "C# scripts", "weight": 0.1, "blocks": [
        ("text", "Only the mono build runs C#, and only after "
                 "`dotnet build`. Classes must be `partial`, in a file "
                 "named like the class."),
    ]},
    {"title": "Floats and delta", "weight": 0.15, "blocks": [
        ("text", "GDScript floats are 64-bit, vectors 32-bit. "
                 "`\"%.1f\" % 2.25` printed 2.2. In C# `delta` is a "
                 "double: `(float)delta`."),
    ]},
    {"title": "Type it", "weight": 0.15, "blocks": [
        ("text", "`var x: int`, `:=` and `-> void` turn mistakes into "
                 "parse errors that `--check-only` finds; untyped code "
                 "fails only when it runs. Turn on the "
                 "`untyped_declaration` warning."),
    ]},
    {"title": "Order of callbacks", "weight": 0.2, "blocks": [
        ("text", "`_ready()` runs on children before parents; "
                 "`@onready` vars are set just before it. "
                 "`_physics_process` runs 60 times a second, "
                 "`_process` once a frame."),
    ]},
    {"title": "Across languages", "weight": 0.25, "blocks": [
        ("text", "GDScript calls C# methods by their C# names; C# "
                 "calls GDScript with `Call(\"m\")`, `Get(\"p\")` and "
                 "`Set(\"p\", v)`. The class reference is in "
                 "snake_case; C# uses PascalCase."),
    ]},
    {"title": "Deterministic tests", "weight": 0.3, "blocks": [
        ("text", "`--fixed-fps 60` steps the same on any machine. "
                 "llvmpipe draws the same pixels every run; GPUs "
                 "differ: keep a tolerance."),
    ]},
    {"title": "Arrays are shared", "weight": 0.1, "blocks": [
        code("var a := [1, 2]",
             "var b := a",
             "b.append(3)     # a is [1, 2, 3]",
             "var c := a.duplicate(true)",
             "# true: nested ones too"),
    ]},
    {"title": "queue_free waits", "weight": 0.15, "blocks": [
        ("text", "After `queue_free()` the node is still valid until "
                 "the frame ends: `is_instance_valid(n)` was true, "
                 "then false a frame later. `free()` at once is unsafe "
                 "inside callbacks."),
    ]},
    {"title": "Signals connect once", "weight": 0.2, "blocks": [
        ("text", "A second `connect` of the same callable prints "
                 "\"already connected\" and is ignored. Check "
                 "`is_connected()`, or pass `CONNECT_ONE_SHOT` for "
                 "one call."),
    ]},
    {"title": "Numbers", "weight": 0.25, "blocks": [
        ("terms", [
            ("5 / 2", "2: ints divide as ints; `5 / 2.0` is 2.5"),
            ("-7 % 3", "-1; `posmod(-7, 3)` is 2"),
            ("\"%d\" % 2.9", "2, and `int(2.9)` 2; `roundi(2.5)` 3"),
            ("str(0.1 + 0.2)", "\"0.3\": printing hides float error; "
                               "compare with `is_equal_approx`"),
        ]),
    ]},
]}

API = {"title": "GDScript and C#", "chapters": [
    {"title": "The tree", "weight": 0, "blocks": [
        ("terms", [
            ("Node", "the building block; nodes form a tree"),
            ("Scene", "a saved tree: `.tscn` text, `.scn` binary"),
            ("SceneTree", "the main loop: `get_tree()`"),
            ("Resource", "shared data: `.tres`, `.res`"),
            ("Autoload", "a singleton node under `/root`"),
            ("Signal", "`signal hit(d)`, `hit.emit(5)`, "
                       "`hit.connect(f)`"),
        ]),
    ]},
    {"title": "GDScript and C# side by side", "weight": 0.05, "blocks": [
        ("terms", [
            ("extends Node2D", "`partial class X : Node2D`"),
            ("@export var v := 1.0", "`[Export] public float V`"),
            ("$Sprite2D", "`GetNode<Sprite2D>(\"Sprite2D\")`"),
            ("signal hit(d: int)", "`[Signal] delegate void "
                                   "HitEventHandler(int d)`"),
            ("print(), push_error()", "`GD.Print()`, `GD.PushError()`"),
            ("preload(\"res://x.tscn\")",
             "`GD.Load<PackedScene>(…)`"),
            ("func _process(delta)",
             "`override void _Process(double d)`"),
        ]),
    ]},
    {"title": "Useful calls", "weight": 0.1, "blocks": [
        ("terms", [
            ("load(p).instantiate()", "a scene as nodes"),
            ("change_scene_to_file", "switch the scene"),
            ("create_timer(1).timeout", "`await` it"),
            ("create_tween()", "animate a property"),
            ("FileAccess.open", "`(p, FileAccess.WRITE)`"),
            ("JSON.stringify", "and `JSON.parse_string`"),
            ("ConfigFile", "INI-like settings files"),
            ("OS.get_environment", "environment variables"),
            ("Engine.get_version_info()", "`.string`: 4.7.2-stable"),
        ]),
    ]},
    {"title": "Typed GDScript", "weight": 0.15, "blocks": [
        code("class_name Player",
             "extends CharacterBody2D",
             "signal died",
             "@export var speed := 200.0",
             "var health: int = 100:",
             "    set(v):",
             "        health = clampi(v, 0, 100)",
             "        if health == 0:",
             "            died.emit()",
             "",
             "func _physics_process(",
             "        delta: float) -> void:",
             "    velocity = Input.get_vector(",
             "        \"left\", \"right\", \"up\",",
             "        \"down\") * speed",
             "    move_and_slide()"),
    ]},
    {"title": "Match", "weight": 0.2, "blocks": [
        code("match value:",
             "    0: return \"zero\"",
             "    var n when n is int and n < 0:",
             "        return \"negative\"",
             "    [var a, var b]: return \"pair\"",
             "    {\"r\": var r}: return \"circle\"",
             "    _: return \"other\""),
    ]},
    {"title": "Process modes", "weight": 0.25, "blocks": [
        ("terms", [
            ("get_tree().paused", "stops nodes in `INHERIT` mode"),
            ("PROCESS_MODE_ALWAYS", "pause menus keep running"),
            ("Engine.time_scale", "slow motion; `0.5` is half"),
            ("process_frame", "SceneTree signal, once a frame"),
        ]),
    ]},
    {"title": "Finding nodes", "weight": 0.3, "blocks": [
        ("terms", [
            ("$Path/To", "`get_node(\"Path/To\")`"),
            ("%Unique", "a scene-unique node, by name"),
            ("add_to_group(\"e\")", "then `get_nodes_in_group(\"e\")`"),
            ("call_group(\"e\", \"f\")", "call `f` on all of them"),
            ("find_child(\"N\")", "search below, slower"),
        ]),
    ]},
]}

RECIPES = {"title": "Recipes", "chapters": [
    {"title": "A tool script", "weight": 0, "blocks": [
        code("extends SceneTree",
             "",
             "func _init() -> void:",
             "    var args := \\",
             "        OS.get_cmdline_user_args()",
             "    print(args)",
             "    await create_timer(0.1) \\",
             "        .timeout",
             "    quit(0 if args else 2)"),
        code("godot --headless -s tool.gd \\",
             "  -- --level 2"),
        ("text", "printed `[\"--level\", \"2\"]`."),
    ]},
    {"title": "Write and read a file", "weight": 0.05, "blocks": [
        code("var f := FileAccess.open(",
             "    \"user://save.json\",",
             "    FileAccess.WRITE)",
             "f.store_string(JSON.stringify(d))",
             "f.close()",
             "var t := FileAccess \\",
             "    .get_file_as_string(",
             "    \"user://save.json\")",
             "var back = JSON.parse_string(t)"),
    ]},
    {"title": "A minimal project", "weight": 0.1, "blocks": [
        code("# project.godot",
             "config_version=5",
             "[application]",
             "config/name=\"Card\"",
             "run/main_scene=\"res://main.tscn\""),
        code("# main.tscn",
             "[gd_scene format=3]",
             "[ext_resource type=\"Script\"",
             " path=\"res://main.gd\" id=\"1\"]",
             "[node name=\"Main\" type=\"Node\"]",
             "script = ExtResource(\"1\")"),
    ]},
    {"title": "Export for Linux", "weight": 0.15, "blocks": [
        code("# export_presets.cfg",
             "[preset.0]",
             "name=\"Linux\"",
             "platform=\"Linux\"",
             "export_filter=\"all_resources\"",
             "[preset.0.options]",
             "binary_format/embed_pck=true"),
        ("text", "One 73 MB file that runs with `--headless` too."),
    ]},
    {"title": "A test in CI", "weight": 0.2, "blocks": [
        code("godot --headless --import",
             "timeout 60 godot --headless \\",
             "  --path . -s tests/run.gd \\",
             "  2> err.log; s=$?",
             "! grep -q 'SCRIPT ERROR' err.log",
             "  && [ $s -eq 0 ]"),
    ]},
    {"title": "Capture a frame", "weight": 0.25, "blocks": [
        code("await process_frame",
             "await RenderingServer \\",
             "    .frame_post_draw",
             "var img := root.get_texture() \\",
             "    .get_image()",
             "img.save_png(\"user://shot.png\")"),
        ("text", "Only with a renderer: under Xvfb, not `--headless`."),
    ]},
    {"title": "Simulated input", "weight": 0.35, "blocks": [
        code("var ev := InputEventAction.new()",
             "ev.action = \"jump\"",
             "ev.pressed = true",
             "Input.parse_input_event(ev)"),
    ]},
    {"title": "Save settings", "weight": 0.3, "blocks": [
        code("var c := ConfigFile.new()",
             "c.set_value(\"audio\", \"volume\",",
             "    0.8)",
             "c.save(\"user://settings.cfg\")",
             "if c.load(\"user://settings.cfg\") \\",
             "        == OK:",
             "    print(c.get_value(\"audio\",",
             "        \"volume\", 1.0))"),
    ]},
]}

DOCUMENT = {
    "title": "Godot headless reference",
    "quarters": [RUNNING, PRACTICES, API, RECIPES],
}
