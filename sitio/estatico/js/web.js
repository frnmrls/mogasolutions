/* ------------------------------------------------------------------
 * MOGA Solutions. Sin dependencias.
 * Los datos de contacto y la clave del formulario salen de sitio/config.py.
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
    cab.classList.toggle('baja', y > ($('.viaje') ? innerHeight * 0.7 : 40));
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
  const pasos = $$('.metodo li'), gigante = $('.gigante'), suben = $$('.persona img');
  let pendiente = false;

  function cuadro() {
    pendiente = false;
    const H = innerHeight;
    for (const li of pasos) {
      const b = li.getBoundingClientRect();
      li.style.setProperty('--c', limitar(1.25 - Math.abs(b.top + b.height / 2 - H * 0.52) / (H * 0.3)).toFixed(3));
    }
    for (const im of suben) { const b = im.parentElement.getBoundingClientRect(); im.style.setProperty('--v', limitar((H - b.top) / H).toFixed(3)); }
    const g = gigante.getBoundingClientRect();
    if (g.top < H) gigante.style.setProperty('--g', limitar((H - g.top) / (g.height * 1.15)).toFixed(3));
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

  /* ---------- Formulario ----------
   * Dos pasos. Se envía a Web3Forms si hay clave en sitio/config.py; si no,
   * enseña el mensaje para copiarlo y dice que no se ha enviado. */
  const form = $('#formulario');
  if (!form) return;
  const clave = form.elements.access_key?.value, aviso = $('#aviso'), hecho = $('.hecho', form), ps = $$('.paso', form), marcha = $$('.marcha li', form);
  const enviar = $('button[type=submit]', form);
  form.classList.add('por-pasos');
  function ir(n, foco = true) {
    ps.forEach((p, i) => { p.hidden = i !== n; });
    marcha.forEach((l, i) => l.classList.toggle('on', i <= n));
    aviso.textContent = '';
    if (foco && ps[n]) $('h2', ps[n]).focus({ preventScroll: true });
    if (foco) form.scrollIntoView({ block: 'start', behavior: quieto ? 'auto' : 'smooth' });
  }
  const error = (id, txt) => {
    $(`#e-${id}`).textContent = txt;
    $(`#${id}`).toggleAttribute('aria-invalid', !!txt);
    if (txt) $(`#${id}`).setAttribute('aria-invalid', 'true');
    return !txt;
  };
  const marcados = () => $$('input[name=servicio]:checked', form).map((c) => c.value);
  const vale1 = () => error('mensaje', $('#mensaje').value.trim() || marcados().length ? '' : 'Marca algo o escribe una línea para saber por dónde empezar.');
  function vale2() {
    const n = error('nombre', $('#nombre').value.trim() ? '' : 'Dinos cómo te llamas.');
    const c = error('correo', /^\S+@\S+\.\S{2,}$/.test($('#correo').value.trim()) ? '' : 'Revisa el correo: lo necesitamos para contestarte.');
    const a = error('acepto', $('#acepto').checked ? '' : 'Marca la casilla para que podamos usar tus datos y contestarte.');
    return n && c && a;
  }
  $('#seguir').addEventListener('click', () => { if (vale1()) ir(1); else $('#mensaje').focus(); });
  $('#volver').addEventListener('click', () => ir(0));
  form.addEventListener('input', (e) => { const x = $(`#e-${e.target.id}`); if (e.target.id && x?.textContent) error(e.target.id, ''); });
  function acabar(titulo, texto, copia) {
    ps.forEach((p) => { p.hidden = true; });
    $('.marcha', form).hidden = true;
    aviso.textContent = '';
    hecho.hidden = false;
    $('h2', hecho).textContent = titulo;
    $('p', hecho).textContent = texto;
    $('pre', hecho).textContent = copia;
    $('pre', hecho).hidden = $('#copiar').hidden = !copia;
    $('h2', hecho).focus({ preventScroll: true });
    form.scrollIntoView({ block: 'start', behavior: quieto ? 'auto' : 'smooth' });
  }
  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    if (!ps[0].hidden) { if (vale1()) ir(1); return; }
    if (!vale2()) { $('[aria-invalid=true]', form).focus(); return; }
    const d = new FormData(form), v = (k) => (d.get(k) || '').trim(), pide = marcados().join(', ');
    const texto = [`Nombre: ${v('name')}`, v('negocio') && `Negocio: ${v('negocio')}`, `Correo: ${v('email')}`, v('telefono') && `Teléfono: ${v('telefono')}`, pide && `Necesita: ${pide}`, v('message') && `\n${v('message')}`].filter(Boolean).join('\n');
    if (!clave) { acabar('Tu mensaje está listo', 'Esto es una vista previa y no se ha enviado nada: falta activar el buzón de MOGA. Así es como llegaría.', texto); return; }
    const datos = Object.fromEntries([...d].filter(([k]) => k !== 'servicio'));
    datos.servicios = pide || 'Sin marcar';
    datos.message ||= '(sin texto)';
    enviar.disabled = true;
    aviso.textContent = 'Enviando…';
    try {
      const r = await fetch('https://api.web3forms.com/submit', { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(datos) });
      if (!r.ok) throw new Error(r.status);
      acabar('Recibido. Gracias.', `Te contestamos a ${v('email')} con preguntas concretas o con una propuesta de día para hablar.`, '');
    } catch {
      acabar('No se ha podido enviar', 'Ha fallado la conexión. Copia el mensaje para no perderlo y vuelve a intentarlo en un rato.', texto);
    }
    enviar.disabled = false;
  });
  $('#copiar').addEventListener('click', async () => {
    try { await navigator.clipboard.writeText($('pre', hecho).textContent); aviso.textContent = 'Mensaje copiado.'; }
    catch { getSelection().selectAllChildren($('pre', hecho)); aviso.textContent = 'Mensaje seleccionado: cópialo con Ctrl+C o ⌘C.'; }
  });
  function marcar() {
    const c = location.hash.length > 1 && $$('input[data-s]', form).find((x) => x.dataset.s.split(' ').includes(decodeURIComponent(location.hash.slice(1))));
    if (c) c.checked = true;
  }
  addEventListener('hashchange', marcar);
  try { $('#negocio').value = sessionStorage.getItem('negocio') || ''; } catch { /* sin almacenamiento */ }
  ir(0, false); marcar();
})();
