/*
 * El edificio de MOGA: siete plantas, una azotea y un sótano, abierto por delante
 * como una casa de muñecas. Cada planta es un servicio.
 *
 * crearEdificio(canvas) devuelve { medir, pintar(estacion, tiempo) }.
 * La estación es un número continuo: 0 azotea, 1 a 7 plantas, 8 sótano,
 * 9 dentro de la cámara acorazada y 10 el edificio entero de noche.
 */
import * as THREE from 'three';
import { RoundedBoxGeometry } from '../vendor/RoundedBoxGeometry.js';

const ALTO = 3.6;
const AZOTEA = ALTO * 7;
const base = (k) => (k === 7 ? -ALTO - 0.5 : (6 - k) * ALTO);

const C = {
  muro: '#f4f2f0', losa: '#e4e0e2', suelo: '#d9c3ae', madera: '#c98f5e', tinta: '#1b1730', blanco: '#ffffff',
  rojo: '#e8402f', amarillo: '#ffc63d', azul: '#2c5bd4', cielo: '#9fd0ea', rosa: '#f7a9a8', verde: '#3f8f5f', gris: '#8d8aa0',
};

const limitar = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const suave = (t) => t * t * (3 - 2 * t);
const rebote = (t) => (t <= 0 ? 0 : t >= 1 ? 1 : 1 + 2.2 * (t - 1) ** 3 + 1.2 * (t - 1) ** 2);
const mezclar = (a, b, t) => a + (b - a) * t;

/* Junta muchas piezas de color en una sola malla, para dibujar poco y rápido. */
class Lote {
  constructor() { this.pos = []; this.nor = []; this.col = []; }
  meter(geo, color, x, y, z, rx = 0, ry = 0, rz = 0) {
    const g = geo.index ? geo.toNonIndexed() : geo;
    g.applyMatrix4(new THREE.Matrix4().compose(new THREE.Vector3(x, y, z),
      new THREE.Quaternion().setFromEuler(new THREE.Euler(rx, ry, rz)), new THREE.Vector3(1, 1, 1)));
    const c = new THREE.Color(color);
    const p = g.attributes.position.array, n = g.attributes.normal.array;
    for (let i = 0; i < p.length; i += 3) {
      this.pos.push(p[i], p[i + 1], p[i + 2]); this.nor.push(n[i], n[i + 1], n[i + 2]); this.col.push(c.r, c.g, c.b);
    }
    return this;
  }
  /** Caja apoyada en y. */
  caja(x, y, z, w, h, d, color, rx, ry, rz) {
    const r = Math.min(0.05, w / 3, h / 3, d / 3);
    return this.meter(r < 0.02 ? new THREE.BoxGeometry(w, h, d) : new RoundedBoxGeometry(w, h, d, 2, r), color, x, y + h / 2, z, rx, ry, rz);
  }
  tubo(x, y, z, r, h, color, r2 = r, rx, ry, rz, lados = 28) { return this.meter(new THREE.CylinderGeometry(r2, r, h, lados), color, x, y + h / 2, z, rx, ry, rz); }
  bola(x, y, z, r, color) { return this.meter(new THREE.SphereGeometry(r, 20, 14), color, x, y, z); }
  malla(material) {
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute(this.pos, 3));
    g.setAttribute('normal', new THREE.Float32BufferAttribute(this.nor, 3));
    g.setAttribute('color', new THREE.Float32BufferAttribute(this.col, 3));
    const m = new THREE.Mesh(g, material);
    m.castShadow = m.receiveShadow = true;
    return m;
  }
}

