"""Portable awk in scripts: the command line, what to watch out for, the
awk language and tested recipes, from the awk documentation in
~/Projects/zzz/docs/awk, tested in gawk 5.2.1, gawk --posix, mawk 1.3.4
and BusyBox 1.37.0 awk. The typesetting keeps what fits into one page,
the most important first."""
from pathlib import Path

SOFTWARE = {
    "name": "AWK",
    "version": "POSIX · gawk 5.2.1 · mawk 1.3.4",
    "author": "Aljaž Mlinarič",
    # the folder of the scripts that make this card: this content and the
    # design in onepage.py
    "source": "https://github.com/aljazmc/libreoffice-scripts/tree/main/"
              f"scripts/{Path(__file__).parent.name}",
}


def code(*lines):
    return ("code", "\n".join(lines))


RUNNING = {"title": "Running awk", "chapters": [
    {"title": "How awk works", "weight": 0, "blocks": [
        ("text", "awk splits every line into fields `$1`…`$NF` and runs "
                 "each `pattern { action }` on it. Without an action it "
                 "prints the line; without a pattern it acts on every "
                 "line."),
        code("awk '{ print $1 }' f",
             "awk -F: '$3>=1000 {print $1}' \\",
             "  /etc/passwd",
             "awk 'NR > 1' data.tsv",
             "awk '{ s += $2 }",
             "     END { print s }' f"),
    ]},
    {"title": "Options", "weight": 0.05, "blocks": [
        ("terms", [
            ("-F SEP", "the field separator, a character or a regex"),
            ("-v var=val", "set a variable before `BEGIN`"),
            ("-f prog.awk", "read the program from a file"),
            ("--", "the end of the options"),
            ("var=val", "between files: set it for the next file"),
        ]),
    ]},
    {"title": "Which awk", "weight": 0.1, "blocks": [
        ("text", "Debian's `awk` may be gawk or mawk, Alpine's is "
                 "BusyBox, macOS has BWK awk. Write POSIX awk for "
                 "scripts that travel, and test them in "
                 "`gawk --posix`, `mawk` and `busybox awk`."),
    ]},
    {"title": "Values from the shell", "weight": 0.1, "blocks": [
        code("awk -v min=\"$min\" '$2 > min' f",
             "P=$pat awk '$0 ~ ENVIRON[\"P\"]' f"),
        ("text", "`-v` turns `\\n` and `\\\\` into escapes; `ENVIRON` "
                 "passes text exactly as it is."),
    ]},
    {"title": "Separators", "weight": 0.25, "blocks": [
        code("awk -F, '{ print $2 }' f.csv",
             "awk -F'\\t' '{ print $3 }' f.tsv",
             "awk -F'[,;]' '{ print $1 }' f",
             "awk -F'::' '{ print $2 }' f"),
        ("text", "A separator longer than one character is a regex. "
                 "`-` names stdin among the files: `awk 1 a - b`."),
    ]},
    {"title": "Exit status", "weight": 0.2, "blocks": [
        ("text", "`exit n` in a rule still runs `END`, then exits with "
                 "n; `exit` in `END` ends at once. A syntax error exits "
                 "with 2."),
    ]},
    {"title": "A program file", "weight": 0.15, "blocks": [
        code("#!/usr/bin/awk -f",
             "BEGIN { FS = OFS = \"\\t\" }",
             "NF != 3 {",
             "  printf \"line %d: %d fields\\n\",",
             "    NR, NF > \"/dev/stderr\"",
             "  bad = 1; next",
             "}",
             "{ total[$1] += $3 }",
             "END {",
             "  for (k in total)",
             "    print k, total[k]",
             "  exit bad",
             "}"),
        ("text", "Run it as `awk -f sum.awk data.tsv`."),
    ]},
    {"title": "Built-in variables", "weight": 0.2, "blocks": [
        ("terms", [
            ("NR, FNR", "the record number, overall and in this file"),
            ("NF", "the number of fields; `$NF` is the last"),
            ("FS, OFS", "the input and output field separators"),
            ("RS, ORS", "the record separators; `RS=\"\"` paragraphs"),
            ("FILENAME", "the current input file"),
            ("RSTART", "and `RLENGTH`, set by `match()`"),
            ("SUBSEP", "joins the keys of `a[i, j]`"),
            ("ENVIRON", "the environment, `ENVIRON[\"HOME\"]`"),
            ("ARGV, ARGC", "the arguments; change them in `BEGIN`"),
        ]),
    ]},
    {"title": "Speed", "weight": 0.3, "blocks": [
        ("text", "mawk is often the fastest; `LC_ALL=C` speeds up every "
                 "awk on large files, since it works on bytes."),
    ]},
]}

