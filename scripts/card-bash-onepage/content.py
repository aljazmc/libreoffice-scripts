"""Bash scripts without a terminal: running and debugging them, what to
watch out for, the language and tested recipes, from the GNU Bash 5.2.37
documentation in ~/Projects/zzz/docs/bash. The typesetting keeps what
fits into one page, the most important first."""
from pathlib import Path

SOFTWARE = {
    "name": "GNU Bash",
    "version": "5.2.37",
    "author": "Aljaž Mlinarič",
    # the folder of the scripts that make this card: this content and the
    # design in onepage.py
    "source": "https://github.com/aljazmc/libreoffice-scripts/tree/main/"
              f"scripts/{Path(__file__).parent.name}",
}


def code(*lines):
    return ("code", "\n".join(lines))


RUNNING = {"title": "Running bash scripts", "chapters": [
    {"title": "The header", "weight": 0, "blocks": [
        code("#!/usr/bin/env bash",
             "set -Eeuo pipefail",
             "trap 'printf \"%s: line %d\\n\" \\",
             "  \"$0\" \"$LINENO\" >&2' ERR"),
        ("text", "`/bin/sh` is dash on Debian: `sh script.sh` runs a "
                 "bash script without `[[ ]]`, arrays and `==`. Run it "
                 "with `bash`, or make it executable."),
    ]},
    {"title": "Run and debug", "weight": 0.05, "blocks": [
        ("terms", [
            ("bash s.sh", "run it, whatever its first line says"),
            ("bash -n s.sh", "check the syntax, run nothing"),
            ("bash -x s.sh", "print every command before it runs"),
            ("set -x … set +x", "trace only a part"),
            ("bash -c 'cmd' a b", "a script in a string; `$0` is a"),
            ("shellcheck s.sh", "a linter that finds most pitfalls"),
        ]),
        code("PS4='+ $LINENO: ' bash -x s.sh"),
    ]},
    {"title": "set and shopt", "weight": 0.1, "blocks": [
        ("terms", [
            ("-e", "exit when a command fails, with exceptions"),
            ("-u", "an unset variable is an error"),
            ("-o pipefail", "a pipeline fails if any part does"),
            ("-E", "functions and subshells inherit the ERR trap"),
            ("nullglob", "a glob that matches nothing vanishes"),
            ("failglob", "… or is an error"),
            ("globstar", "`**` matches directories recursively"),
            ("extglob", "`!(*.bak)`, `+(a|b)` and friends"),
            ("inherit_errexit", "`$( )` keeps `-e`"),
        ]),
    ]},
    {"title": "Exit status", "weight": 0.1, "blocks": [
        ("text", "0 is success. 1–125 the command's failures, 126 not "
                 "executable, 127 not found, 128+N killed by signal N "
                 "(130 Ctrl-C, 143 TERM). `$?` is the last status, "
                 "`\"${PIPESTATUS[@]}\"` those of a pipeline."),
    ]},
    {"title": "Options of a script", "weight": 0.15, "blocks": [
        code("while getopts 'vo:' opt; do",
             "  case $opt in",
             "    v) verbose=1 ;;",
             "    o) out=$OPTARG ;;",
             "    *) exit 2 ;;",
             "  esac",
             "done",
             "shift $((OPTIND - 1))"),
    ]},
    {"title": "Without a terminal", "weight": 0.2, "blocks": [
        ("bullets", [
            "Scripts read no `~/.bashrc` and expand no aliases; "
            "`BASH_ENV` names a file to source.",
            "`[[ -t 0 ]]` tells whether stdin is a terminal; without "
            "one `read` gets the end of the input.",
            "cron and systemd give a short `PATH`: set it, or use "
            "full paths.",
            "Ctrl-C kills the whole job; a script can `trap` INT.",
        ]),
    ]},
    {"title": "Jobs in the background", "weight": 0.25, "blocks": [
        code("for f in *.wav; do",
             "  flac -s \"$f\" &",
             "done",
             "wait"),
        ("text", "`wait \"$pid\"` returns that job's status; `wait -n` "
                 "the next one to finish. `xargs -P 4` caps the number "
                 "of jobs."),
    ]},
    {"title": "Help offline", "weight": 0.35, "blocks": [
        ("text", "`help set`, `help -m getopts` for builtins; "
                 "`man bash`, `/^ *Parameter Expansion` for the rest; "
                 "`type -a cmd` shows what a name runs."),
    ]},
    {"title": "Signals and cleanup", "weight": 0.3, "blocks": [
        code("cleanup() { rm -f -- \"$tmp\"; }",
             "trap cleanup EXIT",
             "trap 'exit 130' INT",
             "trap 'exit 143' TERM"),
        ("text", "The EXIT trap runs on every way out, also after INT "
                 "and TERM once they call `exit`."),
    ]},
]}

