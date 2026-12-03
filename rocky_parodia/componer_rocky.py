"""Inserta la toma editada (sin texto) en el cuadro original 1080x1920 y repone los subtítulos originales.
Uso: python componer_rocky.py <original_1080.mp4> <kling.mp4> <salida.mp4>
"""
import sys, subprocess
import cv2, numpy as np

orig, kl, dst = sys.argv[1:4]
Y0, H_REG = 521, 1092          # zona de imagen (sin franjas negras) en 1080x1920
co = cv2.VideoCapture(orig); ck = cv2.VideoCapture(kl)
fo = co.get(cv2.CAP_PROP_FPS); fk = ck.get(cv2.CAP_PROP_FPS)
kframes = []
while True:
    ok, f = ck.read()
    if not ok: break
    kframes.append(cv2.resize(f, (1080, H_REG), interpolation=cv2.INTER_LANCZOS4))
nk = len(kframes)
p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', str(fo), '-i', '-',
                      '-i', orig, '-map', '0:v', '-map', '1:a?', '-c:v', 'libx264', '-crf', '14', '-preset', 'slow', '-pix_fmt', 'yuv420p',
                      '-c:a', 'copy', '-shortest', dst], stdin=subprocess.PIPE)
n = 0
while True:
    ok, fr = co.read()
    if not ok: break
    t = n / fo
    kf = kframes[min(nk - 1, int(round(t * fk)))]
    out = fr.copy()
    out[Y0:Y0 + H_REG] = kf
    # letras del subtítulo original (blancas) en la franja central
    g = fr.astype(np.float32)
    mn = g.min(axis=2); spread = g.max(axis=2) - mn
    a = np.clip((mn - 150) / 60, 0, 1) * (spread < 45)
    band = np.zeros_like(a); band[int(1920 * .41):int(1920 * .59), :] = 1
    a = (a * band).astype(np.float32)
    a = cv2.morphologyEx(a, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    # sombra suave como la del original
    sh = cv2.GaussianBlur(cv2.dilate(a, np.ones((5, 5), np.uint8)), (0, 0), 5) * .75
    o = out.astype(np.float32)
    o = o * (1 - sh[..., None])
    o = o * (1 - a[..., None]) + g * a[..., None]
    p.stdin.write(np.clip(o, 0, 255).astype(np.uint8).tobytes()); n += 1
p.stdin.close(); p.wait()
print('cuadros', n, 'cuadros kling', nk)
