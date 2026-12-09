#!/usr/bin/env bash
# join out/frames3d/d1..d3 (frames 0-3499, 3500-6999, 7000-10494) + the mix into the final 1080p mp4
set -euo pipefail
cd "$(dirname "$0")/../out"
mkdir -p seg3d
i=0
for spec in "${P:-d}1 0 3499" "${P:-d}2 3500 6999" "${P:-d}3 7000 10494"; do
  set -- $spec; d=frames3d/$1; n=$(( $3 - $2 + 1 )); have=$(ls $d | wc -l)
  [ "$have" -ge "$n" ] || { echo "MISSING frames in $d: $have of $n"; exit 1; }
  first=$(ls $d | sort | head -1 || true); pad=$(( ${#first} - 13 ))
  ffmpeg -v error -y -framerate 30 -start_number $2 -i "$d/element-%0${pad}d.jpeg" -frames:v $n -c:v libx264 -crf 16 -preset medium -pix_fmt yuv420p -r 30 seg3d/p$i.mp4
  i=$((i+1))
done
printf "file 'p0.mp4'\nfile 'p1.mp4'\nfile 'p2.mp4'\n" > seg3d/list.txt
ffmpeg -v error -y -f concat -safe 0 -i seg3d/list.txt -i ../public/mix.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 256k -ar 48000 -af volume=-0.6dB -movflags +faststart -shortest govinda_3d_v3_1080p.mp4
ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames,width,height -show_entries format=duration -of compact govinda_3d_v3_1080p.mp4
