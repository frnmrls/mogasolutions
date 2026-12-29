/* ------------------------------------------------------------------
 * Datos de contacto: es lo único que hay que rellenar antes de publicar.
 *   email     'hola@…'
 *   whatsapp  número con prefijo y sin espacios, por ejemplo '34600000000'
 * ---------------------------------------------------------------- */
const CONTACTO = { email: '', whatsapp: '' };

const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const limitar = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const raiz = document.documentElement;
const quieto = matchMedia('(prefers-reduced-motion: reduce)').matches;

/* ---------- Recorrido ---------- */
const paradas = $$('[data-parada]');
const botones = $$('.ascensor a');
const final = $('.final');
const hojas = $('.hojas');
let edificio = null, estacion = 0, entrada = quieto ? 1 : 0, inicio = 0, ultimo = 0, antes = '';

// Cada parada está «en su sitio» cuando su centro coincide con el de la pantalla.
function leer() {
  const medio = innerHeight / 2;
  const ultima = paradas.length - 1;
  if (hojas.getBoundingClientRect().top < innerHeight * 0.05) return ultima;
  let previo = null;
  for (let i = 0; i < ultima; i++) {
    const b = paradas[i].getBoundingClientRect(), c = b.top + b.height / 2;
    if (c >= medio) {
      if (!previo) return 0;
      const u = (medio - previo.c) / (c - previo.c);
      // Se detiene un momento en cada planta antes de seguir bajando.
      return i - 1 + limitar((u - 0.18) / 0.64);
    }
    previo = { c };
  }
  return ultima - 1;
}

let actual = -1;
function marcar() {
  const n = Math.round(estacion);
  if (n === actual) return;
  actual = n;
  raiz.classList.toggle('oscuro', estacion > 7.5);
  const planta = Math.min(n, 8);
  botones.forEach((b, i) => (i === planta && n < 10 ? b.setAttribute('aria-current', 'true') : b.removeAttribute('aria-current')));
}

function cuadro(ms) {
  requestAnimationFrame(cuadro);
  metodo();
  raiz.classList.toggle('dentro', hojas.getBoundingClientRect().top > innerHeight * 0.75);
  if (!edificio || document.hidden) return;
  const h = hojas.getBoundingClientRect();
  if (h.top <= 0 && h.bottom >= innerHeight) return; // tapado: no se dibuja
  inicio = inicio || ms;
  if (entrada < 1) entrada = limitar((ms - inicio) / 1700);
  const meta = leer();
  if (quieto) estacion = Math.round(meta);
  else if (Math.abs(meta - estacion) > 2.5) estacion = meta;
  else estacion += (meta - estacion) * (1 - Math.exp(-(ms - ultimo) / 140)); // igual de rápido a 30 que a 120 fps
  ultimo = ms;
  marcar();
  const c = edificio.pintar(estacion, quieto ? 1.2 : (ms - inicio) / 1000, 1 - (1 - entrada) ** 3);
  if (c.arriba + c.abajo !== antes) {
    antes = c.arriba + c.abajo;
    raiz.style.setProperty('--arriba', c.arriba);
    raiz.style.setProperty('--abajo', c.abajo);
  }
}

/* ---------- Método: la casa se dibuja mientras la página avanza en horizontal ---------- */
const zona = $('.metodo'), pista = $('.pista'), pasos = $$('.paso');
function metodo() {
  if (quieto) return;
  const b = zona.getBoundingClientRect();
  if (b.top > innerHeight || b.bottom < 0) return;
  const p = limitar(-b.top / (b.height - innerHeight));
  pista.style.transform = `translate3d(${-p * (pista.scrollWidth - innerWidth)}px,0,0)`;
  for (const s of pasos) {
    const c = s.getBoundingClientRect();
    s.style.setProperty('--d', limitar((innerWidth * 0.95 - c.left) / (innerWidth * 0.42)).toFixed(3));
  }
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

// Los enlaces a una planta la dejan centrada en la pantalla.
$$('a[href^="#"]').forEach((a) => {
  const s = $(a.getAttribute('href'));
  if (!s?.matches('.planta')) return;
  a.addEventListener('click', (e) => { e.preventDefault(); s.scrollIntoView({ block: 'center', behavior: quieto ? 'instant' : 'smooth' }); });
});

/* ---------- Arranque ---------- */
const canvas = $('#edificio');
import('./edificio.js').then(({ crearEdificio }) => {
  edificio = crearEdificio(canvas);
  const medir = () => edificio.medir(canvas.clientWidth, canvas.clientHeight);
  new ResizeObserver(medir).observe(canvas);
  medir();
  estacion = leer();
  raiz.classList.add('con-edificio');
}).catch((e) => { console.error('No se pudo cargar el 3D:', e); });
if (!quieto) raiz.classList.add('mueve');
requestAnimationFrame(cuadro);