PRACTICES = {"title": "Pitfalls and good practices", "chapters": [
    {"title": "Quote every expansion", "weight": 0, "blocks": [
        ("text", "Unquoted `$f` is split on spaces and expanded as a "
                 "glob: a file `my file.txt` becomes two arguments. "
                 "Write `\"$f\"`, `\"$(cmd)\"`, `\"${a[@]}\"`."),
    ]},
    {"title": "Globs, not ls", "weight": 0.05, "blocks": [
        code("for f in ./*.txt; do",
             "  [[ -e $f ]] || continue",
             "  wc -l -- \"$f\"",
             "done"),
        ("text", "`$(ls)` splits names with spaces, and a pattern that "
                 "matches nothing stays literal: test it, or "
                 "`shopt -s nullglob`."),
    ]},
    {"title": "A pipe runs in a subshell", "weight": 0.05, "blocks": [
        ("text", "`cmd | while read …` changes its variables in a "
                 "subshell; they are gone after the loop. Feed the "
                 "loop instead:"),
        code("n=0",
             "while IFS= read -r line; do",
             "  n=$((n + 1))",
             "done < <(grep x f)",
             "mapfile -t lines < f"),
    ]},
    {"title": "set -e is a safety net", "weight": 0.1, "blocks": [
        ("bullets", [
            "ignored in functions called from `if`, `&&` and `||`",
            "`local x=$(cmd)` hides the status: declare, then assign",
            "`((i++))` with i at 0 returns 1 and ends the script: "
            "`i=$((i + 1))`",
            "check commands that matter: `if ! cmd; then …; fi`",
        ]),
    ]},
    {"title": "Pipelines", "weight": 0.1, "blocks": [
        ("text", "A pipeline's status is its last command's: "
                 "`false | true` succeeds. `set -o pipefail`, or look "
                 "at `PIPESTATUS`."),
    ]},
    {"title": "[ and [[", "weight": 0.15, "blocks": [
        ("text", "`[` is a command: `[ $x = a ]` breaks when x is empty "
                 "(\"unary operator expected\"). `[[ ]]` is bash's own "
                 "and needs no quotes inside, but dash has neither "
                 "`[[` nor `==`."),
    ]},
    {"title": "Leading zeros", "weight": 0.2, "blocks": [
        ("text", "`$((08))`: \"value too great for base\", since 0 "
                 "means octal. Write `$((10#$n))`."),
    ]},
    {"title": "read, $@ and echo", "weight": 0.2, "blocks": [
        ("bullets", [
            "`IFS= read -r` keeps backslashes and leading spaces.",
            "`\"$@\"` keeps the arguments apart; `$*` and `\"$*\"` "
            "do not.",
            "`printf '%s\\n' \"$x\"` instead of `echo`: echo treats "
            "`-e` and `-n` as options.",
        ]),
    ]},
    {"title": "a && b || c is not if", "weight": 0.25, "blocks": [
        ("text", "When b fails, c runs too. Write `if a; then b; else "
                 "c; fi`."),
    ]},
    {"title": "Dangerous paths", "weight": 0.25, "blocks": [
        code("rm -rf -- \"${dir:?}\"/*",
             "cd -- \"$d\" || exit"),
        ("text", "else an empty `dir` makes it `rm -rf /*`."),
    ]},
    {"title": "sudo and redirection", "weight": 0.3, "blocks": [
        ("text", "In `sudo cmd > /etc/f` the shell opens the file as "
                 "you. Use `cmd | sudo tee /etc/f > /dev/null`."),
    ]},
    {"title": "Numbers in [[ ]]", "weight": 0.15, "blocks": [
        ("text", "`[[ 10 < 9 ]]` is true: `<` and `==` compare strings "
                 "there. Compare numbers with `(( 10 < 9 ))` or "
                 "`-lt`."),
    ]},
    {"title": "Decimals and the locale", "weight": 0.2, "blocks": [
        code("printf '%.1f\\n' 2.25",
             "# invalid number, in sl_SI",
             "LC_ALL=C printf '%.1f\\n' 2.25",
             "# 2.2"),
        ("text", "bash computes in integers only; `printf` reads "
                 "decimals in the locale's format. Use `awk` or `bc` "
                 "for fractions."),
    ]},
    {"title": "$( ) eats newlines", "weight": 0.3, "blocks": [
        ("text", "Command substitution drops every trailing newline: "
                 "`x=$(printf 'a\\n\\n')` is `a`. Add a character and "
                 "cut it, `x=$(cmd; echo .); x=${x%.}`, to keep them."),
    ]},
]}

