/*
 * Las 14 piezas de MOGA.
 *
 * Todo el dibujo de la web sale de una sola primitiva: una caja con cuatro
 * esquinas redondeables. Con ella se hacen círculos, arcos, píldoras y cuadrados,
 * y por eso cualquier figura puede convertirse en cualquier otra.
 *
 * Pieza:  [x, y, ancho, alto, radio, color, giro]
 *   radio  número, o [sup-izq, sup-der, inf-der, inf-izq]
 *   color  k tinta · b azul · r rojo · p rosa · y amarillo · w blanco · g fondo
 *   giro   grados, respecto al centro de la pieza
 * El orden de la lista es el orden de pintado (la última queda encima).
 */
window.Piezas = (() => {
  const COLOR = { k: '#17121a', b: '#1f55ff', r: '#ff4f2b', p: '#ffbfd6', y: '#ffcf33', w: '#ffffff' };
  const TOTAL = 14;
  const arco = (r) => [r, r, 0, 0];

  // Letras sueltas, para poder colocarlas en una fila o en dos.
  const M = (x, y) => [
    [x, y, 57, 100, arco(28.5), 'r'], [x + 53, y, 57, 100, arco(28.5), 'r'],
    [x + 20, y + 36, 17, 64, arco(8.5), 'g'], [x + 73, y + 36, 17, 64, arco(8.5), 'g']];
  const O = (x, y) => [[x, y, 100, 100, 50, 'b'], [x + 30, y + 30, 40, 40, 20, 'g']];
  const G = (x, y) => [
    [x, y, 100, 100, 50, 'k'], [x + 30, y + 30, 40, 40, 20, 'g'],
    [x + 52, y + 30, 52, 20, 0, 'g'], [x + 52, y + 50, 44, 20, 0, 'k']];
  const A = (x, y) => [
    [x, y, 100, 100, arco(50), 'y'], [x + 32, y + 30, 36, 24, arco(18), 'g'], [x + 32, y + 72, 36, 28, 0, 'g']];

  const FIGURAS = {
    palabra: { w: 482, h: 100, p: [...M(0, 0), ...O(120, 0), ...G(230, 0), ...A(340, 0), [450, 68, 32, 32, 16, 'r']] },
    palabra2: { w: 252, h: 210, p: [...M(0, 0), ...O(120, 0), ...G(5, 110), ...A(115, 110), [224, 182, 28, 28, 14, 'r']] },

    web: { w: 200, h: 170, p: [
      [0, 0, 200, 170, 10, 'w'], [0, 0, 200, 24, [10, 10, 0, 0], 'p'],
      [9, 8, 8, 8, 4, 'r'], [21, 8, 8, 8, 4, 'y'],
      [112, 38, 74, 74, 37, 'y'], [112, 75, 74, 37, [0, 0, 37, 37], 'r'],
      [14, 42, 84, 13, 2, 'k'], [14, 60, 62, 13, 2, 'k'], [14, 86, 46, 18, 9, 'b'],
      [14, 126, 52, 30, 4, 'p'], [74, 126, 52, 30, 4, 'b'], [134, 126, 52, 30, 4, 'p'],
      [40, 7, 148, 10, 5, 'w'], [50, 94, 26, 26, [0, 13, 13, 13], 'k', 8]] },

    tienda: { w: 200, h: 190, p: [
      [14, 60, 172, 122, 0, 'w'],
      [10, 36, 36, 46, [4, 0, 18, 18], 'r'], [46, 36, 36, 46, [0, 0, 18, 18], 'p'], [82, 36, 36, 46, [0, 0, 18, 18], 'r'],
      [118, 36, 36, 46, [0, 0, 18, 18], 'p'], [154, 36, 36, 46, [0, 4, 18, 18], 'r'],
      [44, 0, 112, 28, 6, 'k'], [120, 100, 48, 80, arco(24), 'b'], [128, 142, 8, 8, 4, 'y'],
      [30, 98, 74, 56, 4, 'p'], [38, 126, 26, 28, 13, 'r'], [72, 112, 22, 42, arco(11), 'b'],
      [2, 180, 196, 10, 2, 'k'], [92, 6, 16, 16, 8, 'y']] },

    landing: { w: 200, h: 200, p: [
      [0, 20, 180, 180, 90, 'k'], [20, 40, 140, 140, 70, 'w'], [40, 60, 100, 100, 50, 'b'],
      [60, 80, 60, 60, 30, 'p'], [76, 96, 28, 28, 14, 'y'],
      [76, 96, 28, 28, 14, 'y'], [76, 96, 28, 28, 14, 'y'], [76, 96, 28, 28, 14, 'y'],
      [76, 96, 28, 28, 14, 'y'], [76, 96, 28, 28, 14, 'y'],
      [77, 60, 126, 9, 4.5, 'k', -45],
      [164.4, 29.4, 36, 11, [2, 8, 2, 8], 'y', -45], [151.6, 16.6, 36, 11, [8, 2, 8, 2], 'p', -45],
      [83, 103, 14, 14, 7, 'k']] },

    saas: { w: 210, h: 166, p: [
      [0, 0, 210, 166, 12, 'k'], [0, 0, 44, 166, [12, 0, 0, 12], 'b'],
      [10, 14, 24, 24, 12, 'y'], [10, 54, 24, 8, 4, 'w'], [10, 70, 24, 8, 4, 'w'],
      [58, 14, 64, 40, 6, 'w'], [132, 14, 64, 40, 6, 'p'],
      [58, 112, 20, 40, arco(6), 'y'], [84, 96, 20, 56, arco(6), 'y'], [110, 104, 20, 48, arco(6), 'y'],
      [136, 82, 20, 70, arco(6), 'y'], [162, 68, 34, 84, arco(17), 'r'],
      [66, 24, 34, 8, 4, 'k'], [140, 24, 24, 8, 4, 'k']] },

    medida: { w: 214, h: 214, p: [
      [0, 0, 98, 98, 6, 'r'], [100, 0, 98, 98, 6, 'b'], [0, 100, 98, 98, 6, 'y'],
      [86, 34, 32, 32, 16, 'r'], [34, 84, 32, 32, 16, 'y'], [84, 134, 32, 32, 16, 'g'],
      [116, 116, 98, 98, 6, 'k'], [100, 150, 32, 32, 16, 'k'], [149, 101, 32, 32, 16, 'g'],
      [133, 84, 32, 32, 16, 'b'],
      [38, 36, 22, 22, 11, 'p'], [138, 36, 22, 22, 11, 'p'], [38, 142, 22, 22, 11, 'p'], [156, 156, 22, 22, 11, 'p']] },

    seguridad: { w: 164, h: 204, p: [
      [30, 0, 104, 120, arco(52), 'w'], [54, 24, 56, 98, arco(28), 'g'],
      [0, 90, 164, 114, 16, 'y'], [14, 104, 10, 60, 5, 'w'],
      [64, 114, 36, 36, 18, 'k'], [75, 138, 14, 38, 7, 'k'],
      [144, 100, 9, 9, 4.5, 'r'], [144, 185, 9, 9, 4.5, 'r'], [14, 185, 9, 9, 4.5, 'r'],
      [64, 114, 36, 36, 18, 'k'], [64, 114, 36, 36, 18, 'k'], [75, 138, 14, 38, 7, 'k'],
      [75, 138, 14, 38, 7, 'k'], [75, 125, 14, 14, 7, 'p']] },

    transformacion: { w: 220, h: 200, p: [
      [6, 40, 96, 126, 3, 'r', -14], [12, 40, 96, 126, 3, 'p', -7], [18, 42, 96, 126, 3, 'w'],
      [30, 60, 60, 9, 2, 'k'], [30, 78, 44, 9, 2, 'k'], [30, 96, 54, 9, 2, 'k'],
      [102, 0, 112, 200, 18, 'k'], [110, 20, 96, 156, 4, 'b'],
      [120, 32, 34, 34, 8, 'y'], [162, 32, 34, 34, 8, 'w'], [120, 74, 34, 34, 17, 'r'], [162, 74, 34, 34, 8, 'p'],
      [120, 122, 76, 42, 8, 'w'], [142, 7, 32, 6, 3, 'w']] },

    tecnico: { w: 210, h: 190, p: [
      [90, 138, 30, 40, 0, 'k'], [52, 174, 106, 14, arco(7), 'k'],
      [0, 10, 210, 134, 12, 'k'], [10, 20, 190, 108, 4, 'p'],
      [62, 52, 16, 24, 8, 'k'], [118, 52, 16, 24, 8, 'k'], [76, 88, 44, 22, [0, 0, 22, 22], 'k'],
      [138, 10, 84, 28, 14, 'y', 38], [168, 12, 24, 24, 3, 'w', 38],
      [149, 5, 5, 5, 2.5, 'k'], [205, 40, 5, 5, 2.5, 'k'],
      [86, 100, 24, 10, [5, 5, 12, 12], 'r'], [174, 21, 5, 5, 2.5, 'k'], [101, 133, 8, 6, 3, 'r']] },

    // Dibujos pequeños del método
    hablar: { w: 200, h: 160, p: [
      [0, 0, 130, 86, [26, 26, 26, 0], 'k'], [64, 66, 136, 90, [26, 26, 0, 26], 'w'],
      [24, 26, 82, 10, 5, 'p'], [24, 46, 50, 10, 5, 'p'],
      [98, 104, 16, 16, 8, 'r'], [124, 104, 16, 16, 8, 'r'], [150, 104, 16, 16, 8, 'r']] },
    propuesta: { w: 150, h: 180, p: [
      [14, 10, 136, 170, 4, 'k'], [0, 0, 136, 170, 4, 'w'],
      [18, 20, 70, 14, 2, 'k'], [18, 50, 100, 8, 2, 'p'], [18, 66, 100, 8, 2, 'p'], [18, 82, 64, 8, 2, 'p'],
      [18, 112, 46, 38, 4, 'y'], [84, 108, 40, 40, 20, 'r']] },
    construir: { w: 200, h: 180, p: [
      [0, 120, 96, 60, 4, 'k'], [104, 120, 96, 60, 4, 'r'], [30, 56, 60, 60, arco(30), 'b'],
      [98, 56, 74, 60, 4, 'w'], [122, 0, 44, 44, 4, 'k', 14]] },
    publicar: { w: 220, h: 116, p: [[0, 0, 220, 116, 58, 'k'], [112, 8, 100, 100, 50, 'y'], [30, 50, 48, 16, 8, 'w']] },
  };

  // Normaliza: siempre 14 piezas y siempre cuatro radios.
  for (const f of Object.values(FIGURAS)) {
    f.n = f.p.length;
    while (f.p.length < TOTAL) f.p.push([f.w / 2, f.h / 2, 0, 0, 0, 'k']);
    f.p = f.p.map(([x, y, w, h, r, c, g = 0]) => ({ x, y, w, h, r: Array.isArray(r) ? r : [r, r, r, r], c, g }));
  }

  const n = (v) => Math.round(v * 100) / 100;

  function trazo(x, y, w, h, [a, b, c, d]) {
    w = Math.max(w, 0); h = Math.max(h, 0);
    // Igual que CSS: si dos radios no caben en un lado, se reducen todos.
    const k = Math.min(1, w / (a + b || 1), w / (c + d || 1), h / (a + d || 1), h / (b + c || 1));
    a *= k; b *= k; c *= k; d *= k;
    const e = (r, ex, ey) => `A${n(r)} ${n(r)} 0 0 1 ${n(ex)} ${n(ey)}`;
    return `M${n(x + a)} ${n(y)}H${n(x + w - b)}${e(b, x + w, y + b)}V${n(y + h - c)}${e(c, x + w - c, y + h)}` +
      `H${n(x + d)}${e(d, x, y + h - d)}V${n(y + a)}${e(a, x + a, y)}Z`;
  }

  const rgb = (hex) => [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16));
  const RGB = Object.fromEntries(Object.entries(COLOR).map(([k, v]) => [k, rgb(v)]));
  const mezcla = (a, b, t) => a.map((v, i) => Math.round(v + (b[i] - v) * t));

  /** Coloca una figura centrada (o alineada a la izquierda) dentro de un hueco en píxeles. */
  function encajar(nombre, hueco, izquierda) {
    const f = FIGURAS[nombre];
    const s = Math.min(hueco.w / f.w, hueco.h / f.h);
    const ox = hueco.x + (izquierda ? 0 : (hueco.w - f.w * s) / 2);
    const oy = hueco.y + (hueco.h - f.h * s) / 2;
    return f.p.map((p) => ({ x: ox + p.x * s, y: oy + p.y * s, w: p.w * s, h: p.h * s, r: p.r.map((v) => v * s), c: p.c, g: p.g }));
  }

  /** SVG estático, para los dibujos que no se transforman. */
  function dibujar(nombre) {
    const f = FIGURAS[nombre];
    return `<svg viewBox="-12 -12 ${f.w + 24} ${f.h + 24}" aria-hidden="true">` + f.p.slice(0, f.n).map((p) =>
      `<path d="${trazo(p.x, p.y, p.w, p.h, p.r)}" style="fill:${p.c === 'g' ? 'var(--fondo)' : COLOR[p.c]}"` +
      (p.g ? ` transform="rotate(${p.g} ${p.x + p.w / 2} ${p.y + p.h / 2})"` : '') + '/>').join('') + '</svg>';
  }

  return { COLOR, RGB, TOTAL, trazo, mezcla, encajar, dibujar };
})();
