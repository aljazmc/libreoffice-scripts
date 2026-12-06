"""GNU sed in scripts: the command line, what to watch out for, the sed
language and tested recipes, from the GNU sed 4.9 documentation in
~/Projects/zzz/docs/sed (checked against BusyBox 1.37.0 sed). The
typesetting keeps what fits into one page, the most important first."""
from pathlib import Path

SOFTWARE = {
    "name": "GNU sed",
    "version": "4.9",
    "author": "Aljaž Mlinarič",
    # the folder of the scripts that make this card: this content and the
    # design in onepage.py
    "source": "https://github.com/aljazmc/libreoffice-scripts/tree/main/"
              f"scripts/{Path(__file__).parent.name}",
}


def code(*lines):
    return ("code", "\n".join(lines))


RUNNING = {"title": "Running sed", "chapters": [
    {"title": "How sed works", "weight": 0, "blocks": [
        ("text", "sed reads a line into the **pattern space**, runs the "
                 "whole script on it, prints it and goes on to the next "
                 "line. `-n` turns the printing off."),
        code("sed 's/old/new/' in.txt",
             "sed -n '/ERROR/p' app.log",
             "sed -E 's/([0-9]+)px/\\1rem/g' \\",
             "  a.css",
             "printf 'a\\nb\\n' | sed 1d"),
    ]},
    {"title": "Options", "weight": 0.05, "blocks": [
        ("terms", [
            ("-n", "no automatic printing"),
            ("-e SCRIPT", "add a script; repeat it for more"),
            ("-f FILE", "read the script from a file"),
            ("-E", "extended regexes; `-r` in old GNU"),
            ("-i[SUF]", "edit in place, keep a backup with SUF"),
            ("-s", "files separately: `$` and ranges per file"),
            ("-z", "lines end in NUL, e.g. after `find -print0`"),
            ("-u", "unbuffered, for pipes that must flow"),
            ("--debug", "print the program and every step (GNU)"),
            ("--posix", "turn GNU extensions off"),
            ("--follow-symlinks", "with `-i`, edit the target"),
        ]),
    ]},
    {"title": "Addresses", "weight": 0.1, "blocks": [
        ("terms", [
            ("5", "line 5; `$` is the last line"),
            ("/re/", "lines that match; `\\%re%` with another "
                     "delimiter"),
            ("5,10", "a range; `/a/,/b/` from a to b"),
            ("5,+3", "line 5 and the three after it (GNU)"),
            ("0,/re/", "up to the first match, even on line 1 (GNU)"),
            ("1~2", "every second line, from 1 (GNU)"),
            ("addr!", "the lines the address does not match"),
        ]),
    ]},
    {"title": "In place, safely", "weight": 0.15, "blocks": [
        ("text", "Preview first, then keep a backup and compare:"),
        code("sed 's/a/b/' f | diff f -",
             "sed -i.orig 's/a/b/' f",
             "diff f.orig f"),
        ("text", "`-i` writes a new file and renames it: a symlink "
                 "becomes a plain file unless `--follow-symlinks`, hard "
                 "links break and the owner may change."),
    ]},
    {"title": "Script files", "weight": 0.25, "blocks": [
        code("#!/bin/sed -f",
             "# drop comments and blank lines",
             "/^[[:space:]]*#/d",
             "/^[[:space:]]*$/d"),
        ("text", "Run it as `sed -f clean.sed conf`. Long scripts read "
                 "better in a file, with `#` comments."),
    ]},
    {"title": "Exit codes", "weight": 0.3, "blocks": [
        ("text", "0 success, 1 a bad command or syntax, 2 an input file "
                 "could not be opened (the others are still processed), "
                 "4 an I/O error. `q5` quits with 5 after printing; `Q` "
                 "quits without printing (GNU)."),
    ]},
    {"title": "GNU, BusyBox, BSD", "weight": 0.35, "blocks": [
        ("bullets", [
            "GNU only: `\\+ \\? \\|` in BRE, `\\b \\< \\> \\w \\s`, "
            "`\\U \\L \\u` in replacements, `0,/re/`, `1~2`, `e`, `F`, "
            "`--debug`.",
            "BSD and macOS need a suffix argument: `-i ''`.",
            "Alpine's sed is BusyBox: it has `-i`, `-E`, `-n` and `-z`; "
            "test portable scripts with it.",
        ]),
    ]},
    {"title": "Several files", "weight": 0.4, "blocks": [
        ("text", "sed reads all its files as one stream: `$` is the last "
                 "line of the last file. `-s` (and `-i`) treat each file "
                 "on its own; `F` prints the file's name (GNU)."),
        code("sed -n '$=' a b      # 3",
             "sed -s -n '$=' a b   # 2 1"),
    ]},
    {"title": "Environment", "weight": 0.45, "blocks": [
        ("terms", [
            ("LC_ALL=C", "bytes instead of characters: fast, stable"),
            ("POSIXLY_CORRECT", "GNU sed behaves as POSIX asks"),
        ]),
    ]},
]}

