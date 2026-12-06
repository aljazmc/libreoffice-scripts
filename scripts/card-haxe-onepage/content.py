"""Haxe from the command line: compiling and running headless, what goes
wrong between targets, the language in short, and tested recipes, from the
Haxe 4.3.6 documentation in ~/Projects/zzz/docs/haxe, tested in the
aljazmc/heaps-buildforlinux image. The typesetting keeps what fits into one
page, the most important first."""
from pathlib import Path

SOFTWARE = {
    "name": "Haxe",
    "version": "4.3.6",
    "author": "Aljaž Mlinarič",
    # the folder of the scripts that make this card: this content and the
    # design in onepage.py
    "source": "https://github.com/aljazmc/libreoffice-scripts/tree/main/"
              f"scripts/{Path(__file__).parent.name}",
}


def code(*lines):
    return ("code", "\n".join(lines))


RUNNING = {"title": "Running Haxe headless", "chapters": [
    {"title": "Compile, run", "weight": 0, "blocks": [
        code("# build.hxml",
             "-cp src",
             "-main Main"),
        code("haxe build.hxml --interp",
             "haxe -cp src --run Main a b",
             "haxe build.hxml -hl bin/m.hl",
             "hl bin/m.hl a b"),
        ("text", "An `.hxml` file holds arguments, one per line; "
                 "comments only on their own line. Program arguments "
                 "need `--run Main a b`: after `--interp` a `--` "
                 "gave \"unknown option\"."),
    ]},
    {"title": "Targets", "weight": 0.05, "blocks": [
        ("terms", [
            ("--interp", "eval, inside the compiler: no file"),
            ("-hl out.hl", "HashLink bytecode; `hl out.hl` (JIT)"),
            ("-hl out/main.c", "C sources for gcc: a native binary"),
            ("-js out.js", "the browser or Node.js; no `sys`"),
            ("-python out.py", "Python 3"),
            ("-neko out.n", "Neko; strings are bytes there"),
            ("-cpp, -jvm", "need `hxcpp`, `hxjava` from haxelib"),
        ]),
    ]},
    {"title": "Flags", "weight": 0.1, "blocks": [
        ("terms", [
            ("-lib name", "a haxelib library"),
            ("-D name=v", "a define, for `#if name`"),
            ("-debug", "debug info, stack traces with lines"),
            ("-dce std|full|no", "dead code elimination"),
            ("--each, --next", "several builds in one hxml"),
            ("-w -WDeprecated…", "silence one warning (4.3)"),
            ("--times", "where the compile time goes"),
        ]),
    ]},
    {"title": "Exit status", "weight": 0.1, "blocks": [
        ("terms", [
            ("Sys.exit(n)", "exits with `n`"),
            ("compile error", "1: \"src/Bad.hx:1: … String should be "
                              "Int\""),
            ("uncaught", "1, on eval, HashLink and Python"),
        ]),
        ("text", "HashLink prints an uncaught exception and its stack "
                 "to **stdout**, eval to stderr: catch it in `main` "
                 "and write to `Sys.stderr()`."),
    ]},
    {"title": "In Docker", "weight": 0.15, "blocks": [
        code("docker run --rm \\",
             "  --user \"$(id -u):$(id -g)\" \\",
             "  -e HOME=/tmp \\",
             "  -v \"$PWD:/w\" -w /w \\",
             "  --entrypoint bash \\",
             "  aljazmc/heaps-buildforlinux \\",
             "  -c 'haxe build.hxml --interp'"),
        ("text", "haxelib needs `haxelib setup DIR` once: \"This is "
                 "the first time you are running haxelib\"."),
    ]},
    {"title": "Libraries", "weight": 0.2, "blocks": [
        code("haxelib newrepo  # ./.haxelib",
             "haxelib install utest",
             "haxelib install all  # from hxml",
             "haxelib list"),
        ("text", "A project-local repository keeps versions per "
                 "project."),
    ]},
    {"title": "Native with HL/C", "weight": 0.25, "blocks": [
        code("haxe build.hxml -hl bin/c/main.c",
             "gcc -O2 -std=c11 -I bin/c \\",
             "  -o bin/app bin/c/main.c \\",
             "  -lhl -lm"),
        ("text", "A binary that needs `libhl.so`. Without the "
                 "haxelib library `hashlink` the build failed: "
                 "`haxelib install hashlink` first. `-D "
                 "hlgen.makefile` writes a Makefile."),
    ]},
    {"title": "Check without building", "weight": 0.2, "blocks": [
        code("haxe build.hxml --no-output"),
        ("text", "Type-checks everything and exits 1 on an error: a "
                 "fast CI step."),
    ]},
    {"title": "Compile server", "weight": 0.3, "blocks": [
        code("haxe --wait 6000 &",
             "haxe --connect 6000 build.hxml"),
        ("text", "It keeps parsed modules: builds took 25 ms instead "
                 "of 241 ms after the first."),
    ]},
]}