API = {"title": "The bash language", "chapters": [
    {"title": "Parameter expansion", "weight": 0, "blocks": [
        ("terms", [
            ("${v:-def}", "def if v is unset or empty"),
            ("${v:=def}", "… and assign it"),
            ("${v:?msg}", "exit with msg if unset or empty"),
            ("${v:+alt}", "alt if v is set"),
            ("${#v}", "the length"),
            ("${v#pre}", "cut the shortest prefix; `##` the longest"),
            ("${v%suf}", "cut the shortest suffix; `%%` the longest"),
            ("${v/a/b}", "replace the first a; `//` every a"),
            ("${v:2:3}", "three characters from the third"),
            ("${v^^}", "upper case; `${v,,}` lower"),
            ("${!name}", "the variable whose name is in name"),
            ("${v@Q}", "quoted for reuse as input"),
        ]),
        code("p=/a/b/song.flac",
             "echo \"${p##*/} ${p%/*} ${p%.*}\"",
             "# song.flac /a/b /a/b/song"),
    ]},
    {"title": "Arrays", "weight": 0.05, "blocks": [
        code("a=(x \"y z\"); a+=(w)",
             "echo \"${#a[@]} ${a[1]}\"  # 3 y z",
             "for i in \"${!a[@]}\"; do :; done",
             "declare -A m=([k]=v)",
             "m[n]=w; echo \"${!m[@]}\""),
        ("text", "`\"${a[@]}\"` gives each element as one argument: "
                 "the way to build command lines."),
    ]},
    {"title": "Tests", "weight": 0.1, "blocks": [
        ("terms", [
            ("-f, -d, -e", "a file, a directory, anything"),
            ("-s, -r, -x", "not empty, readable, executable"),
            ("-n, -z", "a string not empty, empty"),
            ("== , !=", "glob matching in `[[ ]]`: `[[ $f == *.txt ]]`"),
            ("=~", "a regex; groups in `BASH_REMATCH`"),
            ("-nt", "newer than: `[[ a -nt b ]]`"),
            ("(( n > 3 ))", "arithmetic comparison"),
        ]),
    ]},
    {"title": "Redirection", "weight": 0.15, "blocks": [
        ("terms", [
            ("> f, >> f", "write, append"),
            ("2> f, 2>&1", "stderr to f, stderr to stdout"),
            ("&> f", "both to f"),
            ("<<EOF", "a here document; `<<'EOF'` expands nothing"),
            ("<<< \"$s\"", "a string as stdin"),
            ("<(cmd)", "output as a file name: `diff <(a) <(b)`"),
            ("exec 3> f", "open fd 3 for the rest of the script"),
        ]),
    ]},
    {"title": "Functions", "weight": 0.2, "blocks": [
        code("die() {",
             "  printf '%s\\n' \"$*\" >&2",
             "  exit 1",
             "}",
             "sum() {",
             "  local -n out=$1; shift",
             "  out=0",
             "  for n; do ((out += n)); done",
             "}",
             "sum total 1 2 3; echo \"$total\""),
        ("text", "A function returns a status; results come through "
                 "stdout or a nameref (`local -n`)."),
    ]},
    {"title": "printf", "weight": 0.3, "blocks": [
        code("printf '%-8s %5d\\n' a 42",
             "printf -v line '%03d' 7",
             "printf '%(%F %T)T\\n' -1"),
        ("text", "`-v` assigns instead of printing; `%(…)T` formats "
                 "the date without `date`."),
    ]},
    {"title": "Loops", "weight": 0.2, "blocks": [
        code("for i in {1..5}; do :; done",
             "for ((i = 0; i < n; i++)); do",
             "  :",
             "done",
             "until ping -c1 host; do",
             "  sleep 1",
             "done",
             "echo {01..03} {a,b}.txt",
             "# 01 02 03 a.txt b.txt"),
    ]},
    {"title": "Regexes and arithmetic", "weight": 0.25, "blocks": [
        code("s=12-34",
             "[[ $s =~ ^([0-9]+)-([0-9]+)$ ]] &&",
             "  echo \"${BASH_REMATCH[2]}\"  # 34",
             "echo $((2 ** 10)) $((7 / 2))",
             "# 1024 3"),
        ("text", "Keep the regex unquoted, or put it in a variable: a "
                 "quoted one matches literally."),
    ]},
]}

