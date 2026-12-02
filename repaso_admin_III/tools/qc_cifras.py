"""QC: cifras en pantalla (cuadro final de cada escena) vs. locución, con Gemini."""
import json, subprocess, sys, os
sys.path.insert(0, 'guion'); sys.path.insert(0, 'tools')
from guion import SCENES, locucion
from gemini import ask
TL = {s['id']: s for s in json.load(open('render/timeline.json'))['scenes']}
P = """Eres control de calidad de un video educativo en español de Chile. La imagen es el último cuadro de una escena.
Locución de la escena (cifras escritas en palabras): \"\"\"{t}\"\"\"
1) Lista TODAS las cifras/números/porcentajes/montos visibles en la imagen.
2) Para cada uno indica si coincide con algo dicho en la locución (las palabras "cuatro" = 4, "dos mil veintisiete" = 2027, etc.).
   Números de orden (1, 2, 3...) de pasos o capítulos y el número del capítulo en la etiqueta superior son válidos si la locución menciona la cantidad o el tema.
3) Revisa también si hay texto con faltas de ortografía, palabras cortadas o texto deformado.
Responde JSON: {{"cifras": [{{"texto": str, "coincide": bool, "nota": str}}], "problemas": [str], "ok": bool}}"""
os.makedirs('render/qc', exist_ok=True)
out = {}
for sc in SCENES:
    sid = sc['id']; f = f'render/scenes/{sid}.mp4'
    if not os.path.exists(f): continue
    img = f'render/qc/{sid}_end.jpg'
    t = TL[sid]['dur'] - (2.0 if sid == 's22' else 0.6)
    if sid == 's22': t = TL[sid]['dur'] - 2.2
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.2f}', '-i', f, '-frames:v', '1', '-q:v', '2', img])
    try:
        r = json.loads(ask(P.format(t=locucion(sc)), [img], model='gemini-3.5-flash-lite', json_mode=True))
    except Exception as e:
        r = {'error': str(e)}
    out[sid] = r
    bad = [c for c in r.get('cifras', []) if not c.get('coincide')]
    print(sid, 'OK' if r.get('ok') else 'REVISAR', bad, r.get('problemas'), flush=True)
json.dump(out, open('render/qc/qc_cifras.json', 'w'), ensure_ascii=False, indent=1)
