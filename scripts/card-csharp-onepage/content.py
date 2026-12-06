"""C# from the command line: the dotnet CLI in Docker, what goes wrong,
the language in short, and tested recipes, from the C# 14 documentation in
~/Projects/zzz/docs/csharp, tested with .NET SDK 10.0.404 in the
mcr.microsoft.com/dotnet/sdk:10.0 image. The typesetting keeps what fits
into one page, the most important first."""
from pathlib import Path

SOFTWARE = {
    "name": "C#",
    "version": "14 · .NET 10",
    "author": "Aljaž Mlinarič",
    # the folder of the scripts that make this card: this content and the
    # design in onepage.py
    "source": "https://github.com/aljazmc/libreoffice-scripts/tree/main/"
              f"scripts/{Path(__file__).parent.name}",
}


def code(*lines):
    return ("code", "\n".join(lines))


RUNNING = {"title": "Running C# headless", "chapters": [
    {"title": "One file, no project", "weight": 0, "blocks": [
        code("#:package Humanizer@2.14.1",
             "#:property Nullable=enable",
             "Console.WriteLine(",
             "    string.Join(\",\", args));",
             "return args.Length;"),
        code("dotnet run app.cs -- a b"),
        ("text", "A .NET 10 file-based app: `#:` lines configure the "
                 "hidden project. The first run built for 24 s, the "
                 "next took 0.3 s. `return n` is the exit code."),
    ]},
    {"title": "In Docker", "weight": 0.05, "blocks": [
        code("docker run --rm \\",
             "  --user \"$(id -u):$(id -g)\" \\",
             "  -e HOME=/tmp \\",
             "  -e DOTNET_NOLOGO=1 \\",
             "  -e \\",
             "  DOTNET_CLI_TELEMETRY_OPTOUT=1 \\",
             "  -v \"$PWD:/w\" -w /w \\",
             "  mcr.microsoft.com/dotnet/\\",
             "sdk:10.0 \\",
             "  dotnet run app.cs"),
        ("text", "Mount a volume on `~/.nuget` to keep packages "
                 "between runs."),
    ]},
    {"title": "The dotnet CLI", "weight": 0.05, "blocks": [
        ("terms", [
            ("new console -o App", "a project: App.csproj, Program.cs"),
            ("new sln -n Demo", "writes `Demo.slnx`, XML, in .NET 10"),
            ("sln add A B", "projects into the solution"),
            ("add T reference L", "a project reference"),
            ("add package X", "a NuGet package"),
            ("build, run, test", "`-c Release` for release"),
            ("watch run", "rebuild on every change"),
            ("project convert a.cs", "a file app into a project"),
            ("format", "style fixes; `--verify-no-changes`"),
        ]),
    ]},
    {"title": "Exit status", "weight": 0.1, "blocks": [
        ("terms", [
            ("0", "success, or what `Main` returns"),
            ("1", "build errors; failed tests"),
            ("134", "an unhandled exception (SIGABRT)"),
        ]),
        ("text", "The exception goes to stderr, and a `core.91` file "
                 "appeared in the working folder: catch at the top, "
                 "print, and return a code."),
    ]},
    {"title": "A minimal project", "weight": 0.15, "blocks": [
        code("<Project Sdk=\"Microsoft.NET.Sdk\">",
             " <PropertyGroup>",
             "  <OutputType>Exe</OutputType>",
             "  <TargetFramework>net10.0",
             "   </TargetFramework>",
             "  <ImplicitUsings>enable",
             "   </ImplicitUsings>",
             "  <Nullable>enable</Nullable>",
             "  <TreatWarningsAsErrors>true",
             "   </TreatWarningsAsErrors>",
             " </PropertyGroup>",
             "</Project>"),
    ]},
    {"title": "Pipes and processes", "weight": 0.1, "blocks": [
        ("bullets", [
            "`Console.ReadLine()` returns null at the end of stdin; "
            "`printf 'a\\nb\\nc\\n' |` gave 3 lines.",
            "`Console.IsOutputRedirected` tells a pipe from a "
            "terminal.",
            "`Console.Error.WriteLine` for messages; stdout stays "
            "data.",
            "`Environment.Exit(7)` exits with 7 and still runs "
            "`ProcessExit` handlers.",
        ]),
    ]},
    {"title": "Signals", "weight": 0.15, "blocks": [
        code("using var t = PosixSignal\\",
             "Registration.Create(",
             "  PosixSignal.SIGTERM, ctx => {",
             "    ctx.Cancel = true;",
             "    Cleanup();",
             "    Environment.Exit(143);",
             "  });"),
        ("text", "`docker stop` reached it through `dotnet run`; "
                 "Ctrl+C is `SIGINT`, or `Console.CancelKeyPress`."),
    ]},
]}

