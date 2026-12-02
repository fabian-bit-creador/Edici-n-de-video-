"""Genera una página HTML por escena con los gráficos animados (sincronizados con la voz)."""
import json, os, sys
sys.path.insert(0, 'guion')
from guion import CAPITULOS

TL = json.load(open('render/timeline.json'))
TOTAL = TL['total']
CHTICKS = [s['start'] for s in TL['scenes'] if s['id'] in ('s01', 's06', 's11', 's15', 's18', 's22')]
OUT = 'graficos/html'
os.makedirs(OUT, exist_ok=True)

# Cada escena: (html, js, blur_start) — js puede usar F[i] (inicio de frase i, en s) y D (duración escena).
S = {}

S['s00'] = ("""
<div class="abs" style="inset:0;background:linear-gradient(90deg,rgba(10,16,38,.78) 0%,rgba(10,16,38,.55) 45%,rgba(10,16,38,0) 75%)" id="grad"></div>
<div class="abs" id="logos" style="left:120px;top:110px;display:flex;align-items:center;gap:26px;background:#fff;border-radius:22px;padding:14px 30px;box-shadow:0 12px 40px rgba(0,0,0,.35)">
  <img src="../../logos/belen.png" style="height:92px"><div style="width:2px;height:70px;background:#d6dcec"></div><img src="../../logos/tp.png" style="height:92px">
</div>
<div class="abs" style="left:120px;top:300px;width:1100px">
  <div id="t1" style="font-size:40px;font-weight:600;color:#f2b277;letter-spacing:2px;text-transform:uppercase">Repaso de contenidos</div>
  <div id="t2" style="font-size:96px;font-weight:800;color:#fff;line-height:1.02;letter-spacing:-2px;margin-top:10px;text-shadow:0 4px 24px rgba(0,0,0,.4)">Administración<br>III medio</div>
  <div id="t3" style="margin-top:26px;font-size:30px;color:#dfe6fa;font-weight:500">Contenidos trabajados en los ABP del año</div>
</div>
<div class="abs card" id="rs" style="left:120px;top:690px;width:900px;display:flex;align-items:center;gap:26px;padding:24px 30px">
  <svg width="86" height="86" viewBox="0 0 100 100"><circle cx="50" cy="50" r="48" fill="#1f9d55"/>
<g fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round">
<path d="M43 26 L50 16 L57 26"/><path d="M50 16 C66 18 76 30 78 44"/>
<path d="M84 56 L78 66 L70 58"/><path d="M78 66 C70 80 54 86 40 82"/>
<path d="M30 80 L22 72 L32 66"/><path d="M22 72 C16 58 20 42 30 32"/></g></svg>
  <div><div style="font-size:40px;font-weight:800;color:#18213d">Rumbo Sur SpA</div>
  <div style="font-size:27px;color:#3c4664;font-weight:500;margin-top:4px">Pyme chilena que fabrica mochilas con material reciclado</div></div>
</div>
""", """
fadeIn('#grad', .1, .8); inUp('#logos', .3); inUp('#t1', .6); inUp('#t2', .85, .8); inUp('#t3', 1.3);
inUp('#rs', F[2] + .2);
fadeOut(['#grad','#logos','#t1','#t2','#t3','#rs'].join(','), D - .7, .6);
""", None)

S['s01'] = ("""
<div class="scrim" id="scrim"></div>
<div class="stage">
 <div class="row" style="height:250px">
  <div class="card" id="m1" style="flex:1;border-top:12px solid var(--azul)"><h3 class="c-azul">Misión</h3><p>Qué hace hoy la empresa y para quién.</p></div>
  <div class="card" id="m2" style="flex:1;border-top:12px solid var(--verde)"><h3 class="c-verde">Visión</h3><p>Lo que quiere llegar a ser.</p></div>
  <div class="card" id="m3" style="flex:1;border-top:12px solid var(--naranjo)"><h3 class="c-naranjo">Valores</h3><p>Guían cómo trabaja la empresa.</p></div>
 </div>
 <div class="card" id="vc" style="margin-top:40px;display:flex;align-items:center;gap:36px;padding:34px 44px">
   <div style="font-size:34px;font-weight:800;color:var(--tinta)">Un valor se demuestra con una <span class="c-naranjo">conducta</span></div>
 </div>
 <div class="row" id="ej" style="margin-top:28px;align-items:center">
   <div class="pill bg-naranjo" id="ej1" style="font-size:34px;padding:16px 34px">Transparencia</div>
   <svg id="ej2" width="90" height="40"><path d="M0 20h70m-16-14 16 14-16 14" stroke="#fff" stroke-width="6" fill="none"/></svg>
   <div class="card" id="ej3" style="padding:20px 34px;font-size:32px;font-weight:700">Informar el origen de cada material</div>
 </div>
</div>
""", """
chapterCard(1, 'Procesos Administrativos', .15, F[1] - .35);
fadeIn('#scrim', F[1] - .3); inUp('#m1', F[1]); inUp('#m2', F[2]); inUp('#m3', F[3]);
inUp('#vc', F[4]); pop('#ej1', F[5] + .9); fadeIn('#ej2', F[5] + 1.4); inLeft('#ej3', F[5] + 2.2);
""", 'F[1]-0.3')

S['s02'] = ("""
<div class="scrim" id="scrim"></div>
<div class="abs title" id="ti" style="left:110px;top:115px">4 áreas funcionales de Rumbo Sur</div>
<div class="abs" style="left:110px;right:110px;top:230px;height:240px">
  <div class="abs card ar" id="a1" style="left:0;width:385px;height:200px;border-top:12px solid var(--azul)"><h3 class="c-azul" style="font-size:33px">Gestión de<br>Personas</h3></div>
  <div class="abs card ar" id="a2" style="left:425px;width:385px;height:200px;border-top:12px solid var(--verde)"><h3 class="c-verde" style="font-size:33px">Administración<br>y Finanzas</h3></div>
  <div class="abs card ar" id="a3" style="left:850px;width:385px;height:200px;border-top:12px solid var(--naranjo)"><h3 class="c-naranjo" style="font-size:33px">Operaciones<br>y Logística</h3></div>
  <div class="abs card ar" id="a4" style="left:1275px;width:385px;height:200px;border-top:12px solid var(--azul)"><h3 class="c-azul" style="font-size:33px">Marketing</h3></div>
  <div class="abs wall" style="left:404px;top:-20px;width:8px;height:240px;background:#c62f2f;border-radius:4px;transform-origin:top"></div>
  <div class="abs wall" style="left:829px;top:-20px;width:8px;height:240px;background:#c62f2f;border-radius:4px;transform-origin:top"></div>
  <div class="abs wall" style="left:1254px;top:-20px;width:8px;height:240px;background:#c62f2f;border-radius:4px;transform-origin:top"></div>
</div>
<div class="abs card" id="silo" style="left:110px;top:520px;width:800px;border-left:14px solid #c62f2f">
  <h3 style="color:#c62f2f">Trabajo en silos</h3><p>Cada área por su cuenta: se duplican esfuerzos y se pierde información.</p></div>
<svg class="abs" id="arr" style="left:110px;top:450px" width="1700" height="170">
  <path d="M192 10 C192 90 850 70 850 150" stroke="#1f9d55" stroke-width="7" fill="none"/>
  <path d="M617 10 C617 90 850 80 850 150" stroke="#1f9d55" stroke-width="7" fill="none"/>
  <path d="M1042 10 C1042 90 850 80 850 150" stroke="#1f9d55" stroke-width="7" fill="none"/>
  <path d="M1467 10 C1467 90 850 70 850 150" stroke="#1f9d55" stroke-width="7" fill="none"/>
</svg>
<div class="abs card" id="ali" style="left:560px;top:620px;width:800px;text-align:center;background:#1f9d55">
  <h3 style="color:#fff">Alineación</h3><p style="color:#eafff2">Todas las áreas empujan hacia los mismos objetivos.</p></div>
""", """
fadeIn('#scrim', B); inUp('#ti', B);
const st = F[0] + 2.4, step = (F[1] - st - .4) / 4;
['#a1','#a2','#a3','#a4'].forEach((s, i) => inUp(s, st + i * step));
growY('.wall', F[1] + .6, .6); inUp('#silo', F[1] + 1.2);
fadeOut('.wall', F[2] - .1, .4); fadeOut('#silo', F[2] - .1, .4);
A('#arr', [{opacity: 0, clipPath: 'inset(0 0 100% 0)'}, {opacity: 1, clipPath: 'inset(0 0 0 0)'}], F[2] + .5, .9);
inUp('#ali', F[2] + 1.3);
""", 'F[0]+2.2')

