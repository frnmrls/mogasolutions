/* Tarifa: buscar, marcar servicios, sumar y pasarlos al formulario.
 * Los precios vienen escritos en la página desde sitio/tarifa.txt. */
(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const guarda = {
    lee(k) { try { return sessionStorage.getItem(k) || ''; } catch { return ''; } },
    pon(k, v) { try { sessionStorage.setItem(k, v); } catch { /* sin almacenamiento */ } },
  };
  const euros = (n) => {
    const v = Math.round(n * 100) / 100, [e, d] = v.toFixed(2).split('.');
    return e.replace(/\B(?=(\d{3})+$)/g, '.') + (d === '00' ? '' : ',' + d) + ' €';
  };
  /* Cada opción de un servicio es [nombre, pago único, al mes, desde, precio escrito, nombre de la opción] */
  const titulo = (f) => f[0] + (f[5] ? `, ${f[5][0].toLowerCase()}${f[5].slice(1)}` : '');
  function suma(fichas) {
    const u = fichas.reduce((s, f) => s + f[1], 0), m = fichas.reduce((s, f) => s + f[2], 0);
    const escribe = (k) => [u && euros(u * k) + (m ? ' una vez' : ''), m && `${euros(m * k)} al mes`].filter(Boolean).join(' y ');
    const horas = fichas.some((f) => f[4].includes('/hora')), hay = u || m;
    return {
      total: hay ? (fichas.some((f) => f[3]) ? 'desde ' : '') + escribe(1) : horas ? 'por horas' : 'gratis',
      iva: hay ? `${escribe(1.21)} con IVA` : '',
      notas: [hay && horas && 'más las horas sueltas', fichas.some((f) => f[4].includes('/equipo')) && 'contando 4 ordenadores', fichas.some((f) => f[4].includes('por ordenador')) && 'contando 5 ordenadores'].filter(Boolean).join(', '),
    };
  }

  /* ---------- Marcar y sumar ---------- */
  const casillas = $$('input[data-t]'), barra = $('.tf-barra');
  if (barra) {
    const fichas = new Map(casillas.map((c) => [c.dataset.t, JSON.parse(c.closest('li').dataset.v)]));
    /* Lo marcado en otra página se conserva aunque aquí no salga: id → [opción, ficha] */
    let elegidos = new Map();
    try { elegidos = new Map(JSON.parse(guarda.lee('tarifa-4') || '[]')); } catch { /* datos de otra versión */ }
    const pinta = () => {
      const n = elegidos.size;
      casillas.forEach((c) => {
        const id = c.dataset.t; c.checked = elegidos.has(id);
        const r = c.checked && $(`[name="op-${id}"][value="${elegidos.get(id)[0]}"]`); if (r) r.checked = true;
      });
      barra.hidden = !n;
      document.documentElement.classList.toggle('con-barra', !!n);
      if (n) {
        const s = suma([...elegidos.values()].map((x) => x[1])), p = $('p', barra), b = document.createElement('b');
        b.textContent = s.total[0].toUpperCase() + s.total.slice(1);
        p.replaceChildren(b, ` ${[n === 1 ? '1 servicio' : `${n} servicios`, s.iva, s.notas].filter(Boolean).join(', ')}`);
        $('a', barra).href = `${barra.dataset.ir}#pide=${[...elegidos].map(([id, [k]]) => id + (+k ? `:${+k + 1}` : '')).join(',')}`;
      }
      guarda.pon('tarifa-4', JSON.stringify([...elegidos]));
    };
    casillas.forEach((c) => {
      const id = c.dataset.t, ops = $$(`[name="op-${id}"]`);
      const pon = () => { const k = +(ops.find((o) => o.checked)?.value || 0); elegidos.set(id, [k, fichas.get(id)[k]]); };
      c.addEventListener('change', () => { if (c.checked) pon(); else elegidos.delete(id); pinta(); });
      ops.forEach((o) => o.addEventListener('change', () => { pon(); pinta(); }));
    });
    $('.tf-quita', barra).addEventListener('click', () => { elegidos.clear(); pinta(); (casillas.find((c) => c.offsetParent) || casillas[0]).focus({ preventScroll: true }); });
    pinta();
  }

  /* ---------- Buscar y filtrar ---------- */
  const busca = $('.tf-busca');
  if (busca) {
    const q = $('#tf-q'), radios = $$('[name=tf-grupo]'), grupos = $$('.tf-g'), nada = $('.tf-nada'), todo = $('.tf-todo');
    const llano = (t) => t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, ' ').trim();
    /* Cómo lo llama la gente, y con qué palabra sale en la tarifa */
    const IGUAL = { firewall: 'escudo', cortafuegos: 'escudo', soc: 'alertas', vigilancia: 'alertas', monitorizacion: 'registro central', fuga: 'fugas', prevenir: 'prevencion', ransomware: 'equipos', sgsi: '27001', iso27001: '27001', iso42001: '42001', certificado: 'iso', certificacion: 'iso', certificar: 'iso', hacker: 'hackeada', hackeo: 'hackeada', hackeado: 'hackeada', virus: 'hackeada', malware: 'hackeada', backup: 'copias', antivirus: 'equipos', email: 'correo', mail: 'correo', ecommerce: 'tienda', chatbot: 'asistente', bot: 'asistente', chat: 'asistente', landing: 'una pagina', app: 'aplicacion', ordenador: 'ordenadores', pc: 'ordenadores', informatico: 'ordenadores', router: 'redes', wifi: 'redes', nube: 'aws', cloud: 'aws', excel: 'programa', crm: 'gestion de clientes', erp: 'programa', empleados: 'equipo', estafa: 'phishing', reserva: 'citas', logo: 'logotipo', maps: 'ficha', posicionamiento: 'seo', factura: 'correo protegido', hosting: 'dominio', alojamiento: 'dominio', velocidad: 'velocidad', rediseno: 'redisenada', cuota: 'cuotas', soporte: 'hora' };
    const mas = $$('.tf-mas', todo);
    const filas = grupos.flatMap((g) => $$('.tf-l>li', g).map((li) => ({ li, g, t: llano(`${$('.tf-x', li).textContent} ${$$('.tf-ops label', li).map((x) => x.textContent).join(' ')} ${$('dd', li).textContent} ${g.dataset.g}`) })));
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
      mas.forEach((d) => { const hay = !!$('.tf-l>li:not([hidden])', d); d.hidden = !hay; d.open = hay && (!!txt || !!$('[data-t]:checked', d)); });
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
    elige('web'); filtra(); ancla();
    addEventListener('hashchange', ancla);
  }

  /* ---------- Contacto: lo que se ha marcado ---------- */
  const caja = $('.tf-pide'), json = $('#tarifa');
  if (caja && json) {
    const T = JSON.parse(json.textContent);
    const llega = () => {
      const m = location.hash.match(/^#pide=([\w,:-]+)/);
      if (!m) { caja.hidden = true; caja.replaceChildren(); $('.sobra')?.classList.remove('sobra'); return; }
      const ids = [...new Set(m[1].split(','))].filter((x) => { const [id, k = 1] = x.split(':'); return Object.hasOwn(T, id) && T[id][k - 1]; });
      const de = (x) => { const [id, k = 1] = x.split(':'); return T[id][k - 1]; };
      const dibuja = () => {
        caja.hidden = !ids.length;
        const h = document.createElement('h2'), ul = document.createElement('ul'), p = document.createElement('p'), s = suma(ids.map(de));
        h.textContent = 'Lo que has elegido'; h.tabIndex = -1;
        ids.forEach((id) => {
          const f = de(id), li = document.createElement('li'), n = document.createElement('b'), pr = document.createElement('span'), x = document.createElement('button'), i = document.createElement('input');
          n.textContent = titulo(f); pr.textContent = (f[3] ? 'desde ' : '') + f[4].replace(' € y ', ' € una vez y ');
          x.type = 'button'; x.textContent = 'Quitar'; x.setAttribute('aria-label', `Quitar ${titulo(f)}`);
          x.addEventListener('click', () => { ids.splice(ids.indexOf(id), 1); dibuja(); ($('button', caja) || $('#mensaje')).focus(); });
          /* Oculta y marcada: así entra en el mensaje como cualquier otra opción */
          i.type = 'checkbox'; i.name = 'servicio'; i.checked = true; i.hidden = true; i.value = `${titulo(f)} (${pr.textContent})`;
          li.append(n, pr, x, i); ul.append(li);
        });
        p.textContent = `Total: ${s.total}${s.iva ? ` sin IVA (${s.iva})` : ''}${s.notas ? `, ${s.notas}` : ''}.`;
        caja.replaceChildren(h, ul, p);
        $('.opciones').closest('fieldset').classList.toggle('sobra', !!ids.length);
      };
      dibuja();
    };
    llega();
    addEventListener('hashchange', llega);
  }
})();
