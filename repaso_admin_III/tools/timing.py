"""Alinea cada frase de cada escena con el audio usando silencios (ffmpeg silencedetect)."""
import subprocess, re, json, sys
sys.path.insert(0, 'guion')
from guion import SCENES

def dur(f):
    return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))

def silences(f, noise='-35dB', d=0.12):
    out = subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af',f'silencedetect=noise={noise}:d={d}','-f','null','-'],
                         capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', out)]
    en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', out)]
    return list(zip(st, en))

res = {}
for sc in SCENES:
    f = f"audio/{sc['id']}.mp3"
    D = dur(f); sil = silences(f)
    # inicio/fin de voz
    v0 = sil[0][1] if sil and sil[0][0] < 0.05 else 0.0
    v1 = sil[-1][0] if sil and sil[-1][1] >= D - 0.05 else D
    inner = [(a, b) for a, b in sil if a > v0 + 0.2 and b < v1 - 0.2]
    fr = sc['frases']; L = [len(s) for s, _ in fr]; tot = sum(L)
    bounds = []; prev = v0
    for i in range(len(L) - 1):
        rem = sum(L[i:]); est = prev + (v1 - prev) * L[i] / rem
        cand = [c for c in inner if (c[0] + c[1]) / 2 > prev + 0.4 and c[1] < v1 - 0.4]
        cand.sort(key=lambda c: abs((c[0] + c[1]) / 2 - est) - 0.6 * (c[1] - c[0]))
        pick = cand[0] if cand and abs((cand[0][0] + cand[0][1]) / 2 - est) < 2.5 else (est, est)
        bounds.append(pick); prev = pick[1]
    starts = [v0] + [b[1] for b in bounds]; ends = [b[0] for b in bounds] + [v1]
    res[sc['id']] = dict(dur=D, voice_start=v0, voice_end=v1,
                         frases=[dict(t0=round(a, 3), t1=round(b, 3), loc=s, pan=p) for (a, b), (s, p) in zip(zip(starts, ends), fr)])
    print(sc['id'], round(D, 2), [f"{x['t0']:.2f}-{x['t1']:.2f}" for x in res[sc['id']]['frases']])
json.dump(res, open('audio/timing.json', 'w'), ensure_ascii=False, indent=1)
