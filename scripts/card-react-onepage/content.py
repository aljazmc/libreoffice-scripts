"""React without a browser: rendering and testing it in Node, what to
watch out for, the server and hooks API and tested recipes, from the
React 19.3.1 documentation in ~/Projects/zzz/docs/react, tested with
react 19.3.1, jsdom and esbuild in Node 26. The typesetting keeps what
fits into one page, the most important first."""
from pathlib import Path

SOFTWARE = {
    "name": "React",
    "version": "19.3.1",
    "author": "Aljaž Mlinarič",
    # the folder of the scripts that make this card: this content and the
    # design in onepage.py
    "source": "https://github.com/aljazmc/libreoffice-scripts/tree/main/"
              f"scripts/{Path(__file__).parent.name}",
}


def code(*lines):
    return ("code", "\n".join(lines))


RUNNING = {"title": "Running React headless", "chapters": [
    {"title": "Render in Node", "weight": 0, "blocks": [
        code("npm install react react-dom",
             "npm install -D esbuild",
             "npx esbuild page.jsx --bundle \\",
             "  --platform=node --format=esm \\",
             "  --packages=external \\",
             "  --jsx=automatic --outdir=build",
             "node build/page.js"),
        ("text", "Node does not read JSX: esbuild (or tsc) turns it into "
                 "JavaScript first. No DOM is needed to render HTML."),
    ]},
    {"title": "To HTML", "weight": 0.05, "blocks": [
        code("import { renderToString }",
             "  from 'react-dom/server';",
             "renderToString(<List items={a} />)",
             "// <ul><li>Pen</li></ul>"),
        ("text", "`renderToString` does not wait for data: a "
                 "suspended part shows its fallback. `prerender` waits."),
    ]},
    {"title": "Static pages", "weight": 0.1, "blocks": [
        code("import { prerender }",
             "  from 'react-dom/static';",
             "const { prelude } =",
             "  await prerender(<App />);",
             "const html = await new Response(",
             "  prelude).text();"),
        ("text", "Every Suspense boundary is resolved first: static "
                 "site generation."),
    ]},
    {"title": "A new app", "weight": 0.15, "blocks": [
        code("npm create vite@latest app -- \\",
             "  --template react-ts \\",
             "  --no-interactive",
             "cd app && npm install",
             "npm run build    # dist/",
             "npm run dev -- --host 0.0.0.0"),
        ("text", "In Docker the dev server listens on `0.0.0.0`; "
                 "publish it with `-p 5173:5173`."),
    ]},
    {"title": "Tests in jsdom", "weight": 0.15, "blocks": [
        code("Object.assign(globalThis, {",
             "  IS_REACT_ACT_ENVIRONMENT:",
             "    true });",
             "const root = createRoot(el);",
             "await act(async () =>",
             "  root.render(<Counter />));",
             "await act(async () =>",
             "  button.dispatchEvent(",
             "    new window.MouseEvent('click',",
             "      { bubbles: true })));"),
        ("text", "`act` from `react` flushes renders and effects before "
                 "you look. `react-test-renderer` is deprecated."),
    ]},
    {"title": "React 19 in short", "weight": 0.3, "blocks": [
        ("bullets", [
            "Actions: `<form action={fn}>`, `useActionState`, "
            "`useFormStatus`, `useOptimistic`.",
            "`use(promise)` and `use(context)`, also inside `if`.",
            "`ref` is a prop; no `forwardRef` needed.",
            "`<Context value={v}>` is the provider.",
            "`<title>` and `<meta>` anywhere go to `<head>`.",
            "Gone: `ReactDOM.render`, `propTypes`, string refs.",
        ]),
    ]},
    {"title": "Stream to a response", "weight": 0.2, "blocks": [
        code("const { pipe } =",
             "  renderToPipeableStream(",
             "  <App />, {",
             "    onShellReady() {",
             "      res.setHeader(",
             "        'content-type',",
             "        'text/html');",
             "      pipe(res);",
             "    },",
             "    onShellError(e) {",
             "      res.statusCode = 500;",
             "      res.end('error');",
             "    },",
             "  });"),
        ("text", "The shell goes out at once, slower parts follow as "
                 "they resolve."),
    ]},
]}

