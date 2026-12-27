#!/bin/bash
# Fetches three.js and fonts into this folder. Usage: bash toon/setup.sh
set -e
cd "$(dirname "$0")"
npm i --silent --no-audit --no-fund --no-save three@0.188.0 @fontsource/baloo-2
cp node_modules/three/build/three.module.js node_modules/three/build/three.core.js node_modules/three/examples/jsm/utils/BufferGeometryUtils.js .
cp node_modules/@fontsource/baloo-2/files/baloo-2-{devanagari,latin}-800-normal.woff2 .
python3 -c "import playwright,scipy,cv2" || pip install --break-system-packages -q playwright scipy opencv-python-headless
echo ready
