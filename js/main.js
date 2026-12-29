/* ------------------------------------------------------------------
 * Datos de contacto: es lo único que hay que rellenar antes de publicar.
 *   email     'hola@…'
 *   whatsapp  número con prefijo y sin espacios, por ejemplo '34600000000'
 * ---------------------------------------------------------------- */
const CONTACTO = { email: '', whatsapp: '' };

(() => {
  const { RGB, TOTAL, trazo, mezcla, encajar, dibujar } = window.Piezas;
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const acotar = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
  const suave = (t) => (t < 0.5 ? 4 * t * t * t : 1 - (-2 * t + 2) ** 3 / 2);
  const css = (c) => `rgb(${c.join(',')})`;
  const quieto = matchMedia('(prefers-reduced-motion: reduce)');
  const NS = 'http://www.w3.org/2000/svg';

  $$('[data-dibujo]').forEach((e) => { e.innerHTML = dibujar(e.dataset.dibujo); });

  /* ---------- Escenario: MOGA se desmonta y se convierte en cada servicio ---------- */
  const viaje = $('.viaje');
  const escena = $('.escena');
  const lienzo = $('.lienzo');
  const portada = $('.portada');
  const servicios = $$('.servicio');
  const saltos = $$('.saltos a');
  const pasos = [
    { figura: 'palabra', fondo: RGB.p, el: portada },
    ...servicios.map((el) => ({ figura: el.dataset.figura, fondo: RGB[el.dataset.fondo], el })),
  ];

  const crearTrazos = (svg) => Array.from({ length: TOTAL }, () => svg.appendChild(document.createElementNS(NS, 'path')));
  const trazos = crearTrazos(lienzo);
  let poses = [];

  const hueco = (el, base) => {
    const a = el.getBoundingClientRect(), b = base.getBoundingClientRect();
    return { x: a.left - b.left, y: a.top - b.top, w: a.width, h: a.height };
  };
  const palabraPara = (h) => (h.w / h.h < 2.6 ? 'palabra2' : 'palabra');

  function pintar(nodos, de, a, t, fondo, extra) {
    for (let i = 0; i < TOTAL; i++) {
      const p = de[i], q = a[i];
      // Cada pieza sale un poco después que la anterior.
      const u = suave(acotar(t * 1.45 - (i / TOTAL) * 0.45));
      const m = (x, y) => x + (y - x) * u;
      const w = m(p.w, q.w), h = m(p.h, q.h);
      const salto = Math.sin(u * Math.PI);
      let x = m(p.x, q.x), y = m(p.y, q.y) - salto * (i % 3) * 26;
      const giro = m(p.g, q.g) + salto * (i % 2 ? 50 : -50);
      if (extra) { x += extra[i].x; y += extra[i].y; }
      const c = mezcla(p.c === 'g' ? fondo : RGB[p.c], q.c === 'g' ? fondo : RGB[q.c], u);
      nodos[i].setAttribute('d', trazo(x, y, w, h, p.r.map((r, j) => m(r, q.r[j]))));
      nodos[i].setAttribute('transform', `rotate(${giro.toFixed(2)} ${(x + w / 2).toFixed(1)} ${(y + h / 2).toFixed(1)})`);
      nodos[i].style.fill = css(c);
    }
  }

  // Posición de partida, fuera de la pantalla, para que el logotipo se monte solo.
  const dispersar = (pose, w, h) => pose.map((p, i) => ({
    ...p, x: ((i * 37) % 100) / 100 * w - p.w / 2, y: i % 2 ? -p.h - 80 : h + 60, g: (i % 2 ? 1 : -1) * 120,
  }));

  let actual = 0, meta = 0, entrada = quieto.matches ? 1 : 0, inicio = 0;
  let fuera = [], altoVista = innerHeight;
  const raton = { x: -9999, y: -9999, fuerza: 0 };
  const empuje = Array.from({ length: TOTAL }, () => ({ x: 0, y: 0 }));

  function medir() {
    altoVista = escena.offsetHeight;
    const hp = hueco($('.hueco-palabra'), escena), hf = hueco($('.hueco-figura'), escena);
    poses = pasos.map((p, i) => (i ? encajar(p.figura, hf) : encajar(palabraPara(hp), hp, true)));
    fuera = dispersar(poses[0], escena.offsetWidth, altoVista);
    medirCierre();
  }

  const tramo = () => (viaje.offsetHeight - altoVista) / (pasos.length - 1 + 0.4);
  const avance = () => acotar(-viaje.getBoundingClientRect().top / tramo(), 0, pasos.length - 1);

  let visible = -1;
  function mostrar(i) {
    if (i === visible) return;
    visible = i;
    pasos.forEach((p, j) => {
      p.el.classList.toggle('activo', i === j);
      p.el.inert = i !== j;
    });
    saltos.forEach((a, j) => (j === i - 1 ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current')));
    escena.classList.toggle('en-portada', i === 0);
    escena.style.setProperty('--texto', pasos[i].el.dataset.fondo === 'b' || pasos[i].el.dataset.fondo === 'k' ? '#fff' : '#17121a');
  }

  function empujar() {
    let vivo = false;
    const cerca = actual < 0.3 && entrada === 1 && !quieto.matches;
    for (let i = 0; i < TOTAL; i++) {
      const p = poses[0][i], e = empuje[i];
      let tx = 0, ty = 0;
      if (cerca) {
        const dx = p.x + p.w / 2 - raton.x, dy = p.y + p.h / 2 - raton.y;
        const d = Math.hypot(dx, dy) || 1, f = Math.max(0, 1 - d / 260) * 26;
        tx = (dx / d) * f; ty = (dy / d) * f;
      }
      e.x += (tx - e.x) * 0.12; e.y += (ty - e.y) * 0.12;
      if (Math.abs(tx - e.x) + Math.abs(ty - e.y) > 0.1) vivo = true;
    }
    return vivo;
  }

  function fotograma(ahora) {
    pendiente = false;
    let seguir = false;

    if (entrada < 1) {
      inicio = inicio || ahora;
      entrada = acotar((ahora - inicio) / 1100);
      seguir = true;
    }
    meta = avance();
    if (quieto.matches) actual = Math.round(meta);
    else {
      actual += (meta - actual) * 0.16;
      if (Math.abs(meta - actual) > 0.0008) seguir = true; else actual = meta;
    }

    const caja = viaje.getBoundingClientRect();
    if (caja.bottom > 0) {
      if (empujar()) seguir = true;
      const i = Math.min(Math.floor(actual), pasos.length - 2);
      // La figura se queda quieta la primera mitad del tramo y cambia en la segunda.
      const t = acotar((actual - i - 0.42) / 0.58);
      const fondo = mezcla(pasos[i].fondo, pasos[i + 1].fondo, acotar((t - 0.25) * 2));
      escena.style.setProperty('--fondo', css(fondo));
      if (entrada < 1) pintar(trazos, fuera, poses[0], entrada, RGB.p);
      else pintar(trazos, poses[i], poses[i + 1], t, fondo, empuje);
      mostrar(t > 0.5 ? i + 1 : i);
    }
    escanear();
    if (cerrar()) seguir = true;
    vestirMenu();
    if (seguir) pedir();
  }

  let pendiente = false;
  function pedir() { if (!pendiente) { pendiente = true; requestAnimationFrame(fotograma); } }

  function irA(i) {
    const y = viaje.getBoundingClientRect().top + scrollY + tramo() * i + 2;
    scrollTo({ top: y, behavior: quieto.matches || Math.abs(y - scrollY) > innerHeight * 2.5 ? 'instant' : 'smooth' });
  }
  saltos.forEach((a, j) => a.addEventListener('click', (e) => { e.preventDefault(); irA(j + 1); }));
  $$('[data-ir-servicios]').forEach((a) => a.addEventListener('click', (e) => { e.preventDefault(); irA(1); }));

  escena.addEventListener('pointermove', (e) => {
    if (e.pointerType !== 'mouse') return;
    const b = escena.getBoundingClientRect();
    raton.x = e.clientX - b.left; raton.y = e.clientY - b.top;
    if (actual < 0.3) pedir();
  });
  escena.addEventListener('pointerleave', () => { raton.x = raton.y = -9999; pedir(); });

  /* ---------- Escáner de seguridad ---------- */
  const zona = $('.escaner');
  const maqueta = $('.maqueta');
  const fallos = $$('.rayos .fallo');
  const cuenta = $('.cuenta');
  let vistos = -1;
  function escanear() {
    const b = zona.getBoundingClientRect();
    if (b.bottom < 0 || b.top > innerHeight) return;
    const s = acotar((-b.top + innerHeight * 0.15) / (b.height - innerHeight * 1.1));
    maqueta.style.setProperty('--s', (s * 100).toFixed(2) + '%');
    const k = fallos.filter((_, i) => s * fallos.length > i + 0.6).length;
    if (k === vistos) return;
    vistos = k;
    cuenta.textContent = k === 0 ? 'Analizando…' : k === 1 ? '1 fallo encontrado' : `${k} fallos encontrados`;
  }

  /* ---------- Cierre: las piezas vuelven a formar el nombre ---------- */
  const cierre = $('.cierre'), lienzoFin = $('.cierre svg');
  const trazosFin = crearTrazos(lienzoFin);
  let poseFin = [], fueraFin = [], fin = 0;
  function medirCierre() {
    const b = { x: 0, y: 0, w: lienzoFin.clientWidth, h: lienzoFin.clientHeight };
    poseFin = encajar(palabraPara(b), b, true);
    fueraFin = poseFin.map((p, i) => ({ ...p, x: ((i * 53) % 100) / 100 * b.w - p.w / 2, y: -b.h * (0.4 + (i % 4) * 0.3), g: (i % 2 ? 1 : -1) * 90 }));
  }
  function cerrar() {
    const b = lienzoFin.getBoundingClientRect();
    if (b.top > innerHeight * 1.5) return false;
    const queda = document.documentElement.scrollHeight - innerHeight - scrollY;
    const objetivo = quieto.matches ? 1 : acotar(1 - queda / (innerHeight * 0.7));
    fin += (objetivo - fin) * (quieto.matches ? 1 : 0.16);
    if (Math.abs(objetivo - fin) < 0.001) fin = objetivo;
    pintar(trazosFin, fueraFin, poseFin, fin, RGB.p);
    return fin !== objetivo;
  }

  /* ---------- El menú toma el color de la sección que tiene debajo ---------- */
  const menu = $('.menu');
  const terrenos = $$('[data-terreno]');
  function vestirMenu() {
    let bajo = escena;
    for (const t of terrenos) if (t.getBoundingClientRect().top <= 36) bajo = t;
    const e = getComputedStyle(bajo);
    menu.style.setProperty('--fondo', e.getPropertyValue('--fondo'));
    menu.style.setProperty('--texto', e.getPropertyValue('--texto'));
  }

  /* ---------- Formulario ---------- */
  const form = $('#formulario');
  const mensaje = $('#mensaje');
  const aviso = $('#aviso');
  const lista = (v) => (v.length < 2 ? v.join('') : v.slice(0, -1).join(', ') + ' y ' + v.at(-1));
  let tocado = false;

  function redactar() {
    if (tocado) return;
    const d = new FormData(form);
    const pide = d.getAll('servicio'), nombre = d.get('nombre').trim(), negocio = d.get('negocio').trim();
    mensaje.value = `Hola, ${nombre ? `soy ${nombre}` : 'os escribo desde la web'}${negocio ? `, de ${negocio}` : ''}. ` +
      (pide.length ? `Me interesa: ${lista(pide)}.` : 'Quiero contaros un proyecto.');
  }
  form.addEventListener('input', (e) => { if (e.target === mensaje) tocado = mensaje.value.trim() !== ''; redactar(); });
  form.addEventListener('submit', (e) => e.preventDefault());

  const correo = $('#por-correo'), whats = $('#por-whatsapp'), copiar = $('#copiar');
  correo.hidden = !CONTACTO.email;
  whats.hidden = !CONTACTO.whatsapp;
  if (!CONTACTO.email && !CONTACTO.whatsapp) aviso.textContent = 'Vista previa: falta añadir el correo y el WhatsApp de MOGA.';
  correo.addEventListener('click', () => {
    location.href = `mailto:${CONTACTO.email}?subject=${encodeURIComponent('Consulta desde la web')}&body=${encodeURIComponent(mensaje.value)}`;
  });
  whats.addEventListener('click', () => {
    open(`https://wa.me/${CONTACTO.whatsapp}?text=${encodeURIComponent(mensaje.value)}`, '_blank', 'noopener');
  });
  copiar.addEventListener('click', async () => {
    try { await navigator.clipboard.writeText(mensaje.value); aviso.textContent = 'Mensaje copiado.'; }
    catch { mensaje.focus(); mensaje.select(); aviso.textContent = 'Mensaje seleccionado: cópialo con Ctrl+C o ⌘C.'; }
  });

  // «Pedir esto» deja marcado el servicio en el formulario.
  $$('[data-pedir]').forEach((a) => a.addEventListener('click', () => {
    const c = $$('input[name=servicio]', form).find((x) => x.value === a.dataset.pedir);
    if (c) { c.checked = true; redactar(); }
  }));

  redactar();
  document.documentElement.classList.add('listo');
  medir();
  pedir();
  addEventListener('scroll', pedir, { passive: true });
  new ResizeObserver(() => { medir(); pedir(); }).observe(escena);
  new ResizeObserver(() => { medirCierre(); pedir(); }).observe(lienzoFin);
  document.fonts?.ready.then(() => { medir(); pedir(); });
})();
