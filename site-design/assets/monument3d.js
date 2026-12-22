/* Монумент «Покорителям космоса» в 3D — та же модель и тот же свет, что в онбординге приложения (app/monument.js).
   Подключение: importmap с "three" и "three/addons/" (см. index.html), затем
   import { mountMonument } from './assets/monument3d.js'; mountMonument(el, { base: '../app/' });
   shift: [x, y, масштаб] — сдвиг монумента в долях кадра (−.1 — влево, −.1 — вверх). */
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';

const b64 = (s) => { s = atob(s); const u = new Uint8Array(s.length); for (let i = 0; i < s.length; i++) u[i] = s.charCodeAt(i); return u; };
let P = null;
const load = (base) => P || (P = new Promise((res, rej) => {
  const go = () => { const L = new GLTFLoader(); L.setMeshoptDecoder(MeshoptDecoder); L.parse(b64(window.MONGLB).buffer, '', (g) => res(g.scene), rej); };
  if (window.MONGLB) return go();
  const sc = document.createElement('script'); sc.src = base + 'monument.js'; sc.onload = go; sc.onerror = rej; document.head.appendChild(sc);
}));

export function mountMonument(el, { base = '../app/', still = false, shift = null } = {}) {
  const r = new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: still });
  r.setPixelRatio(Math.min(devicePixelRatio, 2)); r.outputColorSpace = THREE.SRGBColorSpace; r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = 1.1;
  r.domElement.className = 'm3d'; el.prepend(r.domElement);
  const sc = new THREE.Scene(); sc.environment = new THREE.PMREMGenerator(r).fromScene(new RoomEnvironment(), .04).texture; sc.environmentIntensity = 1.1;
  const cam = new THREE.PerspectiveCamera(30, 1, .1, 2000);
  const key = new THREE.DirectionalLight(0xffe2cc, 1.4); key.position.set(60, 30, 40); sc.add(key);
  const rimB = new THREE.DirectionalLight(0xCFE0FF, 6); rimB.position.set(-60, 40, -50); sc.add(rimB);
  const rimO = new THREE.DirectionalLight(0xFF9A62, 2.2); rimO.position.set(60, 10, -40); sc.add(rimO);
  const metal = new THREE.MeshStandardMaterial({ color: 0xC3CBD6, metalness: .95, roughness: .22, side: THREE.DoubleSide });
  { const n = 900, p = new Float32Array(n * 3);
    for (let i = 0; i < n; i++) { const a = Math.random() * Math.PI * 2, e = Math.random() * 1.2 - .05, d = 600; p.set([Math.cos(a) * Math.cos(e) * d, Math.sin(e) * d, Math.sin(a) * Math.cos(e) * d], i * 3); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(p, 3));
    sc.add(new THREE.Points(g, new THREE.PointsMaterial({ color: 0xffffff, size: 1.3, sizeAttenuation: false, transparent: true, opacity: .85 }))); }
  const glow = document.createElement('canvas'); glow.width = glow.height = 256;
  { const g = glow.getContext('2d'), gr = g.createRadialGradient(128, 128, 0, 128, 128, 128); gr.addColorStop(0, 'rgba(255,122,51,.35)'); gr.addColorStop(.35, 'rgba(255,122,51,.08)'); gr.addColorStop(1, 'rgba(255,122,51,0)'); g.fillStyle = gr; g.fillRect(0, 0, 256, 256); }
  sc.add(new THREE.Mesh(new THREE.PlaneGeometry(120, 120).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(glow), transparent: true, depthWrite: false })));
  let c = new THREE.Vector3(), H = 10, ready = false, alive = true;
  const calm = still || matchMedia('(prefers-reduced-motion: reduce)').matches;
  function size() { const w = el.clientWidth, h = el.clientHeight; if (!w || !h) return; r.setSize(w, h, false); cam.aspect = w / h; cam.updateProjectionMatrix(); }
  function frame(t) { const a = Math.PI / 2 + .35 + Math.sin(t * .12) * .2, d = H * 2.15; cam.position.set(Math.sin(a) * d, H * .1 + Math.sin(t * .2) * 1.5, Math.cos(a) * d); cam.lookAt(c.x, H * .52, c.z); if (shift) { const w = el.clientWidth, h = el.clientHeight, z = shift[2] || 1; cam.setViewOffset(w, h, w * (1 - 1 / z) / 2 - w * shift[0], h * (1 - 1 / z) / 2 - h * shift[1], w / z, h / z); } r.render(sc, cam); }
  new ResizeObserver(() => { size(); if (calm && ready) frame(0); }).observe(el); size();
  const done = load(base).then((src) => { if (!alive) return; const mon = src.clone(true); const k = 50 / new THREE.Box3().setFromObject(mon).getSize(new THREE.Vector3()).y; mon.scale.setScalar(k);
    const b0 = new THREE.Box3().setFromObject(mon); mon.position.sub(new THREE.Vector3((b0.min.x + b0.max.x) / 2, b0.min.y, (b0.min.z + b0.max.z) / 2)); sc.add(mon);
    mon.traverse((o) => { if (o.isMesh) o.material = metal; });
    const b = new THREE.Box3().setFromObject(mon); H = b.max.y; c = b.getCenter(new THREE.Vector3()); ready = true; el.classList.add('m3d-on'); if (calm) frame(0); });
  let vis = true; new IntersectionObserver((es) => { vis = es[0].isIntersecting; }).observe(el);
  const t0 = performance.now();
  if (!calm) (function loop(now) { if (!alive) return; requestAnimationFrame(loop); if (!ready || !vis || document.hidden) return; frame((now - t0) / 1000); })(t0);
  return { done, canvas: r.domElement, destroy() { alive = false; r.dispose(); r.domElement.remove(); } };
}
