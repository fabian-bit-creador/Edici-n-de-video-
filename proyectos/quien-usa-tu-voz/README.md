# ¿Quién usa tu voz? — micro-drama vertical (versión mejorada)

Short drama vertical 9:16 hecho en Higgsfield (flujo `/drama-ads`, modelo de video Seedance 2.5, 480p, 58,7 s).

**Video final:**
- Con subtítulos: https://d2ol7oe51mr4n9.cloudfront.net/user_3LyshSpo5qsO7t6jxJeR6G9vywY/7849173a-bb88-4a93-afdd-ca46e3237bd5.mp4
- Sin subtítulos (máster limpio): https://d2ol7oe51mr4n9.cloudfront.net/user_3LyshSpo5qsO7t6jxJeR6G9vywY/82834d70-dd91-4292-aa05-0238e15361e8.mp4

Ambos quedaron también en tu biblioteca de medios de Higgsfield.
Es la versión mejorada del proyecto anterior con los mismos personajes (Cata, Tomás, Mara y Lucho), que había quedado
en 4 borradores sueltos de 480p.

**Logline:** una periodista acorrala a su ex con un audio en su voz que lo hunde; cuando intenta desenmascarar a quien lo
envió, le roban su propia voz.

## Qué se mejoró respecto al proyecto anterior

| Problema en los borradores anteriores | Qué se hizo ahora |
| --- | --- |
| Gancho débil: el video partía con la pantalla de un celular | Abre con conflicto físico: Cata bloquea la puerta y le pone el celular en la cara a Tomás (se entiende en 3 s, sin sonido) |
| 4 clips sueltos (76 s), tres escenas de taxi y exposición sobre IPC/bencina | Una sola escena continua de 58,7 s frente a la cafetería, sin relleno |
| La cara de Cata cambiaba entre clips (pelo castaño/piel clara en el taxi) | Mismas fichas de personaje en cada clip + una imagen limpia del lugar sacada del clip 1 (frame plate) |
| Voces distintas en cada clip | Voces de Cata y Tomás sacadas del clip 1 y pasadas como referencia de audio a los clips 2–4 |
| Error de texto en la pantalla del chat ("EL BESO ES SOLO EL EL PRINCIPIO") | Se usa la pantalla de chat limpia, sin texto legible |
| El giro no dependía de la protagonista | El giro lo provoca Cata: graba una nota de voz para desenmascarar al anónimo y así le entrega su propia voz |
| Sin pista sembrada | "Con tres segundos de audio clonan cualquier voz" se paga cuando le clonan la voz con su nota de 3 s |
| Nunca se unió en un video final | Video final unido, con música de tensión bajo el diálogo, sonoridad normalizada (-14 LUFS) y subtítulos en español |

## Guion (diálogo en español chileno)

| Seg. | Quién | Línea |
| --- | --- | --- |
| 0:00 | — | Cata bloquea la puerta del café y le pone el celular en la cara a Tomás |
| 0:05 | Cata | Seis años juntos y me entero por esto, Tomás. |
| 0:10 | Nota de voz (voz de Tomás) | Mientras hablen del beso, nadie mira los precios. |
| 0:14 | Tomás | Esa no es mi voz, Cata. Escúchame. |
| 0:17 | Cata | Conozco tu voz mejor que nadie. |
| 0:21 | Tomás | El beso fue real. El audio, no. |
| 0:24 | — | A Cata se le quiebra la cara; luego levanta el mentón y se le acerca |
| 0:31 | Tomás | Con tres segundos de audio clonan cualquier voz. |
| 0:35 | Cata | Mañana lo publico igual. Con tu nombre. |
| 0:38 | Cata (grabando una nota de voz) | Sé quién eres. Mañana te expongo. |
| 0:46 | Nota de voz (voz de Cata, clonada) | El audio de Tomás lo inventé yo. |
| 0:50 | Tomás | Ahora también tienen la tuya. |
| 0:53 | — | Cata le entrega el celular a Tomás (al revés del gancho): ahora están del mismo lado. Corte a negro. |

## Producción

- **Clips:** k1 (18 s generado, 16,7 s usados; fija las voces) → k2, k3, k4 (14 s cada uno) con la imagen limpia del lugar y las voces de Cata y Tomás sacadas del clip 1.
- **Referencias reutilizadas del proyecto anterior (sin costo):** fichas de Cata y Tomás, la cafetería, el celular de Cata y la pantalla del chat.
- **Música:** ElevenLabs Music v2, instrumental de tensión (Re menor, 78 BPM), ~10 LU bajo el diálogo.
- **Subtítulos:** mayúsculas blancas con borde (Montserrat), máximo 3 palabras, ubicados para no tapar caras ni la pantalla del celular.
- **Sonido:** -14 LUFS (estándar de redes), música ~10 LU bajo el diálogo.
- **Costo:** se gastaron ≈185,66 de ≈187,16 créditos cotizados.

## Archivos

- `script.json`: guion completo (escenas, personajes, tiempos y líneas medidas).
- `plan.json`: lo que un espectador nuevo debe entender y en qué plano se ve.
- `prompts/`: prompt exacto enviado para cada clip, la imagen del lugar y la música.
- `subtitulos.srt`: subtítulos con los tiempos del video final.
- `jobs.json`: IDs de cada generación en Higgsfield (para rehacer o escalar a 720p/1080p).

## Próximos pasos posibles

- Rehacer la misma versión a 720p o 1080p (mismos prompts, mismas referencias).
- Episodio 2: Cata y Tomás buscan al dueño de la cuenta anónima (aquí pueden volver Mara y Lucho).

Los prompts exactos de cada clip están en `prompts/`.
