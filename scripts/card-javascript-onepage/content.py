"""JavaScript without a browser: running it in Node, what to watch out
for, the modern language and tested recipes, from the JavaScript
documentation (MDN) in ~/Projects/zzz/docs/javascript, tested in Node
26. The typesetting keeps what fits into one page, the most important
first."""
from pathlib import Path

SOFTWARE = {
    "name": "JavaScript",
    "version": "ES2026 · Node 26",
    "author": "Aljaž Mlinarič",
    # the folder of the scripts that make this card: this content and the
    # design in onepage.py
    "source": "https://github.com/aljazmc/libreoffice-scripts/tree/main/"
              f"scripts/{Path(__file__).parent.name}",
}


def code(*lines):
    return ("code", "\n".join(lines))


RUNNING = {"title": "Running JavaScript without a browser", "chapters": [
    {"title": "Node in Docker", "weight": 0, "blocks": [
        code("docker run --rm \\",
             "  -v \"$PWD:/work\" -w /work \\",
             "  aljazmc/node-alpine \\",
             "  node app.mjs"),
        ("text", "The image runs as uid 1000, so new files in the "
                 "mounted folder are yours."),
    ]},
    {"title": "One-liners", "weight": 0.05, "blocks": [
        code("node -p '2 ** 10'",
             "node -e 'console.log(Date())'",
             "node --input-type=module -e \\",
             "  'await import(\"node:fs\")'"),
        ("text", "`-p` prints the value, `-e` only runs. Strings are "
                 "CommonJS unless `--input-type=module`, which allows "
                 "`import` and top-level `await`."),
    ]},
    {"title": "Modules", "weight": 0.1, "blocks": [
        ("terms", [
            (".mjs", "an ES module: `import`, top-level `await`"),
            (".cjs", "CommonJS: `require`, `module.exports`"),
            (".js", "ESM with `\"type\": \"module\"` in package.json"),
            ("node:fs", "built-ins, always with the `node:` prefix"),
        ]),
        code("import data from './d.json'",
             "  with { type: 'json' };"),
    ]},
    {"title": "Input, arguments, exit", "weight": 0.1, "blocks": [
        code("import { text } from",
             "  'node:stream/consumers';",
             "import { parseArgs } from",
             "  'node:util';",
             "const input = await text(",
             "  process.stdin);",
             "const { values, positionals } =",
             "  parseArgs({ options: {",
             "    out: { type: 'string' },",
             "    v: { type: 'boolean',",
             "         short: 'v' } },",
             "  allowPositionals: true });",
             "process.exitCode = 1;"),
        ("text", "`exitCode` lets pending output finish; "
                 "`process.exit()` cuts it off."),
    ]},
    {"title": "What Node 26 has", "weight": 0.15, "blocks": [
        ("text", "Tested: `Temporal`, iterator helpers, `Set` methods, "
                 "`Promise.try`, `Promise.withResolvers`, "
                 "`RegExp.escape`, `Error.isError`, "
                 "`Uint8Array.fromBase64`, `Array.fromAsync`, `using`. "
                 "Not yet: `Math.sumPrecise`."),
    ]},
    {"title": "Print objects", "weight": 0.2, "blocks": [
        code("console.dir(o, { depth: null })",
             "console.table(rows)",
             "console.error('to stderr')",
             "JSON.stringify(o, null, 2)"),
    ]},
    {"title": "Debug", "weight": 0.3, "blocks": [
        ("text", "`node --inspect-brk app.mjs` waits for Chrome's "
                 "`chrome://inspect`; `debugger;` sets a breakpoint. "
                 "`--stack-trace-limit=50` shows longer traces."),
    ]},
    {"title": "Headless browsers", "weight": 0.1, "blocks": [
        ("text", "For code that needs the DOM, Chromium runs without a "
                 "window:"),
        code("chromium --headless --no-sandbox \\",
             "  --dump-dom https://example.org",
             "chromium --headless \\",
             "  --screenshot=s.png \\",
             "  --window-size=1280,800 page.html",
             "chromium --headless \\",
             "  --print-to-pdf=p.pdf page.html"),
        ("text", "Puppeteer and Playwright drive it from scripts; "
                 "Firefox has `--headless` and Marionette."),
    ]},
    {"title": "Watch, env, tests", "weight": 0.25, "blocks": [
        ("terms", [
            ("--watch", "restart when a file changes"),
            ("--env-file=.env", "load variables, no dotenv package"),
            ("--run test", "a script of package.json, quickly"),
            ("--test", "run `*.test.mjs` with `node:test`"),
        ]),
    ]},
]}

