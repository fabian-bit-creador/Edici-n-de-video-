# Reforma de Estatutos 2026 · Video informativo

Video explicativo (sin voz) de la propuesta de reforma de estatutos del
**Sindicato de Empresa N°1 Fundación Belén Educa**. Su objetivo es que los socios
voten **informados**, no inclinar el voto: presenta cada cambio como
«Hoy · estatuto vigente» frente a «Propuesta», sin valoraciones.

- Formato: 1920×1080, 30 fps, H.264 + música de fondo suave (sintetizada, libre de derechos).
- Duración: ~9 min 50 s, ritmo de lectura de ~200 palabras por minuto.
- Archivo final: `salida/reforma-estatutos-2026.mp4`

## Fuentes usadas

1. *Propuesta de reforma de estatutos 2026* (texto final, 6 de noviembre de 2026).
2. *Estatutos vigentes* (reforma del 04-10-2023, copia timbrada).
3. *Reforma estatutos 2026: qué cambia* (comparativo del 26 de octubre).
4. Presentación de la asamblea del 7 de noviembre de 2026.

Cuando el comparativo de octubre y el texto final no coinciden, manda el **texto
final** (por ejemplo, las multas por inasistencia de $20.000 / $40.000 / $50.000 y
la expulsión a la tercera inasistencia).

## Estructura

| # | Tema | Contenido |
|---|------|-----------|
| — | Apertura | Propósito del video, qué es el estatuto, mapa de temas |
| 1 | Cómo se vota | Procedimiento del art. 9° y mayoría absoluta de socios al día |
| 2 | Cuotas y deudas | $3.000 → $5.000 + IPC; 3 meses de deuda; aviso a las 2 cuotas; licencias |
| 3 | Asambleas y participación | Citación, modalidad híbrida, nuevos derechos, correo oficial, nueva comisión, voto electrónico |
| 4 | Directorio | Límites al presidente, urgencias, control del dinero, funcionamiento, nuevos deberes |
| 5 | Afiliación | Ingreso por el directorio, 4 causales de rechazo, cargos directivos, traslados |
| 6 | Faltas y sanciones | 4 medidas, 3 tipos de faltas, procedimiento, inasistencias, expulsión |
| 7 | Otros cambios | Lenguaje inclusivo, datos personales, registro, comisión electoral, disolución |
| — | Cierre | Síntesis, «antes de votar», fuentes |

## Cómo editar y volver a generar

Todo el texto está en `index.html`, en la sección `/* ---------- guion ---------- */`.
La duración de cada escena se calcula sola según la cantidad de palabras
(constante `WPS`, palabras por segundo).

```bash
# vista previa: una imagen por escena
node render.js preview previa/

# video mudo (4 procesos en paralelo)
node render.js render video_mudo.mp4 30 4

# música de fondo con la duración exacta del video
python3 music.py "$(ffprobe -v error -show_entries format=duration -of csv=p=0 video_mudo.mp4)" musica.wav

# mezcla final
ffmpeg -i video_mudo.mp4 -i musica.wav -filter:a "lowpass=f=4000,volume=2dB" -c:v copy -c:a aac -b:a 160k -shortest salida/reforma-estatutos-2026.mp4
```

Requiere Node con Playwright (Chromium), Python 3 con NumPy y ffmpeg.

## Para agregar voz más adelante

El guion en pantalla ya está escrito en frases cortas. Para una versión narrada
conviene subir `WPS` (las escenas se acortan) o fijar la duración de cada escena
según el audio de la locución.
