"""Node.js without a window: running it in scripts and containers, what to
watch out for, its built-in API and tested recipes, from the Node.js
v26.12.1 documentation in ~/Projects/zzz/docs/node, tested in Node
26.13.1. The typesetting keeps what fits into one page, the most
important first."""
from pathlib import Path

SOFTWARE = {
    "name": "Node.js",
    "version": "26.12.1",
    "author": "Aljaž Mlinarič",
    # the folder of the scripts that make this card: this content and the
    # design in onepage.py
    "source": "https://github.com/aljazmc/libreoffice-scripts/tree/main/"
              f"scripts/{Path(__file__).parent.name}",
}


def code(*lines):
    return ("code", "\n".join(lines))


RUNNING = {"title": "Running Node headless", "chapters": [
    {"title": "In Docker", "weight": 0, "blocks": [
        code("docker run --rm \\",
             "  -v \"$PWD:/work\" -w /work \\",
             "  aljazmc/node-alpine \\",
             "  node app.mjs",
             "docker run --rm -it -p 3000:3000 \\",
             "  -v \"$PWD:/work\" -w /work \\",
             "  aljazmc/node-alpine sh"),
        ("text", "A server in a container listens on `0.0.0.0`, not "
                 "`127.0.0.1`, or `-p` cannot reach it."),
    ]},
    {"title": "Options", "weight": 0.05, "blocks": [
        ("terms", [
            ("-e, -p", "run a string; `-p` prints its value"),
            ("--input-type", "`=module` for `import` in strings"),
            ("--watch", "restart when a file changes"),
            ("--env-file=F", "load variables; `-if-exists` too"),
            ("--run NAME", "a package.json script, without npm"),
            ("--test", "the built-in test runner"),
            ("--import=M", "preload a module"),
            ("--inspect-brk", "wait for a debugger"),
            ("--permission", "allow only `--allow-fs-read=…` etc."),
            ("--max-old-space-size", "heap in MiB"),
            ("--disable-warning", "silence one warning by code"),
        ]),
    ]},
    {"title": "TypeScript directly", "weight": 0.1, "blocks": [
        ("text", "`node main.ts` strips the types and runs: nothing is "
                 "checked, so run `tsc --noEmit` too. No enums, "
                 "namespaces or parameter properties; imports end in "
                 "`.ts`."),
    ]},
    {"title": "Modules", "weight": 0.1, "blocks": [
        ("terms", [
            (".mjs, .js", "ES modules (with `\"type\": \"module\"`)"),
            (".cjs", "CommonJS: `require`, `__dirname`"),
            ("require(esm)", "works in Node 26, without top-level await"),
            ("import.meta", "`.dirname`, `.filename` in ESM"),
        ]),
    ]},
    {"title": "Package managers", "weight": 0.15, "blocks": [
        code("npm ci",
             "npm install -D pkg",
             "npm run build",
             "npx tool",
             "corepack enable",
             "pnpm install --frozen-lockfile"),
        ("text", "`npm ci` installs exactly the lockfile: the one for "
                 "CI. corepack runs the pnpm or yarn version named in "
                 "`\"packageManager\"`."),
    ]},
    {"title": "Exit codes", "weight": 0.2, "blocks": [
        ("text", "0 success, 1 an uncaught exception or unhandled "
                 "rejection, 9 bad options, 13 unsettled top-level "
                 "await, 128+N a signal. Set `process.exitCode` and "
                 "let the loop empty."),
    ]},
    {"title": "Permissions", "weight": 0.25, "blocks": [
        code("node --permission \\",
             "  --allow-fs-read=./data \\",
             "  --allow-fs-write=./out app.mjs"),
        ("text", "Everything else, the network and child processes "
                 "too, fails with `ERR_ACCESS_DENIED`."),
    ]},
    {"title": "Environment variables", "weight": 0.2, "blocks": [
        ("terms", [
            ("NODE_OPTIONS", "options for every node, also via npm"),
            ("NODE_ENV", "`production` by custom; libraries read it"),
            ("NODE_DEBUG", "`=http,net` internal debug output"),
            ("NODE_EXTRA_CA_CERTS", "a file of extra CAs"),
        ]),
    ]},
    {"title": "Profile and trace", "weight": 0.3, "blocks": [
        ("terms", [
            ("--cpu-prof", "write a `.cpuprofile` for Chrome"),
            ("--heap-prof", "the same for memory"),
            ("--trace-warnings", "a stack for every warning"),
            ("node -v", "the version; `process.versions` all"),
        ]),
    ]},
]}

