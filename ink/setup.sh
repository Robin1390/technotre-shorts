#!/bin/bash
# three.js (through toon/) and the Poppins font. Usage: bash ink/setup.sh
set -e
cd "$(dirname "$0")"; bash ../toon/setup.sh
T=$(mktemp -d); npm i --silent --no-audit --no-fund --no-save --prefix "$T" @fontsource/poppins; cp "$T"/node_modules/@fontsource/poppins/files/poppins-latin-{800,900}-normal.woff2 .
