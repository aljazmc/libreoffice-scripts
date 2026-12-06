"""TypeScript without an editor: the native tsc 7 on the command line,
what to watch out for, the type system and tested recipes, from the
TypeScript 7.0.2 documentation in ~/Projects/zzz/docs/typescript, tested
with tsc 7.0.2 and Node 26. The typesetting keeps what fits into one
page, the most important first."""
from pathlib import Path

SOFTWARE = {
    "name": "TypeScript",
    "version": "7.0.2",
    "author": "Aljaž Mlinarič",
    # the folder of the scripts that make this card: this content and the
    # design in onepage.py
    "source": "https://github.com/aljazmc/libreoffice-scripts/tree/main/"
              f"scripts/{Path(__file__).parent.name}",
}


def code(*lines):
    return ("code", "\n".join(lines))


RUNNING = {"title": "Running tsc headless", "chapters": [
    {"title": "Set up", "weight": 0, "blocks": [
        code("docker run --rm -it \\",
             "  -v \"$PWD:/work\" -w /work \\",
             "  aljazmc/node-alpine sh",
             "npm install -D typescript@7 \\",
             "  @types/node@26",
             "npx tsc --init",
             "npx tsc --noEmit"),
        ("text", "`--noEmit` only checks: the step for CI. Exit status "
                 "0 means no errors, 1 errors."),
    ]},
    {"title": "TypeScript 7", "weight": 0.05, "blocks": [
        ("bullets", [
            "The compiler is a native Go binary, many times faster, "
            "checking in parallel: `--checkers 4`, `--builders 2`.",
            "The old JavaScript API, `require('typescript')`, is gone; "
            "its successor is `typescript/unstable/*`. Tools that need "
            "the old one need TypeScript 6.",
            "Files named on the command line with a tsconfig.json "
            "present: error TS5112, unless `--ignoreConfig`.",
        ]),
    ]},
    {"title": "Commands", "weight": 0.1, "blocks": [
        ("terms", [
            ("tsc", "build the project of ./tsconfig.json"),
            ("tsc -p dir", "another project"),
            ("tsc -b", "projects with references, if outdated"),
            ("tsc -w", "check again on every change"),
            ("--showConfig", "the final settings, with `extends`"),
            ("--pretty false", "one line per error, for tools"),
            ("--listFiles", "every file in the program"),
            ("--extendedDiagnostics", "time and memory"),
        ]),
    ]},
    {"title": "Node runs .ts", "weight": 0.15, "blocks": [
        ("text", "`node main.ts` strips the types and runs: **nothing "
                 "is checked**. Only erasable syntax works: no enums, "
                 "namespaces with code or parameter properties "
                 "(`ERR_UNSUPPORTED_TYPESCRIPT_SYNTAX`), and imports "
                 "end in `.ts`. `\"erasableSyntaxOnly\": true` makes "
                 "tsc report them as TS1294."),
    ]},
    {"title": "Errors by number", "weight": 0.25, "blocks": [
        ("text", "TS2322 not assignable, TS2345 a bad argument, TS2339 "
                 "no such property, TS2591 a missing `@types` package, "
                 "TS18048 possibly undefined. The codes are searchable."),
    ]},
    {"title": "The tsconfig of --init", "weight": 0.1, "blocks": [
        code("\"module\": \"nodenext\",",
             "\"target\": \"esnext\",",
             "\"types\": [],",
             "\"strict\": true,",
             "\"noUncheckedIndexedAccess\": true,",
             "\"exactOptionalPropertyTypes\":",
             "  true,",
             "\"verbatimModuleSyntax\": true,",
             "\"isolatedModules\": true,",
             "\"moduleDetection\": \"force\",",
             "\"skipLibCheck\": true"),
        ("text", "Add `\"types\": [\"node\"]`, `rootDir` and `outDir`."),
    ]},
    {"title": "Check JavaScript too", "weight": 0.2, "blocks": [
        code("// @ts-check",
             "/** @param {string} s",
             "    @returns {number} */",
             "const len = (s) => s.length;"),
        ("text", "JSDoc types in plain `.js`; `allowJs` and `checkJs` "
                 "check a whole project."),
    ]},
    {"title": "Strictness", "weight": 0.2, "blocks": [
        ("terms", [
            ("strict", "`noImplicitAny`, `strictNullChecks` and more"),
            ("noUncheckedIndexedAccess", "`a[i]` may be undefined"),
            ("exactOptionalPropertyTypes", "`?:` is not `undefined`"),
            ("noImplicitReturns", "every path returns"),
            ("noFallthroughCasesInSwitch", "no silent fall-through"),
        ]),
    ]},
    {"title": "Gone in 7", "weight": 0.3, "blocks": [
        ("text", "Deprecated in 6.0: `target es5`, `downlevelIteration`, "
                 "`moduleResolution node10` and `classic`, `module amd` "
                 "and `umd`, `baseUrl`, `outFile`, `esModuleInterop` "
                 "false."),
    ]},
]}

