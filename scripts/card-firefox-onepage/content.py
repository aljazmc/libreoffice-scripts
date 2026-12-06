"""Firefox without a window: headless runs from the command line, what
fails silently, the Marionette protocol and tested recipes, from the
Firefox 153.7.0esr documentation in ~/Projects/zzz/docs/firefox, tested
with firefox-esr 153.8.0esr and the Python standard library. The
typesetting keeps what fits into one page, the most important first."""
from pathlib import Path

SOFTWARE = {
    "name": "Firefox",
    "version": "153.7.0esr",
    "author": "Aljaž Mlinarič",
    # the folder of the scripts that make this card: this content and the
    # design in onepage.py
    "source": "https://github.com/aljazmc/libreoffice-scripts/tree/main/"
              f"scripts/{Path(__file__).parent.name}",
}


def code(*lines):
    return ("code", "\n".join(lines))


RUNNING = {"title": "Running Firefox headless", "chapters": [
    {"title": "A screenshot", "weight": 0, "blocks": [
        code("firefox --headless --no-remote \\",
             "  --profile \"$(mktemp -d)\" \\",
             "  --screenshot \"$PWD/out.png\" \\",
             "  --window-size=1280,800 \\",
             "  https://example.org/"),
        ("text", "One PNG at the load event. Give an **absolute** "
                 "path: with a relative one no file appeared anywhere, "
                 "and Firefox still exited with 0."),
    ]},
    {"title": "Options", "weight": 0.05, "blocks": [
        ("terms", [
            ("--headless", "no window, the same engine"),
            ("--no-remote", "never talk to a running Firefox"),
            ("--profile DIR", "a profile of its own; `mktemp -d`"),
            ("--window-size=W,H", "default 1366×768, at least 500 wide"),
            ("--marionette", "automation on TCP port 2828"),
            ("--remote-debugging-port", "WebDriver BiDi, default 9222"),
            ("--remote-allow-system-access", "the chrome context"),
        ]),
        ("text", "`MOZ_HEADLESS=1`, `MOZ_HEADLESS_WIDTH` and "
                 "`_HEIGHT` do the same through the environment."),
    ]},
    {"title": "Always a fresh profile", "weight": 0.1, "blocks": [
        ("text", "Without `--no-remote` and a temporary profile a "
                 "headless run can open its page in your desktop "
                 "Firefox, with your cookies and extensions, and "
                 "return at once."),
    ]},
    {"title": "Three ways to drive it", "weight": 0.1, "blocks": [
        ("terms", [
            ("Marionette", "Firefox's own: JSON over TCP, the W3C "
                           "WebDriver commands plus extras"),
            ("WebDriver BiDi", "WebSocket: events for console, "
                               "network, navigation"),
            ("geckodriver", "HTTP for Selenium, on top of "
                            "Marionette; not needed"),
        ]),
        ("text", "Firefox no longer ships CDP, the Chrome protocol."),
    ]},
    {"title": "Headless is not a sandbox", "weight": 0.15, "blocks": [
        ("bullets", [
            "WebGL runs on the real GPU; page compositing is "
            "software, screenshots are exact.",
            "The real audio device opens: pages can make sound.",
            "Network and storage are real: use a local server and a "
            "temporary profile.",
        ]),
    ]},
    {"title": "Test pages from a script", "weight": 0.2, "blocks": [
        ("text", "The pattern of the docs: the page runs its cases on "
                 "load and writes results as JSON into the page; the "
                 "script navigates, polls for a `data-done` flag, reads "
                 "the JSON and screenshots marked elements."),
    ]},
    {"title": "Prefs for tests", "weight": 0.3, "blocks": [
        ("terms", [
            ("media.navigator.streams.fake", "fake camera and mic"),
            ("media.navigator.permission.disabled", "no prompt"),
            ("dom.webgpu.enabled", "WebGPU, off by default"),
            ("marionette.port", "0 for a free port"),
        ]),
        ("text", "Write them into `user.js` in the profile."),
    ]},
    {"title": "Leftover browsers", "weight": 0.15, "blocks": [
        ("text", "A script that dies leaves Firefox running, and the "
                 "next one cannot get port 2828. Quit with "
                 "`Marionette:Quit` in a `finally`, and look for "
                 "leftovers:"),
        code("pgrep -a firefox |",
             "  grep -- --marionette"),
        ("text", "Kill them by pid: `pkill -f` with that pattern "
                 "matches the shell that runs it."),
    ]},
    {"title": "This installation", "weight": 0.25, "blocks": [
        ("text", "firefox-esr from Debian; WebGL 1 and 2 on Mesa iris "
                 "(Intel UHD 620), audio through pulse-rust; "
                 "`about:support` holds the rest."),
    ]},
    {"title": "Start for BiDi", "weight": 0.35, "blocks": [
        code("firefox --headless --no-remote \\",
             "  --profile \"$(mktemp -d)\" \\",
             "  --remote-debugging-port=9222",
             "# ws://127.0.0.1:9222/session"),
    ]},
]}

