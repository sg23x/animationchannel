#!/bin/bash
# Everything a machine needs to make a film. Run it once in every new chat:   ./setup.sh
# Made for the cloud workspace of the Claude app (5 seconds when all is there, about 2 minutes on an empty one). Works on a Mac too: there everything goes into .venv in this folder, nothing of the Mac is changed.
# It can be run again at any time: what is there already is skipped.
cd "$(dirname "$0")" || exit 1
say(){ printf '%-32s %s\n' "$1" "$2"; }; BAD=0; PY=python3; MAC=0; [ "$(uname)" = Darwin ] && MAC=1; L=${TMPDIR:-/tmp}/animation_setup; mkdir -p "$L"
free=$(df -Pk ~ | awk 'NR==2{print int($4/1048576)}'); [ "$free" -lt 6 ] && say "free disk" "only $free GB, a film needs about 5: make room first"
# 1. Python packages
PK="playwright opencv-python-headless numpy scipy soundfile kokoro-onnx sherpa-onnx pillow pyloudnorm fonttools"
have(){ "$1" - 2>"$L/py.log" <<'P'
import playwright,cv2,numpy,scipy,soundfile,kokoro_onnx,sherpa_onnx,PIL,pyloudnorm,fontTools
P
}
if [ -z "$OWN" ] && have python3; then PY=python3
elif [ -x .venv/bin/python3 ] && have .venv/bin/python3; then PY=.venv/bin/python3
elif [ -z "$OWN" ] && [ $MAC = 0 ] && [ "$(id -u)" = 0 ]; then python3 -m pip install -q --break-system-packages --root-user-action=ignore $PK >"$L/pip.log" 2>&1
else
  B=; for p in python3.13 python3.12 python3.11 python3.10 python3; do command -v $p >/dev/null && $p -c 'import sys;sys.exit(not (3,10)<=sys.version_info[:2]<=(3,13))' 2>/dev/null && { B=$p; break; }; done
  if [ -n "$B" ]; then $B -m venv .venv; else python3 -m pip install -q --user uv >"$L/uv.log" 2>&1; python3 -m uv venv --seed --python 3.12 .venv >>"$L/uv.log" 2>&1; fi
  PY=.venv/bin/python3; $PY -m pip install -q $PK static-ffmpeg >"$L/pip.log" 2>&1
fi
have $PY && say "Python packages" ok || { say "Python packages" "MISSING: $(tail -1 "$L/py.log")"; BAD=1; }
# 2. ffmpeg
if ! command -v ffmpeg >/dev/null || ! command -v ffprobe >/dev/null; then
  [ $MAC = 0 ] && [ "$(id -u)" = 0 ] && (apt-get update -q && apt-get install -y -q ffmpeg) >"$L/apt.log" 2>&1
  [ -d .venv ] && { $PY -c "import static_ffmpeg.run as r,os
for x in r.get_or_fetch_platform_executables_else_raise(): d='.venv/bin/'+os.path.basename(x); os.path.lexists(d) or os.symlink(x,d)" >"$L/ffmpeg.log" 2>&1; export PATH="$PWD/.venv/bin:$PATH"; }
fi
command -v ffmpeg >/dev/null && command -v ffprobe >/dev/null && say "ffmpeg (film and sound)" ok || { say "ffmpeg (film and sound)" "MISSING, see $L"; BAD=1; }
# 3. the browser that draws every picture
chrome(){ $PY -c "import sys;sys.path.insert(0,'library/tools');import where;print(where.chrome())" 2>/dev/null; }
chrome >/dev/null || { [ $MAC = 0 ] && W=--with-deps; $PY -m playwright install $W chromium >"$L/chrome.log" 2>&1; }
chrome >/dev/null && say "Chrome (draws the pictures)" ok || { say "Chrome (draws the pictures)" "MISSING, see $L/chrome.log"; BAD=1; }
# 4. the free voice for drafts (Kokoro, 340 MB)
mkdir -p ~/freevoice ~/render ~/out; for f in kokoro-v1.0.onnx voices-v1.0.bin; do
  [ -s ~/freevoice/$f ] || { curl -sfL --retry 3 -o ~/freevoice/$f.part "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f" && mv ~/freevoice/$f.part ~/freevoice/$f; }; done
[ -s ~/freevoice/kokoro-v1.0.onnx ] && [ -s ~/freevoice/voices-v1.0.bin ] && say "free draft voice" ok || { say "free draft voice" "MISSING (github.com blocked?)"; BAD=1; }
# 5. the ear: hears every line of a finished film (Whisper, 200 MB)
N=sherpa-onnx-whisper-base.en; mkdir -p ~/listen
[ -d ~/listen/$N ] || (cd ~/listen && curl -sfL --retry 3 -o m.tar.bz2 "https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/$N.tar.bz2" && tar xjf m.tar.bz2; rm -f m.tar.bz2)
[ -d ~/listen/$N ] && say "listening test" ok || { say "listening test" "MISSING (github.com blocked?)"; BAD=1; }
# 6. is the address open that the final voice comes from?
curl -sI -m 10 https://elevenlabsusercontent.com >/dev/null 2>&1 && say "download of the final voice" ok || say "download of the final voice" "BLOCKED: needed only for the final voice, see handbook/10_FINAL_VOICE.md"
# 7. does the drawing and its guard work?
[ $BAD = 0 ] && { $PY library/tools/guard.py ltk-906 1a 1b 2a 2b 3a 4a 5a 6a 7a 8a 8b >"$L/guard.log" 2>&1 && say "drawing and movement guard" "ok ($(grep -m1 'shots, every frame' "$L/guard.log"))" || { say "drawing and movement guard" "FAILED, see $L/guard.log"; BAD=1; }; }
if [ $BAD = 0 ]; then echo "READY. Next: handbook/00_START.md"
  [ $PY = python3 ] || echo "ON THIS MACHINE begin every command with:   export PATH=\"$PWD/.venv/bin:\$PATH\";"
else echo "NOT READY: repair what says MISSING or FAILED, then run ./setup.sh again"; fi
exit $BAD
