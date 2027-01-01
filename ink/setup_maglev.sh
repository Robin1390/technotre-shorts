#!/bin/bash
# Everything maglev.js (realistic look) needs: three.js with its add-ons and the Poppins font. Usage: bash ink/setup_maglev.sh
set -e
cd "$(dirname "$0")"; bash setup.sh; test -d ../toon/node_modules/three/examples/jsm && echo "realistic kit ready"
