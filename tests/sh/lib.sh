#!/bin/bash
#
# Helpers for the tests of project.sh: a sandbox with a copy of project.sh, a
# few fake projects and stand-ins for python3 and soffice, so a test can run
# project.sh without typesetting anything or touching build/ and odf/.
#
# Source it from a test: . "$(dirname "$0")/lib.sh"

ROOT=$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)
failures=0

# Make a sandbox and cd into it. The stand-in python3 writes each call, with
# the PROJECT and PYTHONPATH it gets, to calls.log, and exits with
# $PYTHON_EXIT (default 0).
sandbox() {

    SANDBOX=$(mktemp -d)
    trap 'rm -rf "$SANDBOX"' EXIT
    cp "$ROOT/project.sh" "$SANDBOX/"
    cd "$SANDBOX" || exit 1

    local project
    for project in accounting-acme-invoice-onepage job-hunting-ada-cv-twopages \
        project-management-depot-risk-register-fourpages; do
        mkdir -p "scripts/$project"
        touch "scripts/$project/${project##*-}.py"
    done
    # the shared typesetters, which are not a project
    mkdir -p scripts/typesetting
    touch scripts/typesetting/report.py

    # what project.sh new runs
    cp "$ROOT/scripts/name_taken.py" "$ROOT/scripts/template.py" \
        "$ROOT/scripts/template_content.py" scripts/

    # the stand-ins for python3 and soffice
    cp -r "$ROOT/tests/sh/fake" bin
    chmod +x bin/*
    PATH="$SANDBOX/bin:$PATH"
    : > calls.log

}

# the FORMATS array of project.sh, one per line, without running it
formats() {
    sed -n '/^FORMATS=(/,/^)/p' project.sh | sed '1d;$d' | tr -s ' ' '\n' | sed '/^$/d'
}

pass() {
    echo "ok: $1"
}

fail() {
    echo "FAIL: $1" >&2
    failures=$((failures + 1))
}

# check <description> <command...>: passes if the command succeeds
check() {
    local description=$1
    shift
    if "$@"; then
        pass "$description"
    else
        fail "$description"
    fi
}

finish() {
    if [ "$failures" -gt 0 ]; then
        echo "FAILED: $failures" >&2
        exit 1
    fi
    echo "PASS"
}
