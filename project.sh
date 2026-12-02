#!/bin/bash

FORMATS=(
    apng bmp doc docbook docm docx dot dotx emf emz eps epub fodg fodt gif
    html jpg odg otg ott pdf png rtf svg svgz tif txt uot webp wmf wmz wordxml
    xhtml
)

status=0

cd "$(dirname "$0")" || exit 1

require() {

    local bin
    if bin=$(command -v "$1"); then
        echo "$1 found at: $bin"
    else
        echo "$1 is required but was not found" >&2
        exit 1
    fi

}

projects() {

    # typesetting/ holds the shared typesetters, not a project
    find scripts -mindepth 1 -maxdepth 1 -type d ! -name __pycache__ \
        ! -name typesetting -printf '%f\n' | sort

}

output() {

    case "$2" in
        odf) echo "odf/$1.odt" ;;
        docbook|wordxml) echo "build/$1.$2.xml" ;;
        *) echo "build/$1.$2" ;;
    esac

}

run() {

    local script file
    script="export$2"
    [ "$2" = "odf" ] && script="saveodf"
    file=$(output "$1" "$2")

    if [ -e "$file" ]; then
        echo "Skipping $file (already exists)"
        return
    fi

    PROJECT="$1" PYTHONPATH="scripts${PYTHONPATH:+:$PYTHONPATH}" python3 "scripts/$script.py" || {
        echo "FAILED: $script for $1" >&2
        status=1
    }

}

remove() {

    local file
    file=$(output "$1" "$2")

    if [ -e "$file" ]; then
        rm -f "$file"
        echo "Removed $file"
    fi

}

process() {

    local format formats=("$2")
    [ "$2" = "all" ] && formats=("${FORMATS[@]}" odf)

    for format in "${formats[@]}"; do
        case "$3" in
            run) run "$1" "$format" ;;
            remove) remove "$1" "$format" ;;
        esac
    done

}

clean() {

    find . -type d -name __pycache__ -prune -exec rm -rf {} +
    rm -rf build odf .cache .config .ruff_cache

}

taken() {

    # needs python3; without it every name passes
    command -v python3 > /dev/null || return 1
    python3 -I -c '
import importlib.util, keyword, sys
name = sys.argv[1]
sys.path.append("scripts")
spec = importlib.util.find_spec(name)
# a folder without __init__.py has no origin and takes no name
sys.exit(0 if keyword.iskeyword(name) or spec and spec.origin else 1)
' "$1"

}

new() {

    # the part of the folder name after its last hyphen is the module and the
    # function, so it must be a Python name that no other module has
    local LC_ALL=C dir="scripts/$1" folder=$1 name
    name=${folder##*-}
    local pages=1

    if ! [[ "$folder" =~ ^[A-Za-z0-9][A-Za-z0-9_-]*$ && "$name" =~ ^[A-Za-z][A-Za-z0-9_]*$ ]]; then
        echo "Bad project name: $1 (use letters, digits, _ and -, and a Python name after the last -)" >&2
        exit 1
    fi

    case "$1" in
        all|clean|new)
            echo "Bad project name: $1 is a command" >&2
            exit 1
            ;;
    esac

    # the names the template uses itself
    case "$name" in
        content|DESIGN|DOCUMENT|PROJECT|typeset)
            echo "Bad project name: the template uses $name" >&2
            exit 1
            ;;
    esac

    if taken "$name"; then
        echo "Bad project name: $name is a Python keyword or another module" >&2
        exit 1
    fi

    if [ -e "$dir" ]; then
        echo "$dir already exists" >&2
        exit 1
    fi

    case "$name" in
        twopages) pages=2 ;;
        fourpages) pages=4 ;;
        eightpages) pages=8 ;;
    esac

    mkdir "$dir" || exit 1

    cat << EOF > "$dir/content.py"
"""The project and everything the document could say. The typesetting keeps
what fits into the pages, the most important (lowest weight) first."""

PROJECT = {
    "name": "Example project",
    "author": "Example author",
}

DOCUMENT = {
    "title": "Example document",
    "subtitle": "A starting point for a new document",
    "sections": [
        {"heading": "Summary", "kind": "text", "weight": 0.1, "step": 0.1,
         "paragraphs": ["A paragraph, with **bold** and *italic* text."]},
        {"heading": "Costs", "kind": "table", "weight": 0.2,
         "columns": [("Item", 3), ("Cost", 1, "end")],
         "rows": [["Design", "1,200"],
                  ["Printing", "800"],
                  {"cells": ["Total", "2,000"], "style": "total"}]},
    ],
}
EOF

    cat << EOF > "$dir/$name.py"
from content import DOCUMENT, PROJECT
from typesetting.project_management import typeset

DESIGN = {
    "accent": "#1d4ed8",
    "font": "Liberation Sans",
    "footer": "Example project · Fictional example",
}


def $name():
    return typeset(PROJECT, DOCUMENT, DESIGN, $pages)
EOF

    echo "Created $dir/content.py"
    echo "Created $dir/$name.py"
    echo "Build it with: $0 $1 pdf"
    if [ "$pages" -gt 1 ]; then
        echo "Add to content.py until it fills $pages pages"
    fi

}

usage() {

    local IFS="|"
    echo "You should use: $0 clean" >&2
    echo "            or: $0 new <project>" >&2
    echo "            or: $0 {all|<project>} {all|odf|${FORMATS[*]}}" >&2
    echo "            or: $0 {all|<project>} clean" >&2
    echo "            or: $0 {all|<project>} {odf|${FORMATS[*]}} clean" >&2
    echo "Projects: $(projects | head | paste -sd'\n' )" >&2
    exit 1

}

valid_format() {

    local format
    [ "$1" = "all" ] || [ "$1" = "odf" ] && return 0
    for format in "${FORMATS[@]}"; do
        [ "$1" = "$format" ] && return 0
    done
    return 1

}

[ "$1" = "clean" ] && [ $# -eq 1 ] && { clean; exit; }
[ "$1" = "new" ] && [ $# -eq 2 ] && { new "$2"; exit; }

if [ $# -eq 2 ] && [ "$2" = "clean" ]; then
    format="all"
    action="remove"
elif [ $# -eq 3 ] && [ "$3" = "clean" ]; then
    format="$2"
    action="remove"
elif [ $# -eq 2 ]; then
    format="$2"
    action="run"
else
    usage
fi

valid_format "$format" || usage

if [ "$1" = "all" ]; then
    mapfile -t targets < <(projects)
elif projects | grep -Fxq -- "$1"; then
    targets=("$1")
else
    usage
fi

[ "$action" = "run" ] && { require soffice; require python3; }

for project in "${targets[@]}"; do
    process "$project" "$format" "$action"
done

exit "$status"