PRACTICES = {"title": "Pitfalls and good practices", "chapters": [
    {"title": "State is a snapshot", "weight": 0, "blocks": [
        ("text", "`setN(n + 1)` twice adds 1, not 2: `n` is fixed for "
                 "the render. Pass an updater:"),
        code("setN(m => m + 1);",
             "setN(m => m + 1); // +2"),
    ]},
    {"title": "Do not mutate", "weight": 0.05, "blocks": [
        ("text", "`items.push(x); setItems(items)` passes the same "
                 "array: no re-render. Make new ones: "
                 "`setItems([...items, x])`, `toSorted`, `with`."),
    ]},
    {"title": "Keys", "weight": 0.05, "blocks": [
        ("text", "`key={index}` matches rows by position: after a "
                 "delete, typed text jumps to the wrong row. Use "
                 "`key={item.id}`."),
    ]},
    {"title": "Effects that run too often", "weight": 0.1, "blocks": [
        ("text", "An object or function made during render is a new "
                 "dependency every time. Depend on primitives (`id`, "
                 "not `options`) or `useMemo` it."),
    ]},
    {"title": "Stale closures", "weight": 0.1, "blocks": [
        ("text", "An interval set up in an effect with `[]` sees the "
                 "first render's state forever: the counter stops at "
                 "1. Use an updater, or list the dependency."),
    ]},
    {"title": "You might not need an effect", "weight": 0.15,
     "blocks": [
        ("bullets", [
            "Derived data: compute it during render, not in state "
            "set by an effect.",
            "User actions: do the work in the event handler.",
            "Reset state for a new user: `<Editor key={userId} />`.",
        ]),
    ]},
    {"title": "Races", "weight": 0.15, "blocks": [
        code("useEffect(() => {",
             "  let stale = false;",
             "  fetchResults(q).then(r => {",
             "    if (!stale) setResults(r);",
             "  });",
             "  return () => { stale = true; };",
             "}, [q]);"),
        ("text", "Old responses that arrive late are ignored."),
    ]},
    {"title": "Small traps", "weight": 0.2, "blocks": [
        ("bullets", [
            "`{count && <X/>}` shows `0`: `{count > 0 && <X/>}`.",
            "A component defined inside another is new on every "
            "render: its state resets. Define it at the top level.",
            "`memo` children re-render for inline `{}`, `[]` and "
            "arrow props.",
            "Changing `ref.current` renders nothing.",
            "The effect callback cannot be `async`: call an async "
            "function inside it.",
        ]),
    ]},
    {"title": "StrictMode", "weight": 0.25, "blocks": [
        ("text", "In development components render twice and effects "
                 "run, clean up and run again: on purpose, to show "
                 "missing cleanups. Production runs once."),
    ]},
    {"title": "Context is not a store", "weight": 0.3, "blocks": [
        ("text", "Every consumer re-renders when the value changes. "
                 "External stores go through "
                 "`useSyncExternalStore`."),
    ]},
    {"title": "Good practices", "weight": 0.25, "blocks": [
        ("bullets", [
            "Lazy initial state: `useState(() => parse(big))` runs "
            "once.",
            "Related state in a reducer, one `dispatch` per event.",
            "Every effect that subscribes returns its cleanup.",
            "`useEffectEvent` reads the latest props without being "
            "a dependency.",
            "Keep state minimal; derive the rest while rendering.",
        ]),
    ]},
    {"title": "Checklist", "weight": 0.35, "blocks": [
        ("bullets", [
            "updaters for state that depends on itself",
            "new arrays and objects, never mutation",
            "stable keys from the data",
            "effects only for the outside world, with cleanup",
            "StrictMode on, and tests with `act`",
        ]),
    ]},
]}

API = {"title": "Headless API and hooks", "chapters": [
    {"title": "Server and static", "weight": 0, "blocks": [
        ("terms", [
            ("renderToString", "HTML at once; fallbacks for Suspense"),
            ("renderToPipeableStream", "streams to a Node response"),
            ("renderToReadableStream", "a Web stream, for edge servers"),
            ("prerender", "`react-dom/static`, waits for all data"),
            ("hydrateRoot", "attach React to server HTML"),
            ("createRoot", "render into an element"),
        ]),
    ]},
    {"title": "Hydration", "weight": 0.05, "blocks": [
        code("hydrateRoot(",
             "  document.getElementById('root'),",
             "  <App />);"),
        ("text", "The first client render must give the same HTML: "
                 "dates, `Math.random()` and `window` checks during "
                 "render cause mismatches."),
    ]},
    {"title": "State hooks", "weight": 0.1, "blocks": [
        ("terms", [
            ("useState", "`[v, setV]`; `useState(() => init())` lazy"),
            ("useReducer", "`(reducer, init)` for related state"),
            ("useActionState", "`(action, init)` for forms"),
            ("useOptimistic", "show a result before it is saved"),
            ("useSyncExternalStore", "subscribe to outside state"),
        ]),
    ]},
    {"title": "Effects and refs", "weight": 0.1, "blocks": [
        ("terms", [
            ("useEffect", "sync with the outside after paint"),
            ("useLayoutEffect", "before paint, to measure"),
            ("useEffectEvent", "read latest props in an effect"),
            ("useRef", "a box that survives renders"),
            ("useImperativeHandle", "what a ref shows"),
        ]),
    ]},
    {"title": "Speed and data", "weight": 0.15, "blocks": [
        ("terms", [
            ("useMemo", "cache a computation"),
            ("useCallback", "cache a function"),
            ("memo(C)", "skip renders with equal props"),
            ("useTransition", "mark updates as not urgent"),
            ("useDeferredValue", "show the old value meanwhile"),
            ("use(p)", "read a promise or context"),
            ("lazy, Suspense", "load code and data on demand"),
        ]),
        ("text", "The React Compiler adds the memoising itself."),
    ]},
    {"title": "A component", "weight": 0.2, "blocks": [
        code("function Item({ name, price = 0,",
             "                onBuy }) {",
             "  const [n, setN] = useState(1);",
             "  return (",
             "    <li>",
             "      {name}:",
             "      {(price * n).toFixed(2)}",
             "      <button onClick={() =>",
             "        onBuy(n)}>Buy</button>",
             "    </li>",
             "  );",
             "}"),
        ("text", "Default values instead of `defaultProps`."),
    ]},
    {"title": "Error boundaries", "weight": 0.25, "blocks": [
        ("text", "Still a class with `getDerivedStateFromError`; "
                 "`createRoot(el, { onUncaughtError })` logs the "
                 "rest."),
    ]},
    {"title": "Portals and refs", "weight": 0.25, "blocks": [
        code("createPortal(<Dialog />,",
             "  document.body)",
             "<input ref={el => {",
             "  el.focus();",
             "  return () => { };",
             "}} />"),
        ("text", "A ref callback may return its cleanup."),
    ]},
    {"title": "Form status", "weight": 0.3, "blocks": [
        ("text", "`useFormStatus()` gives `pending` and `data` of the "
                 "form around a component: a submit button that knows "
                 "it is busy."),
    ]},
]}

