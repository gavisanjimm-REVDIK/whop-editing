#!/usr/bin/env bash
# Bucket Golf Shorts batch. Put footage in footage/, then fix --seg times per clip.
# Times below are placeholders until the official footage arrives.
set -euo pipefail
cd "$(dirname "$0")"
H="@bucketgolfclips"

python3 make_short.py --input footage/bg_clutch.mp4 --seg 0-6 --seg 4.5-6@0.5 \
  --hook "POV: you're trying to beat your friends 💀" --beat "1.5-4.5|wait for it 👀" \
  --cta "Could you make this? 👇" --handle "$H" --out out/bg01_pov_friends.mp4

python3 make_short.py --input footage/bg_family.mp4 --seg 0-9 \
  --hook "When a backyard game becomes a competition 💀" --beat "2-5|last shot to win 😳" \
  --cta "Who wins the rematch? 👇" --handle "$H" --out out/bg02_competition.mp4

python3 make_short.py --input footage/bg_trick.mp4 --seg 0-5 --seg 3.5-5@0.5 \
  --hook "This should not have gone in 😭" --beat "1-3.5|no way this goes in…" \
  --cta "Rate this shot 1-10 👇" --handle "$H" --out out/bg03_trick.mp4

python3 make_short.py --input footage/bg_flag.mp4 --seg 0-7 \
  --hook "Does this count? 🤔" --beat "2-4.5|watch the flag 👀" \
  --cta "Count it or not? 👇" --handle "$H" --out out/bg04_does_it_count.mp4

python3 make_short.py --input footage/bg_glow.mp4 --seg 0-10 \
  --hook "Backyard golf hits different at night 🌙" --beat "3-6|he called it… 😳" \
  --cta "Tag the friend who'd lose 👇" --handle "$H" --out out/bg05_glow.mp4
