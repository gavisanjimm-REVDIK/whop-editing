#!/bin/bash
# Render one batch clip then make a <9.5 MB copy for Drive uploads (connector limit 10 MB).
# usage: popdarts/render_batch.sh NN key
set -e
cd "$(dirname "$0")/.."
n=$1; k=$2; B=${BATCH:-batch}; out=out/popdarts/$B/${n}_${k:1}.mp4; drv=out/popdarts/$B/drive/${n}_${k:1}.mp4
[ -f "$drv" ] && exit 0
python3 popdarts/make_short.py --clip "$k" --out "$out" > "out/popdarts/$B/${n}.log" 2>&1
dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$out")
vb=$(python3 -c "print(int(9.0*8*1024*1024/$dur/1000 - 128))")
cd out/popdarts/$B && ffmpeg -v error -y -i "../../../$out" -c:v libx264 -preset slow -b:v ${vb}k -pass 1 -passlogfile p$n -an -f null /dev/null &&
  ffmpeg -v error -y -i "../../../$out" -c:v libx264 -preset slow -b:v ${vb}k -pass 2 -passlogfile p$n -c:a aac -b:a 128k -movflags +faststart "../../../$drv" && rm -f p$n*
echo "done $n $k $(du -h ../../../$drv | cut -f1)"
