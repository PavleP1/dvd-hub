#!/usr/bin/env bash
set -euo pipefail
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
  ffmpeg -hide_banner -loglevel error -y \
    -loop 1 -framerate 25 -i "assets/menus/$key.png" \
    -i assets/audio/nova_ambient.wav -t 12 \
    -vf "scale=720:576,setsar=64/45" -r 25 \
    -c:v mpeg2video -pix_fmt yuv420p -b:v 4500k -maxrate 8000k -bufsize 1835k \
    -aspect 16:9 -c:a ac3 -b:a 192k -ar 48000 \
    "build/raw/$key.mpg"
  spumux -m dvd -s 0 "authoring/${key}_spumux.xml" < "build/raw/$key.mpg" > "build/menus/$key.mpg"
done
rm -rf build/DVD
dvdauthor -x authoring/dvdauthor.xml
genisoimage -dvd-video -udf -V "NOVA_MEDIA" -o build/NOVA_MEDIA.iso build/DVD
echo "DVD ISO ready: build/NOVA_MEDIA.iso"