RECIPES = {"title": "Recipes", "chapters": [
    {"title": "A page with data", "weight": 0, "blocks": [
        code("function Quote({ id }) {",
             "  const q = use(load(id));",
             "  return <blockquote>{q}",
             "    </blockquote>;",
             "}",
             "<Suspense fallback=\"…\">",
             "  <Quote id=\"9\" />",
             "</Suspense>"),
        ("text", "`load` must return the same promise for the same "
                 "id, from a cache: a new promise every render "
                 "suspends forever."),
    ]},
    {"title": "A form with an action", "weight": 0.05, "blocks": [
        code("const [err, save, pending] =",
             "  useActionState(",
             "    async (prev, form) => {",
             "      const r = await post(",
             "        form.get('name'));",
             "      return r.ok ? null",
             "        : 'Failed';",
             "    }, null);",
             "<form action={save}>",
             "  <input name=\"name\" />",
             "  <button disabled={pending}>",
             "    Save</button>",
             "</form>"),
    ]},
    {"title": "A list from state", "weight": 0.1, "blocks": [
        code("const [items, setItems] =",
             "  useState([]);",
             "const add = x =>",
             "  setItems(a => [...a, x]);",
             "const del = id =>",
             "  setItems(a =>",
             "    a.filter(i => i.id !== id));"),
    ]},
    {"title": "Context", "weight": 0.25, "blocks": [
        code("const Theme =",
             "  createContext('light');",
             "<Theme value=\"dark\">",
             "  <App />",
             "</Theme>",
             "const t = use(Theme);"),
    ]},
    {"title": "A custom hook", "weight": 0.15, "blocks": [
        code("function useOnline() {",
             "  return useSyncExternalStore(",
             "    cb => {",
             "      addEventListener(",
             "        'online', cb);",
             "      return () =>",
             "        removeEventListener(",
             "          'online', cb);",
             "    },",
             "    () => navigator.onLine,",
             "    () => true); // on the server",
             "}"),
    ]},
    {"title": "Write static HTML files", "weight": 0.2, "blocks": [
        code("for (const p of pages) {",
             "  const { prelude } =",
             "    await prerender(",
             "      <Page {...p} />);",
             "  await writeFile(`dist/${p.slug}`",
             "    + '.html', '<!doctype html>'",
             "    + await new Response(prelude)",
             "      .text());",
             "}"),
    ]},
    {"title": "A reducer", "weight": 0.1, "blocks": [
        code("function reducer(s, a) {",
             "  switch (a.type) {",
             "    case 'add':",
             "      return [...s, a.item];",
             "    case 'del':",
             "      return s.filter(i =>",
             "        i.id !== a.id);",
             "    default:",
             "      throw new Error(a.type);",
             "  }",
             "}",
             "const [items, dispatch] =",
             "  useReducer(reducer, []);"),
    ]},
    {"title": "Search while typing", "weight": 0.2, "blocks": [
        code("const [q, setQ] = useState('');",
             "const dq = useDeferredValue(q);",
             "<input value={q} onChange={e =>",
             "  setQ(e.target.value)} />",
             "<Results query={dq} />"),
    ]},
]}

DOCUMENT = {
    "title": "React headless reference",
    "quarters": [RUNNING, PRACTICES, API, RECIPES],
}