PRACTICES = {"title": "Pitfalls and good practices", "chapters": [
    {"title": "Silent failures", "weight": 0, "blocks": [
        ("bullets", [
            "`fetch()` resolves for 404 and 500: check `r.ok`.",
            "WebGL never throws: `getError()`, `COMPILE_STATUS`.",
            "A WebGL canvas read in a later task is blank.",
            "`AudioContext.resume()` without a gesture never settles.",
            "Permission prompts are never shown, so their promises "
            "wait forever.",
            "Rejections inside a worker do not reach the page.",
        ]),
    ]},
    {"title": "Missing in this Firefox", "weight": 0.05, "blocks": [
        ("text", "`SharedArrayBuffer` without cross-origin isolation, "
                 "fetch upload streams (sent as \"[object "
                 "ReadableStream]\"), MediaRecorder MP4 and VP9, "
                 "`CompressionStream('zstd')`, WebGPU unless enabled, "
                 "Web Serial, USB, HID and Bluetooth. Detect features; "
                 "never read the user agent."),
    ]},
    {"title": "A click is not a gesture", "weight": 0.1, "blocks": [
        ("text", "`element.click()` from a script does not unlock "
                 "audio, fullscreen or the clipboard. "
                 "`WebDriver:ElementClick` does: it is hit-tested like "
                 "a real click, so overlays intercept it."),
    ]},
    {"title": "Origins", "weight": 0.1, "blocks": [
        ("bullets", [
            "`localhost` and `127.0.0.1` are secure contexts, and "
            "different origins.",
            "`file://` pages have the origin `null`; automation prefs "
            "relax it, so serve test pages over http.",
            "Navigating to a `data:` URL failed: \"unsupported "
            "operation\".",
        ]),
    ]},
    {"title": "Timers", "weight": 0.15, "blocks": [
        ("text", "`performance.now()` steps by 1 ms, 0.02 ms with "
                 "COOP and COEP headers. Background tabs run timers "
                 "about once a second: measured 1027 ms."),
    ]},
    {"title": "Script results are JSON", "weight": 0.15, "blocks": [
        ("text", "A `Map` came back as `{}`; `undefined` and `NaN` "
                 "become null, dates strings. Convert in the page."),
    ]},
    {"title": "Waiting", "weight": 0.2, "blocks": [
        ("text", "`Navigate` returns at `load`: later content needs a "
                 "poll or the implicit timeout. Element references die "
                 "with their document: \"stale element reference\". "
                 "`ExecuteAsyncScript` must call its callback, within "
                 "30 s by default."),
    ]},
    {"title": "Sandboxed scripts", "weight": 0.25, "blocks": [
        ("text", "Scripts see `var` and `window.x` globals of the "
                 "page, not its `let` and `const`. "
                 "`navigator.webdriver` is true, and some sites act on "
                 "it."),
    ]},
    {"title": "One client per browser", "weight": 0.3, "blocks": [
        ("text", "Marionette takes one connection and one session. "
                 "For parallel runs start more Firefoxes with "
                 "`marionette.port` 0 and read the port from "
                 "`MarionetteActivePort` in the profile."),
    ]},
    {"title": "Sanitised values", "weight": 0.35, "blocks": [
        ("text", "The WebGL renderer reads \"Intel(R) HD Graphics 400, "
                 "or similar\" for a UHD 620; device labels stay empty "
                 "until permission. Do not fingerprint, detect "
                 "features:"),
        code("if ('cancelAndHoldAtTime' in",
             "    AudioParam.prototype) { … }"),
    ]},
    {"title": "Release resources", "weight": 0.4, "blocks": [
        ("text", "`VideoFrame.close()`, `loseContext()` for WebGL, "
                 "`AudioContext.close()`, `worker.terminate()`, "
                 "`URL.revokeObjectURL`: long test runs leak "
                 "otherwise."),
    ]},
    {"title": "Autoplay", "weight": 0.45, "blocks": [
        ("text", "Sound needs a user gesture (`media.autoplay.default` "
                 "is 1); muted video may play. Test pages use "
                 "`ElementClick`, or set the pref to 0."),
    ]},
]}