PRACTICES = {"title": "Pitfalls and good practices", "chapters": [
    {"title": "BRE treats + ? | ( ) literally", "weight": 0, "blocks": [
        code("echo aaa | sed 's/a+/X/'",
             "# aaa",
             "echo aaa | sed -E 's/a+/X/'",
             "# X"),
        ("text", "Basic regexes need `\\+ \\? \\| \\( \\)` (GNU); `-E` "
                 "makes them work as written."),
    ]},
    {"title": ".* is greedy", "weight": 0.05, "blocks": [
        ("text", "`.*` takes as much as it can: `s/<.*>//` removes from "
                 "the first `<` to the last `>`. Use a negated class:"),
        code("sed 's/<[^>]*>//g' page.html"),
    ]},
    {"title": "A dot is any character", "weight": 0.1, "blocks": [
        ("text", "`1.5` also matches `125`: escape it as `1\\.5`. Anchor "
                 "keys with `^` and `$` so that `port` does not match "
                 "`export`."),
    ]},
    {"title": "Slashes and & in values", "weight": 0.1, "blocks": [
        ("text", "A `/` in a value ends the pattern, and `&` in a "
                 "replacement is the whole match. Pick a delimiter the "
                 "data lacks and escape the value:"),
        code("v=$(printf %s \"$url\" |",
             "  sed 's/[&|\\]/\\\\&/g')",
             "sed \"s|@URL@|$v|\" t.html"),
    ]},
    {"title": "Quote the script", "weight": 0.15, "blocks": [
        ("text", "In double quotes the shell expands `$` and backslashes "
                 "first: `\"s/x$5/y/\"` loses `$5`. Single-quote the "
                 "script and splice values in: `'s/x/'\"$v\"'/'`."),
    ]},
    {"title": "Lines, not text", "weight": 0.15, "blocks": [
        ("text", "sed reads a line at a time without its newline, so "
                 "`s/\\n//` does nothing. A newline is in the pattern "
                 "space only after `N`, or everywhere with `-z`:"),
        code("sed -z 's/\\n/,/g' list",
             "sed ':a;N;$!ba;s/\\n/,/g' list"),
    ]},
    {"title": "p prints twice", "weight": 0.2, "blocks": [
        ("text", "Without `-n` every line is printed anyway, so `p` "
                 "doubles the matches: `sed -n '/x/p'`."),
    ]},
    {"title": "Ranges", "weight": 0.25, "blocks": [
        ("text", "The end of a range is searched from the line **after** "
                 "its start, so `/x/,/x/` spans two x-lines, and a range "
                 "whose end never matches runs to the last line. "
                 "`0,/re/` (GNU) ends on line 1 if it matches there."),
    ]},
    {"title": "Letters and locales", "weight": 0.25, "blocks": [
        ("text", "`[a-z]` misses č and depends on the locale: use "
                 "`[[:alpha:]]` in a UTF-8 locale. `LC_ALL=C` works on "
                 "bytes: faster, and the same everywhere."),
    ]},
    {"title": "Portable scripts", "weight": 0.3, "blocks": [
        ("text", "GNU extensions fail on BusyBox, BSD and macOS. For "
                 "scripts that run elsewhere use `-E`, classes such as "
                 "`[[:space:]]`, and `a\\`, `i\\`, `c\\` with the text on "
                 "the next line."),
    ]},
    {"title": "The right tool", "weight": 0.35, "blocks": [
        ("bullets", [
            "sed for lines and substitutions",
            "awk for fields, sums and reports",
            "a parser for CSV, JSON, XML and HTML: `jq`, `xmlstarlet`, "
            "Python",
        ]),
    ]},
    {"title": "The last line", "weight": 0.3, "blocks": [
        ("text", "GNU sed leaves a missing newline at the end missing; "
                 "some other seds add one. `printf 'a\\nb'` stays "
                 "without it."),
    ]},
    {"title": "A newline in the replacement", "weight": 0.3, "blocks": [
        ("text", "`\\n` in the replacement is GNU. Portable: a backslash "
                 "at the end of the line, then the rest:"),
        code("sed 's/, /\\",
             "/g' list"),
    ]},
    {"title": "The empty regex", "weight": 0.35, "blocks": [
        ("text", "`//` reuses the last regex, so `/x/s//y/` replaces the "
                 "x it found; handy, and a surprise when it is not "
                 "meant."),
    ]},
]}

