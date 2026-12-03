"""Intercambio de cara cuadro a cuadro (InsightFace inswapper) conservando subtítulos originales.
Uso: python faceswap.py <video_entrada> <video_salida> <foto1> [foto2 ...]
"""
import sys, os, subprocess
import cv2, numpy as np
import insightface
from insightface.app import FaceAnalysis

MODELS = os.environ['FS_MODELS']
src, dst, fotos = sys.argv[1], sys.argv[2], sys.argv[3:]
app = FaceAnalysis(name='buffalo_l', root=os.path.join(MODELS, 'insightface'), providers=['CPUExecutionProvider'])
app.prepare(ctx_id=-1, det_size=(640, 640), det_thresh=0.35)
swapper = insightface.model_zoo.get_model(os.path.join(MODELS, 'inswapper_128.onnx'), providers=['CPUExecutionProvider'])

# cara fuente: promedio de embeddings de varias fotos del profesor
faces = []
for f in fotos:
    im = cv2.imread(f); fs = app.get(im)
    if fs: faces.append(max(fs, key=lambda x: (x.bbox[2] - x.bbox[0]) * (x.bbox[3] - x.bbox[1])))
base = faces[0]
emb = np.mean([f.normed_embedding for f in faces], axis=0); emb /= np.linalg.norm(emb)
base.embedding = emb * np.linalg.norm(faces[0].embedding)
print('fotos fuente con cara:', len(faces), flush=True)

cap = cv2.VideoCapture(src); fps = cap.get(cv2.CAP_PROP_FPS)
W, H = int(cap.get(3)), int(cap.get(4))
tmp = dst + '.noaudio.mp4'
p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(fps), '-i', '-',
                      '-c:v', 'libx264', '-crf', '14', '-preset', 'slow', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
n = sw = 0; last = None
while True:
    ok, fr = cap.read()
    if not ok: break
    fs = app.get(fr)
    out = fr
    if fs:
        tgt = max(fs, key=lambda x: (x.bbox[2] - x.bbox[0]) * (x.bbox[3] - x.bbox[1]))
        if (tgt.bbox[2] - tgt.bbox[0]) > 30:
            out = swapper.get(fr, tgt, base, paste_back=True); sw += 1
    # restaurar letras blancas de los subtítulos del original
    g = fr.astype(np.int16)
    white = ((g.min(axis=2) > 185) & ((g.max(axis=2) - g.min(axis=2)) < 40)).astype(np.uint8)
    band = np.zeros_like(white); band[int(H * .43):int(H * .57), :] = 1
    m = cv2.dilate(white * band, np.ones((3, 3), np.uint8), 1)
    # sombra negra alrededor de las letras
    shadow = cv2.dilate(m, np.ones((7, 7), np.uint8), 1) & ((g.max(axis=2) < 60).astype(np.uint8))
    m = np.clip(m + shadow, 0, 1)[..., None]
    out = (out * (1 - m) + fr * m).astype(np.uint8)
    p.stdin.write(out.tobytes()); n += 1
p.stdin.close(); p.wait()
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', tmp, '-i', src, '-map', '0:v', '-map', '1:a?', '-c', 'copy', dst])
os.remove(tmp)
print(f'cuadros {n}, con cara reemplazada {sw}', flush=True)
