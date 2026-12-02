"""Línea de tiempo global: inicio de cada escena y de su voz."""
import json, sys
sys.path.insert(0, 'guion')
from guion import SCENES
T = json.load(open('audio/timing.json'))
CHAPTER_START = {'s01': 1, 's06': 2, 's11': 3, 's15': 4, 's18': 5}
FPS = 30

def build():
    out = []; t = 0.0
    for sc in SCENES:
        sid = sc['id']; d = T[sid]['dur']
        if sid == 's00':
            lead, total = 0.7, 15.0
        elif sid == 's22':
            lead, total = 0.5, 20.0
        else:
            lead = 0.8 if sid in CHAPTER_START else 0.15
            total = lead + d + 0.2
        total = round(total * FPS) / FPS
        out.append(dict(id=sid, cap=sc['cap'], start=round(t, 4), dur=total, lead=lead, vdur=d,
                        frases=[dict(f, t0=f['t0'] + lead, t1=f['t1'] + lead) for f in T[sid]['frases']]))
        t += total
    return out, t

if __name__ == '__main__':
    tl, tot = build()
    for s in tl: print(s['id'], f"{s['start']:7.2f}  dur {s['dur']:6.2f}")
    print('TOTAL', round(tot, 2), f"= {int(tot//60)}:{tot%60:05.2f}")
    json.dump(dict(scenes=tl, total=tot), open('render/timeline.json', 'w'), ensure_ascii=False, indent=1)