PRACTICES = {"title": "Pitfalls and good practices", "chapters": [
    {"title": "Targets differ", "weight": 0, "blocks": [
        ("text", "The same program printed, on HashLink and eval:"),
        ("terms", [
            ("Math.PI", "3.14159265358979 and "
                        "3.14159265358979312"),
            ("map keys", "`[b,c,a]` and `[c,b,a]`: sort them"),
            ("Vector<Int>", "new slots 0 on HashLink, null "
                            "elsewhere"),
            ("\"Haxe ✓\".length", "6; 8 on Neko"),
            ("missing field", "null; `undefined` on JS"),
            ("Dynamic as Int", "a missing field: 0, and null"),
        ]),
        ("text", "Test on the target you ship."),
    ]},
    {"title": "Numbers", "weight": 0.05, "blocks": [
        ("terms", [
            ("2147483647 + 1", "-2147483648: Int is 32-bit; "
                               "`haxe.Int64` for more"),
            ("7 / 2", "3.5: `/` is always Float"),
            ("Std.int(-2.7)", "-2, truncates"),
            ("Math.round(-2.5)", "-2; `Math.round(2.5)` is 3"),
            ("-7 % 3", "-1"),
            ("Std.parseInt(\"42px\")", "42; `\"x\"` gives null"),
        ]),
        ("text", "`Std.parseFloat(\"3.5\")` gave 3.5 also under "
                 "`sl_SI`: parsing ignores the locale."),
    ]},
    {"title": "JSON is unchecked", "weight": 0.1, "blocks": [
        ("text", "`var s:Save = Json.parse(t)` trusts the text: a "
                 "missing field is null at run time, with no error. "
                 "Check fields, or use a library such as json2object."),
    ]},
    {"title": "Modules", "weight": 0.1, "blocks": [
        ("text", "A file is a module; its extra types need "
                 "`import Basics;` elsewhere (\"Type not found : "
                 "Stack\"). A class with a macro function must be in "
                 "a module of its own."),
    ]},
    {"title": "Regular expressions", "weight": 0.15, "blocks": [
        ("text", "Every `~/re/` is a new EReg: call `matched()` on the "
                 "object that matched. A regex literal inside `${…}` "
                 "of a string fails: \"Invalid escape sequence\"."),
    ]},
    {"title": "Dynamic", "weight": 0.2, "blocks": [
        ("text", "`Dynamic` turns type checks off, and structure "
                 "patterns cannot match it: \"Cannot field-match "
                 "against Dynamic\". Prefer typedefs and abstracts."),
    ]},
    {"title": "Output", "weight": 0.25, "blocks": [
        ("text", "`trace()` adds `src/Main.hx:20:`; `Sys.println` "
                 "prints plain, on sys targets. JavaScript has no "
                 "`sys`: \"You cannot access the sys package while "
                 "targeting js\"."),
    ]},
    {"title": "Equality", "weight": 0.15, "blocks": [
        ("text", "`[1, 2] == [1, 2]` and `{x: 1} == {x: 1}` are "
                 "false: arrays and structures compare by reference. "
                 "Strings compare by value."),
    ]},
    {"title": "Null on static targets", "weight": 0.2, "blocks": [
        ("text", "On HashLink an `Int` cannot be null: write "
                 "`Null<Int>` for optional numbers, which costs a "
                 "box. Optional arguments `?x:Int` are `Null<Int>`."),
    ]},
    {"title": "Shell commands", "weight": 0.3, "blocks": [
        ("text", "`Sys.command(\"sh\", [\"-c\", \"exit 3\"])` returned "
                 "3. With one string it goes through the shell, so "
                 "quote user input, or pass an argument array."),
    ]},
    {"title": "Dead code elimination", "weight": 0.35, "blocks": [
        ("text", "`-dce std`, the default, drops unused std classes; "
                 "`-dce full` also yours, so reflection needs "
                 "`@:keep`. Tools such as `-xml` doc generation need "
                 "`-dce no`."),
    ]},
    {"title": "Printing floats", "weight": 0.1, "blocks": [
        ("terms", [
            ("HashLink", "`0.1 + 0.2` → 0.3; `1e21` → 1e+21"),
            ("eval", "0.300000000000000044"),
            ("Python", "0.30000000000000004; "
                       "1000000000000000000000"),
        ]),
        ("text", "Format numbers yourself for output that must "
                 "match: `Std.int`, `Math.round(x * 100) / 100`."),
    ]},
]}