API = {"title": "Headless API: Marionette", "chapters": [
    {"title": "The protocol", "weight": 0, "blocks": [
        ("terms", [
            ("transport", "TCP; every packet is `length:JSON`"),
            ("hello", "`{\"applicationType\": \"gecko\", "
                      "\"marionetteProtocol\": 3}`"),
            ("command", "`[0, id, \"WebDriver:Navigate\", {…}]`"),
            ("response", "`[1, id, error or null, result]`"),
        ]),
        ("text", "87 commands: the W3C WebDriver ones as "
                 "`WebDriver:*`, Firefox's own as `Marionette:*`."),
    ]},
    {"title": "Pages and scripts", "weight": 0.05, "blocks": [
        ("terms", [
            ("NewSession", "first, once per connection"),
            ("Navigate", "`{url}`; also `Back`, `Forward`, `Refresh`"),
            ("GetCurrentURL", "and `GetTitle`, `GetPageSource`"),
            ("ExecuteScript", "`{script, args}`; `return` a value"),
            ("ExecuteAsyncScript", "the last argument is the callback"),
            ("SetTimeouts", "`{script, pageLoad, implicit}` in ms"),
        ]),
    ]},
    {"title": "Elements", "weight": 0.1, "blocks": [
        ("terms", [
            ("FindElement", "`{using: 'css selector', value}`"),
            ("FindElements", "a list; empty when nothing matches"),
            ("ElementClick", "a real, hit-tested click"),
            ("ElementSendKeys", "`{id, text}` types"),
            ("GetElementText", "and `GetElementAttribute`, `…Rect`"),
            ("PerformActions", "pointer and key sequences"),
        ]),
        ("text", "An element is `{\"element-6066-11e4-a52e-"
                 "4f735466cecf\": id}` in results and arguments."),
    ]},
    {"title": "Output", "weight": 0.15, "blocks": [
        ("terms", [
            ("TakeScreenshot", "`{full: true}` or `{id}`: base64 PNG"),
            ("Print", "`{}` gives a base64 PDF; page size, margins"),
            ("GetCookies", "and `AddCookie`, `DeleteAllCookies`"),
            ("AcceptAlert", "`DismissAlert`, `GetAlertText`"),
            ("Marionette:Quit", "closes Firefox cleanly"),
        ]),
    ]},
    {"title": "WebDriver BiDi", "weight": 0.25, "blocks": [
        ("text", "With `--remote-debugging-port` a WebSocket gives "
                 "events: `session.subscribe` to `log.entryAdded` for "
                 "console messages, `network.beforeRequestSent`, and "
                 "network interception; 65 commands, 25 events."),
    ]},
    {"title": "Windows and frames", "weight": 0.2, "blocks": [
        ("terms", [
            ("NewWindow", "`{type: 'tab'}` or `'window'`"),
            ("GetWindowHandles", "all; `SwitchToWindow` `{handle}`"),
            ("SetWindowRect", "`{width, height}` resizes"),
            ("SwitchToFrame", "`{id}` an iframe; `SwitchToParentFrame`"),
        ]),
    ]},
    {"title": "Print options", "weight": 0.2, "blocks": [
        code("{\"orientation\": \"landscape\",",
             " \"background\": True,",
             " \"page\": {\"width\": 21.0,",
             "          \"height\": 29.7},",
             " \"margin\": {\"top\": 1,",
             "   \"bottom\": 1, \"left\": 1,",
             "   \"right\": 1}}"),
        ("text", "centimetres: a landscape A4 PDF, 842 × 596 pt."),
    ]},
    {"title": "Errors", "weight": 0.25, "blocks": [
        ("terms", [
            ("no such element", "nothing matched, yet"),
            ("stale element reference", "the document changed"),
            ("element click intercepted", "something lies on top"),
            ("script timeout", "an async script never called back"),
            ("unsupported operation", "e.g. the chrome context "
                                      "without its flag"),
            ("javascript error", "the page script threw"),
        ]),
    ]},
]}