PRACTICES = {"title": "Pitfalls and good practices", "chapters": [
    {"title": "sort() compares strings", "weight": 0, "blocks": [
        code("[10, 9, 1].sort()  // [1, 10, 9]",
             "a.toSorted((x, y) => x - y)",
             "w.sort(new Intl.Collator('sl')",
             "  .compare)"),
        ("text", "Words in Slovenian order: ana, Bor, čebela, Žan."),
    ]},
    {"title": "Floating point", "weight": 0.05, "blocks": [
        ("text", "`0.1 + 0.2` is 0.30000000000000004 and "
                 "`(1.005).toFixed(2)` is `\"1.00\"`: count money in "
                 "integer cents or BigInt."),
    ]},
    {"title": "Copies are shallow", "weight": 0.05, "blocks": [
        ("text", "`{...o}` and `Object.assign` copy one level: nested "
                 "objects are shared. `structuredClone(o)` copies "
                 "deeply."),
    ]},
    {"title": "async in forEach", "weight": 0.1, "blocks": [
        ("text", "`forEach` ignores the promises its callback returns: "
                 "nothing is done when it ends. Use `for…of` with "
                 "`await`, or `await Promise.all(a.map(f))` when the "
                 "jobs are independent: two 50 ms waits then take "
                 "50 ms, not 100."),
    ]},
    {"title": "Lost this", "weight": 0.1, "blocks": [
        ("text", "`setTimeout(obj.m)` calls `m` without its object: "
                 "\"Cannot read properties of undefined\". Pass "
                 "`() => obj.m()` or `obj.m.bind(obj)`."),
    ]},
    {"title": "map(parseInt)", "weight": 0.15, "blocks": [
        ("text", "`map` passes the index as the radix: "
                 "`['1','7','11'].map(parseInt)` is `[1, NaN, 3]`. "
                 "Use `map(Number)`."),
    ]},
    {"title": "Equality and types", "weight": 0.15, "blocks": [
        ("bullets", [
            "`==` converts: `[] == false`. Use `===`; `x == null` is "
            "the one fine use.",
            "`typeof null` is `'object'`: test `x === null`, "
            "`Array.isArray(x)`.",
            "`NaN !== NaN`: `Number.isNaN(x)`, `Object.is(a, b)`.",
            "`||` replaces 0 and `''` too: `??` only null and "
            "undefined.",
        ]),
    ]},
    {"title": "Dates", "weight": 0.2, "blocks": [
        ("text", "`Date` months count from 0, overflow silently, and "
                 "`'2026-01-31'` is UTC midnight. Temporal does not:"),
        code("Temporal.PlainDate",
             "  .from('2026-01-31')",
             "  .add({ months: 1 })",
             "// 2026-02-28"),
    ]},
    {"title": "Unawaited promises", "weight": 0.2, "blocks": [
        ("text", "`try { f() } catch` misses a rejection of an async "
                 "`f`: `await` it inside the `try`. An unhandled "
                 "rejection ends Node with 1."),
    ]},
    {"title": "Strings are UTF-16", "weight": 0.25, "blocks": [
        ("text", "`'Žiga 👍🏽'.length` is 9, the eye sees 6. Count with "
                 "`Intl.Segmenter`, see the recipes."),
    ]},
    {"title": "JSON loses types", "weight": 0.25, "blocks": [
        ("text", "A `Date` becomes a string, `Map` and `Set` become "
                 "`{}`, BigInt throws. Convert them, and revive them "
                 "with `JSON.parse(s, reviver)`."),
    ]},
    {"title": "Smaller traps", "weight": 0.3, "blocks": [
        ("bullets", [
            "A `/g` regex keeps `lastIndex`: `test` alternates true "
            "and false.",
            "`return` and a newline return undefined.",
            "Integer-like keys come first in objects: use a `Map` "
            "for order.",
            "`var` in a loop: every closure sees the last value.",
            "`Array(3).fill([])` puts one array in every slot.",
        ]),
    ]},
    {"title": "Good habits", "weight": 0.35, "blocks": [
        ("bullets", [
            "`const` by default, `let` when it changes, no `var`",
            "`===`, `??` and `?.`",
            "`structuredClone` for copies, `Map` for dictionaries",
            "Temporal for dates, `Intl` for text people read",
            "`await` everything that returns a promise",
        ]),
    ]},
]}

