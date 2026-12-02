"""Arma la pista de voz, mezcla la música a −28 dB bajo la voz y normaliza a −16 LUFS."""
import json, subprocess, re

TL = json.load(open('render/timeline.json')); T = TL['total']

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-3000:]); raise SystemExit(1)
    return r.stderr

def lufs(f):
    e = run(['ffmpeg', '-hide_banner', '-i', f, '-af', 'ebur128=framelog=quiet', '-f', 'null', '-'])
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', e)[-1])

# 1) pista de voz continua (48 kHz)
inputs, flt = [], []
for i, sc in enumerate(TL['scenes']):
    inputs += ['-i', f"audio/{sc['id']}.mp3"]
    ms = int(round((sc['start'] + sc['lead']) * 1000))
    flt.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=mono,adelay={ms}:all=1[a{i}]")
n = len(TL['scenes'])
flt.append(''.join(f'[a{i}]' for i in range(n)) + f"amix=inputs={n}:normalize=0:dropout_transition=0,apad,atrim=0:{T:.3f}[v]")
run(['ffmpeg', '-y', '-v', 'error', *inputs, '-filter_complex', ';'.join(flt), '-map', '[v]', '-c:a', 'pcm_s16le', 'render/voz.wav'])

# 2) música: recorte, fundidos y nivel −28 dB respecto de la voz
md = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', 'render/music.mp3']))
tempo = max(0.9, min(1.0, md / (T + 0.5)))
run(['ffmpeg', '-y', '-v', 'error', '-stream_loop', '-1', '-i', 'render/music.mp3', '-af',
     f"atempo={tempo:.4f},aresample=48000,aformat=channel_layouts=stereo,atrim=0:{T:.3f},afade=t=in:d=2,afade=t=out:st={T - 4:.3f}:d=4",
     '-c:a', 'pcm_s16le', 'render/music_cut.wav'])
lv, lm = lufs('render/voz.wav'), lufs('render/music_cut.wav')
gain = (lv - 28) - lm
print(f'voz {lv:.1f} LUFS, música {lm:.1f} LUFS → ganancia música {gain:+.1f} dB')
run(['ffmpeg', '-y', '-v', 'error', '-i', 'render/voz.wav', '-i', 'render/music_cut.wav', '-filter_complex',
     f"[0:a]aformat=channel_layouts=stereo[v];[1:a]volume={gain:.2f}dB[m];[v][m]amix=inputs=2:normalize=0[x]",
     '-map', '[x]', '-c:a', 'pcm_s16le', 'render/mix_pre.wav'])

# 3) loudnorm en dos pasadas a −16 LUFS, TP −1.5
e = run(['ffmpeg', '-hide_banner', '-i', 'render/mix_pre.wav', '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'])
m = json.loads(e[e.rindex('{'):e.rindex('}') + 1])
af = (f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
      f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,aresample=48000")
run(['ffmpeg', '-y', '-v', 'error', '-i', 'render/mix_pre.wav', '-af', af, '-c:a', 'pcm_s16le', 'render/mix.wav'])
print('mezcla final', lufs('render/mix.wav'), 'LUFS')
