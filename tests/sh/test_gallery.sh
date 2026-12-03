#!/bin/bash
#
# .github/gallery.sh builds every document of gallery/ again and the ones
# it is given, copies the PDF into gallery/ and renders its preview there,
# names a project it can't build and exits with 1, and needs pdftoppm.
#
# Runs in a throwaway folder with stand-ins for project.sh, soffice and
# pdftoppm, so nothing is typeset. Run from anywhere: bash tests/sh/test_gallery.sh

# shellcheck source=tests/sh/lib.sh
. "$(dirname "$0")/lib.sh"

SANDBOX=$(mktemp -d)
trap 'rm -rf "$SANDBOX"' EXIT
cd "$SANDBOX" || exit 1
mkdir -p .github gallery bin
cp "$ROOT/.github/gallery.sh" .github/
# project.sh writes build/<project>.pdf, and fails for "broken"
cat > project.sh <<'STUB'
#!/bin/bash
echo "$*" >> calls.log
[ "$3" = clean ] && exit 0
[ "$1" = broken ] && exit 1
mkdir -p build && echo "new $1" > "build/$1.pdf"
STUB
cat > bin/pdftoppm <<'STUB'
#!/bin/bash
echo "preview of $(cat "${*: -2:1}")" > "${*: -1}.png"
STUB
printf '#!/bin/bash\n' > bin/soffice
chmod +x project.sh bin/*
PATH="$SANDBOX/bin:$PATH"

echo old > gallery/a-cv-onepage.pdf
echo old > gallery/a-cv-onepage.png
.github/gallery.sh b-letter-twopages > output.log 2>&1
code=$?
check "it succeeds" [ "$code" -eq 0 ]
check "it builds the documents of the gallery again, cleaned first" \
    grep -qx "a-cv-onepage pdf clean" calls.log
check "with their new PDF" grep -qx "new a-cv-onepage" gallery/a-cv-onepage.pdf
check "and preview" grep -qx "preview of new a-cv-onepage" gallery/a-cv-onepage.png
check "and adds the ones it is given" grep -qx "preview of new b-letter-twopages" gallery/b-letter-twopages.png

.github/gallery.sh broken > output.log 2>&1
code=$?
check "a project it can't build exits with 1" [ "$code" -eq 1 ]
check "and is named" grep -qx "FAILED: broken" output.log
check "and is not added" [ ! -e gallery/broken.pdf ]

# only the stand-ins and the basic tools gallery.sh uses on the PATH
rm bin/pdftoppm
mkdir tools
for tool in bash dirname basename sort; do
    ln -s "$(command -v "$tool")" "tools/$tool"
done
PATH="$SANDBOX/bin:$SANDBOX/tools" .github/gallery.sh > output.log 2>&1
code=$?
check "without pdftoppm it exits with 1" [ "$code" -eq 1 ] && grep -q "pdftoppm is required" output.log

finish
