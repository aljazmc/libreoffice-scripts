#!/bin/bash
#
# Build the documents of gallery/ again, from the scripts as they are, and
# render the first page of each as its preview, 600 pixels wide, as the
# README shows them. Name projects to add them to the gallery too; link
# them in the Gallery section of README.md, which GitHub Pages publishes
# (.github/gallery_page.py). Needs LibreOffice and pdftoppm (poppler-utils).
#
# Run from anywhere: .github/gallery.sh [project...]

cd "$(dirname "$0")/.." || exit 1

for tool in soffice pdftoppm; do
    command -v "$tool" > /dev/null || { echo "$tool is required" >&2; exit 1; }
done

projects=("$@")
for pdf in gallery/*.pdf; do
    [ -e "$pdf" ] && projects+=("$(basename "$pdf" .pdf)")
done
if [ "${#projects[@]}" -eq 0 ]; then
    echo "usage: .github/gallery.sh [project...] (gallery/ is empty)" >&2
    exit 1
fi
mapfile -t projects < <(printf '%s\n' "${projects[@]}" | sort -u)

status=0
for project in "${projects[@]}"; do
    ./project.sh "$project" pdf clean > /dev/null
    if ./project.sh "$project" pdf > /dev/null && [ -s "build/$project.pdf" ]; then
        cp "build/$project.pdf" gallery/
        pdftoppm -f 1 -l 1 -png -singlefile -scale-to-x 600 -scale-to-y -1 \
            "build/$project.pdf" "gallery/$project"
        echo "gallery/$project.pdf and .png"
    else
        echo "FAILED: $project" >&2
        status=1
    fi
done
exit "$status"
