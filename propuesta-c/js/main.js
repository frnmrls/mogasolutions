/* ------------------------------------------------------------------
 * Datos de contacto: es lo único que hay que rellenar antes de publicar.
 *   email     'hola@…'
 *   whatsapp  número con prefijo y sin espacios, por ejemplo '34600000000'
 * ---------------------------------------------------------------- */
const CONTACTO = { email: '', whatsapp: '' };

(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const limitar = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
  const quieto = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- Scroll ----------
   * Cada zona recibe variables CSS de 0 a 1 y la hoja de estilos decide qué mover:
   *   --q  avance dentro del tramo fijo    --s  cuánto la ha tapado el siguiente panel  */
  const portada = $('.portada'), frase = $('.frase'), palabras = $$('.frase span');
  const tramos = $$('.tramo').map((el) => ({ el, panel: $('.panel-s', el), q: 0 }));
  const pasos = $$('.metodo li'), gigante = $('.gigante');
  const eventos = $$('[style*="--e:"]').map((el) => ({ el, e: +el.style.getPropertyValue('--e'), r: +el.style.getPropertyValue('--r') || 9, t: tramos.find((x) => x.el.contains(el)) }));
  let hq = 0;

  let previo = 0, pendiente = false;
  function cuadro(ms) {
    pendiente = false;
    const H = innerHeight, k = 1 - Math.exp(-Math.min(ms - previo, 60) / 90);
    previo = ms;
    let sigue = false;
    const hacia = (v, meta) => { const n = v + (meta - v) * k; if (Math.abs(meta - n) < 0.0006) return meta; sigue = true; return n; };

    const p = portada.getBoundingClientRect();
    if (p.bottom > -H) { hq = hacia(hq, limitar(-p.top / (p.height - H))); portada.style.setProperty('--q', hq.toFixed(4)); }

    const f = frase.getBoundingClientRect(), luz = limitar((H * 0.82 - f.top) / (f.height * 0.8)) * palabras.length;
    palabras.forEach((w, i) => w.style.setProperty('--l', limitar(luz - i).toFixed(2)));

    tramos.forEach((t, i) => {
      const b = t.el.getBoundingClientRect();
      if (b.top > H * 1.2 || b.bottom < -H * 0.2) return;
      t.q = hacia(t.q, limitar((H * 0.35 - b.top) / (b.height - H * 0.75)));
      t.panel.style.setProperty('--q', t.q.toFixed(4));
      const sig = tramos[i + 1]?.el.getBoundingClientRect().top ?? 9e9;
      t.panel.style.setProperty('--s', limitar(1 - sig / H).toFixed(3));
    });
    for (const { el, e, r, t } of eventos) { el.classList.toggle('ya', t.q >= e); el.classList.toggle('hecho', t.q >= r); }

    for (const li of pasos) {
      const b = li.getBoundingClientRect();
      li.style.setProperty('--c', limitar(1.25 - Math.abs(b.top + b.height / 2 - H * 0.52) / (H * 0.3)).toFixed(3));
    }
    const g = gigante.getBoundingClientRect();
    if (g.top < H) gigante.style.setProperty('--q', limitar((H - g.top) / (g.height * 1.15)).toFixed(3));
    if (sigue) pedir();
  }
  function pedir() { if (!pendiente) { pendiente = true; requestAnimationFrame(cuadro); } }

  if (!quieto) {
    document.documentElement.classList.add('mueve');
    addEventListener('scroll', pedir, { passive: true });
    addEventListener('resize', pedir);
    pedir();
  } else {
    eventos.forEach(({ el }) => el.classList.add('ya', 'hecho'));
  }

  /* ---------- Formulario ---------- */
  const form = $('#formulario'), mensaje = $('#mensaje'), aviso = $('#aviso');
  const lista = (v) => (v.length < 2 ? v.join('') : v.slice(0, -1).join(', ') + ' y ' + v.at(-1));
  let tocado = false;
  function redactar() {
    if (tocado) return;
    const d = new FormData(form), pide = d.getAll('servicio'), nombre = d.get('nombre').trim();
    mensaje.value = `Hola, ${nombre ? `soy ${nombre}` : 'os escribo desde la web'}. ${pide.length ? `Me interesa: ${lista(pide)}.` : 'Quiero contaros un proyecto.'}`;
  }
  form.addEventListener('input', (e) => { if (e.target === mensaje) tocado = mensaje.value.trim() !== ''; redactar(); });
  form.addEventListener('submit', (e) => e.preventDefault());
  $('#por-correo').hidden = !CONTACTO.email;
  $('#por-whatsapp').hidden = !CONTACTO.whatsapp;
  if (!CONTACTO.email && !CONTACTO.whatsapp) aviso.textContent = 'Vista previa: falta añadir el correo y el WhatsApp de MOGA.';
  $('#por-correo').addEventListener('click', () => { location.href = `mailto:${CONTACTO.email}?subject=${encodeURIComponent('Consulta desde la web')}&body=${encodeURIComponent(mensaje.value)}`; });
  $('#por-whatsapp').addEventListener('click', () => open(`https://wa.me/${CONTACTO.whatsapp}?text=${encodeURIComponent(mensaje.value)}`, '_blank', 'noopener'));
  $('#copiar').addEventListener('click', async () => {
    try { await navigator.clipboard.writeText(mensaje.value); aviso.textContent = 'Mensaje copiado.'; }
    catch { mensaje.focus(); mensaje.select(); aviso.textContent = 'Mensaje seleccionado: cópialo con Ctrl+C o ⌘C.'; }
  });
  $$('[data-pedir]').forEach((a) => a.addEventListener('click', () => {
    const c = $$('input[name=servicio]', form).find((x) => x.value === a.dataset.pedir);
    if (c) { c.checked = true; redactar(); }
  }));
  redactar();
})();