PRACTICES = {"title": "Pitfalls and good practices", "chapters": [
    {"title": "for-in has no order", "weight": 0, "blocks": [
        ("text", "`for (k in a)` runs in any order, different in every "
                 "awk. Sort inside awk and close the pipe:"),
        code("{ n[$1]++ }",
             "END { for (k in n)",
             "        print n[k], k | \"sort -rn\"",
             "      close(\"sort -rn\") }"),
    ]},
    {"title": "Strings and numbers", "weight": 0.05, "blocks": [
        ("text", "Fields that look numeric compare as numbers, but "
                 "constants and `substr()` results are strings: "
                 "`\"10\" < \"9\"` is true. Force a number with `x+0` "
                 "and a string with `x \"\"`."),
    ]},
    {"title": "OFS does nothing", "weight": 0.05, "blocks": [
        ("text", "`$0` is rebuilt with `OFS` only after a field is "
                 "assigned:"),
        code("awk -v OFS=, '{ $1 = $1; print }'"),
    ]},
    {"title": "-F' ' is not -F'[ ]'", "weight": 0.1, "blocks": [
        ("text", "A single space is the default: runs of blanks and "
                 "tabs, ignoring them at both ends. `[ ]` splits on "
                 "every single space, so two spaces give an empty "
                 "field."),
    ]},
    {"title": "No shell variables inside", "weight": 0.1, "blocks": [
        ("text", "In `'{ print $USER }'` USER is an empty awk variable, "
                 "so `$USER` is `$0`, the whole line. Pass values with "
                 "`-v` or `ENVIRON`."),
    ]},
    {"title": "Regex strings are parsed twice", "weight": 0.15, "blocks": [
        ("text", "`gsub(\"\\.\", \"\")` may replace every character: "
                 "write `/\\./` or `\"\\\\.\"`; mawk differs here. "
                 "`$1 ~ v` is a regex match, `$1 == v` equality."),
    ]},
    {"title": "getline and close", "weight": 0.2, "blocks": [
        ("text", "A file or command read with `getline` stays open and "
                 "goes on where it stopped: `close()` it to read it "
                 "again, and to stay under the limit of open files."),
    ]},
    {"title": "Windows files", "weight": 0.2, "blocks": [
        ("text", "A `\\r` ends the last field, so `$NF == \"ok\"` "
                 "fails. Strip it first: `{ sub(/\\r$/, \"\") }`."),
    ]},
    {"title": "Numbers and locales", "weight": 0.25, "blocks": [
        ("bullets", [
            "Numbers are doubles, exact to 2^53.",
            "Some awks print `1,50` in a Slovenian locale: "
            "`LC_ALL=C` for data.",
            "BusyBox awk on Debian has no `^` or `**`: "
            "\"Math support is not compiled in\".",
            "mawk counts bytes: `length(\"č\")` is 2, in gawk 1.",
        ]),
    ]},
    {"title": "gawk only", "weight": 0.3, "blocks": [
        ("text", "`length(arr)`, `gensub`, `asort`, `FPAT`, `strftime`, "
                 "`BEGINFILE` and `@include` are gawk's. Quoted CSV is "
                 "not \"split on commas\": use gawk's `--csv` or `FPAT`, "
                 "or a CSV parser."),
    ]},
    {"title": "Robust scripts", "weight": 0.3, "blocks": [
        ("bullets", [
            "check `NF` before using fields",
            "skip comments: `/^#/ { next }`",
            "errors to `\"/dev/stderr\"`, then `exit 1`",
            "programs longer than a line in a file with comments",
        ]),
    ]},
    {"title": "Redirection and concatenation", "weight": 0.15,
     "blocks": [
        ("text", "`print > $1 \".txt\"` is read differently by every "
                 "awk: put the name in parentheses, "
                 "`print > ($1 \".txt\")`."),
    ]},
    {"title": "The decimal comma", "weight": 0.2, "blocks": [
        code("echo 7 | awk '{ print $1 / 2 }'",
             "# 3,5 with LANG=sl_SI.UTF-8",
             "echo 7 | LC_ALL=C \\",
             "  awk '{ print $1 / 2 }'",
             "# 3.5"),
    ]},
    {"title": "Unset variables", "weight": 0.25, "blocks": [
        ("text", "An unset variable is 0 and \"\" at once, so "
                 "`print n` after no matches prints an empty line: "
                 "`print n + 0`. Division is not integer: `7/2` is 3.5, "
                 "`int()` cuts it."),
    ]},
]}