PRACTICES = {"title": "Pitfalls and good practices", "chapters": [
    {"title": "Types do not check data", "weight": 0, "blocks": [
        ("text", "`JSON.parse` and `res.json()` return `any`, and `as` "
                 "believes anything: `u.address.city` then throws at "
                 "run time. Take `unknown` and validate it at the "
                 "boundary, with a guard or a schema."),
    ]},
    {"title": "Types are erased", "weight": 0.05, "blocks": [
        ("text", "There is no `instanceof` for an interface: \"'X' "
                 "only refers to a type\". Tell types apart by a "
                 "`kind` field or `in`."),
    ]},
    {"title": "Equal shapes, equal types", "weight": 0.1, "blocks": [
        ("text", "An `OrderId` and a `UserId` that are both `string` "
                 "mix freely. Brand them (see the recipes)."),
    ]},
    {"title": "any spreads", "weight": 0.1, "blocks": [
        ("text", "`process.env.PORT + 1` typed `any` is `\"80801\"`. "
                 "`unknown` makes you convert first."),
    ]},
    {"title": "Narrowing does not last", "weight": 0.15, "blocks": [
        ("text", "After `if (o.name)`, a function call may change "
                 "`o.name`: TypeScript keeps the narrowing anyway. Copy "
                 "it into a `const` first."),
    ]},
    {"title": "Unsound corners", "weight": 0.15, "blocks": [
        ("bullets", [
            "Arrays are covariant: a `Cat` goes into `Animal[]` that "
            "is a `Dog[]`. Take `readonly T[]` as input.",
            "Method-syntax parameters are bivariant: write "
            "`handle: (e: E) => void`.",
            "A type predicate `x is T` is trusted, not checked.",
            "`Object.keys(o)` is `string[]`: objects may have more "
            "keys.",
        ]),
    ]},
    {"title": "Only at compile time", "weight": 0.2, "blocks": [
        ("text", "`readonly` and `as const` stop nobody at run time: "
                 "`Object.freeze` does. `?:` says nothing about a JSON "
                 "`null`."),
    ]},
    {"title": "Errors do not stop emit", "weight": 0.2, "blocks": [
        ("text", "tsc writes JavaScript despite type errors, and Node "
                 "ignores types completely: run `tsc --noEmit` in CI, "
                 "or set `noEmitOnError`."),
    ]},
    {"title": "A fresh project", "weight": 0.25, "blocks": [
        ("text", "`\"types\": []` hides `@types/node`: `process` is "
                 "unknown, TS2591. npm 11 writes `\"type\": "
                 "\"commonjs\"`, so `export` fails under "
                 "`verbatimModuleSyntax` with TS1295: set `\"module\"`."),
    ]},
    {"title": "Smaller surprises", "weight": 0.3, "blocks": [
        ("bullets", [
            "`{}` is any value but null and undefined; use `object` or "
            "`Record<string, unknown>`.",
            "Excess property checks apply to fresh literals only.",
            "`paths` in tsconfig do not exist for Node: use "
            "`\"imports\"` in package.json.",
            "`let` and arrays widen `'up'` to `string`: `as const`.",
        ]),
    ]},
    {"title": "A missing await", "weight": 0.2, "blocks": [
        ("text", "`if (isAdmin())` tests a promise: always true. tsc "
                 "reports it in conditions (TS2801); a linter finds "
                 "other floating promises."),
    ]},
    {"title": "Optional is not undefined", "weight": 0.25, "blocks": [
        ("text", "With `exactOptionalPropertyTypes`, `{ a?: number }` "
                 "refuses `{ a: undefined }`: leave the key out, or "
                 "write `a?: number | undefined`."),
    ]},
    {"title": "No run-time behaviour", "weight": 0.3, "blocks": [
        ("bullets", [
            "Overloads are not dispatch: one body handles all cases.",
            "A `void` callback may return a value; it is ignored.",
            "`target` changes syntax, not APIs: no polyfills.",
            "Decorators compile with tsc; Node cannot run them yet.",
        ]),
    ]},
    {"title": "Checklist", "weight": 0.35, "blocks": [
        ("bullets", [
            "`strict` and `noUncheckedIndexedAccess` from day one",
            "`unknown` and validation for outside data",
            "`satisfies` and annotations, not `as`",
            "`import type`; `as const` objects, no enums",
            "`tsc --noEmit` in CI",
        ]),
    ]},
]}

