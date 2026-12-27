#!/bin/bash
# Makes work/ : a runnable copy of scene/ with three.js and fonts. Usage: bash setup.sh
set -e
cd "$(dirname "$0")"
mkdir -p work && cp scene/* work/ && cd work
npm i --silent --no-audit --no-fund
cp node_modules/three/build/three.module.js node_modules/three/build/three.core.js .
cp node_modules/@fontsource/mukta/files/mukta-{devanagari,latin}-800-normal.woff2 .
python3 -c "import playwright,scipy,cv2" || pip install --break-system-packages -q playwright scipy opencv-python-headless
which ffmpeg google-chrome
echo ready
