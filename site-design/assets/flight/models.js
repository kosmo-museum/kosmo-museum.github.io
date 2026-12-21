/* Корабль «Восток» и ракета — построены кодом по габаритам, без чужих моделей. Метры. */
import * as THREE from 'three';
const V = THREE.Vector3;
let seed = 7; const rnd = () => { seed = (seed * 16807) % 2147483647; return seed / 2147483647; };
const canvas = (w, h, f) => { const c = document.createElement('canvas'); c.width = w; c.height = h; f(c.getContext('2d'), w, h); return c; };
const tex = (c, srgb = true) => { const t = new THREE.CanvasTexture(c); if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.wrapS = THREE.RepeatWrapping; t.anisotropy = 8; return t; };
const std = (o) => new THREE.MeshStandardMaterial(o);
export function rod(a, b, r, mat, seg = 6) { const A = new V(...a), B = new V(...b), d = B.clone().sub(A), m = new THREE.Mesh(new THREE.CylinderGeometry(r, r, d.length(), seg), mat); m.position.copy(A).addScaledVector(d, .5); m.quaternion.setFromUnitVectors(new V(0, 1, 0), d.normalize()); return m; }

/* ── теплозащита шара: лоскуты экранной изоляции / обгоревшая обмазка ── */
const SK = {};
function skin(burnt) {
  if (SK[burnt]) return SK[burnt];
  const W = 2048, H = 1024; seed = 11;
  const col = canvas(W, H, (g) => {
    g.fillStyle = burnt ? '#3a2a20' : '#b7b2a6'; g.fillRect(0, 0, W, H);
    const rows = 13;
    for (let r = 0; r < rows; r++) { const y = r * H / rows, lat = Math.cos(((r + .5) / rows - .5) * Math.PI), n = Math.max(5, Math.round(26 * lat));
      for (let k = 0; k < n; k++) { const x = (k + (r % 2) * .5) * W / n, v = rnd();
        if (!burnt) { const l = 150 + v * 62; g.fillStyle = `rgba(${l + 10},${l + 5},${l - 8},.8)`; g.fillRect(x, y, W / n, H / rows); if (x + W / n > W) g.fillRect(x - W, y, W / n, H / rows); }
        g.strokeStyle = burnt ? 'rgba(10,6,4,.35)' : 'rgba(60,54,46,.75)'; g.lineWidth = burnt ? 2 : 2.4; g.strokeRect(x, y, W / n, H / rows); } }
    if (burnt) { // обугленная обмазка: шум по объёму, чтобы у полюсов не было «древесных колец»
      const w = 1024, h = 512, im = g.createImageData(w, h), H1 = new Float32Array(4096); for (let i = 0; i < 4096; i++) H1[i] = rnd();
      const at = (x, y, z) => H1[((x * 73 ^ y * 151 ^ z * 283) >>> 0) & 4095], n3 = (x, y, z) => { const a = Math.floor(x), b = Math.floor(y), c = Math.floor(z); let u = x - a, v = y - b, q = z - c; u *= u * (3 - 2 * u); v *= v * (3 - 2 * v); q *= q * (3 - 2 * q); const L = (p, r, k) => p + (r - p) * k; return L(L(L(at(a, b, c), at(a + 1, b, c), u), L(at(a, b + 1, c), at(a + 1, b + 1, c), u), v), L(L(at(a, b, c + 1), at(a + 1, b, c + 1), u), L(at(a, b + 1, c + 1), at(a + 1, b + 1, c + 1), u), v), q); };
      for (let y = 0; y < h; y++) { const th = y / h * Math.PI, st = Math.sin(th), Y = Math.cos(th); for (let x = 0; x < w; x++) { const f = x / w * Math.PI * 2, X = Math.cos(f) * st, Z = Math.sin(f) * st;
        const a = n3(X * 3 + 9, Y * 3 + 9, Z * 3 + 9), b = n3(X * 9 + 30, Y * 9 + 30, Z * 9 + 30), c = n3(X * 26 + 60, Y * 26 + 60, Z * 26 + 60), d = n3(X * 70 + 99, Y * 70 + 99, Z * 70 + 99); const v = a * .4 + b * .3 + c * .18 + d * .12, ash = Math.max(0, b * .5 + c * .5 - .6) * 3.2, rust = Math.max(0, a - .55) * 1.5, cr = Math.abs(b - .5) < .018 ? .55 : 1; const l = (12 + Math.pow(v, 1.7) * 105) * cr, k = (y * w + x) * 4;
        im.data[k] = l * 1.08 + rust * 34 + ash * 70; im.data[k + 1] = l * .96 + rust * 15 + ash * 64; im.data[k + 2] = l * .87 + rust * 4 + ash * 56; im.data[k + 3] = 255; } }
      const o = canvas(w, h, (q) => q.putImageData(im, 0, 0)); g.drawImage(o, 0, 0, W, H);
    } else for (let i = 0; i < 700; i++) { g.fillStyle = `rgba(${rnd() > .5 ? '255,250,235' : '50,44,38'},${rnd() * .09})`; g.fillRect(rnd() * W, rnd() * H, 10 + rnd() * 90, 1 + rnd() * 5); }
  });
  const bump = canvas(1024, 512, (g, w, h) => { g.fillStyle = '#888'; g.fillRect(0, 0, w, h); g.globalAlpha = burnt ? .55 : .45; g.filter = 'grayscale(1)'; g.drawImage(col, 0, 0, w, h); });
  return (SK[burnt] = { map: tex(col), bumpMap: tex(bump, false) });
}
function capAt(group, dir, ang, r, mat, ringMat) {
  const g = new THREE.Group(), cap = new THREE.Mesh(new THREE.SphereGeometry(r, 48, 8, 0, Math.PI * 2, 0, ang), mat), ring = new THREE.Mesh(new THREE.TorusGeometry(Math.sin(ang) * r, .022, 8, 64).rotateX(Math.PI / 2), ringMat);
  ring.position.y = Math.cos(ang) * r; g.add(cap, ring);
  const bolts = new THREE.InstancedMesh(new THREE.SphereGeometry(.014, 6, 5), ringMat, 24), m = new THREE.Matrix4(); for (let i = 0; i < 24; i++) { const a = i / 24 * Math.PI * 2, q = ang * .93; bolts.setMatrixAt(i, m.makeTranslation(Math.sin(q) * r * Math.cos(a), Math.cos(q) * r + .004, Math.sin(q) * r * Math.sin(a))); } g.add(bolts);
  g.quaternion.setFromUnitVectors(new V(0, 1, 0), new V(...dir).normalize()); group.add(g); return g;
}
export function makeBall() {
  const R = 1.15, fresh = new THREE.Group(), burnt = new THREE.Group();
  const sA = skin(false), sB = skin(true);
  const mA = std({ ...sA, bumpScale: 3, metalness: .55, roughness: .46 }), mB = std({ ...sB, bumpScale: 9, metalness: .08, roughness: .93 });
  const metal = std({ color: 0x8d8a84, metalness: .85, roughness: .38 }), dark = std({ color: 0x17140f, metalness: .3, roughness: .6 }), lid = std({ color: 0xa8a294, metalness: .6, roughness: .42 }), glass = std({ color: 0x0b1018, metalness: .1, roughness: .06, envMapIntensity: 2.4 });
  const sph = new THREE.SphereGeometry(R, 96, 64).rotateX(Math.PI / 2);
  fresh.add(new THREE.Mesh(sph, mA));
  capAt(fresh, [.95, .25, .2], .46, R + .012, lid, metal); capAt(fresh, [-.6, .78, .15], .46, R + .012, lid, metal); capAt(fresh, [-.45, -.85, .2], .46, R + .012, lid, metal);
  const vz = capAt(fresh, [.35, -.72, .6], .17, R + .02, glass, metal); vz.children[1].scale.setScalar(1.06);
  capAt(fresh, [.3, .85, .52], .12, R + .02, glass, metal);
  // стяжные ленты и передний замок
  for (let i = 0; i < 4; i++) { const a = i * Math.PI / 2 + Math.PI / 4, t = new THREE.Mesh(new THREE.TorusGeometry(R + .018, .014, 6, 60, Math.PI * .66), metal); t.rotation.set(0, 0, a); const h = new THREE.Group(); t.rotation.z = 0; t.geometry.rotateZ(-.1); h.add(t); t.rotation.y = -Math.PI / 2; h.rotation.z = a; fresh.add(h); }
  const lock = new THREE.Mesh(new THREE.CylinderGeometry(.13, .17, .07, 24).rotateX(Math.PI / 2), metal); lock.position.z = R + .03; fresh.add(lock);
  // ленточные антенны
  for (const s of [-1, 1]) { fresh.add(rod([s * .5, .55, .86], [s * 1.5, 1.35, 1.9], .009, metal), rod([s * .7, -.3, .85], [s * 1.9, -.7, 1.75], .009, metal)); }
  // обгоревший шар
  const gB = sph.clone(), P = gB.attributes.position, v = new V(); for (let i = 0; i < P.count; i++) { v.fromBufferAttribute(P, i); const n = Math.sin(v.x * 9 + 1) * Math.sin(v.y * 11) * Math.sin(v.z * 8 + 2) + .5 * Math.sin(v.x * 23) * Math.sin(v.y * 19 + v.z * 21); v.multiplyScalar(1 + n * .006); P.setXYZ(i, v.x, v.y, v.z); } gB.computeVertexNormals();
  burnt.add(new THREE.Mesh(gB, mB)); const mr = std({ color: 0x4a3d33, metalness: .5, roughness: .7 });
  const hole = capAt(burnt, [.72, .35, .68], .38, R + .006, dark, mr); hole.children[1].scale.set(1.02, 1.3, 1.02);
  const pB = std({ map: sB.map, color: 0xb0a59c, roughness: .8, metalness: .25 }); capAt(burnt, [-.72, .5, .5], .38, R + .012, pB, mr); capAt(burnt, [-.2, -.3, 1], .16, R + .014, glass, mr);
  burnt.visible = false; const g = new THREE.Group(); g.add(fresh, burnt); g.userData = { fresh, burnt }; return g;
}
export function makeModule() {
  const g = new THREE.Group(), body = std({ color: 0x8f9088, metalness: .55, roughness: .5 }), dark = std({ color: 0x3b3c3a, metalness: .6, roughness: .5 }), foil = std({ color: 0xc9c4b4, metalness: .85, roughness: .3 }), green = std({ color: 0x66715f, metalness: .35, roughness: .55 });
  const lat = canvas(1024, 256, (c, w, h) => { c.fillStyle = '#d8d6cc'; c.fillRect(0, 0, w, h); for (let i = 0; i < 16; i++) { const x = i * 64; c.fillStyle = i % 4 === 1 ? '#8b9384' : '#c3c1b6'; c.fillRect(x + 4, 14, 56, h - 28); c.fillStyle = 'rgba(30,30,28,.55)'; for (let y = 24; y < h - 24; y += 9) c.fillRect(x + 8, y, 48, 3); } });
  const rad = std({ map: tex(lat), metalness: .5, roughness: .48 });
  const pts = (a) => a.map(([r, y]) => new THREE.Vector2(r, y));
  const up = new THREE.Mesh(new THREE.LatheGeometry(pts([[1.21, 0], [1.2, .1], [.92, .78], [.86, .8]]), 64), body), lo = new THREE.Mesh(new THREE.LatheGeometry(pts([[.62, -1.18], [1.21, 0]]), 64), rad), belt = new THREE.Mesh(new THREE.TorusGeometry(1.215, .035, 8, 72).rotateX(Math.PI / 2), foil), base = new THREE.Mesh(new THREE.LatheGeometry(pts([[0, -1.24], [.5, -1.24], [.62, -1.18]]), 48), dark);
  const noz = new THREE.Mesh(new THREE.LatheGeometry(pts([[.09, -1.22], [.11, -1.3], [.25, -1.62]]), 40), std({ color: 0x5b4a3c, metalness: .85, roughness: .35, side: THREE.DoubleSide }));
  const b = new THREE.Group(); b.add(up, lo, belt, base, noz);
  for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2, s = new THREE.Mesh(new THREE.SphereGeometry(.17, 24, 16), i % 8 < 2 ? green : foil); s.position.set(Math.cos(a) * 1.05, .78, Math.sin(a) * 1.05); b.add(s); }
  for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2; b.add(rod([Math.cos(a) * 1.23, 0, Math.sin(a) * 1.23], [Math.cos(a) * .66, -1.16, Math.sin(a) * .66], .017, foil)); }
  for (const s of [-1, 1]) b.add(rod([s * 1.1, -.2, .2], [s * 2.6, -1.3, .7], .011, foil), rod([s * .3, -.4, s * 1.0], [s * .7, -1.6, s * 2.5], .011, foil));
  b.rotation.x = Math.PI / 2; b.position.z = -1.55; g.add(b); // ось корабля — z, шар впереди
  const arm = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([new V(0, 1.18, -1.3), new V(0, 1.4, -.7), new V(0, 1.3, .1)]), 20, .06, 8), dark); g.add(arm);
  return g;
}
/* ── ракета 8К72К ── */
function hull(stripes, tone = 178) {
  seed = 23 + stripes; const c = canvas(1024, 1024, (g, w, h) => { g.fillStyle = `rgb(${tone},${tone + 2},${tone - 3})`; g.fillRect(0, 0, w, h);
    for (let y = 0; y < h; y += h / stripes) { g.fillStyle = `rgba(${rnd() > .5 ? '255,255,255' : '70,76,72'},${.05 + rnd() * .12})`; g.fillRect(0, y, w, h / stripes); g.fillStyle = 'rgba(30,32,30,.5)'; g.fillRect(0, y, w, 2.5); }
    for (let i = 0; i < 900; i++) { const l = 30 + rnd() * 190; g.fillStyle = `rgba(${rnd() > .6 ? '245,248,250' : '60,58,52'},${rnd() * .1})`; g.fillRect(rnd() * w, rnd() * h, 2 + rnd() * 5, l); }
    for (let x = 0; x < w; x += 128) { g.fillStyle = 'rgba(30,32,30,.28)'; g.fillRect(x, 0, 2, h); } });
  return std({ map: tex(c), metalness: .28, roughness: .55 });
}
export function makeRocket() {
  const g = new THREE.Group(), L = (a, m, s = 48) => new THREE.Mesh(new THREE.LatheGeometry(a.map(([r, y]) => new THREE.Vector2(r, y)), s), m);
  const white = hull(14, 196), grey = hull(18), dark = std({ color: 0x2c2d2b, metalness: .6, roughness: .5 }), cop = std({ color: 0x9a5a38, metalness: .8, roughness: .35, side: THREE.DoubleSide }), red = std({ color: 0x8c3b2a, metalness: .4, roughness: .5 });
  const bell = (x, z, y) => { const n = L([[.14, .7], [.2, .45], [.36, 0]], cop, 24); n.position.set(x, y, z); return n; };
  const engine = (y) => { const e = new THREE.Group(); [[.42, .42], [-.42, .42], [.42, -.42], [-.42, -.42]].forEach(([x, z]) => e.add(bell(x, z, y))); return e; };
  const core = new THREE.Group(); core.add(L([[1.02, 0], [1.02, 12], [1.02, 17.6], [1.47, 21.4], [1.47, 23.2], [1.28, 27.6]], grey), engine(-.7)); core.add(L([[0, .02], [1.02, .02]], dark));
  const up = new THREE.Group(); const truss = new THREE.Group(); for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2, b = (i + (i % 2 ? 1.5 : -1.5)) / 16 * Math.PI * 2; truss.add(rod([Math.cos(a) * 1.28, 27.6, Math.sin(a) * 1.28], [Math.cos(b) * 1.28, 28.9, Math.sin(b) * 1.28], .05, dark)); } core.add(truss);
  up.add(L([[1.28, 28.9], [1.29, 31.6]], grey), L([[1.29, 31.6], [1.31, 31.7], [1.31, 35], [1.18, 36.2], [.86, 37.4], [.4, 38.2], [0, 38.4]], white), L([[1.32, 31.55], [1.33, 31.75]], red)); up.add(L([[0, 28.95], [1.28, 28.95]], dark));
  const boosters = []; for (let i = 0; i < 4; i++) { const p = new THREE.Group(), b = new THREE.Group(); b.add(L([[1.34, 0], [1.34, 1.6], [1.18, 5], [.52, 16], [.12, 19.2], [0, 19.6]], grey), engine(-.7), L([[0, .02], [1.34, .02]], dark), L([[1.35, .2], [1.36, .5]], red)); b.position.set(2.42, 0, 0); b.rotation.z = .062; const fin = new THREE.Mesh(new THREE.BoxGeometry(.9, 1.5, .06), grey); fin.position.set(1.7, .9, 0); b.add(fin); p.add(b); p.rotation.y = i * Math.PI / 2 + Math.PI / 4; p.userData.b = b; boosters.push(p); g.add(p); }
  g.add(core, up); g.userData = { core, up, boosters }; return g;
}
export function makePad() {
  const g = new THREE.Group(), steel = std({ color: 0x4d5350, metalness: .5, roughness: .6 }), conc = std({ color: 0x6b675f, roughness: .95 }), arms = [];
  const truss = (a, b, w, n) => { const t = new THREE.Group(), A = new V(...a), B = new V(...b), d = B.clone().sub(A).normalize(), s = new V(0, 0, 1).cross(d).normalize(), z = d.clone().cross(s); const C = [[1, 1], [1, -1], [-1, -1], [-1, 1]], at = (k, q, j) => A.clone().lerp(B, k).addScaledVector(s, C[j][0] * w * q / 2).addScaledVector(z, C[j][1] * w * q / 2).toArray(); const Q = (k) => 1 - k * .55;
    for (let j = 0; j < 4; j++) { t.add(rod(at(0, 1, j), at(1, Q(1), j), .07, steel)); for (let i = 0; i < n; i++) { const k = i / n, k2 = (i + 1) / n; t.add(rod(at(k, Q(k), j), at(k2, Q(k2), (j + 1) % 4), .035, steel, 4), rod(at(k2, Q(k2), j), at(k2, Q(k2), (j + 1) % 4), .035, steel, 4)); } } return t; };
  for (let i = 0; i < 4; i++) { const p = new THREE.Group(), h = new THREE.Group(); h.position.set(8.2, -1, 0); h.add(truss([0, 0, 0], [-5.7, 15.6, 0], 1.7, 8)); const w = new THREE.Mesh(new THREE.BoxGeometry(2.6, 2.2, 2.4), steel); w.position.set(1.2, -.4, 0); h.add(w); p.add(h); p.rotation.y = i * Math.PI / 2; g.add(p); arms.push(h); }
  const ring = new THREE.Mesh(new THREE.TorusGeometry(8.6, .9, 8, 48).rotateX(Math.PI / 2), steel); ring.position.y = -1.9; g.add(ring);
  const deck = new THREE.Mesh(new THREE.RingGeometry(7.6, 95, 64, 1).rotateX(-Math.PI / 2), conc); deck.position.y = -2.4; g.add(deck);
  const pit = new THREE.Mesh(new THREE.CylinderGeometry(7.6, 7.6, 12, 48, 1, true), std({ color: 0x1d1b19, roughness: 1, side: THREE.BackSide })); pit.position.y = -8.4; g.add(pit); const bot = new THREE.Mesh(new THREE.CircleGeometry(7.6, 32).rotateX(-Math.PI / 2), std({ color: 0x0a0908 })); bot.position.y = -14; g.add(bot);
  for (const [x, z] of [[-34, -30], [38, -26], [-30, 34]]) { const m = new THREE.Group(); m.add(truss([0, -2.4, 0], [0, 44, 0], 3, 14)); m.position.set(x, 0, z); g.add(m); }
  const tower = new THREE.Group(); tower.add(truss([0, -2.4, 0], [0, 33, 0], 2.6, 14)); for (const y of [9, 17, 25, 31]) { const p = new THREE.Mesh(new THREE.BoxGeometry(4.4, .18, 3.4), steel); p.position.y = y; tower.add(p); } tower.position.set(-7.2, 0, -5.4); g.add(tower);
  g.userData = { arms, tower }; return g;
}
export function makeChute() {
  const c = canvas(1024, 64, (g) => { for (let i = 0; i < 28; i++) { g.fillStyle = i % 2 ? '#efe9dd' : '#d8602f'; g.fillRect(i * 1024 / 28, 0, 1024 / 28 + 1, 64); } });
  const geo = new THREE.SphereGeometry(12, 112, 24, 0, Math.PI * 2, 0, Math.PI * .46), P = geo.attributes.position; for (let i = 0; i < P.count; i++) { const a = Math.atan2(P.getZ(i), P.getX(i)), d = 1 - P.getY(i) / 12, s = 1 + Math.abs(Math.sin(a * 14)) * .035 * d; P.setXYZ(i, P.getX(i) * s, P.getY(i) * .8, P.getZ(i) * s); } geo.computeVertexNormals();
  const g = new THREE.Group(), m = new THREE.Mesh(geo, std({ map: tex(c), roughness: .8, side: THREE.DoubleSide, emissive: 0xffffff, emissiveMap: tex(c), emissiveIntensity: .12 })); m.position.y = 26; g.add(m);
  const pts = []; for (let i = 0; i < 28; i++) { const a = i / 28 * Math.PI * 2; pts.push(Math.cos(a) * 11.9, 26 + 12 * Math.cos(Math.PI * .46) * .8, Math.sin(a) * 11.9, 0, 1.1, 0); }
  g.add(new THREE.LineSegments(new THREE.BufferGeometry().setAttribute('position', new THREE.Float32BufferAttribute(pts, 3)), new THREE.LineBasicMaterial({ color: 0xe9e2d4, transparent: true, opacity: .6 }))); return g;
}
