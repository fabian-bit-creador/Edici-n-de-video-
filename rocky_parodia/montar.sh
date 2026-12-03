#!/bin/bash
# Monta la parodia: original + tomas con cara reemplazada + fotos de los chicos + cierre. Audio original intacto.
set -e
cd "$(dirname "$0")"
S="scale=1080:1920:force_original_aspect_ratio=decrease:flags=lanczos,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30"
ffmpeg -y -v error -i fuente/original.mp4 -i clips/finalA.mp4 -i clips/finalB.mp4 -framerate 30 -i render/ov/f%05d.png -filter_complex "
[0:v]$S[base];
[1:v]$S,trim=duration=10.9333,setpts=PTS-STARTPTS+0/TB[a];
[2:v]$S,trim=duration=7.1,setpts=PTS-STARTPTS+30.3667/TB[b];
[base][a]overlay=enable='lt(t,10.9333)':eof_action=pass[x1];
[x1][b]overlay=enable='between(t,30.3667,37.4667)':eof_action=pass[x2];
[3:v]format=rgba[ov];[x2][ov]overlay=eof_action=pass,format=yuv420p[v]" \
 -map "[v]" -map 0:a -c:v libx264 -preset slow -crf 18 -r 30 -c:a copy -movflags +faststart -shortest entrega/rocky_parodia_III_medio.mp4
ffprobe -v error -show_entries format=duration:stream=codec_name,width,height -of compact entrega/rocky_parodia_III_medio.mp4
