#!/bin/sh
# everything the Mac needs to render, in one file: library/pack.sh VIDEO [OUT.tgz]
cd "$(dirname "$0")/.." || exit 1
v=$(python3 library/tools/where.py "$1") || { echo "$v"; exit 1; }
# the guard: the video must have passed (from which number on it counts stands in channel.json)
python3 -c "import sys;sys.path.insert(0,'library/tools');import where;sys.exit(0 if where.since(where.find('$v'),'guard') else 1)" && { python3 library/tools/guard.py "$v" "ok?" || exit 1; }
tar czhf "${2:-/mnt/user-data/outputs/pack.tgz}" --exclude='library/node_modules/three/examples' --exclude='library/node_modules/three/src' --exclude='library/node_modules/.bin' --exclude='audio' library/*.js library/old library/flat library/*.html library/mac.sh library/tools/where.py library/fonts library/node_modules/three/build channels/*/channel.json "$v"
