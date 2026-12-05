#!/usr/bin/env bash
# Renders the Popdarts Christmas shorts from footage/reel1.mp4 + footage/reel2.mp4 into out/popdarts/
set -euo pipefail
cd "$(dirname "$0")/.."
python3 popdarts/make_short.py --clip one_throw     --out out/popdarts/01_one_throw.mp4 &
python3 popdarts/make_short.py --clip shirt_rip     --out out/popdarts/02_shirt_rip.mp4 &
python3 popdarts/make_short.py --clip guess_it      --out out/popdarts/03_guess_it.mp4 &
wait
# set 2: full-screen style
python3 popdarts/make_short.py --clip red_vs_blue   --out out/popdarts/04_red_vs_blue.mp4 &
python3 popdarts/make_short.py --clip crowd_lost_it --out out/popdarts/05_crowd_lost_it.mp4 &
python3 popdarts/make_short.py --clip twice         --out out/popdarts/06_twice.mp4 &
wait

# set 3: West Coast Wild Card 5-min highlight (footage/src/hl5.mp4)
python3 popdarts/make_short.py --clip final_tied  --out out/popdarts/07_final_tied.mp4 &
python3 popdarts/make_short.py --clip ten_k       --out out/popdarts/08_ten_k.mp4 &
python3 popdarts/make_short.py --clip wiggle      --out out/popdarts/09_wiggle.mp4 &
wait
python3 popdarts/make_short.py --clip dad_and_son --out out/popdarts/10_dad_and_son.mp4 &
python3 popdarts/make_short.py --clip first_dart  --out out/popdarts/11_first_dart.mp4 &
python3 popdarts/make_short.py --clip champion    --out out/popdarts/12_champion.mp4 &
wait
