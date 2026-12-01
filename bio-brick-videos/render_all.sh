#!/usr/bin/env bash
# Render + QA all three modules. Needs: ffmpeg, pycairo, numpy, piper-tts (+ voice in ./voices),
# faster-whisper (optional, for --asr).
set -euo pipefail
cd "$(dirname "$0")"
for m in 7 8 9; do
  python3 build.py "$m"
  python3 qa/check_video.py "out/m$m" --asr --contact
done