API = {"title": "The modern language", "chapters": [
    {"title": "Arrays", "weight": 0, "blocks": [
        ("terms", [
            ("toSorted", "and `toReversed`, `toSpliced`: new arrays"),
            ("with(i, v)", "a copy with one element changed"),
            ("at(-1)", "the last element"),
            ("findLast", "and `findLastIndex`"),
            ("flatMap", "map and flatten one level"),
            ("Array.from", "`({ length: 3 }, (_, i) => i)`"),
            ("Array.fromAsync", "an async iterable to an array"),
        ]),
    ]},
    {"title": "Objects, Maps, Sets", "weight": 0.05, "blocks": [
        ("terms", [
            ("Object.groupBy", "`(a, f)` groups into an object"),
            ("Map.groupBy", "the same, into a Map"),
            ("Object.entries", "`fromEntries`, to transform"),
            ("structuredClone", "a deep copy"),
            ("s.union(t)", "`intersection`, `difference`"),
            ("s.isSubsetOf(t)", "and `isDisjointFrom`"),
        ]),
    ]},
    {"title": "Iterator helpers", "weight": 0.1, "blocks": [
        code("Iterator.from(rows)",
             "  .filter(r => r.ok)",
             "  .map(r => r.id)",
             "  .take(10)",
             "  .toArray()"),
        ("text", "Lazy, step by step: also on generators and "
                 "`map.keys()`."),
    ]},
    {"title": "Async", "weight": 0.1, "blocks": [
        ("terms", [
            ("Promise.all", "all, or the first rejection"),
            ("allSettled", "every result with its `status`"),
            ("any, race", "the first to succeed, to settle"),
            ("withResolvers", "a promise and its `resolve`"),
            ("Promise.try", "a promise from any function"),
            ("for await", "over streams and async generators"),
            ("AbortSignal", "`.timeout(ms)` cancels `fetch`"),
        ]),
    ]},
    {"title": "Temporal", "weight": 0.15, "blocks": [
        code("const T = Temporal;",
             "T.Now.plainDateISO()",
             "T.PlainDate.from('2026-12-06')",
             "T.Duration.from({ minutes: 90 })",
             "  .round({ largestUnit: 'hour' })",
             "// PT1H30M",
             "T.ZonedDateTime.from(",
             "  '2026-12-06T10:00' +",
             "  '[Europe/Ljubljana]')"),
    ]},
    {"title": "Intl", "weight": 0.15, "blocks": [
        code("new Intl.NumberFormat('sl-SI', {",
             "  style: 'currency',",
             "  currency: 'EUR' })",
             "  .format(1234.5)",
             "// 1234,50 €",
             "new Intl.DateTimeFormat('sl-SI',",
             "  { dateStyle: 'long' })",
             "// 6. december 2026",
             "new Intl.ListFormat('sl')",
             "  .format(['a', 'b', 'c'])",
             "// a, b in c"),
    ]},
    {"title": "Classes and errors", "weight": 0.2, "blocks": [
        code("class Cart {",
             "  #items = [];",
             "  static of(...a) { … }",
             "  get size() {",
             "    return this.#items.length; }",
             "}",
             "throw new Error('save failed',",
             "  { cause: err });"),
        ("text", "`#private` fields are truly private; `cause` keeps "
                 "the original error."),
    ]},
    {"title": "using", "weight": 0.25, "blocks": [
        code("{",
             "  using f = openThing();",
             "  …",
             "} // f[Symbol.dispose]() runs"),
        ("text", "Also on exceptions; `await using` with "
                 "`Symbol.asyncDispose`."),
    ]},
]}