S['s03'] = ("""
<div class="scrim" id="scrim"></div>
<div class="abs title" id="ti" style="left:110px;top:115px">¿Cómo se escribe una actividad?</div>
<div class="abs row" style="left:110px;right:110px;top:250px;align-items:center;gap:22px">
  <div class="card" id="f1" style="flex:1;text-align:center;background:var(--azul);color:#fff;font-size:36px;font-weight:800">Verbo de acción</div>
  <div class="title" id="p1" style="font-size:60px">+</div>
  <div class="card" id="f2" style="flex:1;text-align:center;background:var(--naranjo);color:#fff;font-size:36px;font-weight:800">Lo que se hará</div>
  <div class="title" id="p2" style="font-size:60px">+</div>
  <div class="card" id="f3" style="flex:1.25;text-align:center;background:var(--verde);color:#fff;font-size:36px;font-weight:800">Resultado esperado comprobable</div>
</div>
<div class="abs card" id="ex" style="left:110px;right:110px;top:480px;padding:38px 46px">
  <div style="font-size:26px;font-weight:700;color:var(--gris);letter-spacing:2px;text-transform:uppercase;margin-bottom:14px">Ejemplo</div>
  <div style="font-size:40px;line-height:1.35;font-weight:700">
   <span id="e1" style="background:var(--azul);color:#fff;border-radius:10px;padding:2px 12px">Capacitar</span>
   <span id="e2" style="color:var(--naranjo)">al equipo de costura en telas recicladas,</span>
   <span id="e3" style="color:var(--verde)">logrando que cada persona confeccione una mochila sin fallas.</span></div>
</div>
""", """
fadeIn('#scrim', B); inUp('#ti', B);
inUp('#f1', F[1]); fadeIn('#p1', F[1] + 1.0); inUp('#f2', F[1] + 1.1); fadeIn('#p2', F[1] + 2.2); inUp('#f3', F[1] + 2.4);
inUp('#ex', F[2]); fadeIn('#e1', F[2] + 1.0); fadeIn('#e2', F[2] + 1.8); fadeIn('#e3', F[2] + 4.2);
""", 'F[1]-0.2')

S['s04'] = ("""
<div class="scrim" id="scrim"></div>
<div class="abs row" style="left:110px;right:110px;top:110px;gap:20px">
 """ + "".join(f'<div class="card sm" id="sm{i}" style="flex:1;text-align:center;padding:16px 10px"><div style="font-size:64px;font-weight:800;color:{c}">{l}</div><div style="font-size:24px;font-weight:600;color:#3c4664">{w}</div></div>'
               for i, (l, w, c) in enumerate([('S', 'Específico', '#3d5aa8'), ('M', 'Medible', '#1f9d55'), ('A', 'Alcanzable', '#e07b24'), ('R', 'Relevante', '#3d5aa8'), ('T', 'Con plazo', '#1f9d55')])) + """
</div>
<div class="abs" id="kpi" style="left:110px;top:310px;display:flex;gap:18px">
  <div class="pill bg-azul">KPI = indicador</div><div class="pill bg-verde">+ meta</div></div>
<div class="abs" style="left:110px;right:110px;top:390px">
<table class="t" id="tb"><tr><th style="width:15%">Plazo</th><th style="width:37%">Objetivo SMART</th><th style="width:28%">KPI</th><th style="width:20%">Meta</th></tr>
<tr id="r1"><td><b class="c-azul">Corto plazo</b></td><td>Capacitar al 100 % del personal antes del 30 de marzo</td><td>% del personal capacitado</td><td><b>100 %</b> al 30 de marzo</td></tr>
<tr id="r2"><td><b class="c-verde">Largo plazo</b></td><td>Aumentar en 20 % las ventas de la línea reciclada durante 2027</td><td>Variación % de las ventas de la línea reciclada</td><td><b>+20 %</b> en 2027</td></tr></table></div>
""", """
fadeIn('#scrim', B);
[0,1,2,3,4].forEach(i => pop('#sm' + i, F[0] + 2.2 + i * .85));
inUp('#kpi', F[1] + .3);
fadeIn('#tb', F[2] - .2); A('#tb tr:first-child', [{opacity:0},{opacity:1}], F[2] - .2, .4);
inLeft('#r1', F[2] + .2); inLeft('#r2', F[3] + .2);
""", 'F[0]+2.0')

gantt_rows = [
    ('Capacitar al personal', 'Gestión de Personas', 'Sala y relator', 0, 1, '#3d5aa8', .9),
    ('Comprar tela reciclada', 'Operaciones y Logística', 'Presupuesto', 0, 2, '#e07b24', .6),
    ('Producir la línea reciclada', 'Operaciones y Logística', 'Máquinas y equipo', 1, 5, '#e07b24', .3),
    ('Lanzar campaña', 'Marketing', 'Redes sociales', 3, 6, '#1f9d55', 0),
    ('Controlar costos', 'Administración y Finanzas', 'Planilla de costos', 0, 6, '#3d5aa8', .25),
]
meses = ['Mar', 'Abr', 'May', 'Jun', 'Jul', 'Ago']
gx0, gw = 980, 700  # columna de barras
gh = ''.join(f'<div class="abs" style="left:{gx0 + i * gw / 6}px;top:0;width:{gw / 6}px;text-align:center;font-size:24px;font-weight:700;color:#fff">{m}</div>' for i, m in enumerate(meses))
grows = ''
for i, (act, resp, rec, a, b, col, av) in enumerate(gantt_rows):
    y = 70 + i * 118
    grows += f'''<div class="abs grow" id="g{i}" style="left:0;top:{y}px;width:1700px;height:104px;background:rgba(255,255,255,.97);border-radius:18px"></div>
<div class="abs gtx{i}" style="left:24px;top:{y + 14}px;width:470px;font-size:27px;font-weight:700;color:#18213d">{act}</div>
<div class="abs gtx{i}" style="left:24px;top:{y + 55}px;width:470px;font-size:22px;color:#5b6480;font-weight:600">Responsable: {resp}</div>
<div class="abs gtx{i} gcol" style="left:520px;top:{y + 34}px;width:420px;font-size:23px;color:#3c4664;font-weight:600">Recursos: {rec}</div>
<div class="abs gbar" id="b{i}" style="left:{gx0 + a * gw / 6 + 4}px;top:{y + 26}px;width:{(b - a) * gw / 6 - 8}px;height:52px;border-radius:12px;background:{col};transform-origin:left;overflow:hidden">
  <div class="gav" id="v{i}" style="position:absolute;left:0;top:0;bottom:0;width:{av * 100}%;background:rgba(0,0,0,.28);transform-origin:left"></div></div>'''
