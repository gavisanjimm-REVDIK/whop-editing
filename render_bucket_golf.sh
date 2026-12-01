#!/usr/bin/env bash
# Bucket Golf Shorts from the approved YouTube videos.
#   footage/yt1.mp4 = Creative 1  https://www.youtube.com/watch?v=LG9XnbKh44g  (2025 BucketGolf Major Championship)
#   footage/yt4.mp4 = Creative 4  https://www.youtube.com/watch?v=IDMtCjma5Gs  (Trick Shot Battle)
# Creatives 2 and 3 not cut yet (no transcript).
# Times come from the YouTube transcript; nudge them +/-1 s after watching.
# Wide footage is never cropped (--fit auto -> blur): text sits above and below the video,
# so it never covers faces, the product or subtitles.
set -euo pipefail
cd "$(dirname "$0")"
H="@bucketgolfclips"          # your fan page handle
SUB="Subscribe + follow @bucketgolfgame ⛳"
Y1=footage/yt1.mp4
Y4=footage/yt4.mp4
mk() { python3 make_short.py --handle "$H" --sub "$SUB" "$@"; }

# ---------- Creative 1: Major Championship ----------
mk --input $Y1 --seg 0-12 \
  --hook "POV: you have one shot to win 😳" --beat "1-6|wait for it 👀" \
  --cta "Would you make this? 👇" --out out/bg01_one_shot.mp4

mk --input $Y1 --seg 36-46 --seg 55-64.5 \
  --hook "This is how Bucket Golf works ⛳" --beat "10.5-19|in the bucket = 1 stroke off 🤯" \
  --cta "Would you play this with your friends? 👇" --out out/bg02_how_it_works.mp4

mk --input $Y1 --seg 416-448 \
  --hook "When your teammate turns into a GTA NPC 💀" --beat "8-14|\"it's your fault, Cam\" 😭" \
  --cta "Whose fault was it? 👇" --out out/bg03_gta_npc.mp4

mk --input $Y1 --seg 579-600 \
  --hook "Does this count as a hole in one? 🤔" --beat "1-7|wait for it 👀" \
  --cta "Count it or not? 👇" --out out/bg04_does_it_count.mp4

mk --input $Y1 --seg 736-742 --seg 763-786 \
  --hook "POV: you have one shot to win 😳" --beat "6-12|did it go in? 👀" \
  --cta "Robbed or fair? 👇" --out out/bg05_robbed.mp4

mk --input $Y1 --seg 845-870 \
  --hook "POV: your friends take the game seriously 😤" --beat "1-8|\"a force to be reckoned with\" 😤" \
  --cta "Rate this tee shot 1-10 👇" --out out/bg06_tee_box.mp4

mk --input $Y1 --seg 1484-1500 \
  --hook "The moment everyone gets competitive 💀" --beat "2-8|when it matters it gets HARD 😭" \
  --cta "Does this happen to you too? 👇" --out out/bg07_gets_you.mp4

mk --input $Y1 --seg 1570-1592 \
  --hook "One of the best Bucket Golf moments 🏆" --beat "2-9|\$1,000 on the line 😳" \
  --cta "Would you go for it? 👇" --out out/bg08_final_hole.mp4

mk --input $Y1 --seg 236-260 \
  --hook "When a backyard game becomes a competition 💀" --beat "3-12|watch this shot 👀" \
  --cta "Rate this shot 1-10 👇" --out out/bg09_big_brained.mp4

# ---------- Creative 4: Trick Shot Battle ----------
mk --input $Y4 --seg 6.5-25 \
  --hook "When your friends discover Bucket Golf ⛳" --beat "11-18|a bucket for every hole 👀" \
  --cta "Would you play this with your friends? 👇" --out out/bg10_unboxing.mp4

mk --input $Y4 --seg 139-167 \
  --hook "POV: you're trying to beat your friends 💀" --beat "4-10|down the stairs?? 😳" \
  --cta "Could you make this? 👇" --out out/bg11_stairs.mp4

mk --input $Y4 --seg 405-432 \
  --hook "Wait until you see their reaction 😭" --beat "8-15|the basketball hoop?? 🏀" \
  --cta "Rate this shot 1-10 👇" --out out/bg12_hoop.mp4