PRACTICES = {"title": "Pitfalls and good practices", "chapters": [
    {"title": "Do not block the loop", "weight": 0, "blocks": [
        ("text", "300 ms of synchronous work in one request delays "
                 "every other request: measured, a fast route waited "
                 "328 ms. Move CPU work to `worker_threads`, a child "
                 "process or a queue."),
    ]},
    {"title": "Unhandled rejections", "weight": 0.05, "blocks": [
        ("text", "A rejected promise nobody handles ends Node with "
                 "exit code 1. Handle errors where they happen, and "
                 "`await` what you start."),
    ]},
    {"title": "process.exit() loses work", "weight": 0.05, "blocks": [
        ("text", "It ends at once: pending writes and logs are lost. "
                 "Set `process.exitCode = 2` and return."),
    ]},
    {"title": "Paths next to the script", "weight": 0.1, "blocks": [
        ("text", "Relative paths start from `process.cwd()`, not the "
                 "script's folder. In ESM there is no `__dirname`:"),
        code("new URL('cfg.json',",
             "  import.meta.url)",
             "join(import.meta.dirname, 'x')"),
    ]},
    {"title": "Shell injection", "weight": 0.1, "blocks": [
        ("text", "`exec('ls ' + name)` runs a shell: a name like "
                 "`x; rm -rf ~` is a command. `execFile('ls', [name])` "
                 "passes one argument."),
    ]},
    {"title": "error events", "weight": 0.15, "blocks": [
        ("text", "An `'error'` event without a listener throws and "
                 "ends the process. Adding listeners in a loop leaks: "
                 "`MaxListenersExceededWarning`."),
    ]},
    {"title": "Back-pressure", "weight": 0.15, "blocks": [
        ("text", "When `write()` returns false, wait for `'drain'`; "
                 "ignoring it buffered 2000 KiB instead of 15. "
                 "`pipeline()` does it for you."),
    ]},
    {"title": "Buffers share memory", "weight": 0.2, "blocks": [
        ("text", "`subarray` and `slice` of a Buffer are views: "
                 "copy with `Buffer.from(part)`. A string's length is "
                 "not its bytes: `Buffer.byteLength(s)` for "
                 "Content-Length."),
    ]},
    {"title": "Check, then act", "weight": 0.2, "blocks": [
        ("text", "`existsSync` then `writeFile` races: write with "
                 "`{ flag: 'wx' }` and handle `EEXIST`."),
    ]},
    {"title": "It never exits", "weight": 0.25, "blocks": [
        ("text", "A timer, socket or server keeps Node alive: clear "
                 "it, or `.unref()` it."),
    ]},
    {"title": "Install scripts wait", "weight": 0.3, "blocks": [
        ("text", "npm 11.20 runs no `postinstall` until it is allowed: "
                 "`npm install-scripts ls` lists them, "
                 "`npm install-scripts approve esbuild` allows one."),
    ]},
    {"title": "Env values are strings", "weight": 0.3, "blocks": [
        ("text", "`process.env.PORT + 1` is `\"80801\"`: "
                 "`Number(process.env.PORT)`."),
    ]},
    {"title": "No timeout by default", "weight": 0.2, "blocks": [
        ("text", "`fetch` waits as long as the server lets it: pass "
                 "`signal: AbortSignal.timeout(5000)`. "
                 "`timers/promises` timers take a `signal` too."),
    ]},
    {"title": "CommonJS and ESM", "weight": 0.25, "blocks": [
        ("bullets", [
            "`import()` of CommonJS gives `default` and the names "
            "Node can detect.",
            "`require()` of ESM gives the namespace: `.default` for "
            "the default export.",
            "JSON imports need `with { type: 'json' }`.",
        ]),
    ]},
    {"title": "Checklist", "weight": 0.35, "blocks": [
        ("bullets", [
            "`SIGTERM` closes the server, with a forced exit timer",
            "`pipeline()` for streams, with an `AbortSignal`",
            "timeouts on every request",
            "temp file, `sync`, `rename` for updates",
        ]),
    ]},
]}

