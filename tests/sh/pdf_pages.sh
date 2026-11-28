#!/usr/bin/env bash
# Builds the PDFs of the projects changed since a commit and checks that
# each has the number of pages its name promises, as pdfinfo reads it.
#
#   tests/sh/pdf_pages.sh <base commit>   # projects changed since then
#   tests/sh/pdf_pages.sh                 # every project
#
# A change to a project's folder rebuilds that project; a change to a shared
# typesetter rebuilds every project that uses it; a change to common.py or
# exportpdf.py rebuilds them all. Needs git, soffice, python3 and pdfinfo,
# and the fonts the designs name (see the Requirements in README.md).
# Not one of the test_*.sh tests: it runs LibreOffice and writes build/.
set -euo pipefail

cd "$(dirname "$0")/../.."

pages_of() {
    case "$1" in
        *-onepage) echo 1 ;;
        *-twopages) echo 2 ;;
        *-fourpages) echo 4 ;;
        *-eightpages) echo 8 ;;
        *) echo "" ;;
    esac
}

# every project of the families whose names start with one of the prefixes
family() {
    local prefix
    for prefix in "$@"; do
        find scripts -mindepth 1 -maxdepth 1 -type d -name "$prefix*" \
            -printf '%f\n'
    done
}

changed_projects() {
    local base=$1 file
    git diff --name-only "$base" HEAD -- scripts | while read -r file; do
        case "$file" in
            scripts/typesetting/report.py)
                family accounting- project-management- ;;
            scripts/typesetting/accounting.py) family accounting- ;;
            scripts/typesetting/project_management.py)
                family project-management- ;;
            scripts/typesetting/job_hunting.py) family job-hunting- ;;
            scripts/typesetting/*) ;;
            scripts/common.py | scripts/exportpdf.py) family "" ;;
            scripts/*/*) file=${file#scripts/}; echo "${file%%/*}" ;;
        esac
    done
}

if [ $# -gt 0 ]; then
    projects=$(changed_projects "$1")
else
    projects=$(family "")
fi

# only projects that still exist and promise a number of pages
selected=()
for project in $(printf '%s\n' "$projects" | sort -u); do
    if [ -d "scripts/$project" ] && [ -n "$(pages_of "$project")" ]; then
        selected+=("$project")
    fi
done

if [ ${#selected[@]} -eq 0 ]; then
    echo "No changed documents to check."
    exit 0
fi
echo "Checking ${#selected[@]} documents."

failed=0
for project in "${selected[@]}"; do
    pdf="build/$project.pdf"
    rm -f "$pdf"
    if ! ./project.sh "$project" pdf > /dev/null; then
        echo "FAIL $project: the PDF was not built"
        failed=1
        continue
    fi
    want=$(pages_of "$project")
    got=$(pdfinfo "$pdf" | awk '/^Pages:/ {print $2}')
    if [ "$got" = "$want" ]; then
        echo "ok   $project: $got pages"
    else
        echo "FAIL $project: $got pages, the name promises $want"
        failed=1
    fi
done
exit "$failed"
