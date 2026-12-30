// Crea las imágenes para compartir (1200 × 630) y los iconos.
// Uso: python3 sitio/generar.py --vista /tmp/vista && node sitio/imagenes.js /tmp/vista, y generar otra vez.
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const { pathToFileURL } = require('url');
const e = path.join(__dirname, 'estatico'), vista = process.argv[2];
const letra = fs.readFileSync(path.join(e, 'fonts/mona-sans-latin-wdth-normal.woff2')).toString('base64');
(async () => {
  const n = await chromium.launch(), p = await n.newPage({ viewport: { width: 1200, height: 630 }, reducedMotion: 'reduce' });
  const hechas = new Set();
  for (const x of JSON.parse(fs.readFileSync(path.join(__dirname, '.paginas.json')))) {
    if (hechas.has(x.og)) continue;
    hechas.add(x.og);
    const titulo = x.titulo.replace(/\s*\|\s*MOGA.*$/, '');
    /* Servicios y portada: su propia pantalla. El resto: solo el titular. */
    const con = x.ruta === '' ? '.' : /^servicios\/./.test(x.ruta) ? x.ruta : null;
    if (con === '.') {
      await p.goto(pathToFileURL(path.join(vista, 'index.html')).href);
      await p.addStyleTag({ content: '.cab nav,.cab .boton,.elige{display:none!important}.cab{padding:36px 56px!important}.logo{font-size:42px!important}.ini{padding:0 56px 48px!important;justify-content:flex-end}.ini p{display:none}.ini h1{max-width:none!important;font-size:112px!important}.viaje{--velo:linear-gradient(#04150fb3,#04150f33 45%,#04150fcc)!important}' });
    } else if (con) {
      await p.goto(pathToFileURL(path.join(vista, con, 'index.html')).href);
      await p.addStyleTag({ content: `.cab,.s-hero nav,.s-hero .migas,.s-hero .lead,.s-hero .acc,.s-hero .nota-ej,.s-hero .desde{display:none!important}
        .s-hero{height:630px!important;min-height:0!important;padding:0 56px!important;display:grid!important;grid-template-columns:600px 1fr!important;gap:50px!important;align-items:center!important}
        .s-hero h1{font-size:70px!important;line-height:.98!important;margin:60px 0 0!important}.s-hero .mock{height:540px!important}
        .s-hero::before{content:"MOGA";position:absolute;left:56px;top:46px;font-size:42px;font-weight:900;font-stretch:125%;letter-spacing:-.05em;line-height:1}` });
      await p.evaluate((t) => { document.querySelector('.s-hero h1').textContent = t; }, titulo);
    } else if (/^trabajos\/./.test(x.ruta)) {
      const k = x.ruta.split('/')[1], t = JSON.parse(fs.readFileSync(path.join(__dirname, 'trabajos.json')))[k];
      const foto = fs.readFileSync(path.join(e, `img/trabajos/${k}.webp`)).toString('base64');
      await p.setContent(`<style>@font-face{font-family:M;src:url(data:font/woff2;base64,${letra});font-weight:200 900;font-stretch:75% 125%}
        *{margin:0;box-sizing:border-box}body{width:1200px;height:630px;overflow:hidden;background:${t.fondo};color:${t.luz};font-family:M;position:relative}
        b{position:absolute;left:56px;top:46px;font-size:42px;font-weight:900;font-stretch:125%;letter-spacing:-.05em;line-height:1}
        img{position:absolute;left:500px;top:110px;width:900px;border-radius:14px;box-shadow:0 30px 70px -20px #000a}
        h1{position:absolute;left:56px;bottom:50px;width:410px;font-size:92px;line-height:.95;font-weight:850;font-stretch:110%;letter-spacing:-.05em}</style><b>MOGA</b><img src="data:image/webp;base64,${foto}"><h1></h1>`);
      await p.evaluate((n) => { document.querySelector('h1').textContent = n; return document.querySelector('img').decode(); }, t.nombre);
    } else {
      await p.setContent(`<style>@font-face{font-family:M;src:url(data:font/woff2;base64,${letra});font-weight:200 900;font-stretch:75% 125%}
        *{margin:0;box-sizing:border-box}body{width:1200px;height:630px;overflow:hidden;background:#ff5a1f;color:#2b0713;font-family:M;position:relative}
        b{position:absolute;left:56px;top:46px;font-size:42px;font-weight:900;font-stretch:125%;letter-spacing:-.05em;line-height:1}
        h1{position:absolute;left:56px;bottom:50px;width:1080px;font-size:132px;line-height:.93;font-weight:850;font-stretch:110%;letter-spacing:-.055em;text-wrap:balance}</style><b>MOGA</b><h1></h1>`);
      await p.evaluate((t) => { document.querySelector('h1').textContent = t; }, titulo);
    }
    await p.evaluate(async () => { await document.fonts.ready; const h = document.querySelector('h1'); let s = parseFloat(getComputedStyle(h).fontSize); while ((h.offsetHeight > 430 || h.scrollWidth > h.clientWidth + 1) && s > 36) h.style.setProperty('font-size', --s + 'px', 'important'); });
    await p.waitForTimeout(150);
    await p.screenshot({ path: path.join(e, 'og', x.og + '.jpg'), type: 'jpeg', quality: 84 });
  }
  const svg = fs.readFileSync(path.join(e, 'favicon.svg'), 'utf8').replace(/ rx="14"/, '');
  for (const s of [180, 512]) { await p.setViewportSize({ width: s, height: s }); await p.setContent(`<style>*{margin:0}svg{display:block;width:100vw}</style>${svg}`); await p.screenshot({ path: path.join(e, `icono-${s}.png`) }); }
  await n.close();
})();