PRACTICES = {"title": "Pitfalls and good practices", "chapters": [
    {"title": "Culture breaks numbers", "weight": 0, "blocks": [
        ("text", "With `LANG=sl_SI.UTF-8` `double.Parse(\"3.5\")` "
                 "returned **35**, no exception: there `.` groups "
                 "thousands. `$\"{3.5}\"` and `ToString()` gave "
                 "\"3,5\". For data always:"),
        code("double.Parse(s,",
             "    CultureInfo.InvariantCulture)",
             "x.ToString(",
             "    CultureInfo.InvariantCulture)"),
        ("text", "or `<InvariantGlobalization>true` for tools: then "
                 "the culture is empty and both gave 3.5."),
    ]},
    {"title": "Reflection JSON is off", "weight": 0.05, "blocks": [
        ("text", "File-based apps publish as native AOT, so "
                 "`JsonSerializer.Serialize(x)` threw \"Reflection-based "
                 "serialization has been disabled\", after warnings "
                 "IL2026 and IL3050. Use a source-generated context, or "
                 "`#:property PublishAot=false`."),
    ]},
    {"title": "Warnings hide in builds", "weight": 0.05, "blocks": [
        ("text", "An up-to-date build compiles nothing and prints no "
                 "warnings: `-warnaserror` then passed with exit 0 "
                 "despite CS8600. Put `TreatWarningsAsErrors` in the "
                 "project, or build `--no-incremental` in CI."),
    ]},
    {"title": "Nullable only warns", "weight": 0.1, "blocks": [
        ("text", "`string s = Name(0);` warned CS8600, then threw a "
                 "`NullReferenceException` when run. `!` only silences "
                 "the warning."),
    ]},
    {"title": "Strings", "weight": 0.1, "blocks": [
        ("text", "UTF-16: `\"😀\".Length` is 2. Compare with "
                 "`StringComparison.Ordinal` or `OrdinalIgnoreCase` "
                 "unless people read the order; culture rules change "
                 "with the machine."),
    ]},
    {"title": "Async", "weight": 0.15, "blocks": [
        ("text", "Return `Task` or `ValueTask`; `async void` only for "
                 "event handlers, whose exceptions crash the process. "
                 "`.Result` and `.Wait()` deadlock in UI and ASP.NET "
                 "code: `await` all the way."),
    ]},
    {"title": "Values and references", "weight": 0.2, "blocks": [
        ("text", "Records compare by value: two `P(\"a\", 1)` were "
                 "equal. Classes compare by reference. Structs copy "
                 "on assignment, so a mutable struct in a list or a "
                 "readonly field changes a copy."),
    ]},
    {"title": "Time in containers", "weight": 0.2, "blocks": [
        ("text", "The image runs in UTC: `TimeZoneInfo.Local.Id` was "
                 "\"UTC\" until `-e TZ=Europe/Ljubljana`. Store "
                 "`DateTime.UtcNow` or `DateTimeOffset`, show local "
                 "time last."),
    ]},
    {"title": "Harmless noise", "weight": 0.2, "blocks": [
        ("text", "\"An issue was encountered verifying workloads\" "
                 "appears on every `dotnet` call in a container with "
                 "no workloads: ignore it."),
    ]},
    {"title": "Integers wrap", "weight": 0.1, "blocks": [
        ("text", "`int.MaxValue + 1` gave -2147483648 silently; "
                 "`checked(…)` throws `OverflowException`, and "
                 "`<CheckForOverflowUnderflow>` checks everything. "
                 "`0.1 + 0.2 == 0.3` is false; with `decimal` "
                 "(`0.1m`) true: use it for money."),
    ]},
    {"title": "LINQ runs again", "weight": 0.15, "blocks": [
        ("text", "A query runs on every enumeration: `Count()` then "
                 "`Sum()` called its lambda 4 times for 2 items. "
                 "`ToList()` once when you need it twice."),
    ]},
    {"title": "Collections", "weight": 0.15, "blocks": [
        ("text", "Removing from a list inside `foreach` throws "
                 "\"Collection was modified\": use `RemoveAll`. "
                 "`d[\"b\"]` throws `KeyNotFoundException`; "
                 "`TryGetValue` does not."),
    ]},
    {"title": "HTTP status is not an error", "weight": 0.2, "blocks": [
        ("text", "`GetAsync` returned a 404 without throwing: call "
                 "`EnsureSuccessStatusCode()`. HttpClient sends no "
                 "User-Agent, and api.github.com answered 403 until one "
                 "was set. Reuse one client; the default timeout is "
                 "100 s."),
    ]},
]}