API = {"title": "The language in short", "chapters": [
    {"title": "Basics", "weight": 0, "blocks": [
        code("class Main {",
             "  static function main() {",
             "    var x = 1;",
             "    final name = \"Ana\";",
             "    var y:Float = x / 2;",
             "    Sys.println('$name ${x + 1}');",
             "    for (i in 0...3) trace(i);",
             "    var sq = [for (i in 0...5)",
             "      i * i];",
             "  }",
             "}"),
        ("text", "Single quotes interpolate; `0...3` is 0, 1, 2."),
    ]},
    {"title": "Enums and switch", "weight": 0.05, "blocks": [
        code("enum Shape {",
             "  Circle(r:Float);",
             "  Rect(w:Float, h:Float);",
             "}",
             "",
             "function area(s:Shape):Float",
             "  return switch s {",
             "    case Circle(r):",
             "      Math.PI * r * r;",
             "    case Rect(w, h) if (w == h):",
             "      w * w;",
             "    case Rect(w, h): w * h;",
             "  }"),
        ("text", "A switch used as a value must cover every case: "
                 "\"Unmatched patterns: B\"."),
    ]},
    {"title": "Types", "weight": 0.1, "blocks": [
        ("terms", [
            ("typedef P", "`= { x:Float, ?label:String }`"),
            ("Null<T>", "`a?.b`, `a ?? b` (4.3)"),
            ("abstract M(Float)", "a type over another, no cost"),
            ("enum abstract C(Int)", "named constants"),
            ("class Box<T>", "generics; `<T:Constraint>`"),
            ("using StringTools", "`\" a \".trim()`"),
            ("@:nullSafety(Strict)", "null checks at compile time"),
        ]),
    ]},
    {"title": "Conditional code", "weight": 0.15, "blocks": [
        code("#if hl",
             "  Sys.println(\"HashLink\");",
             "#elseif (js && !debug)",
             "  js.Browser.console.log(\"web\");",
             "#else",
             "  trace(\"other\");",
             "#end"),
    ]},
    {"title": "A compile-time value", "weight": 0.35, "blocks": [
        code("static macro function built()",
             "  return macro $v{",
             "    Date.now().toString()};"),
        ("text", "Runs in the compiler: the build time ends up as a "
                 "constant."),
    ]},
    {"title": "Standard library", "weight": 0.2, "blocks": [
        ("terms", [
            ("sys.io.File", "`getContent`, `saveContent`"),
            ("sys.FileSystem", "`exists`, `readDirectory`"),
            ("sys.io.Process", "run a program"),
            ("haxe.Json", "`parse`, `stringify(v, null, \" \")`"),
            ("EReg", "`~/(\\d+)/g`"),
            ("Date", "`Date.now()`, `DateTools.format`"),
            ("haxe.Timer", "`delay`, `stamp()` in seconds"),
            ("Sys", "`args`, `getEnv`, `time`, `command`"),
        ]),
    ]},
    {"title": "Abstracts and properties", "weight": 0.25, "blocks": [
        code("abstract Meters(Float)",
             "    from Float to Float {",
             "  @:op(A + B) static function",
             "    add(a:Meters, b:Meters):Meters",
             "    return (a:Float) + (b:Float);",
             "}",
             "class Counter {",
             "  public var count(default, null)",
             "    :Int = 0;",
             "  public var double(get, never)",
             "    :Int;",
             "  function get_double()",
             "    return count * 2;",
             "}"),
        ("text", "`count` is read-only outside; `double` is "
                 "computed."),
    ]},
]}