export function crearEdificio(canvas) {
  const movil = matchMedia('(max-width: 860px)').matches;
  const render = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance' });
  render.setPixelRatio(Math.min(devicePixelRatio, movil ? 1.6 : 1.75));
  render.shadowMap.enabled = true;
  render.shadowMap.type = THREE.PCFSoftShadowMap;
  render.toneMapping = THREE.NeutralToneMapping;

  const escena = new THREE.Scene();
  const camara = new THREE.PerspectiveCamera(26, 1, 1, 260);
  const cielo = new THREE.HemisphereLight('#ffffff', '#d8b9a8', 1.5);
  const sol = new THREE.DirectionalLight('#fff3df', 2.8);
  sol.castShadow = true;
  sol.shadow.mapSize.setScalar(movil ? 1024 : 2048);
  Object.assign(sol.shadow.camera, { left: -13, right: 13, top: 13, bottom: -13, near: 1, far: 70 });
  sol.shadow.normalBias = 0.05;
  sol.shadow.radius = 5;
  const foco = new THREE.PointLight('#ffd9a0', 0, 14, 1.4);
  escena.add(cielo, sol, sol.target, foco);

  const fuera = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.9 });
  const brillo = { value: 0 };
  const dentro = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.8 });
  dentro.onBeforeCompile = (s) => {
    s.uniforms.uBrillo = brillo;
    s.fragmentShader = 'uniform float uBrillo;\n' + s.fragmentShader.replace('#include <emissivemap_fragment>',
      '#include <emissivemap_fragment>\n totalEmissiveRadiance += diffuseColor.rgb * vec3(1.0,.82,.58) * uBrillo;');
  };
  const luz = new THREE.MeshBasicMaterial({ color: '#fff1cf' });
  const rotulo = new THREE.MeshStandardMaterial({ color: C.rojo, roughness: 0.5, emissive: C.rojo, emissiveIntensity: 0.12 });

  const aparecer = []; // { o, k, orden }: crece cuando la cámara llega a su planta
  const vivos = [];    // (tiempo, estacion) => void
  const poner = (lote, k, orden = 0, mat = dentro) => {
    const m = lote.malla ? lote.malla(mat) : lote;
    const g = new THREE.Group();
    g.add(m); g.position.y = k == null ? 0 : base(k);
    escena.add(g);
    if (k != null) aparecer.push({ o: g, k, orden });
    return g;
  };

  /* ---------- Estructura ---------- */
  const PARED = ['#ffd3c4', '#ffe09a', '#b92d2a', '#22356f', '#a9cfd8', '#e2d8f3', '#ff9e5e', '#4a4563'];
  const est = new Lote(), interior = new Lote();
  for (let k = 0; k < 8; k++) {
    const y = base(k);
    interior.caja(0, y, -2.9, 10, ALTO - 0.3, 0.2, PARED[k]);
    interior.caja(4.93, y, 0, 0.1, ALTO - 0.3, 5.9, PARED[k]).caja(-4.93, y, 0, 0.1, ALTO - 0.3, 5.9, PARED[k]);
    interior.caja(0, y - 0.02, 0, 9.9, 0.06, 5.9, k === 7 ? '#6b6584' : k === 2 ? '#7c1f22' : C.suelo);
    est.caja(0, y - 0.3, 0.1, 10.7, 0.3, 6.3, C.muro);
    est.caja(-5.15, y, 0, 0.3, ALTO - 0.3, 6, C.muro).caja(5.15, y, 0, 0.3, ALTO - 0.3, 6, C.muro);
    est.caja(0, y, -3.1, 10.6, ALTO - 0.3, 0.2, C.muro);
  }
  est.caja(0, AZOTEA - 0.3, 0.1, 10.7, 0.3, 6.3, C.muro).caja(0, -0.9, 0, 10.7, 0.6, 6.2, C.losa);
  est.caja(-5.2, AZOTEA, 0, 0.3, 0.6, 6.3, C.muro).caja(5.2, AZOTEA, 0, 0.3, 0.6, 6.3, C.muro).caja(0, AZOTEA, -2.95, 10.7, 0.6, 0.3, C.muro);
  // Tubería y escalera de incendios del lateral
  est.tubo(5.45, 0, 1.8, 0.09, AZOTEA + 0.5, C.rojo);
  escena.add(est.malla(fuera), interior.malla(dentro));

  const lampara = new THREE.BoxGeometry(2.4, 0.07, 0.3);
  for (let k = 0; k < 8; k++) for (const x of [-2.5, 2.5]) {
    const l = new THREE.Mesh(lampara, luz);
    l.position.set(x, base(k) + ALTO - 0.37, 0.6);
    escena.add(l);
  }

  /* ---------- Gente ---------- */
  const persona = (k, x, z, ropa, pelo, giro = 0, orden = 3) => {
    const l = new Lote();
    l.caja(-0.13, 0, 0, 0.19, 0.6, 0.22, C.tinta).caja(0.13, 0, 0, 0.19, 0.6, 0.22, C.tinta);
    l.meter(new THREE.CapsuleGeometry(0.29, 0.42, 6, 18), ropa, 0, 0.98, 0);
    l.meter(new THREE.CapsuleGeometry(0.085, 0.42, 4, 10), ropa, -0.37, 0.98, 0.1, -0.5, 0, -0.18);
    l.meter(new THREE.CapsuleGeometry(0.085, 0.42, 4, 10), ropa, 0.37, 1.04, 0.18, -1.1, 0, 0.18);
    l.bola(0, 1.66, 0, 0.25, ['#f0bf9c', '#9c6444', '#d99b72'][Math.abs(Math.round(x * 7)) % 3]);
    l.meter(new THREE.SphereGeometry(0.275, 18, 10, 0, 7, 0, 1.5), pelo, 0, 1.7, -0.04, -0.35);
    const m = l.malla(k == null ? fuera : dentro);
    const g = k == null ? new THREE.Group() : poner(m, k, orden);
    if (k == null) { g.add(m); escena.add(g); }
    m.position.set(x, k == null ? AZOTEA : 0.04, z);
    m.rotation.y = giro;
    const fase = x * 3 + z;
    vivos.push((t) => { m.rotation.y = giro + Math.sin(t * 0.9 + fase) * 0.16; m.scale.y = 1 + Math.sin(t * 2.2 + fase) * 0.012; });
    return m;
  };
  const planta = (l, x, z, s = 1) => {
    l.tubo(x, 0, z, 0.2 * s, 0.42 * s, C.blanco, 0.27 * s);
    for (const [a, b, c, r] of [[0, 0.85, 0, 0.34], [0.2, 0.62, 0.1, 0.25], [-0.2, 0.68, 0.06, 0.26], [0, 1.18, 0, 0.23]]) l.bola(x + a * s, b * s, z + c * s, r * s, C.verde);
    return l;
  };
  const mesa = (l, x, z, w = 2, color = C.madera) => l.caja(x, 0.82, z, w, 0.09, 0.95, color)
    .caja(x - w / 2 + 0.12, 0, z, 0.08, 0.82, 0.8, C.tinta).caja(x + w / 2 - 0.12, 0, z, 0.08, 0.82, 0.8, C.tinta);
  const pantalla = (l, x, y, z, color, ry = 0) => l.caja(x, y, z, 0.3, 0.05, 0.25, C.tinta, 0, ry).caja(x, y, z, 0.07, 0.3, 0.07, C.tinta)
    .caja(x, y + 0.24, z, 0.95, 0.6, 0.06, C.tinta, 0, ry).caja(x + Math.sin(ry) * 0.035, y + 0.28, z + Math.cos(ry) * 0.035, 0.87, 0.52, 0.03, color, 0, ry);

  /* ---------- Azotea: el rótulo ---------- */
  {
    const forma = (pts, huecos = []) => {
      const s = new THREE.Shape(pts.map(([x, y]) => new THREE.Vector2(x, y)));
      huecos.forEach((h) => s.holes.push(new THREE.Path(h.map(([x, y]) => new THREE.Vector2(x, y)))));
      return s;
    };
    const m = forma([[0, 0], [0, 3], [0.62, 3], [1.35, 1.6], [2.08, 3], [2.7, 3], [2.7, 0], [2.02, 0], [2.02, 1.65], [1.55, 0.78], [1.15, 0.78], [0.68, 1.65], [0.68, 0]]);
    const o = new THREE.Shape().absarc(1.5, 1.5, 1.55, 0, Math.PI * 2);
    o.holes.push(new THREE.Path().absarc(1.5, 1.5, 0.85, 0, Math.PI * 2, true));
    const g = new THREE.Shape();
    g.absarc(1.5, 1.5, 1.55, 0.72, Math.PI * 2 - 0.02, false);
    g.lineTo(3.05, 1.78); g.lineTo(1.6, 1.78); g.lineTo(1.6, 1.16); g.lineTo(2.28, 1.16);
    g.absarc(1.5, 1.5, 0.85, -0.41, 0.72, true);
    const a = forma([[0, 0], [1.08, 3], [1.82, 3], [2.9, 0], [2.17, 0], [1.94, 0.68], [0.96, 0.68], [0.73, 0]], [[[1.16, 1.28], [1.74, 1.28], [1.45, 2.14]]]);
    const letras = new THREE.Group();
    let x = 0;
    for (const [s, w] of [[m, 2.95], [o, 3.3], [g, 3.3], [a, 2.9]]) {
      const l = new THREE.Mesh(new THREE.ExtrudeGeometry(s, { depth: 0.45, bevelEnabled: true, bevelSize: 0.03, bevelThickness: 0.03, bevelSegments: 2, curveSegments: 48 }), rotulo);
      l.position.x = x; l.castShadow = l.receiveShadow = true; x += w; letras.add(l);
    }
    const s = 9.6 / x;
    letras.scale.setScalar(s);
    letras.position.set(-4.8, AZOTEA + 1.15, -0.6);
    escena.add(letras);

    const l = new Lote();
    for (let i = 0; i < 7; i++) {
      const px = -4.5 + i * 1.5;
      l.caja(px, AZOTEA, -0.95, 0.09, 3.4, 0.09, C.tinta).caja(px, AZOTEA, -1.6, 0.07, 3.1, 0.07, C.tinta, -0.42);
    }
    l.caja(0, AZOTEA + 1.02, -0.5, 9.6, 0.09, 0.5, C.tinta).caja(0, AZOTEA + 2.5, -0.95, 9.6, 0.07, 0.07, C.tinta);
    // Depósito, claraboya, sillas y plantas
    l.tubo(3.7, AZOTEA + 0.7, -2, 0.75, 1.3, C.madera).tubo(3.7, AZOTEA + 2, -2, 0.85, 0.6, C.tinta, 0.05);
    for (const [a, b] of [[-0.5, -0.5], [0.5, -0.5], [-0.5, 0.5], [0.5, 0.5]]) l.caja(3.7 + a, AZOTEA, -2 + b, 0.08, 0.75, 0.08, C.tinta);
    l.caja(-3.9, AZOTEA, 1.9, 1.1, 0.7, 0.9, C.losa).tubo(-3.9, AZOTEA + 0.7, 1.9, 0.34, 0.08, C.gris);
    l.tubo(2.4, AZOTEA, 1.9, 0.05, 0.75, C.tinta).tubo(2.4, AZOTEA + 0.75, 1.9, 0.5, 0.06, C.blanco);
    const v = new Lote(); planta(v, 4.4, 2, 1.1); planta(v, -2.6, 2.1, 0.9);
    const vm = v.malla(fuera); vm.position.y = AZOTEA; escena.add(vm, l.malla(fuera));
    persona(null, 1.5, 1.9, C.amarillo, C.tinta, 0.9); persona(null, 3.3, 2, C.azul, '#7a3b1e', -1.1);
  }

  /* ---------- 0 · Páginas web: montando una web en la pared ---------- */
  {
    const k = 0, z = -2.7;
    poner(new Lote().caja(1.5, 0.45, z, 5.2, 2.7, 0.14, C.tinta).caja(1.5, 0.53, z + 0.06, 5.04, 2.54, 0.06, C.blanco), k, 0);
    const bloques = [[1.5, 2.8, 5.04, 0.27, C.rosa], [-0.05, 2.05, 1.5, 0.2, C.tinta], [-0.25, 1.75, 1.1, 0.2, C.tinta], [-0.45, 1.38, 0.7, 0.24, C.rojo],
      [2.7, 1.4, 2.3, 1.2, C.cielo], [-0.1, 0.65, 1.4, 0.55, C.amarillo], [1.5, 0.65, 1.4, 0.55, C.azul], [3.1, 0.65, 1.4, 0.55, C.rosa]];
    bloques.forEach(([x, y, w, h, c], i) => poner(new Lote().caja(x, y, z + 0.14, w, h, 0.12, c), k, 1 + i * 0.6));
    poner(new Lote().bola(3.2, 2.25, z + 0.2, 0.22, C.amarillo), k, 5);
    const l = mesa(new Lote(), -3.2, -0.2, 2.2); pantalla(l, -3.3, 0.91, -0.35, C.rosa); planta(l, -4.3, 1.9);
    l.caja(0.5, 0, -1.7, 0.08, 1.5, 0.08, C.amarillo, 0.16).caja(1.1, 0, -1.7, 0.08, 1.5, 0.08, C.amarillo, 0.16);
    for (let i = 1; i < 4; i++) l.caja(0.8, i * 0.38, -1.78, 0.6, 0.06, 0.16, C.amarillo);
    poner(l, k, 0.5);
    persona(k, -3.1, 0.75, C.azul, C.tinta, Math.PI, 2); persona(k, 2.6, -0.9, C.rojo, '#7a3b1e', Math.PI - 0.5, 3); persona(k, 4, 1.2, C.blanco, C.tinta, -2.2, 4);
  }

  /* ---------- 1 · Tiendas online: almacén y cinta ---------- */
  {
    const k = 1, tonos = [C.rojo, C.azul, C.blanco, C.madera, C.rosa, C.cielo];
    for (let c = 0; c < 3; c++) {
      const l = new Lote(), x = -3.2 + c * 2.7;
      l.caja(x - 1.2, 0, -2.3, 0.08, 2.9, 0.8, C.tinta).caja(x + 1.2, 0, -2.3, 0.08, 2.9, 0.8, C.tinta);
      for (let f = 0; f < 3; f++) {
        l.caja(x, 0.3 + f * 0.9, -2.3, 2.4, 0.07, 0.85, C.madera);
        for (let i = 0; i < 4; i++) if ((i + f * 2 + c) % 5) l.caja(x - 0.85 + i * 0.56, 0.37 + f * 0.9, -2.25, 0.44, 0.3 + ((i * 3 + f + c) % 3) * 0.13, 0.5, tonos[(i + f * 2 + c * 3) % 6]);
      }
      poner(l, k, c);
    }
    const l = new Lote().caja(-0.6, 0.5, 1, 7.4, 0.18, 1, C.tinta);
    for (let i = 0; i < 6; i++) l.caja(-3.9 + i * 1.3, 0, 1, 0.1, 0.5, 0.8, C.gris);
    mesa(l, 4.05, 0.2, 1.2, C.blanco); pantalla(l, 4.05, 0.91, 0.1, C.cielo, -0.4);
    poner(l, k, 2);
    for (let i = 0; i < 5; i++) {
      const p = new Lote().caja(0, 0, 0, 0.72, 0.5, 0.66, i % 2 ? C.madera : '#dba877').caja(0, 0.005, 0, 0.14, 0.505, 0.67, i % 2 ? C.rojo : C.azul).malla(dentro);
      const g = poner(p, k, 3);
      vivos.push((t) => { p.position.set(-4 + ((i * 1.42 + t * 0.55) % 7.1), 0.68, 1); });
    }
    persona(k, 3.6, 1.6, C.rosa, C.tinta, -1.3, 3); persona(k, -2, -0.6, C.blanco, '#7a3b1e', Math.PI, 4);
  }

  /* ---------- 2 · Landing pages: un escenario, un botón ---------- */
  {
    const k = 2;
    const l = new Lote().tubo(0, 0, -0.6, 2.5, 0.28, '#f0dfe0', 2.5, 0, 0, 0, 64).tubo(0, 0.28, -0.6, 2.05, 0.2, C.blanco, 2.05, 0, 0, 0, 64).tubo(0, 0.48, -0.6, 1.05, 0.55, C.tinta, 0.95, 0, 0, 0, 48);
    poner(l, k, 0);
    const b = new Lote().tubo(0, 0, 0, 0.78, 0.42, C.amarillo, 0.74, 0, 0, 0, 48).malla(dentro);
    poner(b, k, 2);
    vivos.push((t) => { const u = (t % 2.6) / 2.6; b.position.set(0, 1.03 - (u > 0.8 ? Math.sin((u - 0.8) * 5 * Math.PI) * 0.26 : 0), -0.6); });
    for (const s of [-1, 1]) {
      const c = new Lote();
      for (let i = 0; i < 6; i++) c.tubo(s * (3.1 + i * 0.32), 0, -2.3 + (i % 2) * 0.16, 0.2, 3.25, i % 2 ? '#e14a40' : '#cf3630');
      poner(c, k, 1);
    }
    const haz = new THREE.MeshBasicMaterial({ color: '#ffe7ae', transparent: true, opacity: 0.17, depthWrite: false, side: THREE.DoubleSide });
    for (const s of [-1, 1]) {
      const m = new THREE.Mesh(new THREE.ConeGeometry(1.05, 3.1, 32, 1, true), haz);
      m.position.set(s * 0.85, 1.75, -0.4); m.rotation.z = s * -0.5;
      poner(m, k, 2.5);
      vivos.push((t) => { m.rotation.z = s * -0.5 + Math.sin(t * 0.8) * 0.07; });
    }
    persona(k, -2.9, 1.7, C.azul, C.tinta, 2.5, 3); persona(k, -1.7, 2.2, C.blanco, '#7a3b1e', 2.8, 3.4); persona(k, 2.2, 2.1, C.rosa, C.tinta, -2.7, 3.8); persona(k, 3.4, 1.5, C.amarillo, C.tinta, -2.3, 4.2);
  }

  /* ---------- 3 · SaaS: sala de control ---------- */
  {
    const k = 3;
    poner(new Lote().caja(0, 0.4, -2.75, 9, 0.05, 0.12, C.gris).caja(0, 1.35, -2.76, 9, 0.02, 0.05, '#3a5196').caja(0, 2.2, -2.76, 9, 0.02, 0.05, '#3a5196'), k, 0);
    [0.8, 1.15, 0.95, 1.5, 1.35, 1.9, 1.75, 2.45].forEach((h, i) => {
      const b = new Lote().caja(0, 0, 0, 0.55, 1, 0.3, i === 7 ? C.rojo : i % 2 ? C.amarillo : C.cielo).malla(dentro);
      const g = poner(b, k, 0.5 + i * 0.5);
      vivos.push((t) => { b.position.set(-4 + i * 0.8, 0.45, -2.5); b.scale.y = h * (1 + Math.sin(t * 1.3 + i) * 0.04); });
    });
    const d = new THREE.Group();
    [[C.amarillo, 0, 3.4], [C.rosa, 3.5, 1.3], [C.rojo, 4.9, 1.25]].forEach(([c, a, w]) => {
      const m = new Lote().meter(new THREE.TorusGeometry(0.75, 0.2, 14, 40, w), c, 0, 0, 0, 0, 0, a).malla(dentro); d.add(m);
    });
    d.position.set(3.6, 1.9, -2.45); poner(d, k, 4);
    vivos.push((t) => { d.rotation.z = t * 0.25; });
    const l = new Lote();
    for (const x of [-2.8, 0, 2.8]) { mesa(l, x, 0.4, 2.3, C.blanco); pantalla(l, x - 0.5, 0.91, 0.25, C.cielo, 0.15); pantalla(l, x + 0.52, 0.91, 0.25, C.rosa, -0.15); }
    poner(l, k, 1.5);
    persona(k, -2.8, 1.4, C.amarillo, C.tinta, Math.PI, 3); persona(k, 0.1, 1.4, C.rojo, '#7a3b1e', Math.PI, 3.4); persona(k, 3, 1.4, C.blanco, C.tinta, Math.PI + 0.4, 3.8);
  }

  /* ---------- 4 · Software a medida: taller con brazo robot ---------- */
  {
    const k = 4;
    const engranaje = (x, y, r, n, color, v) => {
      const l = new Lote().tubo(0, -0.11, 0, r, 0.22, color, r, 0, 0, 0, 40);
      for (let i = 0; i < n; i++) { const a = (i / n) * Math.PI * 2; l.caja(Math.cos(a) * r, -0.11, Math.sin(a) * r, 0.22, 0.22, 0.24, color, 0, -a); }
      l.tubo(0, -0.13, 0, r * 0.35, 0.28, C.blanco);
      const m = l.malla(dentro); m.position.set(x, y, -2.6); m.rotation.x = Math.PI / 2;
      poner(m, k, 0.5); vivos.push((t) => { m.rotation.y = t * v; });
    };
    engranaje(-3.3, 1.9, 0.95, 14, C.rojo, 0.4); engranaje(-1.85, 1.15, 0.52, 8, C.tinta, -0.7); engranaje(-1.75, 2.4, 0.5, 8, C.amarillo, -0.72);
    const l = new Lote().caja(2.2, 0, -0.2, 3.6, 0.7, 1.7, C.blanco).caja(2.2, 0.7, -0.2, 3.7, 0.08, 1.8, C.madera);
    l.tubo(-0.7, 0, -0.2, 0.62, 0.35, C.tinta); planta(l, 4.4, 2.1);
    poner(l, k, 0);
    [[1.4, 0.78, C.azul], [2.1, 0.78, C.rojo], [2.8, 0.78, C.amarillo], [1.75, 1.42, C.blanco], [2.45, 1.42, C.azul]].forEach(([x, y, c], i) => poner(new Lote().caja(x, y, -0.2, 0.66, 0.62, 0.66, c), k, 1.5 + i * 0.7));
    const brazo = new THREE.Group(), codo = new THREE.Group(), mano = new THREE.Group();
    brazo.add(new Lote().tubo(0, -0.3, 0, 0.3, 0.6, C.amarillo, 0.3, Math.PI / 2).caja(0, 0, 0, 0.34, 1.7, 0.34, C.amarillo).malla(dentro));
    codo.position.y = 1.7; codo.add(new Lote().tubo(0, -0.25, 0, 0.25, 0.5, C.tinta, 0.25, Math.PI / 2).caja(0, 0, 0, 0.26, 1.75, 0.26, C.amarillo).malla(dentro));
    mano.position.y = 1.75; mano.add(new Lote().tubo(0, -0.2, 0, 0.18, 0.4, C.tinta, 0.18, Math.PI / 2).caja(-0.24, 0, 0, 0.08, 0.4, 0.2, C.tinta).caja(0.24, 0, 0, 0.08, 0.4, 0.2, C.tinta).caja(0, 0.16, 0, 0.42, 0.42, 0.42, C.rojo).malla(dentro));
    codo.add(mano); brazo.add(codo); brazo.position.set(-0.7, 0.5, -0.2);
    poner(brazo, k, 1);
    vivos.push((t) => { const s = Math.sin(t * 0.9); brazo.rotation.z = -0.25 + s * 0.2; codo.rotation.z = -1.35 - s * 0.16; mano.rotation.z = Math.PI - brazo.rotation.z - codo.rotation.z - Math.PI * 2; });
    persona(k, 3.9, 1.3, C.azul, C.tinta, -2.5, 3); persona(k, -3, 0.9, C.rosa, '#7a3b1e', 1.4, 3.5);
  }

  /* ---------- 5 · Transformación digital: el archivo se vacía en una tableta ---------- */
  {
    const k = 5, l = new Lote();
    l.caja(-4.7, 0, -2.3, 0.08, 3, 0.8, C.tinta).caja(-1.7, 0, -2.3, 0.08, 3, 0.8, C.tinta);
    for (let f = 0; f < 4; f++) {
      l.caja(-3.2, 0.1 + f * 0.76, -2.3, 3, 0.06, 0.8, C.tinta);
      for (let i = 0; i < 11 - f * 2; i++) l.caja(-4.5 + i * 0.25, 0.16 + f * 0.76, -2.25, 0.19, 0.5 + ((i * 5 + f) % 3) * 0.04, 0.55, [C.madera, C.blanco, C.rosa, C.gris][(i * 3 + f) % 4]);
    }
    l.caja(-3.4, 0, 1.2, 0.9, 0.55, 0.7, C.madera).caja(-3.4, 0.55, 1.2, 0.7, 0.3, 0.55, C.blanco, 0, 0.2).caja(-2.4, 0, 1.6, 0.7, 0.35, 0.55, C.blanco, 0, -0.3);
    poner(l, k, 0);
    poner(new Lote().caja(3, 0.1, -1.7, 2.2, 3, 0.2, C.tinta).caja(3, 0.24, -1.62, 2, 2.72, 0.1, C.azul), k, 1);
    for (let i = 0; i < 6; i++) poner(new Lote().caja(2.5 + (i % 2), 0.45 + Math.floor(i / 2) * 0.86, -1.56, 0.72, 0.62, 0.12, [C.amarillo, C.blanco, C.rosa, C.rojo, C.blanco, C.cielo][i]), k, 2 + i * 0.4);
    for (let i = 0; i < 9; i++) {
      const h = new Lote().caja(0, -0.3, 0, 0.46, 0.6, 0.02, C.blanco).caja(-0.04, 0.12, 0.015, 0.28, 0.04, 0.01, C.tinta).caja(0, 0, 0.015, 0.34, 0.04, 0.01, C.gris).caja(0, -0.12, 0.015, 0.34, 0.04, 0.01, C.gris).malla(dentro);
      poner(h, k, 1.5);
      vivos.push((t) => {
        const u = (i / 9 + t * 0.09) % 1;
        h.position.set(mezclar(-2.6, 2.9, u), 1.5 + Math.sin(u * Math.PI) * 1.05 + Math.sin(i * 9) * 0.25, mezclar(-1.4, -1.4, u) + Math.sin(u * Math.PI) * 1.2);
        h.rotation.set(Math.sin(t + i) * 0.5, Math.sin(t * 0.7 + i * 2) * 0.7, Math.cos(t * 0.8 + i) * 0.5);
        h.scale.setScalar(Math.min(1, Math.sin(u * Math.PI) * 3));
      });
    }
    persona(k, -1.4, 1.3, C.rojo, C.tinta, -2, 3); persona(k, 1.3, 0.6, C.amarillo, '#7a3b1e', 2.2, 3.5);
  }

  /* ---------- 6 · Servicio técnico: a pie de calle ---------- */
  {
    const k = 6, l = new Lote();
    l.caja(-1.8, 1.15, -2.72, 4.6, 1.7, 0.08, C.blanco);
    for (let i = 0; i < 6; i++) l.caja(-3.7 + i * 0.75, 1.5, -2.6, 0.12, 0.85, 0.09, i % 2 ? C.madera : C.tinta).caja(-3.7 + i * 0.75, 2.25, -2.6, i % 2 ? 0.42 : 0.28, 0.2, 0.12, i % 2 ? C.gris : C.rojo);
    mesa(l, -1.8, -0.6, 4.4);
    l.caja(-3, 0.91, -0.7, 0.55, 1, 0.8, C.tinta, 0, 0.3).caja(-2.93, 1.03, -0.4, 0.4, 0.16, 0.2, C.azul, 0, 0.3);
    l.caja(-1.6, 0.91, -0.6, 1, 0.05, 0.65, C.gris).caja(-1.6, 0.95, -0.95, 1, 0.65, 0.05, C.gris, -0.2);
    l.caja(3.3, 0, -2.1, 2.2, 2.4, 0.5, C.blanco);
    for (let i = 0; i < 9; i++) l.caja(2.6 + (i % 3) * 0.7, 0.2 + Math.floor(i / 3) * 0.75, -1.83, 0.5, 0.42, 0.12, [C.azul, C.tinta, C.gris][i % 3]);
    poner(l, k, 0);
    // Una pantalla que vuelve a sonreír
    const p = new Lote().caja(-0.2, 0.91, -0.6, 0.5, 0.06, 0.35, C.tinta).caja(-0.2, 0.95, -0.6, 0.1, 0.25, 0.1, C.tinta).caja(-0.2, 1.15, -0.6, 1.35, 0.95, 0.1, C.tinta).caja(-0.2, 1.21, -0.56, 1.22, 0.83, 0.05, C.amarillo)
      .caja(-0.47, 1.62, -0.52, 0.1, 0.18, 0.03, C.tinta).caja(0.07, 1.62, -0.52, 0.1, 0.18, 0.03, C.tinta)
      .meter(new THREE.TorusGeometry(0.2, 0.035, 8, 20, Math.PI), C.tinta, -0.2, 1.53, -0.51, 0, 0, Math.PI);
    poner(p, k, 2);
    const cable = new Lote().caja(0, -0.95, 0, 0.03, 0.95, 0.03, C.tinta).tubo(0, -1.25, 0, 0.42, 0.32, C.rojo, 0.12).malla(dentro);
    cable.position.set(-1.8, ALTO - 0.3, -0.3); poner(cable, k, 1);
    vivos.push((t) => { cable.rotation.z = Math.sin(t * 1.5) * 0.12; });
    persona(k, -1.7, 0.6, C.azul, C.tinta, Math.PI, 3); persona(k, 1.7, 0.6, C.rosa, '#7a3b1e', -1.9, 3.5);
    // Toldo
    const a = new Lote();
    for (let i = 0; i < 10; i++) a.caja(-4.68 + i * 1.04, ALTO - 0.62, 3.75, 1.03, 0.06, 1.35, i % 2 ? C.blanco : C.rojo, 0.42);
    poner(a, k, 1.5, fuera);
  }

  /* ---------- 7 · Ciberseguridad: la cámara acorazada ---------- */
  {
    const k = 7;
    const marco = new Lote();
    marco.meter(new THREE.TorusGeometry(1.5, 0.24, 18, 60), '#c9c6d8', 0, 1.62, -2.6);
    marco.meter(new THREE.CircleGeometry(1.42, 48), '#ffcf6a', 0, 1.62, -2.72);
    for (let i = 0; i < 3; i++) { marco.caja(-0.75 + i * 0.75, 0.5, -2.68, 0.6, 2.1, 0.16, C.tinta); for (let j = 0; j < 7; j++) marco.caja(-0.75 + i * 0.75, 0.68 + j * 0.27, -2.6, 0.42, 0.06, 0.05, j % 3 ? C.cielo : C.rojo); }
    poner(marco, k, 0);
    const puerta = new THREE.Group();
    const hoja = new Lote().meter(new THREE.CylinderGeometry(1.42, 1.42, 0.42, 60), '#aeabc4', 1.5, 0, 0, Math.PI / 2).meter(new THREE.CylinderGeometry(1.08, 1.08, 0.5, 60), '#d5d3e2', 1.5, 0, 0, Math.PI / 2);
    for (let i = 0; i < 12; i++) hoja.bola(1.5 + Math.cos(i * Math.PI / 6) * 1.24, Math.sin(i * Math.PI / 6) * 1.24, 0.22, 0.07, C.tinta);
    puerta.add(hoja.malla(dentro));
    const rueda = new Lote().meter(new THREE.TorusGeometry(0.52, 0.07, 12, 40), C.rojo, 0, 0, 0).bola(0, 0, 0, 0.16, C.rojo);
    for (let i = 0; i < 3; i++) rueda.caja(0, -0.52, 0, 0.08, 1.04, 0.08, C.rojo, 0, 0, i * Math.PI / 3);
    const rm = rueda.malla(dentro); rm.position.set(1.5, 0, 0.42); puerta.add(rm);
    puerta.position.set(-1.5, 1.62, -2.3); poner(puerta, k, 0.5);
    vivos.push((t, e) => { const u = suave(limitar((e - 8.1) / 0.8)); rm.rotation.z = -u * 7 + Math.sin(t * 0.6) * 0.1; puerta.rotation.y = -suave(limitar((e - 8.3) / 0.7)) * 1.9; });
    // Haces de alarma
    const rayo = new THREE.MeshBasicMaterial({ color: '#ff4a3a' });
    [[-4.8, 0.5, 4.8, 1.5, 0.3], [-4.8, 2.4, 4.8, 0.9, 0.9], [-4.8, 1.3, 4.8, 2.7, 1.5]].forEach(([x1, y1, x2, y2, z], i) => {
      const m = new THREE.Mesh(new THREE.CylinderGeometry(0.018, 0.018, Math.hypot(x2 - x1, y2 - y1), 6), rayo);
      m.rotation.z = Math.atan2(y2 - y1, x2 - x1) - Math.PI / 2; m.position.set(0, (y1 + y2) / 2, z);
      const g = poner(m, k, 2 + i);
      vivos.push((t, e) => { m.visible = e < 8.5 || e > 9.6; });
    });
    const l = new Lote().caja(3.6, 0, -2, 1.9, 2.2, 0.7, '#2b2742');
    for (let i = 0; i < 12; i++) l.caja(3 + (i % 4) * 0.4, 0.35 + Math.floor(i / 4) * 0.6, -1.62, 0.26, 0.36, 0.05, i % 5 === 1 ? C.rojo : C.cielo);
    mesa(l, -3.6, -1.4, 1.8, C.blanco); pantalla(l, -3.6, 0.91, -1.6, C.rojo);
    poner(l, k, 1);
    persona(k, -3.5, -0.4, C.tinta, C.tinta, Math.PI, 3); persona(k, 2.6, 0.7, C.amarillo, '#7a3b1e', -2.4, 3.5);
  }

  /* ---------- Calle, tierra y cielo ---------- */
  {
    const t = '#33294a', l = new Lote();
    const bloque = (x, y, w, h, c, z = -2.6, d = 11) => l.meter(new THREE.BoxGeometry(w, h, d), c, x, y + h / 2, z);
    bloque(-45.3, -30, 80, 29.9, t); bloque(45.3, -30, 80, 29.9, t); bloque(0, -30, 10.7, 30 - ALTO - 0.8, t);
    for (const [x, y, w] of [[-14, -1.9, 9], [-19, -4.4, 13], [-9.5, -6.3, 6], [13, -2.6, 9], [18, -5.4, 14], [2, -7.6, 12], [-25, -8.6, 20]]) l.caja(x, y, 2.86, w, 0.32, 0.14, '#43375d');
    for (const [x, y, r] of [[-8, -2.6, 0.4], [-16, -3.2, 0.55], [-11.6, -4.9, 0.32], [8.4, -4, 0.5], [12, -1.4, 0.3], [-21, -6.9, 0.6], [15, -7.4, 0.45], [5, -8.8, 0.5]]) l.meter(new THREE.SphereGeometry(r, 12, 8), '#4b3f66', x, y, 2.9);
    bloque(0, -0.32, 170, 0.32, '#d8d4dc', -2, 16.5);
    l.caja(0, -0.02, 5.4, 170, 0.06, 0.25, C.blanco);
    // Farolas, árboles y bici. Lo de la izquierda solo sale en la vista final, para no estorbar al texto.
    const izq = new Lote();
    for (const x of [-8.6, 9.4]) (x < 0 ? izq : l).tubo(x, 0, 3.6, 0.07, 4, C.tinta).caja(x + 0.4, 4, 3.6, 0.95, 0.08, 0.2, C.tinta);
    for (const [x, z, s] of [[7.6, 0.5, 1.2], [12.4, -2, 1.7], [-12, -5, 1.5], [17, 1, 1.3], [-18, -4, 1.8], [-24, -3, 1.4], [23, -3, 1.8]]) {
      const l2 = x < 0 ? izq : l;
      l2.tubo(x, 0, z, 0.14 * s, 1.6 * s, C.madera);
      l2.bola(x, 2.4 * s, z, 0.95 * s, C.verde).bola(x + 0.55 * s, 1.95 * s, z + 0.2, 0.62 * s, '#4da36e').bola(x - 0.5 * s, 2.1 * s, z, 0.65 * s, '#378055');
    }
    for (const x of [7.1, 8.3]) l.meter(new THREE.TorusGeometry(0.42, 0.045, 8, 28), C.tinta, x, 0.44, 3.4);
    l.caja(7.7, 0.62, 3.4, 0.95, 0.07, 0.07, C.rojo).caja(7.4, 0.44, 3.4, 0.07, 0.65, 0.07, C.rojo).caja(8.15, 0.44, 3.4, 0.07, 0.8, 0.07, C.rojo).caja(7.4, 1.08, 3.4, 0.35, 0.08, 0.16, C.tinta).caja(8.1, 1.2, 3.4, 0.08, 0.06, 0.6, C.tinta);
    escena.add(l.malla(fuera));
    const im = izq.malla(fuera); escena.add(im); vivos.push((t, e) => { im.visible = e > 9.5; });
    for (const x of [-8, 10]) { const f = new THREE.Mesh(new THREE.SphereGeometry(0.17, 14, 10), luz); f.position.set(x, 3.92, 3.6); (x < 0 ? im : escena).add(f); }
  }
  const nubeMat = new THREE.MeshStandardMaterial({ color: '#ffffff', roughness: 1, transparent: true });
  [[-15, 27, -14, 1.5], [13, 30, -16, 1.9], [-21, 21.8, -18, 1.8], [16, 15, -14, 1.4], [-13, 9.5, -16, 1.3]].forEach(([x, y, z, s], i) => {
    const g = new THREE.Group();
    [[0, 0, 1], [1.05, -0.15, 0.75], [-1.1, -0.2, 0.7], [0.4, 0.5, 0.7], [1.9, -0.3, 0.45]].forEach(([a, b, r]) => { const m = new THREE.Mesh(new THREE.SphereGeometry(r * s, 22, 16), nubeMat); m.position.set(a * s, b * s, 0); m.scale.y = 0.72; g.add(m); });
    escena.add(g);
    vivos.push((t) => g.position.set(x + Math.sin(t * 0.06 + i) * 2.5, y, z));
  });
  const estrellas = new THREE.BufferGeometry();
  estrellas.setAttribute('position', new THREE.Float32BufferAttribute(Array.from({ length: 260 }, (_, i) => [((i * 73.13) % 150) - 75, 6 + ((i * 41.7) % 48), -42]).flat(), 3));
  const estMat = new THREE.PointsMaterial({ color: '#fff', size: 0.32, transparent: true, opacity: 0 });
  escena.add(new THREE.Points(estrellas, estMat));

  /* ---------- Recorrido de la cámara ---------- */
  const yk = (k) => base(k) + 1.65;
  // y del objetivo, ancho visible, giro, altura, cielo arriba, cielo abajo, noche
  const E = [
    [AZOTEA + 1.3, 19, 0.32, 0.06, '#7cc4ea', '#d6eefa', 0],
    [yk(0), 19.6, -0.3, 0.12, '#86c9ec', '#dcf0fa', 0],
    [yk(1), 19.6, 0.26, 0.12, '#93cdec', '#e3f2f8', 0],
    [yk(2), 19.6, -0.24, 0.13, '#a5d2ea', '#f3efe6', 0.05],
    [yk(3), 19.6, 0.28, 0.12, '#b9d3e4', '#ffe9d2', 0.1],
    [yk(4), 19.6, -0.28, 0.12, '#cfd0dd', '#ffdcbd', 0.15],
    [yk(5), 19.6, 0.24, 0.12, '#e6c6cf', '#ffcfa6', 0.22],
    [yk(6) + 0.2, 19.6, -0.3, 0.1, '#eab3bd', '#ffbd92', 0.32],
    [yk(7), 19.6, 0.2, 0.1, '#33294a', '#33294a', 0.6],
    [yk(7), 17, 0.05, 0.04, '#33294a', '#33294a', 0.75],
    [12.6, 0, -0.42, 0.07, '#10143a', '#3b2f6e', 1],
  ].map(([y, ancho, giro, alza, a, b, noche]) => ({ y, ancho, giro, alza, a: new THREE.Color(a), b: new THREE.Color(b), noche }));

  let W = 1, H = 1, estrecho = false;
  const TAN = Math.tan(THREE.MathUtils.degToRad(13));
  function medir(w, h) {
    W = w; H = h; estrecho = w <= 860;
    render.setSize(w, h, false);
    camara.aspect = w / h;
    camara.updateProjectionMatrix();
  }
  const distancia = (e, i) => {
    if (i === E.length - 1) return (estrecho ? 50 : 44) / (2 * TAN);
    const ancho = estrecho ? (i === 0 ? 11.4 : i === 9 ? 6 : 8.6) : e.ancho;
    return Math.max(ancho / (2 * TAN * (W / H)), estrecho ? 0 : 8.2 / (2 * TAN));
  };

  const colA = new THREE.Color(), colB = new THREE.Color(), objetivo = new THREE.Vector3();
  function pintar(estacion, t, entrada = 1) {
    const i = Math.min(Math.floor(estacion), E.length - 2), u = suave(limitar(estacion - i));
    const p = E[i], q = E[i + 1], m = (k) => mezclar(p[k], q[k], u);
    const d = mezclar(distancia(p, i), distancia(q, i + 1), u) * (1 + (1 - entrada) * 0.9);
    const giro = m('giro') + (1 - entrada) * 0.7, alza = m('alza'), y = m('y') - (1 - entrada) * 5, noche = m('noche');

    objetivo.set(0, y, 0);
    camara.position.set(Math.sin(giro) * Math.cos(alza) * d, y + Math.sin(alza) * d, Math.cos(giro) * Math.cos(alza) * d);
    camara.lookAt(objetivo);
    // El edificio va a la derecha; en móvil, arriba.
    if (estrecho) camara.setViewOffset(W, H, 0, H * (estacion > 9.5 ? 0 : estacion < 0.5 ? 0.17 : 0.24), W, H);
    else camara.setViewOffset(W, H, -W * 0.165, 0, W, H);

    colA.lerpColors(p.a, q.a, u); colB.lerpColors(p.b, q.b, u);
    sol.intensity = mezclar(2.8, 0.35, noche);
    sol.color.set('#fff3df').lerp(new THREE.Color(noche > 0.7 ? '#8fa2ff' : '#ffb27a'), limitar(noche * 1.6));
    cielo.intensity = mezclar(1.55, 0.42, noche);
    cielo.color.set('#ffffff').lerp(new THREE.Color('#8e92d8'), noche);
    sol.target.position.copy(objetivo);
    sol.position.set(-9 + noche * 6, y + 13, 20);
    const ab = estacion > 9.5 ? 24 : 13;
    if (sol.shadow.camera.right !== ab) { Object.assign(sol.shadow.camera, { left: -ab, right: ab, top: ab, bottom: -ab }); sol.shadow.camera.updateProjectionMatrix(); }
    foco.position.set(0, y + 0.9, 2.4); foco.intensity = limitar(estacion) * mezclar(9, 26, noche) * (estacion > 9.5 ? 0 : 1);
    brillo.value = noche * 0.62;
    rotulo.emissiveIntensity = 0.12 + noche * 1.1;
    nubeMat.opacity = 1 - noche * 0.9;
    estMat.opacity = limitar((noche - 0.75) * 4);

    for (const { o, k, orden } of aparecer) o.scale.setScalar(Math.max(0.0001, rebote(limitar((estacion - (k + 0.38) - orden * 0.05) / 0.36))));
    for (const f of vivos) f(t, estacion);
    render.render(escena, camara);
    return { arriba: colA.getStyle(), abajo: colB.getStyle() };
  }
  return { medir, pintar };
}
