"""Genera subtítulos .srt y .ass sincronizados por frase (texto de pantalla, cifras en números)."""
import json, re
TL = json.load(open('render/timeline.json'))
MAXC = 84   # máx. caracteres por subtítulo (2 líneas)

def split_chunks(text):
    if len(text) <= MAXC: return [text]
    # corta en signos de puntuación cercanos a la mitad (recursivo)
    cands = [m.end() for m in re.finditer(r'[:;,] ', text)]
    if not cands: cands = [m.start() for m in re.finditer(r' ', text)]
    mid = len(text) / 2
    k = min(cands, key=lambda c: abs(c - mid))
    return split_chunks(text[:k].strip()) + split_chunks(text[k:].strip())

def wrap2(text, maxl=46):
    if len(text) <= maxl: return [text]
    words = text.split(' '); best = None
    for i in range(1, len(words)):
        a, b = ' '.join(words[:i]), ' '.join(words[i:])
        sc = max(len(a), len(b))
        if best is None or sc < best[0]: best = (sc, a, b)
    return [best[1], best[2]]

cues = []
for sc in TL['scenes']:
    fr = sc['frases']
    for i, f in enumerate(fr):
        t0 = sc['start'] + f['t0']; t1 = sc['start'] + f['t1']
        nxt = sc['start'] + fr[i + 1]['t0'] if i + 1 < len(fr) else sc['start'] + sc['dur']
        t1 = min(max(t1 + 0.25, t0 + 1.0), nxt - 0.02)
        ch = split_chunks(f['pan']); tot = sum(len(c) for c in ch); acc = t0
        for c in ch:
            d = (t1 - t0) * len(c) / tot
            cues.append((acc, acc + d - (0.02 if c is not ch[-1] else 0), c)); acc += d

def ts(t, sep=','):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h:02d}:{m:02d}:{int(s):02d}{sep}{int(round((s - int(s)) * 1000)):03d}" if sep == ',' else f"{h:d}:{m:02d}:{s:05.2f}"

with open('entrega/video_repaso_administracion_III.srt', 'w', encoding='utf-8') as f:
    for n, (a, b, c) in enumerate(cues, 1):
        f.write(f"{n}\n{ts(a)} --> {ts(b)}\n" + "\n".join(wrap2(c)) + "\n\n")

ass = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Inter SemiBold,46,&H00FFFFFF,&H00FFFFFF,&H50140C0A,&H50140C0A,0,0,0,0,100,100,0,0,3,13,0,2,140,140,44,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
for a, b, c in cues:
    ass += f"Dialogue: 0,{ts(a, '.')},{ts(b, '.')},Sub,,0,0,0,,{'\\N'.join(wrap2(c))}\n"
open('render/subs.ass', 'w', encoding='utf-8').write(ass)
print(len(cues), 'subtítulos'); print(max(len(c) for _, _, c in cues))
