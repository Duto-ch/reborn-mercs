#!/bin/sh
# 그림 전부 다시 굽기. 재료가 없으면 먼저 sh tools/sources.sh
set -e
cd "$(dirname "$0")/.."
node tools/roster.mjs
python3 tools/sprites.py
python3 tools/backgrounds.py
python3 tools/water.py
python3 tools/ui.py
python3 tools/atlas.py
