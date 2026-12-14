#!/bin/sh
# Compile the UFO sources already in this directory.
# Design changes still go through tools/build.py, which refreshes these UFOs
# from the Dastkhat masters and then runs this same compile.
set -eu
root=$(CDPATH= cd -- "$(dirname "$0")/.." && pwd)
cd "$root"
exec "$root/.venv/bin/python" "$root/tools/build.py" --from-ufo
