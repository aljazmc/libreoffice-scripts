#!/bin/bash
#
# Run CI on localhost with act. The jobs that need LibreOffice run in
# aljazmc/libreoffice-alpine, the others in aljazmc/actions-alpine (see .actrc). If a
# job fails, all jobs run again in the -debian images, as act itself can't fall
# back. A run that only passes there says so. GitHub runs the same workflow on
# ubuntu-26.04.
#
# Arguments go to act, e.g. .github/act.sh -j test-python

cd "$(dirname "$0")/.." || exit 1

# the images, pinned by tag and digest: raise them by hand, to the tags and
# digests on Docker Hub (.actrc pins the Alpine ones too)
ACTIONS_ALPINE=aljazmc/actions-alpine:3.24.4-20261130@sha256:dd7cbd2653f18a0cadc32138218ab3c6c84b1cb152ef6892e4f690d28bbba24b
LIBREOFFICE_ALPINE=aljazmc/libreoffice-alpine:25.8.7.3-20261130@sha256:63158153830add62b86497f493f95477240ee75c6ac9e002054b1b556bdef261
ACTIONS_DEBIAN=aljazmc/actions-debian:13.8-20261130@sha256:36baeabb09810cd38130966c32c70a68b5c9de875d93a24db38bbf57cd44f650
LIBREOFFICE_DEBIAN=aljazmc/libreoffice-debian:25.2.3.2-20261130@sha256:f6479b447d43aeac777dd8f82fad321b69cfa94af72a44a6649fe3820f186a23

# run <alpine|debian> [argument...]
run() {

    local system=$1
    shift
    if [ "$system" = alpine ]; then
        gh act -P "ubuntu-26.04=$ACTIONS_ALPINE" -P "libreoffice=$LIBREOFFICE_ALPINE" "$@"
    else
        gh act -P "ubuntu-26.04=$ACTIONS_DEBIAN" -P "libreoffice=$LIBREOFFICE_DEBIAN" "$@"
    fi

}

run alpine "$@"
code=$?
# done, or stopped with Ctrl+C
if [ "$code" -eq 0 ] || [ "$code" -gt 128 ]; then
    exit "$code"
fi

echo "FAILED in the Alpine images (exit code $code), trying the Debian ones" >&2
run debian "$@"
code=$?
if [ "$code" -eq 0 ]; then
    echo "PASSED in the Debian images, but FAILED in the Alpine ones" >&2
else
    echo "FAILED in the Alpine and the Debian images" >&2
fi
exit "$code"
