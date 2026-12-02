"""Monta cada escena: clips de fondo (+ desenfoque desde B) + gráficos PNG; luego concatena todo."""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

TL = json.load(open('render/timeline.json'))
META = json.load(open('graficos/meta.json'))
FPS = 30
# clips por escena: (clip, velocidad)
SC = {
    's00': [('c01', .8), ('c02', .8)], 's01': [('c03', 1), ('c04', 1)], 's02': [('c05', 1), ('c06', 1)],
    's03': [('c07', 1)], 's04': [('c08', 1)], 's05': [('c09', 1)], 's06': [('c10', 1), ('c11', 1)],
    's07': [('c12', 1), ('c13', 1)], 's08': [('c14', 1)], 's09': [('c15', 1), ('c16', 1)], 's10': [('c17', 1)],
    's11': [('c18', 1)], 's12': [('c19', 1)], 's13': [('c20', 1)], 's14': [('c21', 1)], 's15': [('c22', 1)],
    's16': [('c23', 1)], 's17': [('c24', 1)], 's18': [('c25', 1), ('c26', 1)], 's19': [('c27', 1)],
    's20': [('c28', 1)], 's21': [('c30', 1), ('c29', 1)], 's22': [('c31', 1), ('c32', 1)],
}
os.makedirs('render/norm', exist_ok=True); os.makedirs('render/scenes', exist_ok=True)

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print(' '.join(cmd)); print(r.stderr[-2000:]); raise SystemExit(1)

def dur(f):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))

def norm(clip, speed):
    """Normaliza a 1920x1080, 30 fps; versiones adelante (f) y reversa (r)."""
    out = f'render/norm/{clip}_{speed}_f.mp4'; rev = f'render/norm/{clip}_{speed}_r.mp4'
    if not os.path.exists(out):
        vf = f"scale=1920:-2:flags=lanczos,crop=1920:1080,setpts=PTS/{speed},fps={FPS},format=yuv420p"
        run(['ffmpeg', '-y', '-v', 'error', '-i', f'clips/{clip}.mp4', '-an', '-vf', vf, '-c:v', 'libx264', '-crf', '15', '-preset', 'fast', out])
    if not os.path.exists(rev):
        run(['ffmpeg', '-y', '-v', 'error', '-i', out, '-vf', 'reverse', '-c:v', 'libx264', '-crf', '15', '-preset', 'fast', rev])
    return out, rev

def scene(sc):
    sid = sc['id']; D = sc['dur']; B = META[sid]['blur_start']
    pieces = []; t = 0
    clips = SC[sid]
    for clip, sp in clips:
        f, r = norm(clip, sp); d = dur(f); pieces.append((f, d)); t += d
    # rellenar con ida y vuelta del último clip
    f, r = norm(*clips[-1]); d = dur(f); k = 0
    while t < D + 0.5:
        pieces.append((r if k % 2 == 0 else f, d)); t += d; k += 1
    lst = f'render/scenes/{sid}_list.txt'
    open(lst, 'w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p, _ in pieces))
    N = round(D * FPS)
    fc = f"[0:v]trim=end_frame={N},setpts=PTS-STARTPTS"
    if B is None:
        fc += "[base];"
    else:
        fc += (f",split[a][b];[b]gblur=sigma=20,eq=brightness=-0.04:saturation=0.85,format=yuva420p,"
               f"fade=t=in:st={B:.3f}:d=0.6:alpha=1[bl];[a][bl]overlay=format=auto[base];")
    fc += "[1:v]format=rgba[g];[base][g]overlay=format=auto:eof_action=pass"
    if sid == 's00': fc += ",fade=t=in:st=0:d=0.8"
    if sid == 's22': fc += f",fade=t=out:st={D - 1.4:.3f}:d=1.4"
    fc += ",format=yuv420p[v]"
    out = f'render/scenes/{sid}.mp4'
    run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst,
         '-framerate', str(FPS), '-i', f'graficos/frames/{sid}/f%05d.png',
         '-filter_complex', fc, '-map', '[v]', '-frames:v', str(N), '-r', str(FPS),
         '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', out])
    print('escena', sid, round(dur(out), 2), 'de', D, flush=True)

if __name__ == '__main__':
    only = sys.argv[1:] or [s['id'] for s in TL['scenes']]
    # normalizar clips primero (en paralelo)
    todo = sorted({c for s in only for c in SC[s]})
    with ThreadPoolExecutor(4) as ex: list(ex.map(lambda c: norm(*c), todo))
    with ThreadPoolExecutor(2) as ex: list(ex.map(scene, [s for s in TL['scenes'] if s['id'] in only]))
    if not sys.argv[1:]:
        open('render/scenes/all.txt', 'w').write(''.join(f"file '{os.path.abspath(f'render/scenes/{s['id']}.mp4')}'\n" for s in TL['scenes']))
        run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', 'render/scenes/all.txt', '-c', 'copy', 'render/video_noaudio.mp4'])
        print('video sin audio', dur('render/video_noaudio.mp4'))
