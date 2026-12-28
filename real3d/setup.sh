#!/bin/bash
# Installs Blender (as the Python module bpy), the caption font and Python helpers. Usage: bash real3d/setup.sh
set -e
cd "$(dirname "$0")"
P="pip install --break-system-packages -q"
python3 -c "import bpy" 2>/dev/null || $P "bpy==5.3.1" || $P bpy
python3 -c "import scipy,cv2,PIL,fontTools,brotli" 2>/dev/null || $P scipy opencv-python-headless pillow fonttools brotli
if [ ! -f poppins.ttf ]; then T=$(mktemp -d); npm i --silent --no-audit --no-fund --no-save --prefix "$T" @fontsource/poppins; python3 -c "
from fontTools.ttLib import TTFont
f=TTFont('$T/node_modules/@fontsource/poppins/files/poppins-latin-600-normal.woff2');f.flavor=None;f.save('poppins.ttf')"; fi
python3 -c "import bpy;print('ready, Blender',bpy.app.version_string)"
