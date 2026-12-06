"""Vim without a screen: running it from scripts, what to watch out for,
the Vim script API and tested recipes, from the Vim 9.1 documentation in
~/Projects/zzz/docs/vim. The typesetting keeps what fits into one page,
the most important first."""
from pathlib import Path

SOFTWARE = {
    "name": "Vim",
    "version": "9.1",
    "author": "Aljaž Mlinarič",
    # the folder of the scripts that make this card: this content and the
    # design in onepage.py
    "source": "https://github.com/aljazmc/libreoffice-scripts/tree/main/"
              f"scripts/{Path(__file__).parent.name}",
}


def code(*lines):
    return ("code", "\n".join(lines))


RUNNING = {"title": "Running Vim headless", "chapters": [
    {"title": "The safe command line", "weight": 0, "blocks": [
        code("vim -Nu NONE -i NONE -n -es \\",
             "  -c '%s/foo/bar/ge' -c wq \\",
             "  file.txt < /dev/null"),
        ("text", "Silent Ex mode: no screen, no vimrc, no viminfo, no "
                 "swap file. Ex mode reads commands from stdin, so give "
                 "it `/dev/null`."),
    ]},
    {"title": "Options", "weight": 0.05, "blocks": [
        ("terms", [
            ("-N", "nocompatible; `-u NONE` alone means Vi mode"),
            ("-u NONE", "no vimrc and no plugins; or `-u my.vim`"),
            ("--clean", "defaults.vim only, no user files"),
            ("-i NONE", "no viminfo"),
            ("-n", "no swap file"),
            ("-es", "silent Ex mode: no UI, errors not shown"),
            ("-c cmd", "run after the first file loads; up to 10"),
            ("--cmd cmd", "run before any vimrc"),
            ("-S f.vim", "source a script after loading"),
            ("+N, +/re", "start on line N, or at a match"),
            ("-b", "binary: no EOL changes"),
            ("-X", "no X server: starts faster over ssh"),
            ("-V1", "verbose; `-V20log` writes a log"),
        ]),
    ]},
    {"title": "Output", "weight": 0.1, "blocks": [
        ("text", "`:print` and `:number` write to stdout in `-es`; "
                 "`:echo` and messages do not. For anything else:"),
        code("call writefile(lines,",
             "  '/dev/stdout', 'a')"),
        ("text", "Without `a`, as with `:redir!`, a stdout file is "
                 "truncated."),
    ]},
    {"title": "Exit status", "weight": 0.1, "blocks": [
        ("text", "`:qa!` exits with 0, `:cq` with 1 and `:cq 3` with 3: "
                 "the way to fail a check. Errors in `-es` are silent; "
                 "catch them:"),
        code("try",
             "  source script.vim",
             "catch",
             "  call writefile([v:exception],",
             "    '/dev/stderr', 'a')",
             "  cquit",
             "endtry"),
    ]},
    {"title": "Run a script", "weight": 0.15, "blocks": [
        code("vim -Nu NONE -i NONE -n -es \\",
             "  -S fix.vim -c 'qa!' \\",
             "  *.txt < /dev/null"),
        ("text", "The files are in the argument list: `:argdo` reaches "
                 "all of them."),
    ]},
    {"title": "Where Ex mode starts", "weight": 0.2, "blocks": [
        ("text", "`ex file` and `vim -e` start on the **last** line, so "
                 "`:normal dd` deletes it. Give every command its range "
                 "or line: `:1`, `gg`, `:%`."),
    ]},
    {"title": "Help offline", "weight": 0.3, "blocks": [
        ("text", "`:help :s`, `:help E37`, `:helpgrep pattern`. 154 "
                 "help files: `usr_*.txt` is the manual, `quickref` the "
                 "summary."),
    ]},
    {"title": "In a pipe", "weight": 0.15, "blocks": [
        code("printf 'foo bar\\n' |",
             "  vim -Nu NONE -i NONE -n -es \\",
             "  +'%s/foo/baz/' +'%p' +'qa!' \\",
             "  /dev/stdin"),
        ("text", "stdin is a file here, not commands; `%p` prints the "
                 "result: `baz bar`."),
    ]},
    {"title": "Keys in :normal", "weight": 0.2, "blocks": [
        ("text", "`:normal` takes keys literally, so `<Esc>` is five "
                 "characters. Build the keys in a string:"),
        code("exe \"normal! gg0ihi\\<Esc>\""),
    ]},
    {"title": "Features and environment", "weight": 0.25, "blocks": [
        ("terms", [
            ("vim --version", "`+vim9script`, `-python3`: what is in"),
            ("has('job')", "the same from a script"),
            ("--not-a-term", "no warning when stdout is a file"),
            ("VIMINIT", "Ex commands used instead of a vimrc"),
            ("$VIMRUNTIME", "the runtime files: syntax, indent"),
        ]),
    ]},
]}

