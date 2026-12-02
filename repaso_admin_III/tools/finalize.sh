#!/bin/bash
# Ensamblaje final: concatena escenas, quema subtítulos, mezcla audio y exporta 1080p + 720p.
set -e
cd "$(dirname "$0")/.."
python3 - <<'PY'
import json, os
tl = json.load(open('render/timeline.json'))
open('render/scenes/all.txt', 'w').write(''.join(f"file '{os.path.abspath('render/scenes/' + s['id'] + '.mp4')}'\n" for s in tl['scenes']))
PY
ffmpeg -y -v error -f concat -safe 0 -i render/scenes/all.txt -c copy render/video_noaudio.mp4
ffmpeg -y -v error -i render/video_noaudio.mp4 -i render/mix.wav \
  -vf "ass=render/subs.ass:fontsdir=/usr/share/fonts/opentype/inter" \
  -map 0:v -map 1:a -c:v libx264 -preset slow -crf 18 -profile:v high -level 4.1 -pix_fmt yuv420p -r 30 \
  -c:a aac -b:a 192k -ar 48000 -movflags +faststart -shortest entrega/video_repaso_administracion_III.mp4
ffmpeg -y -v error -i entrega/video_repaso_administracion_III.mp4 -vf "scale=1280:720:flags=lanczos" \
  -c:v libx264 -preset slow -crf 23 -maxrate 1700k -bufsize 3400k -profile:v high -pix_fmt yuv420p \
  -c:a aac -b:a 128k -movflags +faststart entrega/video_repaso_administracion_III_720p_whatsapp.mp4
ls -la entrega
