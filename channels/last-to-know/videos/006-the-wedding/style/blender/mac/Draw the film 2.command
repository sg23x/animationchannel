#!/bin/bash
# Leave this window open: it draws what Claude puts into the folder "queue". Close the window to stop at any time.
# Only the film's own drawing programs in the folder "code" can be started, nothing else.
cd "$(dirname "$0")" || exit 1
mkdir -p queue done film result; R="$PWD/result/check.txt"; H="$HOME/Movies/Channel Studio 3D"; mkdir -p "$H"; P="$H/program/python/bin/python3"   # not on the Desktop: iCloud takes files away from there
works() { "$P" -c "import bpy,scipy,skimage,cv2" >> "$R" 2>&1; local e=$?; echo "test exit $e" >> "$R"; return $e; }
{ date; sw_vers; df -g . | tail -1; } > "$R" 2>&1
if ! works; then
 echo "Getting Python and Blender (about 400 MB, 1 to 3 minutes)."
 rm -rf "$H/program"; mkdir -p "$H/program"
 curl -fL -o "$H/program/py.tgz" "https://github.com/astral-sh/python-build-standalone/releases/download/20261215/cpython-3.13.18%2B20261215-aarch64-apple-darwin-install_only_stripped.tar.gz" || { echo "download failed" >> "$R"; echo "STOPPED: download failed"; read -r; exit 1; }
 echo "d48c41b0e03bb060c3a87e18b00e4b1947671fb0286fa6c9066e1637f40c82c8  $H/program/py.tgz" | shasum -a 256 -c - || { echo "damaged" >> "$R"; echo "STOPPED: download damaged"; read -r; exit 1; }
 tar -xzf "$H/program/py.tgz" -C "$H/program" && rm "$H/program/py.tgz"
 "$P" -m pip install --disable-pip-version-check --no-cache-dir -q bpy==5.3.1 numpy==2.5.3 scipy==1.18.1 scikit-image==0.26.0 opencv-python-headless pillow 2>&1 | tail -3 | tee -a "$R"
 works || { echo "STILL BROKEN" >> "$R"; echo "STOPPED: macOS still blocks Python. Tell Claude: blocked"; read -r; exit 1; }
fi
[ -d program ] && (rm -rf program; echo "old copy on the Desktop removed" >> "$R") &
echo "READY" >> "$R"; echo; echo "Ready. Leave this window open, the Mac plugged in and the lid open."; idle=0; caffeinate -i -w $$ &
while [ $idle -lt 7200 ]; do
 date +%s > result/alive.txt; J=$(ls queue/*.job 2>/dev/null | head -1)
 if [ -z "$J" ]; then sleep 3; idle=$((idle+3)); continue; fi
 idle=0; read -r S A B C D _ < "$J"; N=$(basename "$J"); case "$S" in daniel.py|body.py|film3d.py|shot2.py) ;; *) mv "$J" done/; echo "Skipped: $S"; continue;; esac
 echo "$(date +%H:%M) drawing: $S $A $B $C"; (cd code && "$P" "$S" $A $B $C $D > "../result/$N.log" 2>&1); e=$?; echo "exit $e" >> "result/$N.log"
 if [ $e -ne 0 ]; then echo "STOPPED: error $e in $S. Tell Claude: stopped"; echo "stopped $e $N" >> "$R"; read -r; exit 1; fi
 mv "$J" done/; echo "$(date +%H:%M) finished"
done
echo "Nothing to draw for two hours. You can close this window."