RECIPES = {"title": "Recipes", "chapters": [
    {"title": "Count and group", "weight": 0, "blocks": [
        code("const n = Map.groupBy(words,",
             "  w => w[0]);",
             "const c = {};",
             "for (const w of words)",
             "  c[w] = (c[w] ?? 0) + 1;"),
    ]},
    {"title": "Unique and sorted", "weight": 0.05, "blocks": [
        code("[...new Set(a)]",
             "rows.toSorted((a, b) =>",
             "  a.name.localeCompare(",
             "    b.name, 'sl'))"),
    ]},
    {"title": "Chunks", "weight": 0.1, "blocks": [
        code("const chunk = (a, n) =>",
             "  Array.from({ length:",
             "    Math.ceil(a.length / n) },",
             "    (_, i) =>",
             "      a.slice(i * n, i * n + n));"),
    ]},
    {"title": "Fetch with a timeout", "weight": 0.1, "blocks": [
        code("const r = await fetch(url, {",
             "  signal:",
             "    AbortSignal.timeout(5000)",
             "});",
             "if (!r.ok)",
             "  throw new Error(`${r.status}`);",
             "const data = await r.json();"),
    ]},
    {"title": "Files", "weight": 0.15, "blocks": [
        code("import { readFile, writeFile }",
             "  from 'node:fs/promises';",
             "const cfg = JSON.parse(",
             "  await readFile('c.json',",
             "    'utf8'));",
             "await writeFile('o.json',",
             "  JSON.stringify(cfg, null, 2));"),
    ]},
    {"title": "Sleep and retry", "weight": 0.2, "blocks": [
        code("import { setTimeout as sleep }",
             "  from 'node:timers/promises';",
             "for (let i = 1; ; i++) {",
             "  try { return await job(); }",
             "  catch (e) {",
             "    if (i === 5) throw e;",
             "    await sleep(2 ** i * 100);",
             "  }",
             "}"),
    ]},
    {"title": "Characters, not code units", "weight": 0.25, "blocks": [
        code("const seg = new Intl.Segmenter(",
             "  'sl',",
             "  { granularity: 'grapheme' });",
             "[...seg.segment('Žiga 👍🏽')].length",
             "// 6"),
    ]},
    {"title": "Some at a time", "weight": 0.3, "blocks": [
        code("async function pool(jobs, n) {",
             "  const out = [];",
             "  const it = jobs.entries();",
             "  await Promise.all(Array.from(",
             "    { length: n }, async () => {",
             "      for (const [i, job] of it)",
             "        out[i] = await job();",
             "    }));",
             "  return out;",
             "}"),
        ("text", "n workers share one iterator, so each job runs "
                 "once; results keep their order."),
    ]},
    {"title": "Days and money", "weight": 0.15, "blocks": [
        code("Temporal.PlainDate",
             "  .from('2026-12-06')",
             "  .until('2027-01-01').days  // 26",
             "const eur = new Intl.NumberFormat(",
             "  'sl-SI', { style: 'currency',",
             "             currency: 'EUR' });",
             "eur.format(123456 / 100)",
             "// 1234,56 €"),
    ]},
    {"title": "Escape HTML", "weight": 0.2, "blocks": [
        code("const esc = s => s.replace(",
             "  /[&<>\"']/g,",
             "  c => `&#${c.charCodeAt(0)};`);"),
    ]},
]}

DOCUMENT = {
    "title": "JavaScript headless reference",
    "quarters": [RUNNING, PRACTICES, API, RECIPES],
}
