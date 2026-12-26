#!/bin/bash
# Renders on the owner's Mac without a click, in the Mac's own Linux side. Slow: about 75 minutes for 9 minutes of video.
# library/mac.sh setup                      once per chat, installs the renderer (20 s)
# library/mac.sh round DIR VIDEO SECONDS    four workers fill DIR with small pieces; at most 150 s, repeat until it says ALL DONE
# library/mac.sh join DIR VIDEO OUT.mp4     joins the pieces, refuses if one is missing
cd "$(dirname "$0")/.."; unset NODE_OPTIONS DBUS_SESSION_BUS_ADDRESS DBUS_SYSTEM_BUS_ADDRESS   # they crash Electron
E=node_modules/electron/dist/electron
need() { python3 - "$1" "$2" <<'P'
import json,sys,os
d,v=sys.argv[1:];C=[]
for q in json.load(open(f'{v}/timeline.json')):
    i,e=round(q['t0']*24),round(q['t1']*24)
    while i<e: n=min(e-i,-(-(e-i)//2) if 60<e-i<96 else 60);C.append(i);i+=n
miss=[i for i in C if not os.path.exists(f'{d}/{i:06d}.mp4')]
open(d+'/list.txt','w').write(''.join(f"file '{i:06d}.mp4'\n" for i in C))
print('ALL DONE' if not miss else f'{len(miss)} of {len(C)} pieces to go');sys.exit(bool(miss))
P
}
[ -n "$3" ] && { V=$(python3 library/tools/where.py "$3") || { echo "$V"; exit 1; }; }
case $1 in
setup) exec </dev/null; [ -f package.json ] || npm init -y >/dev/null; export ELECTRON_GET_USE_PROXY=1   # without /dev/null npm can hang
 timeout 60 npm i electron@latest --no-audit --no-fund 2>&1 | tail -2; [ -x $E ] || timeout 90 node node_modules/electron/install.js
 timeout 10 $E --version --no-sandbox 2>/dev/null || echo 'STOP: Electron did not install';;
round) mkdir -p "$2"; rm -rf "$2"/*.lock "$2"/*.t.mp4
 for i in 1 2 3 4; do $E --no-sandbox --ozone-platform=headless --headless library/render_mac.js work "$2" "$V" 0 9999999 "${4:-150}" 2>&1 | grep -E '^(WORKED|ERR|LOG)' & done; wait; need "$2" "$V";;
join) need "$2" "$V" && ffmpeg -y -v error -f concat -safe 0 -i "$2/list.txt" -c copy -movflags +faststart "$4" && echo "joined $4";;
*) sed -n 2,5p "$0";;
esac
