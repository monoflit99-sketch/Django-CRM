#!/bin/bash
set -eu
cd "$(dirname "$0")"
mkdir -p brand
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
sed 's/rx="270"/rx="0"/' alder.svg > "$tmp/square.svg"
for n in 16 32 48 180 192 512 4096; do
 src=alder.svg
 if [ "$n" = 180 ] || [ "$n" = 4096 ]; then src="$tmp/square.svg"; fi
 inkscape "$src" -w "$n" -o "$tmp/$n.png"
 convert "$tmp/$n.png" -strip -dither None -colors 128 -define png:compression-level=9 "brand/icon-$n.png"
done
convert "$tmp/16.png" "$tmp/32.png" "$tmp/48.png" brand/favicon.ico
inkscape brand/share.svg -w 1200 -o "$tmp/social.png"
convert "$tmp/social.png" -strip -dither None -colors 192 brand/social.png