RECIPES = {"title": "Recipes", "chapters": [
    {"title": "A client in Python", "weight": 0, "blocks": [
        code("def recv(s, buf=b\"\"):",
             "    while b\":\" not in buf:",
             "        buf += s.recv(65536)",
             "    n, _, rest = buf.partition(",
             "        b\":\")",
             "    while len(rest) < int(n):",
             "        rest += s.recv(65536)",
             "    return json.loads(",
             "        rest[:int(n)])",
             "",
             "def send(s, i, name, p={}):",
             "    d = json.dumps(",
             "        [0, i, name, p]).encode()",
             "    s.sendall(str(len(d)).encode()",
             "              + b\":\" + d)",
             "    _, _, err, res = recv(s)",
             "    if err:",
             "        raise RuntimeError(",
             "            err[\"error\"])",
             "    return res"),
        ("text", "Enough for one command at a time; standard library "
                 "only."),
    ]},
    {"title": "Start, use, quit", "weight": 0.05, "blocks": [
        code("ff = subprocess.Popen([\"firefox\",",
             "    \"--headless\", \"--marionette\",",
             "    \"--no-remote\", \"--profile\",",
             "    tempfile.mkdtemp()])",
             "s = socket.create_connection(",
             "    (\"127.0.0.1\", 2828))  # retry",
             "recv(s)  # the hello",
             "send(s, 1, \"WebDriver:NewSession\")",
             "send(s, 2, \"WebDriver:Navigate\",",
             "     {\"url\": url})",
             "send(s, 3, \"Marionette:Quit\")"),
    ]},
    {"title": "Run JavaScript", "weight": 0.1, "blocks": [
        code("r = send(s, 4,",
             "    \"WebDriver:ExecuteScript\",",
             "    {\"script\": \"return \"",
             "     \"document.title\",",
             "     \"args\": []})[\"value\"]"),
    ]},
    {"title": "A PDF and a screenshot", "weight": 0.15, "blocks": [
        code("pdf = send(s, 5,",
             "    \"WebDriver:Print\",",
             "    {})[\"value\"]",
             "Path(\"p.pdf\").write_bytes(",
             "    base64.b64decode(pdf))",
             "png = send(s, 6,",
             "    \"WebDriver:TakeScreenshot\",",
             "    {\"full\": True})[\"value\"]"),
    ]},
    {"title": "Wait for the page", "weight": 0.2, "blocks": [
        code("def wait_for(js, t=30):",
             "    end = time.time() + t",
             "    while time.time() < end:",
             "        v = send(s, next(ids),",
             "        \"WebDriver:ExecuteScript\",",
             "        {\"script\": js,",
             "         \"args\": []})[\"value\"]",
             "        if v:",
             "            return v",
             "        time.sleep(0.1)",
             "    raise TimeoutError(js)"),
        ("text", "Polling instead of `sleep()`."),
    ]},
    {"title": "Serve test pages", "weight": 0.25, "blocks": [
        code("python3 -m http.server 8765 \\",
             "  --bind 127.0.0.1 -d www"),
        ("text", "a secure context, unlike `file://`."),
    ]},
    {"title": "Fill a form", "weight": 0.25, "blocks": [
        code("E = \"element-6066-11e4-a52e-\" \\",
             "    \"4f735466cecf\"",
             "el = send(s, 7,",
             "    \"WebDriver:FindElement\",",
             "    {\"using\": \"css selector\",",
             "     \"value\": \"#name\"})[\"value\"]",
             "send(s, 8,",
             "    \"WebDriver:ElementSendKeys\",",
             "    {\"id\": el[E], \"text\": \"Ptuj\"})"),
        ("text", "then `ElementClick` on the button."),
    ]},
]}

DOCUMENT = {
    "title": "Firefox headless reference",
    "quarters": [RUNNING, PRACTICES, API, RECIPES],
}
