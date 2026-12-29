/* ------------------------------------------------------------------
 * MOGA Solutions. Sin dependencias.
 * El correo y el WhatsApp llegan desde sitio/config.py en <body data-*>.
 * ---------------------------------------------------------------- */
(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const limitar = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
  const quieto = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const raiz = document.documentElement;

  /* ---------- Cabecera ---------- */
  const cab = $('.cab'), abre = $('.abre');
  let ultimo = scrollY;
  function cabecera() {
    const y = scrollY;
    cab.classList.toggle('baja', y > innerHeight * 0.7);
    if (Math.abs(y - ultimo) > 6) {
      cab.classList.toggle('oculta', y > ultimo && y > 160 && !cab.contains(document.activeElement));
      ultimo = y;
    }
  }
  abre.addEventListener('click', () => {
    const si = raiz.classList.toggle('menu');
    abre.setAttribute('aria-expanded', si);
    abre.textContent = si ? 'Cerrar' : 'Menú';
  });
  addEventListener('keydown', (e) => { if (e.key === 'Escape' && raiz.classList.contains('menu')) { abre.click(); abre.focus(); } });

  /* ---------- Pantallas de ejemplo ----------
   * Cada .mock lee --q de 0 a 1. Los elementos con --e aparecen al llegar a su valor. */
  const mocks = new Map($$('.mock').map((m) => [m, {
    ev: $$('[style*="--e:"]', m).map((el) => ({ el, e: +el.style.getPropertyValue('--e'), r: +el.style.getPropertyValue('--r') || 9 })),
  }]));
  function avanza(m, q) {
    m.style.setProperty('--q', q.toFixed(4));
    for (const { el, e, r } of mocks.get(m).ev) { el.classList.toggle('ya', q >= e); el.classList.toggle('hecho', q >= r); }
  }

  /* ---------- Scroll ---------- */
  const hero = $('.hero'), frase = $('.frase'), palabras = $$('.frase span');
  const tramos = $$('.tramo').map((el) => {
    const t = { el, fam: $('.fam', el), li: $$('.fam-l li', el), mk: $$('.mock', el), q: 0, i: -1, mano: -1 };
    t.li.forEach((li, i) => {
      li.addEventListener('pointerenter', (e) => { if (e.pointerType === 'mouse') { t.mano = i; pedir(); } });
      li.addEventListener('pointerleave', () => { t.mano = -1; pedir(); });
      li.addEventListener('focusin', () => { t.mano = i; pedir(); });
      li.addEventListener('focusout', () => { t.mano = -1; pedir(); });
    });
    return t;
  });
  const pasos = $$('.metodo li'), gigante = $('.gigante'), suben = $$('.persona img');
  let hq = 0, previo = 0, pendiente = false;

  function cuadro(ms) {
    pendiente = false;
    const H = innerHeight, k = 1 - Math.exp(-Math.min(ms - previo, 60) / 90);
    previo = ms;
    let sigue = false;
    const hacia = (v, meta) => { const n = v + (meta - v) * k; if (Math.abs(meta - n) < 0.0006) return meta; sigue = true; return n; };

    if (hero) {
      const p = hero.getBoundingClientRect();
      if (p.bottom > -H) { hq = hacia(hq, limitar(-p.top / (p.height - H))); hero.style.setProperty('--q', hq.toFixed(4)); }
    }
    if (frase) {
      const f = frase.getBoundingClientRect(), luz = limitar((H * 0.82 - f.top) / (f.height * 0.8)) * palabras.length;
      palabras.forEach((w, i) => w.style.setProperty('--l', limitar(luz - i).toFixed(2)));
    }
    tramos.forEach((t, j) => {
      const b = t.el.getBoundingClientRect();
      if (b.top > H * 1.2 || b.bottom < -H * 0.2) return;
      const n = t.li.length, fin = j < tramos.length - 1 ? 2 * H : H;
      t.q = hacia(t.q, limitar(-b.top / (b.height - fin)));
      const x = Math.min(t.q * n, n - 0.0001), auto = Math.floor(x), i = t.mano < 0 ? auto : t.mano;
      if (i !== t.i) {
        t.i = i;
        t.li.forEach((li, a) => li.classList.toggle('on', a === i));
        t.mk.forEach((m, a) => m.classList.toggle('on', a === i));
      }
      avanza(t.mk[i], i === auto ? limitar(0.12 + (x - auto) * 1.25) : 1);
      const sig = tramos[j + 1]?.el.getBoundingClientRect().top ?? 9e9;
      t.fam.style.setProperty('--s', limitar(1 - sig / H).toFixed(3));
    });
    for (const li of pasos) {
      const b = li.getBoundingClientRect();
      li.style.setProperty('--c', limitar(1.25 - Math.abs(b.top + b.height / 2 - H * 0.52) / (H * 0.3)).toFixed(3));
    }
    for (const im of suben) { const b = im.parentElement.getBoundingClientRect(); im.style.setProperty('--v', limitar((H - b.top) / H).toFixed(3)); }
    const g = gigante.getBoundingClientRect();
    if (g.top < H) gigante.style.setProperty('--g', limitar((H - g.top) / (g.height * 1.15)).toFixed(3));
    if (sigue) pedir();
  }
  function pedir() { if (!pendiente) { pendiente = true; requestAnimationFrame(cuadro); } }
  addEventListener('scroll', cabecera, { passive: true });
  cabecera();

  const solos = $$('.mock[data-solo]');
  if (!quieto) {
    raiz.classList.add('mueve');
    addEventListener('scroll', pedir, { passive: true });
    addEventListener('resize', pedir);
    pedir();
    /* En las páginas de servicio la pantalla se reproduce sola al verse */
    const ver = new IntersectionObserver((es) => es.forEach(({ target, isIntersecting }) => {
      if (!isIntersecting) return;
      ver.unobserve(target);
      const t0 = performance.now(), dura = 6500;
      (function paso(t) { const q = limitar((t - t0) / dura); if (target.dataset.mano) return; avanza(target, q); if (q < 1) requestAnimationFrame(paso); })(t0);
    }), { threshold: 0.35 });
    solos.forEach((m) => { avanza(m, 0); ver.observe(m); });
  } else {
    mocks.forEach((_, m) => avanza(m, 1));
    tramos.forEach((t) => { t.li[0].classList.add('on'); t.mk[0].classList.add('on'); });
  }

  /* ---------- Pantallas que se pueden tocar ---------- */
  const wp = $('#wp-t')?.closest('.mock[data-solo]');
  if (wp) {
    for (const k of ['t', 'x', 'b']) $(`#wp-${k}`, wp).addEventListener('input', (e) => { $(`#wp-v${k}`, wp).textContent = e.target.value; });
    $$('.wp-col button', wp).forEach((b) => b.addEventListener('click', () => {
      $$('.wp-col button', wp).forEach((x) => x.classList.toggle('on', x === b));
      $('.wp-ver', wp).style.setProperty('--c1', b.style.getPropertyValue('--c1'));
    }));
  }
  const RESPUESTAS = [
    ['Sí, si lo pides hoy antes de las 14:00. A la península tarda dos días laborables. A Baleares y Canarias, algo más.', 'Fuente: condiciones de envío'],
    ['A partir de 24 piezas hay tarifa para hostelería, y eso lo cierra Inés, del taller. Le paso esta conversación. ¿Me dejas un teléfono?', 'Pasa a una persona'],
    ['Vaya. Si llegó así, te enviamos otra. Mándame una foto y el número de pedido y abro la incidencia ahora mismo.', 'Fuente: política de roturas'],
  ];
  const ia = $('.mock[data-solo] #ia-c');
  if (ia) ia.parentElement.addEventListener('click', (e) => {
    const b = e.target.closest('[data-ia]');
    if (!b) return;
    const di = (c, txt, fuente) => {
      const p = document.createElement('p'); p.className = c; p.textContent = txt;
      if (fuente) { const u = document.createElement('u'); u.textContent = fuente; p.append(u); }
      ia.append(p); ia.scrollTop = ia.scrollHeight;
    };
    const [txt, fuente] = RESPUESTAS[b.dataset.ia];
    di('yo', b.textContent); b.remove();
    setTimeout(() => di('moga', txt, fuente), quieto ? 0 : 650);
  });

  /* ---------- Formulario ---------- */
  const form = $('#formulario');
  if (!form) return;
  const { correo, whatsapp } = document.body.dataset;
  const mensaje = $('#mensaje'), aviso = $('#aviso');
  const lista = (v) => (v.length < 2 ? v.join('') : v.slice(0, -1).join(', ') + ' y ' + v.at(-1));
  let tocado = false;
  function redactar() {
    if (tocado) return;
    const d = new FormData(form), pide = d.getAll('servicio'), nombre = d.get('nombre').trim(), negocio = d.get('negocio').trim();
    mensaje.value = `Hola, Francisco. ${nombre ? `Soy ${nombre}${negocio ? `, de ${negocio}` : ''}` : 'Te escribo desde la web'}. ${pide.length ? `Me interesa: ${lista(pide)}.` : 'Quiero contarte un proyecto.'}`;
  }
  form.addEventListener('input', (e) => { if (e.target === mensaje) tocado = mensaje.value.trim() !== ''; redactar(); });
  form.addEventListener('submit', (e) => e.preventDefault());
  $('#por-correo').hidden = !correo;
  $('#por-whatsapp').hidden = !whatsapp;
  if (!correo && !whatsapp) aviso.textContent = 'Vista previa: falta añadir el correo y el WhatsApp de MOGA.';
  $('#por-correo').addEventListener('click', () => { location.href = `mailto:${correo}?subject=${encodeURIComponent('Consulta desde la web')}&body=${encodeURIComponent(mensaje.value)}`; });
  $('#por-whatsapp').addEventListener('click', () => open(`https://wa.me/${whatsapp}?text=${encodeURIComponent(mensaje.value)}`, '_blank', 'noopener'));
  $('#copiar').addEventListener('click', async () => {
    try { await navigator.clipboard.writeText(mensaje.value); aviso.textContent = 'Mensaje copiado.'; }
    catch { mensaje.focus(); mensaje.select(); aviso.textContent = 'Mensaje seleccionado: cópialo con Ctrl+C o ⌘C.'; }
  });
  function marcar() {
    const c = $(`input[data-s="${CSS.escape(location.hash.slice(1))}"]`, form);
    if (c) { c.checked = true; redactar(); }
  }
  addEventListener('hashchange', marcar);
  redactar(); marcar();
})();