RECIPES = {"title": "Recipes", "chapters": [
    {"title": "Temporary files", "weight": 0, "blocks": [
        code("tmp=$(mktemp -d)",
             "trap 'rm -rf -- \"$tmp\"' EXIT"),
    ]},
    {"title": "Line by line", "weight": 0.05, "blocks": [
        code("while IFS= read -r line; do",
             "  printf '%s\\n' \"${line^^}\"",
             "done < in.txt"),
    ]},
    {"title": "Any file name", "weight": 0.05, "blocks": [
        code("find . -name '*.log' -print0 |",
             "  xargs -0 -r gzip --",
             "while IFS= read -r -d '' f; do",
             "  echo \"$f\"",
             "done < <(find . -type f -print0)"),
        ("text", "NUL is the one byte a name cannot hold."),
    ]},
    {"title": "The script's folder", "weight": 0.1, "blocks": [
        code("here=$(cd -- \"$(dirname -- \\",
             "  \"${BASH_SOURCE[0]}\")\" && pwd)"),
    ]},
    {"title": "Retry", "weight": 0.1, "blocks": [
        code("for i in 1 2 3 4 5; do",
             "  curl -fsS \"$url\" -o out && break",
             "  sleep $((i * 2))",
             "done"),
    ]},
    {"title": "One copy at a time", "weight": 0.15, "blocks": [
        code("exec 9> /tmp/backup.lock",
             "flock -n 9 || exit 1"),
        ("text", "The lock goes away when the script ends."),
    ]},
    {"title": "Build a command", "weight": 0.15, "blocks": [
        code("opts=(-a --delete)",
             "[[ $dry ]] && opts+=(--dry-run)",
             "rsync \"${opts[@]}\" -- src/ dst/"),
    ]},
    {"title": "Logs and time", "weight": 0.2, "blocks": [
        code("log() {",
             "  printf '%(%T)T %s\\n' -1 \"$*\" >&2",
             "}",
             "start=$SECONDS",
             "log \"took $((SECONDS - start)) s\"",
             "timeout 10 cmd",
             "(( $? == 124 )) && log timeout"),
    ]},
    {"title": "Ask", "weight": 0.25, "blocks": [
        code("read -rp 'Continue? [y/N] ' a",
             "[[ $a == [yY] ]] || exit 1"),
    ]},
    {"title": "Write a file", "weight": 0.25, "blocks": [
        code("cat > app.conf <<EOF",
             "user=$USER",
             "date=$(date +%F)",
             "EOF"),
        ("text", "`<<'EOF'` keeps `$` as it is."),
    ]},
    {"title": "Rename many files", "weight": 0.3, "blocks": [
        code("for f in *.jpeg; do",
             "  mv -n -- \"$f\" \"${f%.jpeg}.jpg\"",
             "done"),
    ]},
    {"title": "Parallel, four at a time", "weight": 0.35, "blocks": [
        code("printf '%s\\0' *.png |",
             "  xargs -0 -P 4 -n 1 optipng -q"),
    ]},
    {"title": "Needs and defaults", "weight": 0.1, "blocks": [
        code("for c in ffmpeg jq; do",
             "  command -v \"$c\" > /dev/null ||",
             "    die \"missing: $c\"",
             "done",
             "out=${1:-out.txt}",
             "(( EUID == 0 )) ||",
             "  exec sudo -- \"$0\" \"$@\""),
    ]},
    {"title": "Wait for something", "weight": 0.2, "blocks": [
        code("until [[ -s ready.flag ]]; do",
             "  sleep 1",
             "done",
             "timeout 30 bash -c \\",
             "  'until nc -z db 5432; do",
             "     sleep 1; done'"),
    ]},
]}

DOCUMENT = {
    "title": "Bash headless reference",
    "quarters": [RUNNING, PRACTICES, API, RECIPES],
}
