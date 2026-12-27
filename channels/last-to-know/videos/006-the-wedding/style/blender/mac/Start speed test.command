#!/bin/bash
# Draws 10 pictures and measures the time. Everything stays inside this folder: to remove it, put the folder in the Trash.
cd "$(dirname "$0")" || exit 1
say_() { echo; echo "== $1"; }
stop_() { echo; echo "STOPPED: $1"; echo "$1" > result/stopped.txt; read -r -p "Press Return to close."; exit 1; }
mkdir -p result program; rm -f result/stopped.txt; exec > >(tee result/log.txt) 2>&1
[ "$(uname -m)" = arm64 ] || stop_ "This Mac has no Apple chip."
[ "$(df -g . | awk 'NR==2{print $4}')" -ge 5 ] || stop_ "Less than 5 GB free on this Mac."
P=program/python/bin/python3
if [ ! -x $P ]; then say_ "1 of 3: getting Python"
 curl -fL -o program/py.tgz "https://github.com/astral-sh/python-build-standalone/releases/download/20261215/cpython-3.13.18%2B20261215-aarch64-apple-darwin-install_only_stripped.tar.gz" || stop_ "Download failed."
 echo "d48c41b0e03bb060c3a87e18b00e4b1947671fb0286fa6c9066e1637f40c82c8  program/py.tgz" | shasum -a 256 -c - || stop_ "The download is damaged."
 tar -xzf program/py.tgz -C program && rm program/py.tgz || stop_ "Could not unpack Python."; fi
if ! $P -c "import bpy,scipy,skimage,cv2" 2>/dev/null; then say_ "2 of 3: getting Blender (about 400 MB, a few minutes)"
 $P -m pip install --disable-pip-version-check --no-cache-dir bpy==5.3.1 numpy==2.5.3 scipy==1.18.1 scikit-image==0.26.0 opencv-python-headless pillow || stop_ "Blender could not be installed."; fi
say_ "3 of 3: drawing 10 pictures (the first one takes longest)"
P="$PWD/$P"; cd code
[ -f head.npz ] || "$P" daniel.py || { cd ..; stop_ "The head could not be built."; }
[ -f cloth.npz ] || "$P" body.py || { cd ..; stop_ "The clothes could not be built."; }
caffeinate -i "$P" speed.py | grep -E '^(Picture|Graphics)'; cd ..
grep -q '"done"' result/times.json 2>/dev/null || stop_ "Drawing stopped too early."
say_ "Done. You can close this window and tell Claude: done"