PRACTICES = {"title": "Pitfalls and good practices", "chapters": [
    {"title": ":s changes one match", "weight": 0, "blocks": [
        ("text", "Without `g`, `:s` changes the first match on a line. "
                 "`e` keeps a pattern that does not match from being an "
                 "error: `:%s/a/b/ge`."),
    ]},
    {"title": "Vim regex is not PCRE", "weight": 0.05, "blocks": [
        ("terms", [
            ("\\+ \\? \\|", "one or more, optional, or (magic mode)"),
            ("\\( \\)", "a group; `\\v` very magic needs no backslash"),
            ("\\< \\>", "word edges; there is no `\\b`"),
            (".\\{-}", "lazy, like `.*?`"),
            ("\\zs \\ze", "where the match starts and ends"),
            ("\\C, \\c", "case: always, never"),
        ]),
        code(":%s/\\v(\\w+)\\s+\\1/\\1/g"),
        ("text", "removes a repeated word."),
    ]},
    {"title": "The unnamed register", "weight": 0.1, "blocks": [
        ("text", "Every delete fills `\"\"`, so `p` after `dd` pastes "
                 "the deleted line, not the last yank. `\"0p` pastes "
                 "the yank; `\"_d` deletes without touching registers."),
    ]},
    {"title": "Mappings in scripts", "weight": 0.1, "blocks": [
        ("text", "`:map` is recursive, and `:normal` uses mappings: a "
                 "user's mapping changes what a script does. Use "
                 "`nnoremap` and `:normal!`."),
    ]},
    {"title": "Autocommands twice", "weight": 0.15, "blocks": [
        code("augroup my",
             "  autocmd!",
             "  autocmd BufWritePre *.py",
             "    \\ %s/\\s\\+$//e",
             "augroup END"),
        ("text", "Sourcing a vimrc again adds every autocmd again; "
                 "`autocmd!` in a group clears it first."),
    ]},
    {"title": "Case in :s", "weight": 0.2, "blocks": [
        ("text", "`ignorecase` applies to `:s` and `:g` too: `foo` "
                 "matches FOO. Put `\\C` in the pattern, or "
                 "`set smartcase`."),
    ]},
    {"title": "Tabs and line ends", "weight": 0.2, "blocks": [
        ("bullets", [
            "`expandtab` changes only new text: `:retab` the rest.",
            "One LF-only line makes the whole file `unix`, so the "
            "others show `^M`: `:%s/\\r$//`.",
        ]),
    ]},
    {"title": "Where is it set?", "weight": 0.25, "blocks": [
        ("text", "`:verbose set tw?` and `:verbose map <leader>w` name "
                 "the file and line that set it."),
    ]},
    {"title": "Undo is a tree", "weight": 0.3, "blocks": [
        ("text", "Undoing and changing again does not lose the old "
                 "branch: `:earlier 10m`, `:later 1f`, `g-`. "
                 "`set undofile` keeps undo across sessions."),
    ]},
    {"title": "Vim or sed?", "weight": 0.35, "blocks": [
        ("text", "sed and awk are simpler for stream edits. Vim pays "
                 "off for text objects, `gq` formatting, filetype "
                 "indenting and `:g` with `:normal`."),
    ]},
    {"title": "Literal patterns", "weight": 0.15, "blocks": [
        ("text", "`\\V` is very nomagic: only `\\` is special. Put a "
                 "string from a variable into a pattern with it:"),
        code("exe 'g/\\V' . escape(s, '\\/')",
             "  \\ . '/d'"),
    ]},
    {"title": "One error stops :normal", "weight": 0.2, "blocks": [
        ("text", "A motion that fails, like `f,` on a line without a "
                 "comma, ends the rest of the keys. `:g/,/normal! f,x` "
                 "runs only on lines that have one."),
    ]},
    {"title": "Searches wrap", "weight": 0.25, "blocks": [
        ("text", "`/` and `search()` go on at the top after the end: "
                 "a loop never ends. Use `search(p, 'W')` or "
                 "`set nowrapscan` in scripts."),
    ]},
    {"title": "Changed buffers", "weight": 0.25, "blocks": [
        ("text", "E37, \"No write since last change\", stops `:next` "
                 "and `:argdo` on changed buffers: `set hidden`, or "
                 "`| update` in the loop."),
    ]},
    {"title": "Checklist", "weight": 0.35, "blocks": [
        ("bullets", [
            "`-Nu NONE -i NONE -n -es` and `< /dev/null`",
            "explicit ranges and lines; `:normal!` and `noremap`",
            "`\\v` for complex patterns, `\\V` for literal ones",
        ]),
    ]},
]}

