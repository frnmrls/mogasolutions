// Crea las imágenes para compartir (1200 × 630) y los iconos. Uso: node sitio/imagenes.js, después de generar la web.
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const aqui = __dirname, e = path.join(aqui, 'estatico');
const b64 = (f) => fs.readFileSync(path.join(e, f)).toString('base64');
const letra = b64('fonts/mona-sans-latin-wdth-normal.woff2'), foto = b64('img/francisco-860.webp');
(async () => {
  const n = await chromium.launch(), p = await n.newPage({ viewport: { width: 1200, height: 630 } });
  const hechas = new Set();
  for (const x of JSON.parse(fs.readFileSync(path.join(aqui, '.paginas.json')))) {
    if (hechas.has(x.og)) continue;
    hechas.add(x.og);
    const titulo = x.titulo.replace(/\s*\|\s*MOGA.*$/, '').replace(/[<&]/g, (c) => `&#${c.charCodeAt(0)};`);
    await p.setContent(`<style>@font-face{font-family:M;src:url(data:font/woff2;base64,${letra});font-weight:200 900;font-stretch:75% 125%}
      *{margin:0;box-sizing:border-box}body{width:1200px;height:630px;overflow:hidden;background:#ff5a1f;color:#2b0713;font-family:M;position:relative}
      img{position:absolute;right:-60px;bottom:-250px;height:830px}b{position:absolute;left:60px;top:50px;font-size:44px;font-weight:900;font-stretch:125%;letter-spacing:-.05em}
      h1{position:absolute;left:60px;bottom:54px;width:640px;font-size:76px;line-height:.98;font-weight:800;font-stretch:112%;letter-spacing:-.05em;text-wrap:balance}</style>
      <img src="data:image/webp;base64,${foto}"><b>MOGA</b><h1>${titulo}</h1>`);
    await p.evaluate(async () => { await document.fonts.ready; await document.querySelector('img').decode(); const h = document.querySelector('h1'); let s = 76; while ((h.offsetHeight > 400 || h.scrollWidth > 640) && s > 40) h.style.fontSize = --s + 'px'; });
    await p.screenshot({ path: path.join(e, 'og', x.og + '.jpg'), type: 'jpeg', quality: 82 });
  }
  const svg = fs.readFileSync(path.join(e, 'favicon.svg'), 'utf8').replace(/ rx="14"/, '');
  for (const s of [180, 512]) { await p.setViewportSize({ width: s, height: s }); await p.setContent(`<style>*{margin:0}svg{display:block;width:100vw}</style>${svg}`); await p.screenshot({ path: path.join(e, `icono-${s}.png`) }); }
  await n.close();
})();
