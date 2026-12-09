"""Música de fondo suave y neutra (sintetizada, sin derechos de autor).

Uso: python3 music.py <segundos> <salida.wav>
Pad cálido con progresión lenta + notas de campana espaciadas, pensado para
ir muy por debajo de la lectura, sin distraer.
"""
import sys
import wave
import numpy as np

SR = 44100
dur = float(sys.argv[1])
out = sys.argv[2]
n = int(dur * SR)
t = np.arange(n) / SR
rng = np.random.default_rng(7)


def hz(midi):
    return 440.0 * 2 ** ((midi - 69) / 12)


# Re mayor: D – Bm – G – A (I–vi–IV–V), 8 s por acorde
CHORDS = [[50, 57, 62, 66, 69], [47, 54, 62, 66, 69], [43, 55, 62, 67, 71], [45, 57, 61, 64, 69]]
BAR = 8.0

left = np.zeros(n)
right = np.zeros(n)


def env_seg(length, att, rel):
    e = np.ones(length)
    a, r = int(att * SR), int(rel * SR)
    e[:a] = np.linspace(0, 1, a) ** 2
    e[-r:] *= np.linspace(1, 0, r) ** 2
    return e


# pad: cada acorde se solapa con el siguiente (cross-fade de 3 s)
k = 0
start = 0.0
while start < dur:
    chord = CHORDS[k % len(CHORDS)]
    seg = BAR + 3.0
    a = int(start * SR)
    b = min(n, int((start + seg) * SR))
    L = b - a
    if L <= 0:
        break
    tt = np.arange(L) / SR
    e = env_seg(L, 2.5, 3.0) if L > 6 * SR else np.hanning(L)
    for j, m in enumerate(chord):
        f = hz(m)
        amp = 0.11 if j == 0 else 0.07
        for det, pan in ((-0.12, 0.7), (0.12, 0.3)):   # leve chorus estéreo
            ph = rng.uniform(0, 2 * np.pi)
            w = np.sin(2 * np.pi * (f + det) * tt + ph) + 0.18 * np.sin(2 * np.pi * 2 * (f + det) * tt + ph)
            w *= 1 + 0.08 * np.sin(2 * np.pi * 0.13 * tt + j)
            left[a:b] += amp * e * w * pan
            right[a:b] += amp * e * w * (1 - pan)
    start += BAR
    k += 1

# campanas suaves: una nota del acorde cada ~4 s, a veces dos
bell_t = 1.5
while bell_t < dur - 3:
    chord = CHORDS[int(bell_t // BAR) % len(CHORDS)]
    m = int(rng.choice(chord[2:])) + 12
    f = hz(m)
    a = int(bell_t * SR)
    L = min(n - a, int(4.5 * SR))
    tt = np.arange(L) / SR
    e = np.exp(-tt * 1.3) * (1 - np.exp(-tt * 60))
    w = (np.sin(2 * np.pi * f * tt) + 0.25 * np.sin(2 * np.pi * 2.01 * f * tt) * np.exp(-tt * 2)) * e * 0.05
    pan = rng.uniform(0.3, 0.7)
    left[a:a + L] += w * pan
    right[a:a + L] += w * (1 - pan)
    bell_t += float(rng.choice([4.0, 4.0, 2.0, 6.0]))

# eco simple para dar espacio
for d, g in ((0.37, 0.28), (0.61, 0.18)):
    s = int(d * SR)
    left[s:] += g * right[:-s]
    right[s:] += g * left[:-s]

# el paso bajo final se aplica con ffmpeg al mezclar (lowpass=f=4000)
st = np.stack([left, right], 1)
# fade in/out global
fi, fo = int(3 * SR), int(5 * SR)
st[:fi] *= np.linspace(0, 1, fi)[:, None]
st[-fo:] *= np.linspace(1, 0, fo)[:, None] ** 1.5
st /= np.max(np.abs(st)) + 1e-9
st *= 10 ** (-14 / 20)  # pico a -14 dBFS: queda de fondo
pcm = (st * 32767).astype(np.int16)
with wave.open(out, 'wb') as wf:
    wf.setnchannels(2)
    wf.setsampwidth(2)
    wf.setframerate(SR)
    wf.writeframes(pcm.tobytes())
print('ok', out, dur)
