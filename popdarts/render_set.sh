#!/bin/bash
# Render a set of registered clips in parallel, then upscale each to 4K (2160x3840).
# usage: popdarts/render_set.sh NN:clip [NN:clip ...]   e.g. 13:villain 14:down_6_11
set -e
cd "$(dirname "$0")/.."
mkdir -p out/popdarts/4k
for item in "$@"; do
  n=${item%%:*}; c=${item#*:}
  ( python3 popdarts/make_short.py --clip "$c" --out "out/popdarts/${n}_${c}.mp4" &&
    ffmpeg -v error -y -i "out/popdarts/${n}_${c}.mp4" -vf "scale=2160:3840:flags=lanczos" \
      -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -c:a copy -movflags +faststart \
      "out/popdarts/4k/${n}_${c}_4k.mp4" && echo "4K: out/popdarts/4k/${n}_${c}_4k.mp4" ) &
done
wait