API = {"title": "Headless API: node: modules", "chapters": [
    {"title": "Files", "weight": 0, "blocks": [
        code("import { readFile, writeFile,",
             "  mkdir, glob, readdir }",
             "  from 'node:fs/promises';",
             "await mkdir('out',",
             "  { recursive: true });",
             "for await (const f of",
             "    glob('**/*.md'))",
             "  console.log(f);",
             "await readdir('.',",
             "  { recursive: true })"),
        ("text", "The `*Sync` versions are fine in command-line "
                 "tools; servers use the promises."),
    ]},
    {"title": "Child processes", "weight": 0.05, "blocks": [
        code("import { execFile } from",
             "  'node:child_process';",
             "import { promisify }",
             "  from 'node:util';",
             "const run = promisify(execFile);",
             "const { stdout } = await run(",
             "  'git', ['log', '-1']);"),
        ("text", "`spawn` streams the output; `{ stdio: 'inherit' }` "
                 "passes it through."),
    ]},
    {"title": "Streams", "weight": 0.1, "blocks": [
        code("import { pipeline } from",
             "  'node:stream/promises';",
             "await pipeline(",
             "  createReadStream('a.log'),",
             "  createGzip(),",
             "  createWriteStream('a.log.gz'));"),
        ("text", "Errors and cleanup included; `signal` cancels."),
    ]},
    {"title": "HTTP", "weight": 0.15, "blocks": [
        code("import { createServer } from",
             "  'node:http';",
             "createServer((req, res) => {",
             "  res.writeHead(200, {",
             "    'content-type':",
             "      'text/plain' });",
             "  res.end('ok');",
             "}).listen(3000, '0.0.0.0');"),
        ("text", "`fetch`, `WebSocket` and Web Streams are global."),
    ]},
    {"title": "SQLite", "weight": 0.2, "blocks": [
        code("import { DatabaseSync } from",
             "  'node:sqlite';",
             "const db =",
             "  new DatabaseSync('a.db');",
             "db.exec('CREATE TABLE IF NOT '",
             "  + 'EXISTS t(id INT, name TEXT)')",
             "db.prepare(",
             "  'INSERT INTO t VALUES(?, ?)')",
             "  .run(1, 'Ana');",
             "db.prepare('SELECT * FROM t')",
             "  .all()"),
    ]},
    {"title": "More built-ins", "weight": 0.25, "blocks": [
        ("terms", [
            ("node:path", "`join`, `resolve`, `extname`"),
            ("node:crypto", "`randomUUID`, `createHash('sha256')`"),
            ("node:util", "`parseArgs`, `styleText`, `promisify`"),
            ("node:worker_threads", "CPU work off the loop"),
            ("node:readline", "lines from a stream, prompts"),
            ("node:events", "`once(emitter, 'x')` as a promise"),
            ("node:test", "`test`, `mock.timers`, coverage"),
            ("node:assert/strict", "`equal`, `deepEqual`, `rejects`"),
        ]),
    ]},
    {"title": "Workers", "weight": 0.2, "blocks": [
        code("const w = new Worker(",
             "  new URL('./fib.mjs',",
             "    import.meta.url),",
             "  { workerData: 25 });",
             "const [r] = await once(w,",
             "  'message');",
             "// fib.mjs:",
             "parentPort.postMessage(",
             "  fib(workerData));"),
    ]},
    {"title": "process", "weight": 0.3, "blocks": [
        ("terms", [
            ("argv", "`[node, script, …args]`"),
            ("env, cwd()", "variables, the current folder"),
            ("stdin, stdout", "streams; `isTTY` without pipes"),
            ("exitCode", "the status when the loop ends"),
            ("on('exit')", "last synchronous cleanup"),
        ]),
    ]},
]}