API = {"title": "The sed language", "chapters": [
    {"title": "Commands", "weight": 0, "blocks": [
        ("terms", [
            ("s/re/rep/fl", "substitute"),
            ("d", "delete the line, start the next cycle"),
            ("p", "print the pattern space"),
            ("q, Q", "quit, printing or not (Q is GNU)"),
            ("n", "print, then read the next line"),
            ("N", "append the next line after a newline"),
            ("a, i, c", "append, insert or change text"),
            ("y/abc/xyz/", "transliterate characters"),
            ("=", "print the line number"),
            ("r F, w F", "read a file in after the line, write to F"),
            ("l", "print unambiguously, `\\t` and `$`"),
            ("{ ; }", "group commands under one address"),
        ]),
    ]},
    {"title": "Substitution", "weight": 0.05, "blocks": [
        ("terms", [
            ("g", "every match, not only the first"),
            ("3", "the third match; `3g` from the third on"),
            ("p, w F", "print or write a changed line"),
            ("I", "ignore case (GNU)"),
            ("M", "`^ $` match at inner newlines (GNU)"),
            ("e", "run the result as a command (GNU)"),
        ]),
        ("text", "In the replacement `&` is the match and `\\1`…`\\9` "
                 "the groups; GNU adds `\\n` and `\\U \\L \\u \\l \\E` "
                 "for case."),
        code("echo 'jane doe' |",
             "  sed -E 's/\\b(.)/\\u\\1/g'",
             "# Jane Doe"),
    ]},
    {"title": "BRE and ERE", "weight": 0.1, "blocks": [
        ("terms", [
            ("\\( \\)", "group in BRE; `( )` in ERE"),
            ("\\{2,3\\}", "repeat; `{2,3}` in ERE"),
            ("\\+ \\? \\|", "GNU BRE; `+ ? |` in ERE"),
            ("[[:digit:]]", "also `alpha alnum space upper punct`"),
            ("\\< \\> \\b", "word edges (GNU); `\\w \\s` word, space"),
        ]),
    ]},
    {"title": "Hold space", "weight": 0.15, "blocks": [
        ("text", "A second buffer that keeps its text between lines: "
                 "`h` copies the pattern space to it, `H` appends, `g` "
                 "copies it back, `G` appends it back, `x` swaps them."),
        code("# print the lines backwards",
             "sed -n '1!G;h;$p' f"),
    ]},
    {"title": "Branches", "weight": 0.2, "blocks": [
        ("text", "`:a` sets a label, `b a` jumps to it, `t a` jumps if a "
                 "substitution succeeded since the last line or `t`, `T` "
                 "if none did (GNU). Join lines ending in a backslash:"),
        code("sed -e :a -e '/\\\\$/N' \\",
             "  -e 's/\\\\\\n//' -e ta f"),
    ]},
    {"title": "Several lines", "weight": 0.25, "blocks": [
        ("text", "`N` appends the next line, `P` prints up to the first "
                 "newline, `D` deletes up to it and runs the script again "
                 "without reading. Like `uniq`:"),
        code("sed '$!N; /^\\(.*\\)\\n\\1$/!P; D' f"),
    ]},
    {"title": "Append, insert, change", "weight": 0.3, "blocks": [
        code("sed '/^\\[db\\]/a\\",
             "port=5432' f",
             "sed '1i # generated' f",
             "sed '/^old$/c new' f"),
        ("text", "The one-line forms after `a`, `i` and `c` are GNU; "
                 "the backslash and newline form is POSIX."),
    ]},
    {"title": "Syntax rules", "weight": 0.2, "blocks": [
        ("bullets", [
            "Commands are separated by `;` or newlines; `#` starts a "
            "comment.",
            "`a i c r w` take the rest of the line, so nothing may "
            "follow them: end them with a newline or another `-e`.",
            "Spaces may come before a command and after `!`.",
            "`/re/I` matches without case (GNU), `/re/,+2` adds lines.",
        ]),
    ]},
    {"title": "Line numbers and files", "weight": 0.25, "blocks": [
        ("terms", [
            ("=", "print the number of the line"),
            ("$=", "count the lines, like `wc -l`"),
            ("F", "print the name of the file (GNU)"),
            ("w /dev/stderr", "a special name, also `/dev/stdout`"),
            ("R F", "insert the next line of F (GNU)"),
        ]),
    ]},
]}