API = {"title": "The awk language", "chapters": [
    {"title": "Patterns", "weight": 0, "blocks": [
        ("terms", [
            ("BEGIN, END", "before the first and after the last line"),
            ("/re/", "lines that match; `$2 ~ /re/` one field"),
            ("$3 > 100", "any expression; 0 and \"\" are false"),
            ("/a/, /b/", "a range, from a to b"),
            ("!, &&, ||", "combine patterns"),
        ]),
    ]},
    {"title": "Fields", "weight": 0.05, "blocks": [
        ("text", "`$0` is the line, `$NF` the last field, `$(NF-1)` the "
                 "one before. Assigning `$7` adds fields; `NF = 3` "
                 "drops the rest and rebuilds `$0`."),
    ]},
    {"title": "Arrays", "weight": 0.05, "blocks": [
        ("text", "Arrays are associative, with string keys:"),
        code("a[\"x\"] = 1; delete a[\"x\"]",
             "if (\"x\" in a) print \"yes\"",
             "n = split(\"a:b:c\", p, \":\")",
             "m[i, j] = 1",
             "for (k in m) {",
             "  split(k, ij, SUBSEP)",
             "}"),
        ("text", "Testing `a[k] != \"\"` creates `a[k]`: use `in`."),
    ]},
    {"title": "Strings", "weight": 0.1, "blocks": [
        ("terms", [
            ("length(s)", "the length; `length` alone is `$0`'s"),
            ("substr(s, i, n)", "n characters from i, counting from 1"),
            ("index(s, t)", "where t starts in s, or 0"),
            ("match(s, re)", "sets `RSTART`, `RLENGTH`"),
            ("sub(re, r, t)", "the first match; `gsub` all, a count"),
            ("sprintf(f, …)", "format like `printf`"),
            ("tolower(s)", "and `toupper(s)`"),
        ]),
        ("text", "In `sub` and `gsub`, `&` is the match."),
    ]},
    {"title": "Output", "weight": 0.15, "blocks": [
        ("terms", [
            ("print a, b", "joined with `OFS`, ended with `ORS`"),
            ("printf", "`printf \"%-10s %6.2f\\n\", $1, $2`"),
            ("> \"f\"", "truncates once, then appends"),
            (">> \"f\"", "appends from the start"),
            ("| \"cmd\"", "pipes into a command"),
            ("close(x)", "closes a file or command"),
        ]),
    ]},
    {"title": "Input", "weight": 0.2, "blocks": [
        ("terms", [
            ("getline", "the next line into `$0`"),
            ("getline v < f", "a line of file f into v"),
            ("\"cmd\" | getline v", "a line of the command's output"),
        ]),
        ("text", "getline returns 1, 0 at the end, -1 on an error: "
                 "`while ((getline l < f) > 0)`."),
    ]},
    {"title": "Control flow", "weight": 0.2, "blocks": [
        ("text", "`if`/`else`, `while`, `do`, `for (i = 1; i <= NF; "
                 "i++)`, `for (k in a)`, `break`, `continue`; `next` "
                 "goes to the next line, `exit` to `END`."),
    ]},
    {"title": "Functions", "weight": 0.25, "blocks": [
        code("function max(a, b) {",
             "  return a > b ? a : b",
             "}",
             "function join(a, n,    s, i) {",
             "  for (i = 1; i <= n; i++)",
             "    s = s (i > 1 ? \",\" : \"\") a[i]",
             "  return s",
             "}   # s, i: locals"),
    ]},
    {"title": "Maths", "weight": 0.3, "blocks": [
        ("text", "`int sqrt exp log sin cos atan2`, `rand()` with "
                 "`srand()`, `%` and `^`. Strings concatenate by being "
                 "side by side: `x = a \"-\" b`."),
    ]},
    {"title": "printf formats", "weight": 0.2, "blocks": [
        ("terms", [
            ("%s, %d", "a string, an integer"),
            ("%.2f", "two decimals; `%e` and `%g` too"),
            ("%-10s", "left-aligned in 10 characters"),
            ("%5d, %05d", "right-aligned, or with zeros"),
            ("%x, %o, %c", "hex, octal, a character"),
            ("%%", "a percent sign"),
        ]),
    ]},
    {"title": "Special files", "weight": 0.3, "blocks": [
        ("text", "`\"/dev/stdout\"` and `\"/dev/stderr\"` work as "
                 "names in every awk tested; `\"-\"` is stdin for "
                 "getline. A multi-character `RS` is a regex in gawk "
                 "and mawk, not in POSIX."),
    ]},
]}