API = {"title": "The type system", "chapters": [
    {"title": "Unions and narrowing", "weight": 0, "blocks": [
        code("type Shape =",
             "  | { kind: 'circle'; r: number }",
             "  | { kind: 'square'; s: number };",
             "function area(x: Shape) {",
             "  switch (x.kind) {",
             "    case 'circle':",
             "      return Math.PI * x.r ** 2;",
             "    case 'square':",
             "      return x.s ** 2;",
             "    default:",
             "      const n: never = x;",
             "      return n;",
             "  }",
             "}"),
        ("text", "`never` fails to compile when a new kind is not "
                 "handled. Also `typeof`, `in`, `instanceof`, `===`."),
    ]},
    {"title": "Generics", "weight": 0.05, "blocks": [
        code("function first<T>(a: readonly T[])",
             "  : T | undefined { return a[0]; }",
             "function get<T,",
             "  K extends keyof T>(o: T, k: K)",
             "  : T[K] { return o[k]; }"),
    ]},
    {"title": "Utility types", "weight": 0.1, "blocks": [
        ("terms", [
            ("Partial<T>", "every property optional; `Required`"),
            ("Readonly<T>", "no writes"),
            ("Pick<T, K>", "some properties; `Omit<T, K>` the rest"),
            ("Record<K, V>", "an object of V by keys K"),
            ("ReturnType<F>", "and `Parameters<F>`"),
            ("Awaited<T>", "what a promise resolves to"),
            ("NonNullable<T>", "without null and undefined"),
            ("Extract<U, X>", "and `Exclude` for unions"),
        ]),
    ]},
    {"title": "Imports of types", "weight": 0.3, "blocks": [
        ("text", "`import type { User } from './u.ts'` disappears from "
                 "the output; `verbatimModuleSyntax` requires it for "
                 "type-only imports."),
    ]},
    {"title": "Mapped and conditional", "weight": 0.15, "blocks": [
        code("type Opt<T> = {",
             "  [K in keyof T]?: T[K] };",
             "type Getters<T> = {",
             "  [K in keyof T as",
             "    `get${Capitalize<",
             "      string & K>}`]:",
             "    () => T[K] };",
             "type Elem<T> =",
             "  T extends (infer E)[] ? E : T;"),
    ]},
    {"title": "satisfies, as const", "weight": 0.2, "blocks": [
        code("const cfg = {",
             "  port: 8080, host: 'x',",
             "} satisfies Record<string,",
             "             string | number>;",
             "const n: number = cfg.port;"),
        ("text", "`satisfies` checks without widening: `port` stays a "
                 "number. `as` would silence errors instead."),
    ]},
    {"title": "Guards and assertions", "weight": 0.25, "blocks": [
        code("function isUser(v: unknown)",
             "  : v is { name: string } {",
             "  return typeof v === 'object'",
             "    && v !== null && 'name' in v",
             "    && typeof v.name === 'string';",
             "}",
             "function assert(c: unknown):",
             "  asserts c {",
             "  if (!c) throw new Error();",
             "}"),
    ]},
    {"title": "Operators on types", "weight": 0.15, "blocks": [
        ("terms", [
            ("keyof T", "the union of T's keys"),
            ("typeof v", "the type of a value"),
            ("T[K]", "the type of a property"),
            ("T[number]", "the element type of an array"),
            ("${number}px", "in backticks: a template literal type"),
            ("unknown, never", "the top and bottom types"),
        ]),
    ]},
]}