API = {"title": "Vim script", "chapters": [
    {"title": "Legacy script", "weight": 0, "blocks": [
        code("let g:n = 0",
             "function! Count(pat) abort",
             "  let n = 0",
             "  for l in getline(1, '$')",
             "    let n += l =~# a:pat",
             "  endfor",
             "  return n",
             "endfunction",
             "echo Count('^#')"),
        ("text", "`abort` stops at the first error; `=~#` matches with "
                 "case, `=~?` without."),
    ]},
    {"title": "Vim9 script", "weight": 0.05, "blocks": [
        code("vim9script",
             "def Count(pat: string): number",
             "  return getline(1, '$')",
             "    ->filter((_, l) => l =~ pat)",
             "    ->len()",
             "enddef"),
        ("text", "Compiled and typed, many times faster; `var` instead "
                 "of `let`, no `call`, comments with `#`."),
    ]},
    {"title": "Buffers", "weight": 0.1, "blocks": [
        ("terms", [
            ("getline(1, '$')", "all lines as a list"),
            ("setline(n, s)", "replace a line, or a list from n"),
            ("append(n, l)", "insert after line n"),
            ("deletebufline", "`(bufnr(), a, b)` delete lines"),
            ("line('$')", "the number of lines; `line('.')`"),
            ("search(p, 'W')", "move to a match; 0 if none"),
            ("searchcount()", "`#{pattern: p}.total` counts"),
            ("bufnr(), bufload()", "other buffers, by name"),
        ]),
    ]},
    {"title": "Strings, lists, dicts", "weight": 0.15, "blocks": [
        ("terms", [
            ("substitute", "`(s, pat, rep, 'g')`"),
            ("matchstr", "`(s, pat)` the matched text"),
            ("split, join", "`split(s, ',')`, `join(l, ' ')`"),
            ("map, filter", "`map(l, {_, v -> v * 2})`"),
            ("sort, uniq", "`uniq(sort(l))`"),
            ("get(d, k, def)", "a key, or a default"),
            ("printf", "`printf('%3d %s', n, s)`"),
        ]),
    ]},
    {"title": "Files and processes", "weight": 0.2, "blocks": [
        ("terms", [
            ("readfile(f)", "a list of lines; `writefile(l, f)`"),
            ("glob('**/*.md')", "file names; `globpath`"),
            ("systemlist(cmd)", "output lines; `v:shell_error`"),
            ("json_decode", "and `json_encode`"),
            ("job_start", "`(cmd, {'out_cb': F})` async"),
            ("timer_start", "`(ms, F)`, `timer_stop`"),
        ]),
    ]},
    {"title": "Commands and mappings", "weight": 0.25, "blocks": [
        code("command! -nargs=1 Grep",
             "  \\ vimgrep /<args>/j **/*.py",
             "nnoremap <leader>w <Cmd>update<CR>"),
    ]},
    {"title": "Tests with asserts", "weight": 0.3, "blocks": [
        code("call assert_equal(3, Count('x'))",
             "call assert_true(line('$') > 9)",
             "if !empty(v:errors)",
             "  call writefile(v:errors,",
             "    '/dev/stderr', 'a')",
             "  cquit",
             "endif"),
        ("text", "asserts collect failures in `v:errors`; `:cq` "
                 "fails the run."),
    ]},
    {"title": "Scopes", "weight": 0.15, "blocks": [
        ("terms", [
            ("g:", "global; `s:` the script's own"),
            ("b:, w:, t:", "the buffer's, window's, tab's"),
            ("l:, a:", "a function's locals, arguments"),
            ("v:", "Vim's: `v:errors`, `v:shell_error`"),
            ("&tw, &l:sw", "options; local with `l:`"),
            ("$HOME", "environment variables"),
        ]),
    ]},
    {"title": "Events", "weight": 0.25, "blocks": [
        ("terms", [
            ("BufReadPost", "after a file is read"),
            ("BufWritePre", "before a buffer is written"),
            ("FileType", "when a filetype is set"),
            ("VimEnter", "after the startup"),
            ("TextChanged", "after a change in Normal mode"),
        ]),
    ]},
]}

