#!/usr/bin/env bash
# Renders the Popdarts Christmas shorts from footage/reel1.mp4 + footage/reel2.mp4 into out/popdarts/
set -euo pipefail
cd "$(dirname "$0")/.."
python3 popdarts/make_short.py --clip one_throw     --out out/popdarts/01_one_throw.mp4 &
python3 popdarts/make_short.py --clip shirt_rip     --out out/popdarts/02_shirt_rip.mp4 &
python3 popdarts/make_short.py --clip which_crazier --out out/popdarts/03_which_crazier.mp4 &
wait
