#!/bin/sh
# everything the Mac needs to render, in one file
cd "$(dirname "$0")/.."
# the guard: every video from 3 on that has scenes must have passed
for d in videos/[0-9]*; do n=$(basename "$d" | cut -c1-3); [ "$n" -ge 3 ] && [ "$(cat "$d/scenes/parts.json")" != "[]" ] && { python3 library/tools/guard.py "$n" "ok?" || exit 1; }; done
tar czhf "${1:-/mnt/user-data/outputs/pack.tgz}" --exclude='library/node_modules/three/examples' --exclude='library/node_modules/three/src' --exclude='library/node_modules/.bin' --exclude='videos/*/audio' library/*.js library/old library/flat library/*.html library/mac.sh library/fonts library/node_modules/three/build videos/*/scenes videos/*/timeline.json