RECIPES = {"title": "Recipes", "chapters": [
    {"title": "Files and JSON", "weight": 0, "blocks": [
        code("typedef Save = {",
             "  name:String, level:Int,",
             "  ?items:Array<String> };",
             "",
             "var s:Save = haxe.Json.parse(",
             "  File.getContent(\"save.json\"));",
             "File.saveContent(\"out.json\",",
             "  haxe.Json.stringify(s));"),
    ]},
    {"title": "Run a program", "weight": 0.05, "blocks": [
        code("var p = new sys.io.Process(\"ls\",",
             "  [\"-1\"]);",
             "var out = p.stdout.readAll()",
             "  .toString();",
             "var code = p.exitCode();",
             "p.close();"),
        ("text", "Arguments in an array go without a shell."),
    ]},
    {"title": "Tests with utest", "weight": 0.1, "blocks": [
        code("class TestMath",
             "    extends utest.Test {",
             "  function setup() { … }",
             "  function testAdd()",
             "    Assert.equals(4, 2 + 2);",
             "  function testThrows()",
             "    Assert.raises(() -> f(),",
             "      haxe.Exception);",
             "}",
             "",
             "utest.UTest.run([new TestMath()]);"),
        ("text", "`-lib utest` in `test.hxml`; a failure exits 1 "
                 "with \"SOME TESTS FAILURES\"."),
    ]},
    {"title": "A clean main", "weight": 0.15, "blocks": [
        code("static function main() {",
             "  try {",
             "    run(Sys.args());",
             "  } catch (e:haxe.Exception) {",
             "    Sys.stderr().writeString(",
             "      e.message + \"\\n\");",
             "    Sys.exit(1);",
             "  }",
             "}"),
        ("text", "The same output and exit code on every sys "
                 "target."),
    ]},
    {"title": "Several builds", "weight": 0.2, "blocks": [
        code("-cp src",
             "-main Main",
             "--each",
             "-hl bin/main.hl",
             "--next",
             "-python bin/main.py"),
    ]},
    {"title": "Lambda and lists", "weight": 0.25, "blocks": [
        code("using Lambda;",
             "xs.exists(x -> x > 2);   // true",
             "xs.filter(x -> x > 1);",
             "xs.fold((x, acc) -> x + acc, 0);",
             "xs.sort(Reflect.compare);"),
    ]},
    {"title": "Hashes and dates", "weight": 0.3, "blocks": [
        code("haxe.crypto.Sha256.encode(\"abc\")",
             "DateTools.format(Date.now(),",
             "  \"%Y-%m-%d %H:%M\")",
             "haxe.io.Bytes.ofString(\"Žiga\")",
             "  .length   // 5; the string 4"),
    ]},
    {"title": "Read stdin", "weight": 0.05, "blocks": [
        code("var lines = [];",
             "try {",
             "  while (true)",
             "    lines.push(Sys.stdin()",
             "      .readLine());",
             "} catch (e:haxe.io.Eof) {}"),
        ("text", "The end of input is an exception: `Eof`."),
    ]},
    {"title": "Threads", "weight": 0.3, "blocks": [
        code("var m = new sys.thread.Mutex();",
             "var done = new sys.thread.Lock();",
             "for (i in 0...4)",
             "  sys.thread.Thread.create(() -> {",
             "    m.acquire(); total += i;",
             "    m.release(); done.release();",
             "  });",
             "for (i in 0...4) done.wait();",
             "// sys targets only"),
    ]},
]}

DOCUMENT = {
    "title": "Haxe headless reference",
    "quarters": [RUNNING, PRACTICES, API, RECIPES],
}
