# Reforma de Estatutos 2026 · Video informativo

Video explicativo (sin voz) de la propuesta de reforma de estatutos del
**Sindicato de Empresa N°1 Fundación Belén Educa**. Su objetivo es que los socios
voten **informados**, no inclinar el voto: presenta cada cambio como
«Hoy · estatuto vigente» frente a «Propuesta», sin valoraciones.

Versión 2: destaca que la propuesta nace del trabajo de los socios en la asamblea
de junio («una reforma de todos») y anuncia la **votación electrónica del jueves
10 de diciembre** (revisar el correo).

- Formato: 1920×1080, 30 fps, H.264 + música de fondo suave (sintetizada, libre de derechos).
- Duración: ~6 min 55 s.
- Archivo final: `salida/reforma-estatutos-2026.mp4`

## Identidad visual

- Colores: azul marino del sitio web del sindicato (`#1E3D60`) y los colores de
  las manos del logo.
- Tipografías: DM Sans e Instrument Serif (las mismas del sitio web).
- Manos del logo recortadas en capas (`assets/manos/`) para animarlas: se levantan
  una a una en la portada y el cierre; cada tema tiene la mano de su color.

## Fuentes usadas

1. *Propuesta de reforma de estatutos 2026* (texto final, 6 de noviembre de 2026).
2. *Estatutos vigentes* (reforma del 04-10-2023, copia timbrada): cada dato de la
   columna «Hoy» se contrastó con el texto del estatuto (fotos legibles de sus
   páginas) y con el resumen del sitio web del sindicato.
3. *Reforma estatutos 2026: qué cambia* (comparativo del 26 de octubre).
4. Presentación y acta de la III Asamblea (7 de noviembre de 2026).

Cuando el comparativo de octubre y el texto final no coinciden, manda el **texto
final** (por ejemplo, las multas por inasistencia de $20.000 / $40.000 / $50.000 y
la expulsión a la tercera inasistencia).

## Estructura

| # | Tema | Contenido |
|---|------|-----------|
| — | Apertura | Origen (asamblea de junio → propuesta → 7 nov → votación), «una reforma de todos», aviso del 10 de diciembre, mapa de temas |
| 1 | Cómo se vota | Mayoría absoluta de socios al día |
| 2 | Cuotas y deudas | $3.000 → $5.000 + IPC; 3 meses de deuda; aviso a las 2 cuotas; licencias |
| 3 | Asambleas y participación | Citación, modalidad híbrida, correo oficial, nuevos derechos, voto electrónico, nueva comisión |
| 4 | Directorio | Límites al presidente, control del dinero, funcionamiento y nuevos deberes |
| 5 | Afiliación | Ingreso por el directorio, causales de rechazo, cargos directivos |
| 6 | Faltas y sanciones | 4 medidas, 3 tipos de faltas, procedimiento, inasistencias |
| 7 | Otros cambios | Expulsión, lenguaje inclusivo, datos personales, registro, comisión electoral, disolución |
| — | Cierre | Síntesis, «antes de votar», frase final |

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