API = {"title": "The language in short", "chapters": [
    {"title": "Records and patterns", "weight": 0, "blocks": [
        code("abstract record Shape;",
             "record Circle(double R) : Shape;",
             "record Rect(double W, double H)",
             "    : Shape;",
             "",
             "string Kind(Shape s) => s switch",
             "{",
             "    Circle { R: > 0 } c =>",
             "        $\"circle {c.R}\",",
             "    Rect { W: var w, H: var h }",
             "      when w == h => $\"sq {w}\",",
             "    Rect r => $\"{r.W}x{r.H}\",",
             "    _ => \"unknown\",",
             "};",
             "var m = new Rect(2, 3)",
             "    with { W = 10 };"),
    ]},
    {"title": "Collections and LINQ", "weight": 0.05, "blocks": [
        code("int[] xs = [1, 2, 3];",
             "List<int> ys = [..xs, 4];",
             "var top = words.CountBy(w => w)",
             "    .OrderByDescending(",
             "        p => p.Value)",
             "    .Take(2);",
             "words.MaxBy(w => w.Length);",
             "words.Chunk(4);"),
    ]},
    {"title": "Null and strings", "weight": 0.1, "blocks": [
        ("terms", [
            ("a?.B", "null if `a` is null; C# 14 also `a?.B = x`"),
            ("a ?? b", "`b` when `a` is null; `a ??= b`"),
            ("$\"{x,-12} {y:F2}\"", "width and format"),
            ("\"\"\"…\"\"\"", "raw strings, no escapes"),
            ("span[..eq]", "ranges on spans and arrays"),
        ]),
    ]},
    {"title": "Async", "weight": 0.15, "blocks": [
        code("using var cts = new",
             "  CancellationTokenSource(",
             "  TimeSpan.FromSeconds(5));",
             "var rs = await Task.WhenAll(",
             "  ids.Select(i =>",
             "    WorkAsync(i, cts.Token)));",
             "await foreach (var n in",
             "    CountdownAsync(3)) { … }"),
    ]},
    {"title": "What is new", "weight": 0.2, "blocks": [
        ("terms", [
            ("C# 14", "extension blocks, `field` in accessors, "
                      "`a?.B = x`, `nameof(List<>)`"),
            ("C# 13", "`params` collections, `Lock`, `\\e`"),
            ("C# 12", "primary constructors, `[..]` collections"),
            ("C# 11", "raw strings, list patterns, `required`"),
        ]),
        ("text", "C# 14 comes with .NET 10, 13 with 9, 12 with 8."),
    ]},
    {"title": "Classes, short", "weight": 0.1, "blocks": [
        code("class Point(double x, double y)",
             "{",
             "  public double Len =>",
             "    Math.Sqrt(x * x + y * y);",
             "}",
             "class Thing {",
             "  public required string Name",
             "    { get; init; }",
             "  public string Tag {",
             "    get => field ?? \"none\";",
             "    set => field = value.Trim();",
             "  }",
             "}"),
        ("text", "A primary constructor; `required` must be set in "
                 "the initializer; C# 14 `field` is the hidden "
                 "backing field."),
    ]},
    {"title": "Extension members", "weight": 0.25, "blocks": [
        code("public static class Ext",
             "{",
             "  extension(string s)",
             "  {",
             "    public string Shout() =>",
             "      s.ToUpperInvariant() + \"!\";",
             "  }",
             "}"),
        ("text", "C# 14: `\"Ana\".Shout()` gave \"ANA!\"."),
    ]},
]}