RECIPES = {"title": "Recipes", "chapters": [
    {"title": "Print a part", "weight": 0, "blocks": [
        code("sed -n '10,20p' f",
             "sed -n '$p' f",
             "sed '1d' data.csv",
             "sed -n '/^BEGIN/,/^END/p' f",
             "sed '/^END/q' f"),
        ("text", "`q` stops reading at once: fast on huge files."),
    ]},
    {"title": "Trim and clean", "weight": 0.05, "blocks": [
        code("sed -e 's/^[[:space:]]*//' \\",
             "    -e 's/[[:space:]]*$//' f",
             "sed 's/\\r$//' win.txt",
             "sed '/^#/d; /^$/d' conf",
             "sed 's/<[^>]*>//g' page.html"),
    ]},
    {"title": "Set a config value", "weight": 0.1, "blocks": [
        code("sed -Ei.bak \\",
             "  's/^#?(Port) .*/\\1 2222/' \\",
             "  /etc/ssh/sshd_config"),
        ("text", "uncomments the line too; check with `grep` that it "
                 "exists, since sed changes nothing silently."),
    ]},
    {"title": "Take a value out", "weight": 0.1, "blocks": [
        code("sed -nE \\",
             "  's/^ *\"name\": \"(.*)\",$/\\1/p' \\",
             "  package.json"),
        ("text", "Fine for a known file; use `jq` for JSON in general."),
    ]},
    {"title": "Many files", "weight": 0.15, "blocks": [
        code("find . -name '*.md' -exec \\",
             "  sed -i 's/foo/bar/g' {} +",
             "grep -rlZ foo src |",
             "  xargs -0 sed -i 's/foo/bar/g'"),
        ("text", "`grep -l` first changes only the files with a match, "
                 "so the others keep their times."),
    ]},
    {"title": "Number and join", "weight": 0.2, "blocks": [
        code("sed = f | sed 'N; s/\\n/ /'",
             "sed -z 's/\\n$//; s/\\n/,/g' f"),
        ("text", "The second joins all lines with commas (GNU)."),
    ]},
    {"title": "Change case", "weight": 0.25, "blocks": [
        code("sed 's/.*/\\U&/' f",
             "sed -E 's/^(.)/\\l\\1/' f",
             "sed 'y/abc/ABC/' f"),
        ("text", "`\\U` and `\\l` are GNU; `y` is portable."),
    ]},
    {"title": "Insert a file", "weight": 0.3, "blocks": [
        code("sed '/@FOOTER@/{",
             "  r footer.html",
             "  d",
             "}' page.html"),
        ("text", "`r` queues the file for the end of the cycle, so it "
                 "survives the `d`."),
    ]},
    {"title": "Every n-th line", "weight": 0.35, "blocks": [
        code("sed -n '0~3p' f",
             "sed -n 'n;n;p' f"),
        ("text", "every third line: GNU, and the portable form."),
    ]},
    {"title": "Between markers", "weight": 0.2, "blocks": [
        code("sed -n '/^BEGIN$/,/^END$/{",
             "  //!p",
             "}' f"),
        ("text", "the lines inside without the markers: `//` is the "
                 "regex that matched last."),
    ]},
    {"title": "Blank lines", "weight": 0.25, "blocks": [
        code("sed '/^$/N;/^\\n$/D' f",
             "sed -e :a -e '/^\\n*$/{$d;N;ba' \\",
             "  -e '}' f"),
        ("text", "squeeze runs of blank lines into one; drop the blank "
                 "lines at the end."),
    ]},
    {"title": "Colours and versions", "weight": 0.3, "blocks": [
        code("sed 's/\\x1b\\[[0-9;]*m//g' log",
             "sed -Ei 's/^(version = \")[^\"]*/'\\",
             "'\\1'\"$v\"/ pyproject.toml"),
        ("text", "strip ANSI colours (GNU `\\x`); set the version to "
                 "`$v`."),
    ]},
    {"title": "The third match", "weight": 0.35, "blocks": [
        code("echo aaaa | sed 's/a/X/3'",
             "# aaXa"),
    ]},
]}

DOCUMENT = {
    "title": "GNU sed headless reference",
    "quarters": [RUNNING, PRACTICES, API, RECIPES],
}
