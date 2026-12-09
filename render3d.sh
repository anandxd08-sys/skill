#!/usr/bin/env bash
# usage: tools/render3d.sh <first> <last> <dir>   (resumable: starts at the first missing frame)
set -uo pipefail
cd "$(dirname "$0")/.."
a=$1 b=$2 d=out/frames3d/$3; mkdir -p "$d"
B=$(ls -d /opt/pw-browsers/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell | head -1)
first=$(ls "$d" 2>/dev/null | sort | head -1 || true); pad=$(( ${#first} > 13 ? ${#first} - 13 : 4 ))
s=$a; while [ $s -le $b ] && [ -f "$d/element-$(printf "%0${pad}d" $s).jpeg" ]; do s=$((s+1)); done
[ $s -gt $b ] && { echo "$3 complete"; exit 0; }
echo "$3: rendering $s-$b"
npx remotion render src/index.ts Govinda "$d" --sequence --image-format=jpeg --jpeg-quality=93 --frames=$s-$b --gl=swangle --concurrency=2 --browser-executable=$B --log=error 2>&1 | grep -v "^Rendered\|^Stitched" | tail -5
echo "$3 done: $(ls $d | wc -l) files"