RECIPES = {"title": "Recipes", "chapters": [
    {"title": "Tests with xUnit", "weight": 0, "blocks": [
        code("dotnet new sln -n Demo",
             "dotnet new classlib -o Calc",
             "dotnet new xunit -o Calc.Tests",
             "dotnet sln add Calc Calc.Tests",
             "dotnet add Calc.Tests \\",
             "  reference Calc",
             "dotnet test"),
        code("[Fact] public void Adds() =>",
             "  Assert.Equal(5,",
             "    MathX.Add(2, 3));",
             "[Theory, InlineData(1, 1, 2),",
             "  InlineData(-1, 1, 0)]",
             "public void Many(int a, int b,",
             "  int s) => Assert.Equal(s,",
             "  MathX.Add(a, b));"),
        ("text", "A failing test: \"Failed! - Failed: 1, Passed: "
                 "3\", exit 1. Run some with `--filter "
                 "\"FullyQualifiedName!~Slow\"`."),
    ]},
    {"title": "JSON without reflection", "weight": 0.05, "blocks": [
        code("record Save(string Name,",
             "  int Level);",
             "",
             "[JsonSourceGenerationOptions(",
             "  PropertyNamingPolicy =",
             "  JsonKnownNamingPolicy",
             "  .CamelCase)]",
             "[JsonSerializable(typeof(Save))]",
             "partial class AppJson",
             "  : JsonSerializerContext;",
             "",
             "var json = JsonSerializer",
             "  .Serialize(s,",
             "  AppJson.Default.Save);"),
    ]},
    {"title": "One file to ship", "weight": 0.1, "blocks": [
        code("dotnet publish App -c Release \\",
             "  -r linux-x64 --self-contained \\",
             "  -p:PublishSingleFile=true \\",
             "  -o pub"),
        ("text", "A 74 MB `pub/App` that runs without .NET "
                 "installed."),
    ]},
    {"title": "A generated regex", "weight": 0.15, "blocks": [
        code("static partial class Re",
             "{",
             "  [GeneratedRegex(",
             "    @\"^\\S+ (?<l>[A-Z]+) \" +",
             "    @\"(?<m>.+)$\",",
             "    RegexOptions.Multiline)]",
             "  public static partial Regex",
             "    Log();",
             "}"),
    ]},
    {"title": "Run a program", "weight": 0.2, "blocks": [
        code("var psi = new ProcessStartInfo(",
             "  \"ls\", [\"-1\", \"/w\"])",
             "  { RedirectStandardOutput =",
             "    true };",
             "using var p = Process.Start(psi)!;",
             "var o = await p.StandardOutput",
             "  .ReadToEndAsync();",
             "await p.WaitForExitAsync();",
             "// p.ExitCode"),
        ("text", "An argument list needs no shell quoting."),
    ]},
    {"title": "Files", "weight": 0.25, "blocks": [
        code("foreach (var f in Directory",
             "  .EnumerateFiles(\".\", \"*.cs\",",
             "  SearchOption.AllDirectories))",
             "  …",
             "var all = await File",
             "  .ReadAllLinesAsync(f);",
             "await File.WriteAllTextAsync(",
             "  \"out.txt\", text);"),
    ]},
    {"title": "Fetch over HTTP", "weight": 0.15, "blocks": [
        code("using var http = new HttpClient {",
             "  Timeout =",
             "    TimeSpan.FromSeconds(10)",
             "};",
             "http.DefaultRequestHeaders",
             "  .UserAgent.ParseAdd(\"card/1.0\");",
             "using var r = await http.GetAsync(",
             "  \"https://api.github.com/zen\");",
             "r.EnsureSuccessStatusCode();",
             "var text = await r.Content",
             "  .ReadAsStringAsync();"),
    ]},
]}

DOCUMENT = {
    "title": "C# headless reference",
    "quarters": [RUNNING, PRACTICES, API, RECIPES],
}
