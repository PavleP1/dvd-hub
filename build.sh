#!/usr/bin/env bash
set -euo pipefail
export VIDEO_FORMAT=PAL
cd "$(dirname "$0")"
command -v ffmpeg >/dev/null
command -v spumux >/dev/null
command -v dvdauthor >/dev/null
command -v genisoimage >/dev/null
python3 scripts/generate_project.py
mkdir -p build/raw build/menus
keys=(language home_en home_sr games_en games_sr themes_en themes_sr settings_en settings_sr about_en about_sr media_en media_sr puzzle_en puzzle_sr memory_en memory_sr home_light_en home_light_sr home_neon_en home_neon_sr win_en win_sr lose_en lose_sr remote_en remote_sr)
for key in "${keys[@]}"; do
  echo "Encoding menu: $key"
  # Produce a DVD-compliant MPEG program stream with DVD pack headers for spumux.
  ffmpeg -hide_banner -loglevel error -y \
    -loop 1 -framerate 25 -i "assets/menus/$key.png" \
    -i assets/audio/nova_ambient.wav -t 12 \
    -vf "scale=720:576,setsar=64/45,format=yuv420p" -r 25 \
    -target pal-dvd -aspect 16:9 -b:v 4500k -maxrate 8000k -bufsize 1835k \
    -c:a ac3 -b:a 192k -ar 48000 \
    -muxpreload 0.5 -muxdelay 0.7 \
    "build/raw/$key.mpg"
  spumux -m dvd -s 0 "authoring/${key}_spumux.xml" < "build/raw/$key.mpg" > "build/menus/$key.mpg"
done
rm -rf build/DVD
mkdir -p build/DVD
dvdauthor -o build/DVD -x authoring/dvdauthor.xml
test -s build/DVD/VIDEO_TS/VIDEO_TS.IFO
genisoimage -dvd-video -udf -V "NOVA_MEDIA" -o build/NOVA_MEDIA.iso build/DVD
test -s build/NOVA_MEDIA.iso
echo "DVD ISO ready: build/NOVA_MEDIA.iso"