RECIPES = {"title": "Recipes", "chapters": [
    {"title": "Enums without enum", "weight": 0, "blocks": [
        code("const Role = {",
             "  Admin: 'admin',",
             "  User: 'user',",
             "} as const;",
             "type Role = (typeof Role)",
             "  [keyof typeof Role];"),
        ("text", "Erasable, so Node runs it as it is."),
    ]},
    {"title": "Branded IDs", "weight": 0.05, "blocks": [
        code("type OrderId = string &",
             "  { readonly __brand: 'OrderId' };",
             "const asOrderId = (s: string) =>",
             "  s as OrderId;"),
        ("text", "A plain string or a `UserId` no longer fits."),
    ]},
    {"title": "A result instead of throw", "weight": 0.1, "blocks": [
        code("type Result<T, E = Error> =",
             "  | { ok: true; value: T }",
             "  | { ok: false; error: E };",
             "const r = parse(s);",
             "if (r.ok) use(r.value);"),
    ]},
    {"title": "Validate at the boundary", "weight": 0.15, "blocks": [
        code("const data: unknown =",
             "  await res.json();",
             "if (!isUser(data))",
             "  throw new Error('bad user');",
             "data.name; // string"),
    ]},
    {"title": "Typed events", "weight": 0.2, "blocks": [
        code("type Events = {",
             "  save: { id: string };",
             "  quit: undefined;",
             "};",
             "function on<",
             "  K extends keyof Events>(k: K,",
             "  f: (e: Events[K]) => void) { }"),
    ]},
    {"title": "A library", "weight": 0.25, "blocks": [
        ("text", "Compile with tsc: `\"declaration\": true` writes the "
                 "`.d.ts` files and `rewriteRelativeImportExtensions` "
                 "turns `./x.ts` into `./x.js`. Point `\"types\"` and "
                 "`\"exports\"` in package.json at them."),
    ]},
    {"title": "Type tests", "weight": 0.3, "blocks": [
        code("// @ts-expect-error: not a number",
             "area({ kind: 'circle', r: '1' });"),
        ("text", "fails the build when the error goes away."),
    ]},
    {"title": "A label for every case", "weight": 0.1, "blocks": [
        code("type Status = 'draft' | 'live';",
             "const label: Record<Status,",
             "    string> = {",
             "  draft: 'Osnutek',",
             "  live: 'Objavljeno',",
             "};"),
        ("text", "A new status fails to compile until it has a label."),
    ]},
    {"title": "Filter out null", "weight": 0.15, "blocks": [
        code("const n = [1, null, 2]",
             "  .filter(x => x !== null);",
             "// number[], since TS 5.5"),
    ]},
    {"title": "Deeply read-only", "weight": 0.2, "blocks": [
        code("type DeepReadonly<T> = {",
             "  readonly [K in keyof T]:",
             "    DeepReadonly<T[K]> };"),
    ]},
    {"title": "A typed fetch", "weight": 0.2, "blocks": [
        code("async function getJson<T>(",
             "  url: string,",
             "  guard: (v: unknown) => v is T,",
             "): Promise<T> {",
             "  const r = await fetch(url);",
             "  const v: unknown =",
             "    await r.json();",
             "  if (!guard(v))",
             "    throw new Error(url);",
             "  return v;",
             "}"),
    ]},
    {"title": "Scripts of a package", "weight": 0.25, "blocks": [
        code("\"type\": \"module\",",
             "\"scripts\": {",
             "  \"check\": \"tsc --noEmit\",",
             "  \"test\": \"node --test\",",
             "  \"start\": \"node src/main.ts\"",
             "}"),
    ]},
]}

DOCUMENT = {
    "title": "TypeScript headless reference",
    "quarters": [RUNNING, PRACTICES, API, RECIPES],
}
