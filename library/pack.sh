#!/bin/sh
# everything the Mac needs to render, in one file
cd "$(dirname "$0")/.." && tar czhf "${1:-/mnt/user-data/outputs/pack.tgz}" --exclude='library/node_modules/three/examples' --exclude='library/node_modules/three/src' --exclude='library/node_modules/.bin' --exclude='videos/*/audio' library/*.js library/old library/flat library/*.html library/mac.sh library/fonts library/node_modules/three/build videos/*/scenes videos/*/timeline.json
