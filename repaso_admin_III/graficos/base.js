// Motor de animación determinista: todas las animaciones se crean pausadas y se buscan con seek(t).
const ANIMS = [];
const COUNTERS = [];
const _count = new WeakMap();
const EASE = 'cubic-bezier(.2,.8,.2,1)';
function $(s){ return typeof s === 'string' ? Array.from(document.querySelectorAll(s)) : [s]; }
function A(sel, kf, t0, d = 0.6, easing = EASE){
  $(sel).forEach(el => {
    const n = _count.get(el) || 0; _count.set(el, n + 1);
    const a = el.animate(kf, {delay: t0 * 1000, duration: d * 1000, fill: n === 0 ? 'both' : 'forwards', easing});
    a.pause(); ANIMS.push(a);
  });
}
const inUp   = (s, t, d = .6) => A(s, [{opacity: 0, transform: 'translateY(34px)'}, {opacity: 1, transform: 'translateY(0)'}], t, d);
const inLeft = (s, t, d = .6) => A(s, [{opacity: 0, transform: 'translateX(-50px)'}, {opacity: 1, transform: 'translateX(0)'}], t, d);
const pop    = (s, t, d = .55) => A(s, [{opacity: 0, transform: 'scale(.6)'}, {opacity: 1, transform: 'scale(1.06)', offset: .7}, {opacity: 1, transform: 'scale(1)'}], t, d);
const fadeIn = (s, t, d = .5) => A(s, [{opacity: 0}, {opacity: 1}], t, d, 'linear');
const fadeOut= (s, t, d = .45) => A(s, [{opacity: 1}, {opacity: 0}], t, d, 'linear');
const dim    = (s, t, to = .35, d = .5) => A(s, [{opacity: 1}, {opacity: to}], t, d, 'linear');
const growX  = (s, t, d = .9) => A(s, [{transform: 'scaleX(0)'}, {transform: 'scaleX(1)'}], t, d);
const growY  = (s, t, d = .9) => A(s, [{transform: 'scaleY(0)'}, {transform: 'scaleY(1)'}], t, d);
const hilite = (s, t, color = '#e07b24') => A(s, [{boxShadow: '0 0 0 0 rgba(0,0,0,0)'}, {boxShadow: `0 0 0 8px ${color}`}], t, .5);
function fmtCLP(v){ return '$' + Math.round(v).toLocaleString('de-DE'); }
function fmtUSD(v){ return 'USD ' + Math.round(v).toLocaleString('de-DE'); }
function counter(sel, t0, d, to, fmt = fmtCLP, from = 0){ $(sel).forEach(el => COUNTERS.push({el, t0, d, to, from, fmt})); }

// capa global: barra de progreso y etiqueta de capítulo
function globalLayer(){
  const p = document.createElement('div'); p.id = 'prog';
  p.innerHTML = '<div id="progfill"></div>' + (typeof CHTICKS !== 'undefined' ? CHTICKS : []).map(x => `<div class="tick" style="left:${x / TOTAL * 1920}px"></div>`).join('');
  document.body.appendChild(p);
  if (CAP > 0 && CAP < 6){
    const c = document.createElement('div'); c.id = 'captag';
    const col = ['', '#3d5aa8', '#e07b24', '#1f9d55', '#3d5aa8', '#e07b24'][CAP];
    c.innerHTML = `<span class="n" style="background:${col}">${CAP}</span>${CAPNAME}`;
    document.body.appendChild(c);
    A('#captag', [{opacity: 0, transform: 'translateX(-20px)'}, {opacity: 1, transform: 'none'}], window.CAPTAG_T || 0.2, .5);
    A('#captag', [{opacity: 1}, {opacity: 0}], D - 0.25, .2);
  }
}
function chapterCard(n, name, t0, t1){
  const col = ['', '#3d5aa8', '#e07b24', '#1f9d55', '#3d5aa8', '#e07b24'][n];
  const el = document.createElement('div'); el.className = 'chap'; el.id = 'chap';
  el.innerHTML = `<div class="box"><div class="big" style="background:${col}">${n}</div><div><div class="lbl">Capítulo ${n}</div><div class="nm">${name}</div></div></div>`;
  document.body.appendChild(el);
  A('#chap .box', [{opacity: 0, transform: 'scale(.85)'}, {opacity: 1, transform: 'scale(1)'}], t0, .6);
  A('#chap .box', [{opacity: 1, transform: 'scale(1)'}, {opacity: 0, transform: 'scale(1.05)'}], t1, .45);
  window.CAPTAG_T = t1 + .2;
}
window.seek = function(t){
  ANIMS.forEach(a => a.currentTime = t * 1000);
  COUNTERS.forEach(c => {
    const k = Math.max(0, Math.min(1, (t - c.t0) / c.d)); const e = 1 - Math.pow(1 - k, 3);
    c.el.textContent = c.fmt(c.from + (c.to - c.from) * e);
  });
  const pf = document.getElementById('progfill');
  if (pf) pf.style.width = ((G0 + t) / TOTAL * 1920) + 'px';
};
