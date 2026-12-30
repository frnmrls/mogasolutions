/* Tarifa: buscar, marcar servicios, sumar con o sin IVA y pasarlos al formulario.
 * Los precios vienen escritos en la página desde sitio/tarifa.txt. */
(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const guarda = {
    lee(k) { try { return sessionStorage.getItem(k) || ''; } catch { return ''; } },
    pon(k, v) { try { sessionStorage.setItem(k, v); } catch { /* sin almacenamiento */ } },
  };
  const IVA = 1.21;
  const euros = (n) => {
    const v = Math.round(n * 100) / 100, [e, d] = v.toFixed(2).split('.');
    return e.replace(/\B(?=(\d{3})+$)/g, '.') + (d === '00' ? '' : ',' + d) + ' €';
  };
  /* Cada ficha es [nombre, pago único, al mes, desde, precio escrito] */
  function suma(fichas, iva) {
    const k = iva ? IVA : 1, u = fichas.reduce((s, f) => s + f[1], 0), m = fichas.reduce((s, f) => s + f[2], 0);
    const partes = [u && euros(u * k), m && `${euros(m * k)} al mes`].filter(Boolean);
    const horas = fichas.some((f) => f[4].includes('/hora'));
    const equipos = fichas.some((f) => f[4].includes('/equipo'));
    return {
      total: partes.length ? (fichas.some((f) => f[3]) ? 'desde ' : '') + partes.join(' y ') : horas ? 'por horas' : 'gratis',
      notas: [partes.length && horas && 'más las horas de servicio técnico', equipos && 'contando 4 equipos'].filter(Boolean).join(', '),
    };
  }

  /* ---------- Marcar y sumar ---------- */
  const casillas = $$('[data-t]'), barra = $('.tf-barra');
  if (barra) {
    const fichas = new Map(casillas.map((c) => [c.dataset.t, JSON.parse(c.dataset.v)]));
    /* Lo marcado en otra página se conserva aunque aquí no salga */
    const elegidos = new Map(JSON.parse(guarda.lee('tarifa') || '[]'));
    const ivas = $$('[data-iva]');
    const pinta = () => {
      const iva = ivas[0].checked, n = elegidos.size;
      casillas.forEach((c) => { c.checked = elegidos.has(c.dataset.t); });
      $$('[data-n]').forEach((b) => { b.textContent = euros(b.dataset.n * (iva ? IVA : 1)); });
      barra.hidden = !n;
      document.documentElement.classList.toggle('con-barra', !!n);
      if (n) {
        const s = suma([...elegidos.values()], iva), p = $('p', barra), b = document.createElement('b');
        b.textContent = s.total[0].toUpperCase() + s.total.slice(1);
        p.replaceChildren(b, ` ${n === 1 ? '1 servicio' : `${n} servicios`}, ${s.total === 'gratis' ? 'sin compromiso' : iva ? 'IVA incluido' : 'sin IVA'}${s.notas ? `, ${s.notas}` : ''}`);
        $('a', barra).href = `${barra.dataset.ir}#pide=${[...elegidos.keys()].join(',')}`;
      }
      guarda.pon('tarifa', JSON.stringify([...elegidos]));
    };
    casillas.forEach((c) => c.addEventListener('change', () => {
      if (c.checked) elegidos.set(c.dataset.t, fichas.get(c.dataset.t)); else elegidos.delete(c.dataset.t);
      pinta();
    }));
    ivas.forEach((i) => i.addEventListener('change', () => { ivas.forEach((x) => { x.checked = i.checked; }); guarda.pon('iva', i.checked ? '1' : ''); pinta(); }));
    $('.tf-quita', barra).addEventListener('click', () => { elegidos.clear(); pinta(); (casillas.find((c) => c.offsetParent) || casillas[0]).focus({ preventScroll: true }); });
    ivas.forEach((i) => { i.checked = !!guarda.lee('iva'); });
    pinta();
  }

  /* ---------- Buscar y filtrar ---------- */
  const busca = $('.tf-busca');
  if (busca) {
    const q = $('#tf-q'), radios = $$('[name=tf-grupo]'), grupos = $$('.tf-g'), nada = $('.tf-nada'), todo = $('.tf-todo');
    const llano = (t) => t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');
    /* Cómo lo llama la gente, y con qué palabra sale en la tarifa */
    const IGUAL = { hacker: 'hackeada', hackeo: 'hackeada', virus: 'hackeada', backup: 'copias', antivirus: 'equipos', email: 'correo', mail: 'correo', ecommerce: 'tienda', chatbot: 'asistente', bot: 'asistente', chat: 'asistente', landing: 'una pagina', app: 'aplicacion', movil: 'movil', ordenador: 'equipos', pc: 'equipos', router: 'wifi', telefono: 'centralita', nube: 'aws', cloud: 'aws', hosting: 'alojamiento', excel: 'panel', empleados: 'plantilla', estafa: 'phishing', reservas: 'citas', logo: 'logotipo', maps: 'ficha de google', posicionamiento: 'seo', factura: 'correo protegido' };
    const filas = grupos.flatMap((g) => $$('li', g).map((li) => ({ li, g, t: llano(`${$('.tf-x b', li).textContent} ${$('.tf-x span', li).textContent} ${g.dataset.g}`) })));
    busca.hidden = false;
    const filtra = () => {
      const txt = llano(q.value.trim()), sel = radios.find((r) => r.checked)?.value ?? '';
      const palabras = txt.split(/\s+/).filter((w) => w.length > 1 && !['de', 'la', 'el', 'mi', 'una', 'un', 'en', 'para', 'web'].includes(w) || txt === w);
      let n = 0;
      for (const f of filas) {
        const vale = txt ? palabras.every((w) => { const r = w.replace(/(es|s)$/, ''), hay = (x) => ` ${f.t}`.includes(` ${x}`); return hay(w) || (r.length > 3 && hay(r)) || (IGUAL[w] && hay(IGUAL[w])); }) : !sel || f.g.dataset.g === sel;
        f.li.hidden = !vale; n += vale;
      }
      grupos.forEach((g) => { g.hidden = !filas.some((f) => f.g === g && !f.li.hidden); });
      busca.classList.toggle('buscando', !!txt);
      nada.textContent = !txt ? '' : n ? `${n} ${n === 1 ? 'resultado' : 'resultados'}` : 'No sale nada con esas palabras. Cuéntanos qué necesitas y te decimos si podemos hacerlo.';
    };
    const elige = (v) => { const r = radios.find((x) => x.value === v); if (r) { r.checked = true; const f = r.closest('.opciones'); f.scrollLeft = r.parentElement.offsetLeft - f.offsetLeft - 20; } };
    const sube = () => { if (busca.getBoundingClientRect().top < 100) todo.scrollIntoView({ block: 'start', behavior: 'instant' }); };
    q.addEventListener('input', () => { filtra(); sube(); });
    radios.forEach((r) => r.addEventListener('change', () => { q.value = ''; filtra(); sube(); }));
    const ancla = () => {
      const h = decodeURIComponent(location.hash.slice(1)), g = grupos.find((x) => x.id === h || x.dataset.g === h);
      if (!g) return;
      elige(g.dataset.g); q.value = ''; filtra();
      (g.id === h ? g : todo).scrollIntoView({ behavior: 'instant' });
    };
    elige('webs'); filtra(); ancla();
    addEventListener('hashchange', ancla);
  }

  /* ---------- Contacto: lo que se ha marcado ---------- */
  const caja = $('.tf-pide'), json = $('#tarifa');
  if (caja && json) {
    const T = JSON.parse(json.textContent);
    const llega = () => {
      const m = location.hash.match(/^#pide=([\w,-]+)/);
      if (!m) { caja.hidden = true; caja.replaceChildren(); $('.sobra')?.classList.remove('sobra'); return; }
      const ids = [...new Set(m[1].split(','))].filter((x) => Object.hasOwn(T, x));
      const dibuja = () => {
        caja.hidden = !ids.length;
        const h = document.createElement('h2'), ul = document.createElement('ul'), p = document.createElement('p'), s = suma(ids.map((x) => T[x]), false);
        h.textContent = 'Lo que has elegido'; h.tabIndex = -1;
        ids.forEach((id) => {
          const f = T[id], li = document.createElement('li'), n = document.createElement('b'), pr = document.createElement('span'), x = document.createElement('button'), i = document.createElement('input');
          n.textContent = f[0]; pr.textContent = (f[3] ? 'desde ' : '') + f[4];
          x.type = 'button'; x.textContent = 'Quitar'; x.setAttribute('aria-label', `Quitar ${f[0]}`);
          x.addEventListener('click', () => { ids.splice(ids.indexOf(id), 1); dibuja(); ($('button', caja) || $('#mensaje')).focus(); });
          /* Oculta y marcada: así entra en el mensaje como cualquier otra opción */
          i.type = 'checkbox'; i.name = 'servicio'; i.checked = true; i.hidden = true; i.value = `${f[0]} (${pr.textContent})`;
          li.append(n, pr, x, i); ul.append(li);
        });
        p.textContent = `Total: ${s.total}${s.total === 'gratis' ? '' : ', sin IVA'}${s.notas ? `, ${s.notas}` : ''}.`;
        caja.replaceChildren(h, ul, p);
        $('.opciones').closest('fieldset').classList.toggle('sobra', !!ids.length);
      };
      dibuja();
    };
    llega();
    addEventListener('hashchange', llega);
  }
})();
