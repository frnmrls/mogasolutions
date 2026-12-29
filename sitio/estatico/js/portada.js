/* ------------------------------------------------------------------
 * Portada. Un solo tablero con todo lo digital de un negocio y una
 * cámara que lo recorre con el scroll. El visitante elige el negocio
 * y le pone nombre; los textos salen de sitio/negocios.json.
 * ---------------------------------------------------------------- */
(() => {
  const viaje = document.querySelector('.viaje');
  if (!viaje) return;
  const $ = (s, r = viaje) => r.querySelector(s), $$ = (s, r = viaje) => [...r.querySelectorAll(s)];
  const limitar = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
  const suave = (t) => (t < 0.5 ? 4 * t ** 3 : 1 - (-2 * t + 2) ** 3 / 2);
  const NEG = JSON.parse(document.getElementById('negocios').textContent);
  const quieto = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const tablero = $('#tablero'), escena = $('.escena'), ini = $('.ini'), campo = $('#nombre-negocio');
  const paradas = $$('.parada'), textos = $$('[data-t]');

  /* ---------- Elegir negocio y nombre ---------- */
  let clave = viaje.dataset.n;
  function escribir() {
    const d = NEG[clave], nombre = campo.value.trim() || d.nombre;
    for (const t of textos) t.textContent = t.dataset.t === 'nombre' ? nombre : d[t.dataset.t];
  }
  function elegir(n) {
    clave = viaje.dataset.n = n;
    campo.placeholder = NEG[n].nombre;
    escribir();
  }
  for (const r of $$('input[name=negocio-demo]')) r.addEventListener('change', () => {
    const vieja = $('#foto > .f-a'), copia = vieja.cloneNode();
    copia.style.backgroundImage = getComputedStyle(vieja).backgroundImage;
    vieja.after(copia);
    elegir(r.value);
    requestAnimationFrame(() => requestAnimationFrame(() => copia.classList.add('sale')));
    setTimeout(() => copia.remove(), 600);
  });
  /* El nombre viaja al formulario de contacto sin pasar por la dirección */
  const guardar = () => { try { sessionStorage.setItem('negocio', campo.value.trim()); } catch { /* sin almacenamiento */ } };
  campo.addEventListener('input', () => { escribir(); guardar(); });
  elegir($('input[name=negocio-demo]:checked')?.value || clave);
  $('.elige').addEventListener('submit', (e) => {
    e.preventDefault();
    campo.blur();
    if (quieto) $('.paradas').scrollIntoView(); else irA(0);
  });
  addEventListener('load', () => setTimeout(() => Object.keys(NEG).forEach((n) => {
    if (n !== clave) new Image().src = `${$('.elige').dataset.img}${n}-a.webp`;
  }), 600));
  /* ---------- Recorrido ---------- */
  const PASOS = 7, COLA = 0.55, MUEVE = 0.56;
  const botones = $$('.ruta button');
  function irA(i) {
    const alto = viaje.offsetHeight - escena.clientHeight;
    scrollTo({ top: viaje.offsetTop + ((i + 0.9) / (PASOS + COLA)) * alto, behavior: 'smooth' });
  }
  botones.forEach((b, i) => b.addEventListener('click', () => irA(i)));
  if (quieto) return;

  /* ---------- Medidas ---------- */
  const ORDEN = ['web', 'tel', 'google', 'venta', 'chat', 'panel'];
  const pieza = Object.fromEntries(ORDEN.map((n) => [n, $(`[data-p=${n}]`)]));
  const hilos = $$('.hilos path');
  let camaras = [], H = 0;
  const caja = (el) => ({ x: el.offsetLeft, y: el.offsetTop, w: el.offsetWidth, h: el.offsetHeight });
  const encaja = (r, z) => ({ s: Math.min(z.w / r.w, z.h / r.h), x: r.x + r.w / 2, y: r.y + r.h / 2, cx: z.x + z.w / 2, cy: z.y + z.h / 2 });
  function medir() {
    const W = escena.clientWidth, movil = innerWidth <= 860, m = movil ? 22 : Math.max(40, W * 0.035);
    H = escena.clientHeight;
    const zona = (i) => {
      if (movil) { const y = paradas[i].offsetHeight + 104; return { x: m, y, w: W - m * 2, h: H - y - 58 }; }
      const x = Math.min(W * 0.27, 470) + W * 0.04 + m * 1.4;
      return { x, y: 48, w: W - x - m, h: H - 134 };
    };
    const web = caja(pieza.web), barra = $('.bar').offsetHeight, alto = web.h - barra;
    camaras = [{ s: Math.max(W / web.w, H / alto), x: web.w / 2, y: barra + alto / 2, cx: W / 2, cy: H / 2 }];
    ORDEN.forEach((n, i) => camaras.push(encaja(caja(pieza[n]), zona(i))));
    camaras.push(encaja({ x: -40, y: -60, w: tablero.offsetWidth + 40, h: tablero.offsetHeight + 60 }, zona(6)));
    for (const h of hilos) {
      const a = caja(pieza[h.dataset.de]), b = caja(pieza[h.dataset.a]);
      const ax = a.x + a.w / 2, ay = a.y + a.h / 2, bx = b.x + b.w / 2, by = b.y + b.h / 2, mx = (ax + bx) / 2, my = (ay + by) / 2;
      h.setAttribute('d', Math.abs(bx - ax) > Math.abs(by - ay) ? `M${ax} ${ay}C${mx} ${ay} ${mx} ${by} ${bx} ${by}` : `M${ax} ${ay}C${ax} ${my} ${bx} ${my} ${bx} ${by}`);
    }
  }

  /* ---------- Cámara ---------- */
  let x = -1, previo = 0, pendiente = false;
  function pintar(v) {
    const k = Math.min(Math.floor(v), PASOS - 1), f = suave(limitar((v - k) / MUEVE)), a = camaras[k], b = camaras[k + 1];
    const mezcla = (n) => a[n] + (b[n] - a[n]) * f;
    const vuelo = k && k < PASOS - 1 ? 1 - 0.2 * Math.sin(Math.PI * f) : 1;
    const s = Math.exp(Math.log(a.s) + Math.log(b.s / a.s) * f) * vuelo;
    tablero.style.transform = `translate(${(mezcla('cx') - mezcla('x') * s).toFixed(2)}px,${(mezcla('cy') - mezcla('y') * s).toFixed(2)}px) scale(${s.toFixed(5)})`;
    escena.style.setProperty('--t', limitar(v / MUEVE).toFixed(4));
    for (let i = 1; i < PASOS; i++) tablero.style.setProperty(`--e${i}`, limitar((v - i - 0.18) / 0.66).toFixed(3));
    const on = v < 0.4 ? -1 : Math.min(Math.floor(v - 0.36), PASOS - 1);
    paradas.forEach((p, i) => p.classList.toggle('on', i === on));
    ini.classList.toggle('fuera', v > 0.3);
    botones.forEach((b, i) => { b.style.setProperty('--k', limitar((v - i - 0.3) / 0.7).toFixed(2)); if (i === on) b.setAttribute('aria-current', 'step'); else b.removeAttribute('aria-current'); });
    if (on >= 0) escena.style.setProperty('--ap', `${paradas[on].offsetHeight + 104}px`);
  }
  function cuadro(ms) {
    pendiente = false;
    const r = viaje.getBoundingClientRect(), meta = limitar(-r.top / (r.height - H)) * (PASOS + COLA);
    const k = 1 - Math.exp(-Math.min(ms - previo, 60) / 95);
    previo = ms;
    x = x < 0 || Math.abs(meta - x) < 0.0006 ? meta : x + (meta - x) * k;
    pintar(x);
    tablero.style.willChange = x === meta ? '' : 'transform';
    if (x !== meta) pedir();
  }
  function pedir() { if (!pendiente) { pendiente = true; requestAnimationFrame(cuadro); } }
  const rehacer = () => { medir(); x = -1; pedir(); };
  addEventListener('scroll', pedir, { passive: true });
  addEventListener('resize', rehacer);
  document.fonts.ready.then(rehacer);
  rehacer();
})();

/* ---------- La foto que acompaña a cada problema ---------- */
(() => {
  const fotos = [...document.querySelectorAll('.pasa .fotos i')], filas = [...document.querySelectorAll('.pasa li')];
  if (!fotos.length) return;
  const caja = fotos[0].parentElement;
  new IntersectionObserver((es, o) => { if (es.some((e) => e.isIntersecting)) { caja.classList.add('cerca'); o.disconnect(); } }, { rootMargin: '1200px' }).observe(caja);
  const pon = (i) => fotos.forEach((f, j) => f.classList.toggle('on', j === i % fotos.length));
  const mira = () => {
    const linea = innerHeight * (innerWidth <= 860 ? 0.68 : 0.5);
    let mejor = 0, d = Infinity;
    filas.forEach((l, i) => { const b = l.getBoundingClientRect(), e = Math.abs(b.top + b.height / 2 - linea); if (e < d) { d = e; mejor = i; } });
    pon(mejor);
  };
  filas.forEach((l, i) => l.addEventListener('pointerenter', () => pon(i)));
  addEventListener('scroll', mira, { passive: true });
  mira();
})();
