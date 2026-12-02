import sys, json, concurrent.futures as cf
sys.path.insert(0, 'guion'); sys.path.insert(0, 'tools')
from guion import SCENES, locucion
from gemini import ask
P = """Eres control de calidad de una locución en español de Chile. Texto esperado:
\"\"\"{t}\"\"\"
1) Transcribe el audio tal como suena (siglas como suenan).
2) Compara con el texto esperado. Las pronunciaciones esperadas: 'abepe'=A-B-P, 'fob', 'sif', 'ka pe i', 'nic uno', 'din', 'esmart', 'iva'.
Responde JSON: {{"transcripcion": str, "ok": bool, "problemas": [str]}}. Marca problema solo si falta/sobra/cambia una palabra o cifra, si hay un corte, ruido, palabra trabada o una pronunciación claramente incorrecta."""
def run(sc):
    try:
        r = ask(P.format(t=locucion(sc)), [f"audio/{sc['id']}.mp3"], json_mode=True)
        return sc['id'], json.loads(r)
    except Exception as e:
        return sc['id'], {"error": str(e)}
import os
prev = json.load(open('audio/qc_audio.json')) if os.path.exists('audio/qc_audio.json') else {}
todo = [s for s in SCENES if 'ok' not in prev.get(s['id'], {})]
with cf.ThreadPoolExecutor(2) as ex:
    res = dict(prev); res.update(dict(ex.map(run, todo)))
json.dump(res, open('audio/qc_audio.json', 'w'), ensure_ascii=False, indent=1)
for k, v in sorted(res.items()):
    print(k, v.get('ok'), v.get('problemas', v.get('error')))