RECIPES = {"title": "Recipes", "chapters": [
    {"title": "Sums and averages", "weight": 0, "blocks": [
        code("awk '{ s += $1 }",
             "  END { print s, s / NR }' f",
             "awk '$2 > m { m = $2 }",
             "  END { print m }' f"),
    ]},
    {"title": "Count by key", "weight": 0.05, "blocks": [
        code("awk '{ c[$1]++ }",
             "  END { for (k in c)",
             "    print c[k], k }' f |",
             "  sort -rn"),
    ]},
    {"title": "Unique lines, in order", "weight": 0.05, "blocks": [
        code("awk '!seen[$0]++' f",
             "awk '!seen[$2]++' f"),
        ("text", "the first line of every value of `$2` in the second."),
    ]},
    {"title": "Join two files", "weight": 0.1, "blocks": [
        code("awk 'NR == FNR { n[$1] = $2",
             "                 next }",
             "  { print $0, n[$1] }' \\",
             "  names.txt orders.txt"),
        ("text", "`NR == FNR` only while the first file is read."),
    ]},
    {"title": "Columns", "weight": 0.1, "blocks": [
        code("awk '{ print $NF }' f",
             "awk -F: -v OFS=: \\",
             "  '{ t = $1; $1 = $2; $2 = t",
             "     print }' f",
             "awk '{ $2 = \"\"; print }' f",
             "awk '{ printf \"%.2f\\n\", $1 }' f"),
    ]},
    {"title": "Logs", "weight": 0.15, "blocks": [
        code("awk '$9 >= 500 { n++ }",
             "  END { print n + 0 }' access.log",
             "awk '{ b[$1] += $10 }",
             "  END { for (ip in b)",
             "    print b[ip], ip }' \\",
             "  access.log | sort -rn | head"),
        ("text", "server errors; the bytes sent to every address."),
    ]},
    {"title": "Lines and ranges", "weight": 0.2, "blocks": [
        code("awk 'length > 80' f",
             "awk 'NR % 2' f",
             "awk '/^BEGIN/, /^END/' f",
             "awk 'NF' f",
             "awk 'END { print NR }' f"),
        ("text", "long lines, odd lines, a range, no blank lines, a "
                 "count."),
    ]},
    {"title": "Paragraphs", "weight": 0.25, "blocks": [
        code("awk -v RS= '/error/' f",
             "awk -v RS= -F '\\n' \\",
             "  '{ print $1 }' f"),
        ("text", "With an empty `RS` a record is a paragraph and a "
                 "newline always splits fields."),
    ]},
    {"title": "Columns by name", "weight": 0.15, "blocks": [
        code("awk 'NR == 1 {",
             "  for (i = 1; i <= NF; i++)",
             "    col[$i] = i",
             "  next",
             "} { print $col[\"price\"] }' f"),
    ]},
    {"title": "Reverse and transpose", "weight": 0.2, "blocks": [
        code("awk '{ a[NR] = $0 } END {",
             "  for (i = NR; i; i--)",
             "    print a[i] }' f",
             "awk '{ for (i = 1; i <= NF; i++)",
             "  t[i] = t[i] (NR>1 ? \" \" : \"\") $i",
             "} END { for (i = 1; i <= NF; i++)",
             "  print t[i] }' f"),
    ]},
    {"title": "Split a file", "weight": 0.25, "blocks": [
        code("awk '{ print > ($1 \".txt\") }' f"),
        ("text", "a file for every value of `$1`; `close()` them when "
                 "there are hundreds."),
    ]},
    {"title": "Shares of a total", "weight": 0.3, "blocks": [
        code("awk '{ v[NR] = $1; s += $1 }",
             "  END { for (i = 1; i <= NR; i++)",
             "    printf \"%d %.0f%%\\n\",",
             "      v[i], 100 * v[i] / s }' f"),
    ]},
]}

DOCUMENT = {
    "title": "AWK headless reference",
    "quarters": [RUNNING, PRACTICES, API, RECIPES],
}