RECIPES = {"title": "Recipes", "chapters": [
    {"title": "Many files", "weight": 0, "blocks": [
        code("vim -Nu NONE -i NONE -n -es \\",
             "  -c 'argdo %s/a/b/ge | update' \\",
             "  -c 'qa!' *.txt < /dev/null"),
        ("text", "`update` writes only the files that changed."),
    ]},
    {"title": ":global", "weight": 0.05, "blocks": [
        code(":g/^#/d",
             ":v/error/d",
             ":g/^func/normal! A {",
             ":g/^$/,/./-j"),
        ("text", "delete comments; keep only errors; append to "
                 "matching lines; squeeze blank lines."),
    ]},
    {"title": "Reindent", "weight": 0.1, "blocks": [
        code("vim -Nu NONE -i NONE -n -es \\",
             "  -c 'filetype indent on' \\",
             "  -c 'set ft=c' \\",
             "  -c 'norm gg=G' -c wq f.c \\",
             "  < /dev/null"),
    ]},
    {"title": "Every line", "weight": 0.1, "blocks": [
        code(":%normal! A;",
             ":%normal! I# ",
             ":%s/^/\\=line('.') . '. '/"),
        ("text", "end every line with `;`; comment every line; number "
                 "the lines."),
    ]},
    {"title": "Sort and filter", "weight": 0.15, "blocks": [
        code(":sort u",
             ":sort n",
             ":sort /\\w\\+,/",
             ":%!column -t"),
        ("text", "unique; by number; by what follows the first word; "
                 "through any command."),
    ]},
    {"title": "Format text", "weight": 0.2, "blocks": [
        code("vim -Nu NONE -i NONE -n -es \\",
             "  -c 'set tw=72' \\",
             "  -c 'norm gggqG' -c wq \\",
             "  notes.txt < /dev/null"),
    ]},
    {"title": "Line ends and encodings", "weight": 0.2, "blocks": [
        code(":set ff=unix | w",
             ":set nobomb | w",
             ":e ++enc=cp1250 | w ++enc=utf-8"),
    ]},
    {"title": "Count matches", "weight": 0.25, "blocks": [
        code("call writefile([searchcount(",
             "  #{pattern: 'TODO', maxcount: 0}",
             "  ).total], '/dev/stdout', 'a')"),
        ("text", "`:%s/x//gn` counts too, but only as a message."),
    ]},
    {"title": "Spaces", "weight": 0.3, "blocks": [
        code(":%s/\\s\\+$//e",
             ":set et ts=4 | retab"),
        ("text", "trailing spaces away; tabs to four spaces."),
    ]},
    {"title": "Hex", "weight": 0.35, "blocks": [
        code("vim -b f.bin",
             ":%!xxd",
             ":%!xxd -r"),
    ]},
    {"title": "Across a project", "weight": 0.05, "blocks": [
        code(":vimgrep /TODO/j **/*.py",
             ":cdo s/TODO/DONE/ | update"),
        ("text", "`:cdo` runs on every match in the quickfix list; "
                 "`:cfdo` once per file."),
    ]},
    {"title": "Words and numbers", "weight": 0.15, "blocks": [
        code(":%s/\\v(\\w+) (\\w+)/\\2 \\1/",
             ":%s/\\d\\+/\\=submatch(0) + 1/g"),
        ("text", "swap the first two words; add one to every number: "
                 "`v1 a9` becomes `v2 a10`."),
    ]},
    {"title": "Reverse and join", "weight": 0.25, "blocks": [
        code(":g/^/m0",
             ":g/^/j"),
        ("text", "the lines backwards; every two lines into one."),
    ]},
]}

DOCUMENT = {
    "title": "Vim headless reference",
    "quarters": [RUNNING, PRACTICES, API, RECIPES],
}
