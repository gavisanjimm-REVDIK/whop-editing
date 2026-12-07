#!/bin/bash
# Re-encode finished batch videos to ~6.8 MB for the Drive connector (7.5 MB per call).
cd "$(dirname "$0")/../out/popdarts/${BATCH:-batch}"; mkdir -p drive7
for f in drive/*.mp4; do
  b=$(basename "$f"); [ -f "drive7/$b" ] && continue
  src="$b"; dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$src")
  vb=$(python3 -c "print(int(6.8*8*1024*1024/$dur/1000 - 96))")
  ffmpeg -v error -y -i "$src" -c:v libx264 -preset slow -b:v ${vb}k -pass 1 -passlogfile s_$b -an -f null /dev/null &&
  ffmpeg -v error -y -i "$src" -c:v libx264 -preset slow -b:v ${vb}k -pass 2 -passlogfile s_$b -c:a aac -b:a 96k -movflags +faststart "drive7/$b" && rm -f s_$b*
  echo "$b $(stat -c %s drive7/$b)"
done