S['s05'] = (f"""
<div class="scrim" id="scrim"></div>
<div class="abs title" id="ti" style="left:110px;top:105px">Carta Gantt · Rumbo Sur</div>
<div class="abs" id="leg" style="left:1180px;top:118px;display:flex;gap:14px;align-items:center;font-size:23px;color:#fff;font-weight:600">
 <span style="display:inline-block;width:40px;height:22px;border-radius:6px;background:#3d5aa8"></span>inicio → término
 <span style="display:inline-block;width:40px;height:22px;border-radius:6px;background:#26355f;margin-left:14px"></span>avance</div>
<div class="abs" style="left:110px;top:190px;width:1700px;height:680px">
 <div class="abs" id="mh" style="left:0;top:20px;width:1700px;height:40px">{gh}</div>
 {grows}
</div>
""", """
fadeIn('#scrim', B); inUp('#ti', B); fadeIn('#mh', B + .3);
[0,1,2,3,4].forEach(i => { inLeft('#g' + i, F[1] + i * .3); fadeIn('.gtx' + i, F[1] + .2 + i * .3); });
fadeIn('#leg', F[1] + 2.0);
[0,1,2,3,4].forEach(i => { growX('#b' + i, F[2] + .3 + i * .7, .8); growX('#v' + i, F[2] + 3.8 + i * .2, .8); });
""", 'F[1]-0.3')

S['s06'] = ("""
<div class="scrim" id="scrim"></div>
<div class="abs title" id="ti" style="left:110px;top:130px">Las 4 etapas de una importación</div>
<div class="abs" id="ln" style="left:300px;top:395px;width:1320px;height:10px;background:rgba(255,255,255,.8);border-radius:5px;transform-origin:left"></div>
""" + "".join(f'''<div class="abs et" id="et{i}" style="left:{180 + i * 440}px;top:300px;width:240px;text-align:center">
  <div style="margin:0 auto;width:200px;height:200px;border-radius:50%;background:{c};display:flex;align-items:center;justify-content:center;font-size:96px;font-weight:800;color:#fff;box-shadow:0 14px 40px rgba(0,0,0,.35)">{i + 1}</div></div>
<div class="abs card" id="el{i}" style="left:{120 + i * 440}px;top:540px;width:360px;text-align:center;padding:24px 18px"><div style="font-size:31px;font-weight:800;color:{c}">{n}</div></div>'''
                  for i, (n, c) in enumerate([('Negociación y compra', '#3d5aa8'), ('Transporte internacional', '#e07b24'), ('Despacho en Aduanas', '#1f9d55'), ('Recepción y venta', '#3d5aa8')])), """
chapterCard(2, 'Importación', .15, F[1] - .25);
fadeIn('#scrim', F[1] - .3); inUp('#ti', F[1]); growX('#ln', F[1] + 1.5, 1.2);
const st = F[1] + 4.2, step = (D - .4 - st - 1.5) / 3;
[0,1,2,3].forEach(i => { pop('#et' + i, st + i * step); inUp('#el' + i, st + i * step + .25); });
""", 'F[1]-0.3')