RECIPES = {"title": "Recipes", "chapters": [
    {"title": "Graceful shutdown", "weight": 0, "blocks": [
        code("for (const s of ['SIGTERM',",
             "                 'SIGINT'])",
             "  process.on(s, () => {",
             "    server.close(() =>",
             "      process.exit(0));",
             "    setTimeout(() =>",
             "      process.exit(1), 10_000)",
             "      .unref();",
             "  });"),
        ("text", "`docker stop` sends TERM, then KILL after 10 s."),
    ]},
    {"title": "Safe file updates", "weight": 0.05, "blocks": [
        code("const tmp =",
             "  `${file}.${process.pid}`;",
             "const fh = await open(tmp, 'w');",
             "await fh.writeFile(data);",
             "await fh.sync();",
             "await fh.close();",
             "await rename(tmp, file);"),
        ("text", "Readers see the old file or the new one, never half."),
    ]},
    {"title": "Lines of a big file", "weight": 0.1, "blocks": [
        code("import { createInterface } from",
             "  'node:readline';",
             "const rl = createInterface({",
             "  input: createReadStream(f),",
             "  crlfDelay: Infinity });",
             "for await (const line of rl) { }"),
    ]},
    {"title": "Tests with fake time", "weight": 0.15, "blocks": [
        code("import { test, mock } from",
             "  'node:test';",
             "test('retries', (t) => {",
             "  t.mock.timers.enable({",
             "    apis: ['setTimeout'] });",
             "  start();",
             "  t.mock.timers.tick(5000);",
             "});"),
        ("text", "`node --test` finds `*.test.*` files."),
    ]},
    {"title": "A command-line tool", "weight": 0.2, "blocks": [
        code("#!/usr/bin/env node",
             "import { parseArgs, styleText }",
             "  from 'node:util';",
             "const { values } = parseArgs({",
             "  options: { n: { type: 'string',",
             "    default: '1' } } });",
             "console.log(styleText('green',",
             "  `n = ${values.n}`));"),
        ("text", "`\"bin\"` in package.json installs it as a command."),
    ]},
    {"title": "Hash and IDs", "weight": 0.25, "blocks": [
        code("import { createHash, randomUUID }",
             "  from 'node:crypto';",
             "createHash('sha256')",
             "  .update(buf).digest('hex')",
             "randomUUID()"),
    ]},
    {"title": "Run a command, see its output", "weight": 0.15,
     "blocks": [
        code("const child = spawn('make',",
             "  ['all'], { stdio: 'inherit' });",
             "const [status] = await once(",
             "  child, 'exit');",
             "if (status !== 0)",
             "  process.exitCode = status;"),
    ]},
    {"title": "POST JSON", "weight": 0.2, "blocks": [
        code("const r = await fetch(url, {",
             "  method: 'POST',",
             "  headers: { 'content-type':",
             "    'application/json' },",
             "  body: JSON.stringify(data),",
             "  signal:",
             "    AbortSignal.timeout(5000) });"),
    ]},
    {"title": "JSON from stdin", "weight": 0.3, "blocks": [
        code("import { json } from",
             "  'node:stream/consumers';",
             "const data = await json(",
             "  process.stdin);"),
        ("text", "`curl -s api | node f.mjs`."),
    ]},
]}

DOCUMENT = {
    "title": "Node.js headless reference",
    "quarters": [RUNNING, PRACTICES, API, RECIPES],
}