docs = [
    ('Factura comercial', 'Proveedor', 'Negociación y compra', 'Acredita qué se vendió y a qué precio'),
    ('Bill of Lading (B/L)', 'Naviera', 'Transporte internacional', 'Contrato de transporte y comprobante de embarque'),
    ('Póliza de seguro', 'Aseguradora', 'Transporte internacional', 'Protege la carga durante el viaje'),
    ('Certificado de origen', 'Entidad autorizada del país de origen', 'Se presenta en el despacho', 'Acredita dónde se fabricó la mercancía'),
    ('DIN · Declaración de Ingreso', 'Agente de aduana, ante el Servicio Nacional de Aduanas', 'Despacho en Aduanas', 'Declara la mercancía para su ingreso al país'),
]
S['s07'] = ("""
<div class="scrim" id="scrim"></div>
<div class="abs" style="left:90px;right:90px;top:95px">
<table class="t" id="tb"><tr id="hd"><th style="width:23%">Documento</th><th style="width:25%">¿Quién lo emite?</th><th style="width:21%">Etapa</th><th style="width:31%">¿Para qué sirve?</th></tr>
""" + "".join(f'<tr id="d{i}"><td><b>{a}</b></td><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for i, (a, b, c, d) in enumerate(docs)) + """
</table></div>
""", """
fadeIn('#scrim', B); fadeIn('#tb', B, .3); inUp('#hd', B);
[0,1,2,3,4].forEach(i => inLeft('#d' + i, Math.max(F[i] + .1, B + .3)));
""", 'F[0]+2.0')

S['s08'] = ("""
<div class="scrim" id="scrim"></div>
<div class="abs title" id="ti" style="left:110px;top:120px">Conversión de divisas en 3 pasos</div>
<div class="abs row" style="left:110px;right:110px;top:250px;gap:30px">
 """ + "".join(f'''<div class="card" id="p{i}" style="flex:1;height:300px;border-top:12px solid {c}">
   <div style="width:74px;height:74px;border-radius:50%;background:{c};color:#fff;font-size:42px;font-weight:800;display:flex;align-items:center;justify-content:center;margin-bottom:18px">{i + 1}</div>
   <div style="font-size:34px;font-weight:800;line-height:1.2">{t}</div><div style="font-size:30px;color:{c};font-weight:800;margin-top:12px">{e}</div></div>'''
               for i, (t, e, c) in enumerate([('Identificar el monto en moneda extranjera', 'USD', '#3d5aa8'), ('Consultar el tipo de cambio vigente', '$ por dólar', '#e07b24'), ('Multiplicar monto × tipo de cambio', '= valor en pesos', '#1f9d55')])) + """
</div>
<div class="abs card" id="bc" style="left:110px;right:110px;top:610px;display:flex;align-items:center;gap:30px;background:#24386f">
  <div class="pill bg-naranjo" style="font-size:28px">Regula</div>
  <div style="font-size:31px;color:#fff;font-weight:600;line-height:1.3"><b>Banco Central de Chile</b> · Ley 18.840 y Compendio de Normas de Cambios Internacionales</div></div>
""", """
fadeIn('#scrim', B); inUp('#ti', B);
inUp('#p0', F[0] + 3.2); inUp('#p1', F[0] + 5.6); inUp('#p2', F[0] + 7.4);
inUp('#bc', F[1] + .2);
""", 'F[0]+2.8')

S['s09'] = ("""
<div class="scrim" id="scrim"></div>
<div class="abs title" id="ti" style="left:110px;top:110px">FOB y CIF: ¿cuándo pasa el riesgo y quién paga?</div>
<div class="abs" id="map" style="left:110px;top:220px;width:1700px;height:260px">
  <div class="abs card" style="left:0;top:40px;width:300px;text-align:center;padding:20px"><div style="font-size:28px;font-weight:800">Puerto de<br>origen</div></div>
  <div class="abs card" style="left:1400px;top:40px;width:300px;text-align:center;padding:20px"><div style="font-size:28px;font-weight:800">Puerto de<br>destino</div></div>
  <div class="abs" style="left:300px;top:96px;width:1100px;height:0;border-top:6px dashed rgba(255,255,255,.85)"></div>
  <svg class="abs" id="ship" style="left:300px;top:44px" width="120" height="70" viewBox="0 0 120 70"><path d="M5 40 h110 l-16 26 h-78z" fill="#fff"/><rect x="25" y="18" width="20" height="20" fill="#e07b24"/><rect x="48" y="18" width="20" height="20" fill="#3d5aa8"/><rect x="71" y="18" width="20" height="20" fill="#1f9d55"/><rect x="85" y="2" width="10" height="16" fill="#fff"/></svg>
</div>
<div class="abs" id="ab" style="left:395px;top:205px;text-align:center;width:170px">
  <div class="pill bg-naranjo" style="font-size:26px;padding:8px 18px">A BORDO</div>
  <div style="margin:6px auto 0;width:6px;height:290px;background:#e07b24"></div></div>
<div class="abs" id="rk" style="left:110px;top:510px;width:1700px;height:66px">
  <div class="abs" style="left:0;width:370px;height:66px;background:#5b6480;border-radius:14px 0 0 14px;color:#fff;font-size:25px;font-weight:700;display:flex;align-items:center;justify-content:center">Riesgo: vendedor</div>
  <div class="abs" style="left:376px;width:1324px;height:66px;background:#3d5aa8;border-radius:0 14px 14px 0;color:#fff;font-size:27px;font-weight:800;display:flex;align-items:center;justify-content:center">Riesgo: COMPRADOR (en FOB y en CIF)</div></div>
<div class="abs" id="fob" style="left:110px;top:610px;width:1700px;height:100px">
  <div class="abs pill bg-azul" style="left:0;top:18px;font-size:32px">FOB</div>
  <div class="abs card" style="left:376px;top:0;width:1324px;padding:22px 30px;font-size:29px;font-weight:700">Flete y seguro: los contrata y paga el <span class="c-azul">COMPRADOR</span></div></div>
<div class="abs" id="cif" style="left:110px;top:730px;width:1700px;height:100px">
  <div class="abs pill bg-naranjo" style="left:0;top:18px;font-size:32px">CIF</div>
  <div class="abs card" style="left:376px;top:0;width:1324px;padding:22px 30px;font-size:29px;font-weight:700">Flete y seguro: los paga el <span class="c-naranjo">VENDEDOR</span> hasta el puerto de destino</div></div>
""", """
fadeIn('#scrim', B); inUp('#ti', B); fadeIn('#map', B + .2);
A('#ship', [{transform:'translateX(0)'},{transform:'translateX(80px)'}], F[1] + .5, 3);
A('#ship', [{transform:'translateX(80px)'},{transform:'translateX(960px)'}], F[2], D - F[2], 'linear');
A('#ab', [{opacity:0, transform:'translateY(-30px)'},{opacity:1, transform:'none'}], F[1] + 3.2, .5);
inLeft('#rk', F[1] + 4.0);
inUp('#fob', F[2] + 2.0); inUp('#cif', F[2] + 5.0);
""", 'F[1]-0.2')

casc = [  # (id, etiqueta, valor_txt, contador(to, fmt) o None, color, t_expr, barra(x0,x1) en px)
    ('c0', 'Valor ex fábrica', 10000, 'fmtUSD', '#3d5aa8', 'F[1]+0.1', (0, 590)),
    ('c1', '+ Flete', 800, 'fmtUSD', '#e07b24', 'F[1]+2.0', (590, 637)),
    ('c2', '+ Seguro', 200, 'fmtUSD', '#e07b24', 'F[1]+3.2', (637, 649)),
    ('c3', '= Valor CIF', 11000, 'fmtUSD', '#24386f', 'F[1]+4.5', (0, 649)),
    ('c4', '× Tipo de cambio', 900, 'fmtCLP', '#5b6480', 'F[2]+0.4', None),
    ('c5', '= Base imponible', 9900000, 'fmtCLP', '#3d5aa8', 'F[2]+3.2', (0, 590)),
    ('c6', '+ Ad valorem (6 %)', 594000, 'fmtCLP', '#e07b24', 'F[3]+0.4', (590, 625)),
    ('c7', '= Costo total de importación', 10494000, 'fmtCLP', '#1f9d55', 'F[4]+0.6', (0, 625)),
]
crows = ''
for i, (cid, lab, val, fmt, col, t, bar) in enumerate(casc):
    y = i * 74
    strong = 'font-weight:800;' if lab.startswith('=') else 'font-weight:600;'
    crows += f'''<div class="abs cr" id="{cid}" style="left:0;top:{y}px;width:1700px;height:66px">
 <div class="abs" style="left:0;top:0;width:1700px;height:66px;background:rgba(255,255,255,{.97 if lab.startswith('=') else .9});border-radius:14px"></div>
 <div class="abs" style="left:24px;top:14px;font-size:29px;{strong}color:#18213d">{lab}</div>
 <div class="abs num" id="{cid}v" style="left:470px;top:12px;width:260px;text-align:right;font-size:31px;font-weight:800;color:{col}"></div>
 {f'<div class="abs" id="{cid}b" style="left:{780 + bar[0]}px;top:14px;width:{bar[1] - bar[0]}px;height:38px;background:{col};border-radius:8px;transform-origin:left"></div>' if bar else ''}
</div>'''
S['s10'] = (f"""
<div class="scrim" id="scrim"></div>
<div class="abs title" id="ti" style="left:110px;top:100px;font-size:48px">Costo de importación · Rumbo Sur</div>
<div class="abs" style="left:110px;top:180px;width:1700px;height:600px">{crows}</div>
<div class="abs card" id="iva" style="left:110px;top:780px;width:1700px;display:flex;align-items:center;gap:24px;padding:18px 28px;background:#fff7ef;border:4px solid #e07b24">
  <div style="font-size:29px;font-weight:700">IVA de importación = 19 % × (CIF + ad valorem) =</div>
  <div class="num" id="ivav" style="font-size:34px;font-weight:800;color:#e07b24"></div>
  <div class="pill bg-verde" style="font-size:25px;margin-left:auto">Se usa como crédito fiscal</div></div>
""", "fadeIn('#scrim', B); inUp('#ti', B);\n" + "".join(
    f"inLeft('#{cid}', {t}); counter('#{cid}v', {t}+0.1, 1.0, {val}, {fmt});" + (f" growX('#{cid}b', {t}+0.2, .8);" if bar else '') + "\n"
    for cid, lab, val, fmt, col, t, bar in casc) + "inUp('#iva', F[5]+0.4); counter('#ivav', F[5]+0.6, 1.4, 1993860);\n", 'F[1]-0.3')

S['s11'] = ("""
<div class="scrim" id="scrim"></div>
<div class="abs" id="tac" style="left:460px;top:120px;width:1000px">
  <div style="text-align:center;font-size:36px;font-weight:800;color:#fff;margin-bottom:10px">Cuenta</div>
  <div style="height:10px;background:#fff;border-radius:5px"></div>
  <div style="display:flex"><div style="flex:1;text-align:center;font-size:44px;font-weight:800;color:#fff;padding-top:16px">Debe</div>
  <div style="width:10px;height:380px;background:#fff;border-radius:5px"></div>
  <div style="flex:1;text-align:center;font-size:44px;font-weight:800;color:#fff;padding-top:16px">Haber</div></div></div>
<div class="abs card" id="cf" style="left:390px;top:330px;width:520px;border-top:12px solid var(--verde)">
  <h3 class="c-verde">IVA crédito fiscal</h3><p>IVA de las <b>compras</b></p><div class="pill bg-verde" style="margin-top:14px">Activo</div></div>
<div class="abs card" id="df" style="left:1010px;top:330px;width:520px;border-top:12px solid var(--naranjo)">
  <h3 class="c-naranjo">IVA débito fiscal</h3><p>IVA de las <b>ventas</b></p><div class="pill bg-naranjo" style="margin-top:14px">Pasivo</div></div>
<div class="abs pill" id="dl" style="left:860px;top:720px;background:#24386f;font-size:30px">Según el DL 825</div>
""", """
chapterCard(3, 'IVA, libros y centralización', .15, F[1] - .3);
fadeIn('#scrim', F[1] - .3); inUp('#tac', F[1]);
fadeIn('#dl', F[2] + .4); inUp('#cf', F[2] + 2.6); inUp('#df', F[2] + 6.4);
""", 'F[1]-0.3')

S['s12'] = ("""
<div class="scrim" id="scrim"></div>
<div class="abs" id="fx" style="left:110px;top:120px;display:flex;gap:22px">
  <div class="pill bg-azul" id="fx1" style="font-size:34px;padding:14px 30px">IVA = Neto × 19 %</div>
  <div class="pill bg-verde" id="fx2" style="font-size:34px;padding:14px 30px">Total = Neto + IVA</div></div>
<div class="abs" style="left:110px;right:110px;top:250px">
<table class="t" id="tb"><tr><th colspan="4" style="background:#24386f;font-size:30px">Libro de compras · Rumbo Sur</th></tr>
<tr><th style="background:#3d5aa8">Documento</th><th class="r">Neto</th><th class="r">IVA (19 %)</th><th class="r">Total</th></tr>
<tr id="rw"><td><b>Factura de compra</b></td><td class="r num" id="n1" style="font-size:32px;font-weight:800"></td><td class="r num c-naranjo" id="n2" style="font-size:32px;font-weight:800"></td><td class="r num c-verde" id="n3" style="font-size:32px;font-weight:800"></td></tr></table></div>
<div class="abs card" id="no" style="left:110px;right:110px;top:600px;display:flex;align-items:center;gap:40px;border-left:14px solid #c62f2f">
  <div style="font-size:31px;font-weight:800">No van al libro de compras:</div>
  <div style="font-size:30px;font-weight:600"><span class="x">✕</span> Boleta de honorarios</div>
  <div style="font-size:30px;font-weight:600"><span class="x">✕</span> Compras con boleta</div></div>
""", """
fadeIn('#scrim', B); inUp('#fx1', F[0] + 1.2); inUp('#fx2', F[0] + 4.2);
inUp('#tb', F[1] - .2); counter('#n1', F[1] + .6, .9, 1000000); counter('#n2', F[1] + 2.8, .9, 190000); counter('#n3', F[1] + 4.6, .9, 1190000);
inUp('#no', F[2] + .2);
""", 'F[0]+1.0')

S['s13'] = ("""
<div class="scrim" id="scrim"></div>
<div class="abs title" id="ti" style="left:110px;top:110px">Resultado del mes</div>
<div class="abs" style="left:110px;top:230px;width:1700px">
  <div id="l1" style="font-size:30px;font-weight:700;color:#fff;margin-bottom:8px">IVA débito fiscal (ventas)</div>
  <div style="display:flex;align-items:center;gap:24px"><div id="b1" style="width:800px;height:80px;background:#e07b24;border-radius:14px;transform-origin:left"></div><div class="num title" id="v1" style="font-size:44px"></div></div>
  <div id="l2" style="font-size:30px;font-weight:700;color:#fff;margin:26px 0 8px">IVA crédito fiscal (compras)</div>
  <div style="display:flex;align-items:center;gap:24px"><div id="b2" style="width:600px;height:80px;background:#1f9d55;border-radius:14px;transform-origin:left"></div><div class="num title" id="v2" style="font-size:44px"></div></div>
</div>
<div class="abs" id="dif" style="left:1150px;top:316px;width:60px;height:152px;border:5px dashed #fff;border-left:none;border-radius:0 14px 14px 0"></div>
<div class="abs card" id="ip" style="left:1240px;top:270px;width:570px;text-align:center;border-top:12px solid #e07b24">
  <div style="font-size:30px;font-weight:700">IVA por pagar</div><div class="num" id="v3" style="font-size:56px;font-weight:800;color:#e07b24"></div>
  <div class="pill" id="f29" style="background:#24386f;margin-top:10px">Formulario 29</div></div>
<div class="abs card" id="rem" style="left:110px;top:640px;width:1700px;border-left:14px solid var(--verde);padding:24px 34px">
  <div style="font-size:30px;font-weight:700">Si el crédito es mayor que el débito → <span class="c-verde">remanente de crédito fiscal</span> que pasa al mes siguiente</div></div>
""", """
fadeIn('#scrim', B); inUp('#ti', B);
fadeIn('#l1', F[0] + .8); growX('#b1', F[0] + 1.0, .9); counter('#v1', F[0] + 1.0, .9, 400000);
fadeIn('#l2', F[0] + 2.8); growX('#b2', F[0] + 3.0, .9); counter('#v2', F[0] + 3.0, .9, 300000);
fadeIn('#dif', F[1] + .3); inLeft('#ip', F[1] + .7); counter('#v3', F[1] + .8, .9, 100000); pop('#f29', F[1] + 3.4);
inUp('#rem', F[2] + .2);
""", 'F[0]+0.6')

S['s14'] = ("""
<div class="scrim" id="scrim"></div>
<div class="abs" style="left:260px;right:260px;top:110px">
<table class="t" id="tb"><tr><th colspan="3" style="background:#24386f;font-size:31px">Asiento de centralización del IVA</th></tr>
<tr><th style="width:52%;background:#3d5aa8">Cuenta</th><th class="r" style="width:24%;background:#3d5aa8">Debe</th><th class="r" style="width:24%;background:#3d5aa8">Haber</th></tr>
<tr id="r1"><td><b>IVA débito fiscal</b></td><td class="r num" style="font-weight:800;font-size:31px">$400.000</td><td></td></tr>
<tr id="r2"><td style="padding-left:70px"><b>IVA crédito fiscal</b></td><td></td><td class="r num" style="font-weight:800;font-size:31px">$300.000</td></tr>
<tr id="r3"><td style="padding-left:70px"><b>IVA por pagar</b> <span class="pill bg-naranjo" style="font-size:20px;padding:4px 14px">pasivo</span></td><td></td><td class="r num" style="font-weight:800;font-size:31px">$100.000</td></tr>
<tr id="r4" style="background:#eef7f1"><td><b>Totales</b></td><td class="r num c-verde" style="font-weight:800;font-size:33px">$400.000</td><td class="r num c-verde" style="font-weight:800;font-size:33px">$400.000</td></tr></table></div>
<div class="abs pill bg-verde" id="ok" style="left:1380px;top:640px;font-size:30px">✓ Asiento cuadrado</div>
<div class="abs card" id="alt" style="left:260px;right:260px;top:730px;padding:20px 30px;border-left:14px solid var(--verde)">
  <div style="font-size:28px;font-weight:700">Con remanente: <span class="c-verde">Remanente de IVA crédito fiscal</span> (activo) → va al <b>Debe</b></div></div>
""", """
fadeIn('#scrim', B); inUp('#tb', B);
A('#tb tr:nth-child(n+3)', [{opacity:0},{opacity:0}], 0, .1);
inLeft('#r1', F[0] + 2.0); inLeft('#r2', F[0] + 4.4); inLeft('#r3', F[0] + 6.6);
inLeft('#r4', F[1] + .2); pop('#ok', F[1] + 3.0);
inUp('#alt', F[2] + .3);
""", 'F[0]+1.6')

S['s15'] = ("""
<div class="scrim" id="scrim"></div>
<div class="abs row" id="eq" style="left:110px;right:110px;top:130px;align-items:center;gap:24px">
  <div class="card" id="e1" style="flex:1;text-align:center;background:var(--azul);color:#fff;font-size:46px;font-weight:800">Activo</div>
  <div class="title" style="font-size:70px">=</div>
  <div class="card" id="e2" style="flex:1;text-align:center;background:var(--naranjo);color:#fff;font-size:46px;font-weight:800">Pasivo</div>
  <div class="title" style="font-size:70px">+</div>
  <div class="card" id="e3" style="flex:1;text-align:center;background:var(--verde);color:#fff;font-size:46px;font-weight:800">Patrimonio</div></div>
<div class="abs row" style="left:110px;right:110px;top:300px;gap:24px">
  <div class="sub" id="s1" style="flex:1;text-align:center;font-size:29px;color:#fff;font-weight:600">Lo que la empresa tiene</div><div style="width:64px"></div>
  <div class="sub" id="s2" style="flex:1;text-align:center;font-size:29px;color:#fff;font-weight:600">Lo que debe a terceros</div><div style="width:64px"></div>
  <div class="sub" id="s3" style="flex:1;text-align:center;font-size:29px;color:#fff;font-weight:600">Lo que pertenece a los dueños</div></div>
<div class="abs" style="left:110px;right:110px;top:400px">
<table class="t" id="tb"><tr><th style="width:22%"></th><th>Corriente <span style="font-weight:500">(hasta 1 año)</span></th><th>No corriente <span style="font-weight:500">(más de 1 año)</span></th></tr>
<tr><td><b class="c-azul">Activo</b></td><td>Caja · mochilas en bodega</td><td>Máquinas de coser</td></tr>
<tr><td><b class="c-naranjo">Pasivo</b></td><td>Deudas con proveedores</td><td>Préstamo de largo plazo</td></tr></table></div>
""", """
chapterCard(4, 'Estados financieros', .15, F[1] - .3);
fadeIn('#scrim', F[1] - .3); pop('#e1', F[1] + 2.0); fadeIn('#eq .title', F[1] + 2.6); pop('#e2', F[1] + 2.7); pop('#e3', F[1] + 3.3);
inUp('#s1', F[2] + .2); inUp('#s2', F[2] + 1.9); inUp('#s3', F[2] + 3.7);
inUp('#tb', F[3] + .3);
""", 'F[1]-0.3')

wf = [  # etiqueta, valor, base, alto, color, t
    ('Ventas', 30000000, 0, 30, '#3d5aa8', 'F[1]+0.3'),
    ('Costo de ventas', -18000000, 12, 18, '#e07b24', 'F[1]+2.4'),
    ('Margen bruto', 12000000, 0, 12, '#3d5aa8', 'F[1]+5.2'),
    ('Gastos', -5000000, 7, 5, '#e07b24', 'F[2]+0.4'),
    ('Utilidad antes de impuesto', 7000000, 0, 7, '#3d5aa8', 'F[2]+2.6'),
    ('Impuesto (27 %)', -1890000, 5.11, 1.89, '#e07b24', 'F[3]+1.2'),
    ('Utilidad neta', 5110000, 0, 5.11, '#1f9d55', 'F[3]+5.0'),
]
sc_ = 15.5  # px por millón
base_y = 760
wbars = ''; wjs = ''
for i, (lab, v, b, h, col, t) in enumerate(wf):
    x = 120 + i * 245
    top = base_y - (b + h) * sc_
    wbars += f'''<div class="abs" id="w{i}" style="left:{x}px;top:{top}px;width:170px;height:{h * sc_}px;background:{col};border-radius:10px 10px 4px 4px;transform-origin:{'bottom' if v > 0 else 'top'}"></div>
<div class="abs num" id="wv{i}" style="left:{x - 40}px;top:{top - 50}px;width:250px;text-align:center;font-size:27px;font-weight:800;color:#fff;text-shadow:0 2px 8px rgba(0,0,0,.6)">{'−' if v < 0 else ''}<span id="wn{i}"></span></div>
<div class="abs" id="wl{i}" style="left:{x - 40}px;top:{base_y + 14}px;width:250px;text-align:center;font-size:24px;font-weight:700;color:#fff;line-height:1.15">{lab}</div>'''
    wjs += f"growY('#w{i}', {t}, .8); fadeIn('#wv{i}', {t}+.2); fadeIn('#wl{i}', {t}); counter('#wn{i}', {t}+.2, .8, {abs(v)});\n"
S['s16'] = (f"""
<div class="scrim" id="scrim"></div>
<div class="abs title" id="ti" style="left:110px;top:100px;font-size:48px">Estado de Resultados <span style="font-weight:600;color:#f2b277">(NIC 1)</span></div>
<div class="abs" id="axis" style="left:100px;top:{base_y}px;width:1720px;height:5px;background:rgba(255,255,255,.8)"></div>
{wbars}
""", "fadeIn('#scrim', B); inUp('#ti', B); fadeIn('#axis', B + .4);\n" + wjs, 'F[0]+1.2')

S['s17'] = ("""
<div class="scrim" id="scrim"></div>
<div class="abs row" style="left:90px;right:90px;top:110px;gap:26px">
 <div class="card" id="k1" style="flex:1;height:560px;border-top:12px solid var(--verde)"><h3 class="c-verde">Margen neto</h3>
   <p style="font-size:25px">Utilidad neta ÷ Ventas</p><div class="num" style="font-size:96px;font-weight:800;color:var(--verde);margin:16px 0">17 %</div>
   <p id="k1i" style="font-size:27px;font-weight:700">De cada $100 que vende, Rumbo Sur gana $17.</p></div>
 <div class="card" id="k2" style="flex:1;height:560px;border-top:12px solid var(--azul)"><h3 class="c-azul">Liquidez corriente</h3>
   <p style="font-size:25px">Activo corriente ÷ Pasivo corriente</p><p class="num" style="font-size:27px;font-weight:700;margin-top:6px">$12.000.000 ÷ $6.000.000</p>
   <div class="num" style="font-size:96px;font-weight:800;color:var(--azul);margin:6px 0">2,0</div>
   <p id="k2i" style="font-size:27px;font-weight:700">Tiene $2 por cada $1 que debe a corto plazo.</p></div>
 <div class="card" id="k3" style="flex:1;height:560px;border-top:12px solid var(--naranjo)"><h3 class="c-naranjo">Capital de trabajo</h3>
   <p style="font-size:25px">Activo corriente − Pasivo corriente</p><div class="num" style="font-size:78px;font-weight:800;color:var(--naranjo);margin:26px 0">$6.000.000</div>
   <p id="k3i" style="font-size:27px;font-weight:700">Recursos disponibles para operar.</p></div></div>
<div class="abs card" id="int" style="left:90px;right:90px;top:710px;background:#24386f;text-align:center;padding:24px">
  <div style="font-size:33px;font-weight:700;color:#fff"><span style="color:#f2b277">Interpretar</span> = decir qué significa cada número para la empresa</div></div>
""", """
fadeIn('#scrim', B); inUp('#k1', B); fadeIn('#k1i', F[0] + 3.0);
inUp('#k2', F[1]); fadeIn('#k2i', F[1] + 5.4); inUp('#k3', F[2]); fadeIn('#k3i', F[2] + 2.2);
inUp('#int', F[3] + .3);
""", 'F[0]+0.6')

S['s18'] = ("""
<div class="scrim" id="scrim"></div>
<div class="abs" id="ci" style="left:110px;top:120px;width:1700px;display:flex;align-items:center;gap:26px">
  <div class="card" style="padding:22px 34px;font-size:32px;font-weight:800;color:var(--azul)">Administración y Finanzas</div>
  <svg width="300" height="60"><path d="M0 30h270m-24-20 24 20-24 20" stroke="#fff" stroke-width="7" fill="none"/></svg>
  <div class="card" style="padding:22px 34px;font-size:32px;font-weight:800;color:var(--naranjo)">Operaciones y Logística</div>
  <div class="pill bg-verde" style="font-size:26px">cliente interno</div></div>
<div class="abs" id="def" style="left:110px;top:260px;font-size:32px;color:#fff;font-weight:600">Cliente interno: área que recibe el trabajo de otra.</div>
<div class="abs" style="left:110px;right:110px;top:350px">
<table class="t" id="tb"><tr><th>Área</th><th>Necesidad</th><th>Reclamo</th><th>Solución esperada</th></tr>
<tr><td id="c1"><b class="c-naranjo">Operaciones</b></td><td id="c2">Tela a tiempo</td><td id="c3">Las órdenes de compra se aprueban tarde</td><td id="c4"><b>Aprobación en 2 días</b></td></tr></table></div>
""", """
chapterCard(5, 'Atención de Clientes', .15, F[1] - .3);
fadeIn('#scrim', F[1] - .3); inUp('#ci', F[1]); fadeIn('#def', F[1] + .8);
inUp('#tb', F[2] + .2); A('#c1,#c2,#c3,#c4', [{opacity:0},{opacity:0}], 0, .1);
fadeIn('#c1', F[3]); fadeIn('#c2', F[3] + 1.2); fadeIn('#c3', F[3] + 2.6); fadeIn('#c4', F[3] + 5.6);
""", 'F[1]-0.3')

lv = [('Intrapersonal', 'Dentro de una persona'), ('Interpersonal', 'Entre dos personas'), ('Intragrupal', 'Dentro de un equipo'), ('Intergrupal', 'Entre grupos distintos')]
S['s19'] = ("""
<div class="scrim" id="scrim"></div>
<div class="abs title" id="ti" style="left:110px;top:110px">Los 4 niveles del conflicto</div>
""" + "".join(f'''<div class="abs card lv" id="lv{i}" style="left:{110}px;top:{220 + i * 140}px;width:{900 + i * 200}px;height:118px;display:flex;align-items:center;gap:30px;padding:0 34px;border-left:16px solid {['#3d5aa8', '#1f9d55', '#3d5aa8', '#e07b24'][i]}">
  <div style="font-size:36px;font-weight:800;width:330px">{a}</div><div style="font-size:29px;font-weight:600;color:#3c4664">{b}</div></div>''' for i, (a, b) in enumerate(lv)) + """
<div class="abs pill bg-naranjo" id="tag" style="left:1430px;top:660px;font-size:30px">Entre áreas de una empresa</div>
""", """
fadeIn('#scrim', B); inUp('#ti', B);
[0,1,2,3].forEach(i => inLeft('#lv' + i, F[0] + 2.0 + i * 1.1));
dim('#lv0,#lv1,#lv2', F[1] + .5); hilite('#lv3', F[1] + .5); pop('#tag', F[1] + 1.2);
""", 'F[0]+1.8')

tec = [('Negociación', 'Deciden las partes'), ('Mediación', 'Deciden las partes; un tercero facilita'), ('Conciliación', 'Un tercero propone soluciones'), ('Arbitraje', 'Decide un árbitro'), ('Juicio', 'Decide un tribunal')]
S['s20'] = ("""
<div class="scrim" id="scrim"></div>
<div class="abs title" id="ti" style="left:110px;top:100px">5 técnicas de resolución, según quién decide</div>
<div class="abs" id="ax" style="left:110px;top:200px;width:1700px;display:flex;justify-content:space-between;font-size:27px;font-weight:700;color:#fff">
  <span>◀ Deciden las partes</span><span>Decide un tercero ▶</span></div>
<div class="abs" id="axl" style="left:110px;top:246px;width:1700px;height:6px;background:linear-gradient(90deg,#1f9d55,#e07b24);border-radius:3px;transform-origin:left"></div>
""" + "".join(f'''<div class="abs card tc" id="tc{i}" style="left:{110 + i * 344}px;top:{560 - i * 70}px;width:324px;height:{240 + i * 70}px;padding:24px 22px;border-top:12px solid {['#1f9d55', '#1f9d55', '#3d5aa8', '#e07b24', '#e07b24'][i]}">
  <div style="font-size:33px;font-weight:800">{a}</div><div style="font-size:25px;font-weight:600;color:#3c4664;margin-top:10px;line-height:1.25">{b}</div></div>''' for i, (a, b) in enumerate(tec)) + """
<div class="abs pill bg-verde" id="rec" style="left:110px;top:830px;font-size:28px">✓ Recomendadas entre áreas: negociación o mediación</div>
""", """
fadeIn('#scrim', B); inUp('#ti', B); fadeIn('#ax', B + .4); growX('#axl', B + .4, 1.2);
inUp('#tc0', F[1] + .3); inUp('#tc1', F[1] + 2.0); inUp('#tc2', F[2] + .3); inUp('#tc3', F[2] + 2.6); inUp('#tc4', F[2] + 4.9);
dim('#tc2,#tc3,#tc4', F[3] + .3, .45); hilite('#tc0,#tc1', F[3] + .3, '#1f9d55'); inUp('#rec', F[3] + .6);
""", 'F[0]+1.2')

S['s21'] = ("""
<div class="scrim" id="scrim"></div>
<div class="abs title" id="ti" style="left:110px;top:105px">Reunión de sinergia</div>
<div class="abs row" style="left:110px;right:110px;top:200px;gap:26px">
 <div class="card" id="m1" style="width:470px;height:600px;border-top:12px solid var(--azul)"><h3 class="c-azul">1 · Temario</h3>
  <p class="ti1">• Asistentes</p><p class="ti2">• Quién modera</p><p class="ti3">• Objetivo</p><p class="ti4">• Temas</p></div>
 <div class="card" id="m2" style="width:400px;height:600px;border-top:12px solid var(--naranjo)"><h3 class="c-naranjo">2 · Acta</h3>
  <p>Registro escrito de lo que se conversa y se decide.</p>
  <div style="margin-top:30px">""" + "".join(f'<div style="height:14px;width:{w}%;background:#dfe4f1;border-radius:7px;margin:16px 0"></div>' for w in (90, 75, 85, 60, 80)) + """</div></div>
 <div class="card" id="m3" style="flex:1;height:600px;border-top:12px solid var(--verde)"><h3 class="c-verde">3 · Acuerdo</h3>
  <div style="display:grid;grid-template-columns:200px 1fr;row-gap:22px;column-gap:18px;margin-top:18px;font-size:27px">
   <b>Qué</b><span id="q1">Aprobar cada orden de compra en 2 días hábiles</span>
   <b>Quién</b><span id="q2">Finanzas</span>
   <b>Cuándo</b><span id="q3">Desde el lunes</span>
   <b>Cómo se comprueba</b><span id="q4">Registro semanal</span></div></div>
</div>
""", """
fadeIn('#scrim', B); inUp('#ti', B);
inUp('#m1', F[1]); fadeIn('.ti1', F[1] + 1.2); fadeIn('.ti2', F[1] + 2.0); fadeIn('.ti3', F[1] + 3.0); fadeIn('.ti4', F[1] + 3.9);
inUp('#m2', F[1] + 4.9); inUp('#m3', F[2]);
A('#q1,#q2,#q3,#q4', [{opacity:0},{opacity:0}], 0, .1);
fadeIn('#q2', F[3] + 1.3); fadeIn('#q1', F[3] + 2.4); fadeIn('#q3', F[3] + 5.0); fadeIn('#q4', F[3] + 6.4);
""", 'F[1]-0.2')

S['s22'] = ("""
<div class="scrim" id="scrim"></div>
<div class="abs title" id="ti" style="left:110px;top:110px">Repasamos 5 temas</div>
""" + "".join(f'''<div class="abs card tp" id="tp{i}" style="left:110px;top:{210 + i * 118}px;width:1000px;height:100px;display:flex;align-items:center;gap:26px;padding:0 28px">
 <div style="width:62px;height:62px;border-radius:50%;background:{c};color:#fff;font-weight:800;font-size:34px;display:flex;align-items:center;justify-content:center">{i + 1}</div>
 <div style="font-size:34px;font-weight:800">{n}</div></div>''' for i, (n, c) in enumerate(zip(['Procesos Administrativos', 'Importación', 'IVA, libros y centralización', 'Estados financieros', 'Atención de Clientes'], ['#3d5aa8', '#e07b24', '#1f9d55', '#3d5aa8', '#e07b24']))) + """
<div class="abs" id="qt" style="left:160px;right:160px;top:270px;text-align:center">
  <div style="font-size:40px;font-weight:600;color:#f2b277">Recuerden, queridos:</div>
  <div style="font-size:76px;font-weight:800;color:#fff;line-height:1.12;margin-top:16px;text-shadow:0 4px 24px rgba(0,0,0,.45)">aprender bien hoy es<br>trabajar mejor mañana.</div></div>
<div class="abs" id="lg" style="left:710px;top:640px;display:flex;align-items:center;gap:26px;background:#fff;border-radius:22px;padding:14px 30px;box-shadow:0 12px 40px rgba(0,0,0,.35)">
  <img src="../../logos/belen.png" style="height:92px"><div style="width:2px;height:70px;background:#d6dcec"></div><img src="../../logos/tp.png" style="height:92px"></div>
""", """
fadeIn('#scrim', B); inUp('#ti', B);
const st = F[0] + 1.9, step = (F[1] - .6 - st) / 4.4;
[0,1,2,3,4].forEach(i => inLeft('#tp' + i, st + i * step));
fadeOut('#ti,.tp', F[2] - .3, .4);
inUp('#qt', F[2]); inUp('#lg', F[2] + 2.0);
""", 'F[0]+1.5')

TPL = """<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="../base.css"></head>
<body>{html}
<script>const F={F};const D={D};const G0={G0};const TOTAL={TOTAL};const CAP={CAP};const CAPNAME={CAPNAME};const CHTICKS={CHTICKS};const B={B};</script>
<script src="../base.js"></script>
<script>{js}
globalLayer(); window.READY = true;</script></body></html>"""

meta = {}
for sc in TL['scenes']:
    sid = sc['id']; html, js, blur = S[sid]
    F = [round(f['t0'], 3) for f in sc['frases']]
    capname = CAPITULOS.get(sc['cap'], '')
    open(f'{OUT}/{sid}.html', 'w', encoding='utf-8').write(TPL.format(
        html=html, js=js, F=json.dumps(F), D=sc['dur'], G0=sc['start'], TOTAL=TOTAL, CAP=sc['cap'],
        CAPNAME=json.dumps(capname, ensure_ascii=False), CHTICKS=json.dumps(CHTICKS), B=('null' if blur is None else round(eval(blur, {'F': F}), 3))))
    bs = None if blur is None else eval(blur, {'F': F})
    meta[sid] = dict(blur_start=bs, dur=sc['dur'], F=F)
json.dump(meta, open('graficos/meta.json', 'w'), indent=1)
print('ok', len(meta))
