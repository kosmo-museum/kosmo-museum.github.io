/* Сцена «108 минут»: три мира (стартовый стол, орбита, зал), всё — функция прокрутки p и часов полёта t. */
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { T, ground, sunPoint, vec, sunElev } from './orbit.js';
import { makeBall, makeModule, makeRocket, makePad, makeChute } from './models.js';
const V = THREE.Vector3, sat = (x) => Math.min(1, Math.max(0, x)), ss = (a, b, x) => { x = sat((x - a) / (b - a)); return x * x * (3 - 2 * x); }, mix = (a, b, k) => a + (b - a) * k;
const TM = '\n#include <tonemapping_fragment>\n#include <colorspace_fragment>\n';
const NOISE = `float hs(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hs(i),hs(i+vec2(1,0)),f.x),mix(hs(i+vec2(0,1)),hs(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*ns(p);p=p*2.03+17.;a*=.5;}return s;}`;
/* ключевые точки: прокрутка → время полёта, с */
export const KEYS = [[0, -13020], [.055, -9], [.085, 0], [.15, 22], [.2, 119], [.245, 175], [.27, 688], [.4, 1800], [.53, 3780], [.6, 4722], [.66, 4775], [.705, 5130], [.725, 5340], [.785, 5820], [.79, 6200], [.88, 6470], [.89, 6480], [1, 6480]];
export const timeAt = (p) => { for (let i = 1; i < KEYS.length; i++) if (p <= KEYS[i][0]) { const [a, b] = KEYS[i - 1], [c, d] = KEYS[i]; return mix(b, d, (p - a) / (c - a)); } return KEYS.at(-1)[1]; };
export const scrollAt = (t) => { for (let i = 1; i < KEYS.length; i++) if (t <= KEYS[i][1]) { const [a, b] = KEYS[i - 1], [c, d] = KEYS[i]; return mix(a, c, (t - b) / (d - b || 1)); } return .89; };
/* ключи камеры на орбите: [p, вбок, вверх, вперёд (м), смещение кадра x,y, отъезд к глобусу 0..1] */
const CAM = [[.262, 6.5, 4.4, 7.5, .16, .02, 0], [.33, 9, 3.8, .5, .17, .03, 0], [.385, 7, 5, -7, .15, .05, .0], [.44, -6, 6, 9, .12, 0, 1], [.5, -6, 6, 9, .12, 0, 1], [.545, 7, 4, 7.5, .16, .04, 0], [.6, 10, 4.6, 6.2, .1, .02, 0], [.66, 11.5, 5.4, 5, .08, .02, 0], [.7, 8.6, 4.4, 6.4, .14, -.02, 0], [.725, 5.4, 2.6, 5.2, .15, .02, 0], [.76, 4.6, 2.2, 6.2, .15, .02, 0], [.8, 3.4, 1.6, 6.6, .14, 0, 0]];
const camAt = (p) => { let i = 1; while (i < CAM.length - 1 && p > CAM[i][0]) i++; const a = CAM[i - 1], b = CAM[i], k = ss(a[0], b[0], p); return a.map((v, j) => mix(v, b[j], k)); };

export function createFlight(cv, base) {
  const r = new THREE.WebGLRenderer({ canvas: cv, antialias: true, powerPreference: 'high-performance' }); r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = 1; r.autoClear = false;
  const env = new THREE.PMREMGenerator(r).fromScene(new RoomEnvironment(), .04).texture;
  const cam = new THREE.PerspectiveCamera(34, 1, .1, 1000), narrow = () => innerWidth < 760;
  const uni = { sun: { value: new V(1, 0, 0) }, clk: { value: 0 } };

  /* ═ небо и степь: луч против шара Земли, поэтому горизонт сам закругляется с высотой ═ */
  const skyU = { h: { value: .002 }, sun: { value: new V() }, el: { value: .1 }, field: { value: 0 }, off: { value: new THREE.Vector2() }, glow: { value: 0 } };
  const sky = new THREE.Mesh(new THREE.SphereGeometry(500, 48, 32), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, depthTest: false, uniforms: skyU,
    vertexShader: 'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*mat4(mat3(modelViewMatrix))*vec4(position,1.);}',
    fragmentShader: `varying vec3 d;uniform float h,el,field,glow;uniform vec3 sun;uniform vec2 off;${NOISE}
    void main(){vec3 v=normalize(d);float R=6371.,b=R*v.y,c=h*(2.*R+h),D=b*b-c,dip=-sqrt(2.*h/R);
      float day=smoothstep(-.02,.5,el),thin=exp(-h/16.),mu=dot(v,sun);
      vec3 zen=mix(vec3(.018,.03,.06),vec3(.05,.115,.23),day),hor=mix(vec3(.62,.27,.12),vec3(.42,.5,.58),day);
      float e=v.y-dip,az=pow(max(0.,dot(normalize(v.xz+1e-4),normalize(sun.xz+1e-4)))*.5+.5,3.);
      hor=mix(mix(vec3(.09,.085,.11),vec3(.3,.37,.45),day),hor,az);
      float w=mix(.035,.24,thin);vec3 s=mix(zen*thin,hor,exp(-max(e,0.)/w)*mix(.75,1.,thin));
      s+=vec3(1.,.62,.32)*pow(max(mu,0.),40.)*.24*thin+vec3(1.,.86,.66)*smoothstep(.99955,.9998,mu)*3.+vec3(1.,.7,.42)*pow(max(mu,0.),900.)*.5;
      vec3 g=s;if(v.y<0.&&D>0.){float t=c/(-b+sqrt(D));vec2 q=v.xz*t+off;float lod=1./(1.+t*.25);
        float n=fb(q*.22),n2=fb(q*2.2+4.)*lod+.5*(1.-lod),n3=fb(q*60.)*exp(-t*9.);
        vec3 st=mix(vec3(.105,.085,.055),vec3(.17,.145,.09),n)*(.72+.5*n2+.5*n3);
        vec3 fd=mix(vec3(.13,.09,.06),vec3(.17,.17,.08),step(.52,hs(floor(q*1.3))))*(.8+.35*n3);fd*=.9+.18*sin(q.x*900.)*exp(-t*14.);
        vec3 gr=mix(st,fd,field)*mix(vec3(.55,.42,.36),vec3(1.7,1.65,1.55),day);gr+=vec3(1.,.45,.12)*glow*exp(-length(q-off*0.)*14.)*.5;
        float hz=1.-exp(-t/mix(120.,16.,thin));vec3 far=mix(zen*.6+hor*.2,hor*.92,thin);g=mix(gr,far,hz);}
      gl_FragColor=vec4(g,1.);${TM}}` })); sky.frustumCulled = false;

  /* ═ старт ═ */
  const G = new THREE.Scene(); G.environment = env; const gSun = new THREE.DirectionalLight(0xffd9b0, 3), gFill = new THREE.HemisphereLight(0x9db4d6, 0x4a3a28, .5), fireL = new THREE.PointLight(0xff8a3c, 0, 260, 1.5); G.add(sky, gSun, gFill, fireL);
  const rocket = makeRocket(), pad = makePad(); G.add(rocket, pad);
  const flameU = { clk: uni.clk, k: { value: 0 }, w: { value: 0 } }, plume = new THREE.Mesh(new THREE.CylinderGeometry(1, 1, 1, 40, 24, true).translate(0, -.5, 0), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, uniforms: flameU,
    vertexShader: 'uniform float w;varying float y;varying float a;varying float f;void main(){y=-position.y;a=atan(position.z,position.x);float s=mix(3.1,1.1,pow(y,.6))+w*y*9.;vec3 p=vec3(position.x*s,position.y,position.z*s);vec4 m=modelViewMatrix*vec4(p,1.);vec3 n=normalize(normalMatrix*vec3(position.x,0.,position.z));f=abs(dot(n,normalize(-m.xyz)));gl_Position=projectionMatrix*m;}',
    fragmentShader: `uniform float clk,k,w;varying float y,a,f;${NOISE}void main(){float n=fb(vec2(a*2.5,y*7.-clk*7.));float i=pow(1.-y,mix(1.3,2.4,w))*pow(f,mix(1.5,2.,w))*(.4+n)*(1.+.35*sin(y*46.-1.)*exp(-y*5.)*(1.-w));vec3 c=mix(vec3(1.,.36,.08),vec3(1.,.86,.6),smoothstep(.3,.95,i));gl_FragColor=vec4(c*i*k*mix(1.55,1.5,w),1.);${TM}}` })); plume.frustumCulled = false; G.add(plume);
  /* дым: частицы — чистая функция секунд от зажигания, поэтому пуск можно мотать назад */
  const N = 340, q = new THREE.InstancedBufferGeometry(); q.index = new THREE.PlaneGeometry(1, 1).index; q.setAttribute('position', new THREE.PlaneGeometry(1, 1).attributes.position); q.setAttribute('uv', new THREE.PlaneGeometry(1, 1).attributes.uv); const sd = new Float32Array(N * 4); let z = 5; const rn = () => (z = z * 16807 % 2147483647) / 2147483647; for (let i = 0; i < N * 4; i++) sd[i] = rn(); q.setAttribute('sd', new THREE.InstancedBufferAttribute(sd, 4));
  const smokeU = { t: { value: -1 }, clk: uni.clk, ry: { value: 0 }, lit: { value: new THREE.Color() }, shade: { value: new THREE.Color() }, fire: { value: 0 } }, smoke = new THREE.Mesh(q, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: smokeU,
    vertexShader: `attribute vec4 sd;uniform float t,clk,ry;varying vec2 u;varying float al,hot,sh;varying float sdv;void main(){u=uv;sdv=sd.w;float trail=step(.62,sd.w);float born=trail>.5?sd.x*17.:sd.x*sd.x*13.-2.;float age=t-born;float a=sd.y*6.2832,L=max(age,0.);
      float sp=(1.-exp(-L*.33));vec3 p;float s;if(trail<.5){float side=(sd.z*.75+.25);p=vec3(cos(a)*sp*92.*side,-1.5+pow(L,.8)*1.5*sd.z+sp*6.*sd.w,sin(a)*sp*70.*side-sp*16.);s=6.+sp*26.*(.4+sd.z);}
      else{float yb=.5*2.35*born*born;p=vec3((sd.y-.5)*(3.+L*1.6),yb-6.-L*2.2,(sd.z-.5)*(3.+L*1.6));s=6.+L*1.5;}
      p+=vec3(sin(clk*.11+a)*1.4,sin(clk*.17+a*3.),0.)*min(L*.2,1.);
      al=step(0.,age)*smoothstep(0.,1.2,age)*(1.-smoothstep(30.,75.,L))*(trail>.5?.4:.46);hot=exp(-L*(trail>.5?.55:.3))*exp(-length(p.xz)*.03);sh=sd.z;
      float ro=a+clk*.03*(sd.x-.5);mat2 m=mat2(cos(ro),-sin(ro),sin(ro),cos(ro));vec4 mv=modelViewMatrix*vec4(p,1.);mv.xy+=m*position.xy*s;al*=smoothstep(34.,66.,-mv.z);gl_Position=projectionMatrix*mv;}`,
    fragmentShader: `uniform vec3 lit,shade;uniform float fire;varying vec2 u;varying float al,hot,sh,sdv;${NOISE}void main(){vec2 c=u-.5;float r=length(c)*2.,n=fb(u*3.2+sdv*31.);float a=smoothstep(1.,.15,r+(n-.5)*.95)*al;if(a<.004)discard;vec3 k=mix(shade,lit,smoothstep(-.35,.45,c.y+(n-.5)*.9)*(.65+.35*sh));k+=vec3(3.4,1.35,.4)*hot*fire*(.3+n*1.2);gl_FragColor=vec4(k,a);${TM}}` })); smoke.frustumCulled = false; smoke.renderOrder = 5; G.add(smoke);
  const gBall = makeBall(); gBall.userData.burnt.visible = true; gBall.userData.fresh.visible = false; const chute = makeChute(), drop = new THREE.Group(); drop.add(gBall, chute); G.add(drop);

  /* ═ орбита ═ */
  const B = new THREE.Scene(), F = new THREE.Scene(); F.environment = env; B.add(new THREE.AmbientLight(0));
  const tl = new THREE.TextureLoader(), emap = tl.load(base + 'app/earth.webp', () => { dirty = true; }); emap.colorSpace = THREE.SRGBColorSpace; emap.anisotropy = r.capabilities.getMaxAnisotropy(); emap.wrapS = THREE.RepeatWrapping;
  const earth = new THREE.Mesh(new THREE.SphereGeometry(1, 192, 128), new THREE.ShaderMaterial({ uniforms: { m: { value: emap }, sun: uni.sun, clk: uni.clk }, vertexShader: 'varying vec2 u;varying vec3 n,w;void main(){u=uv;n=normalize(position);w=(modelMatrix*vec4(position,1.)).xyz;gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}',
    fragmentShader: `uniform sampler2D m;uniform vec3 sun;varying vec2 u;varying vec3 n,w;${NOISE}void main(){vec3 c=texture2D(m,u).rgb,N=normalize(n),E=normalize(cameraPosition-w);float cl=smoothstep(.35,.85,min(c.r,min(c.g,c.b)));float dt=length(cameraPosition-w);float dn=fb(vec2(u.x*2.*cos((u.y-.5)*3.14),u.y)*420.);c*=mix(1.,.72+.56*dn,exp(-dt*1.4));
      float s=dot(N,sun),day=smoothstep(-.08,.22,s);vec3 warm=mix(vec3(1.,.42,.2),vec3(1.),smoothstep(-.02,.32,s));vec3 k=c*(.05+1.55*max(s,0.))*warm*day;
      float wat=(1.-cl)*smoothstep(.02,.16,c.b-c.r);k+=vec3(1.,.82,.6)*pow(max(dot(reflect(-sun,N),E),0.),42.)*.75*wat*day;
      k+=(c*.8+.12)*vec3(.03,.05,.1)*(1.-day);float f=pow(1.-max(dot(N,E),0.),2.6);vec3 at=mix(vec3(.9,.35,.12),vec3(.2,.46,.95),smoothstep(-.05,.25,s));k=mix(k,at*(.25+.9*day),f*.72*smoothstep(-.18,.1,s));gl_FragColor=vec4(k,1.);${TM}}` }));
  const atm = new THREE.Mesh(new THREE.SphereGeometry(1.045, 128, 96), new THREE.ShaderMaterial({ side: THREE.BackSide, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { sun: uni.sun }, vertexShader: 'varying vec3 w;void main(){w=(modelMatrix*vec4(position,1.)).xyz;gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}',
    fragmentShader: `uniform vec3 sun;varying vec3 w;void main(){vec3 d=normalize(w-cameraPosition);float b=-dot(cameraPosition,d);vec3 c=cameraPosition+d*max(b,0.);float h=length(c)-1.;float a=exp(-max(h,0.)/.0105);float s=dot(normalize(c),sun),k=smoothstep(-.22,.18,s);vec3 col=mix(vec3(1.,.34,.1),vec3(.22,.52,1.),smoothstep(-.1,.2,s));gl_FragColor=vec4(col*a*k*1.25,1.);${TM}}` }));
  const sp = [], sc = []; for (let i = 0; i < 2600; i++) { const v = new V(rn() * 2 - 1, rn() * 2 - 1, rn() * 2 - 1).normalize().multiplyScalar(40); sp.push(v.x, v.y, v.z); const m = Math.pow(rn(), 5) * .9 + .1, w = rn(); sc.push(m, m * (.88 + w * .12), m * (.8 + w * .3)); }
  const stars = new THREE.Points(new THREE.BufferGeometry().setAttribute('position', new THREE.Float32BufferAttribute(sp, 3)).setAttribute('color', new THREE.Float32BufferAttribute(sc, 3)), new THREE.PointsMaterial({ size: 1.6 * Math.min(devicePixelRatio, 2), sizeAttenuation: false, vertexColors: true, transparent: true, depthWrite: false, toneMapped: false }));
  const glowT = (() => { const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d'), l = g.createRadialGradient(128, 128, 0, 128, 128, 128); l.addColorStop(0, 'rgba(255,255,255,1)'); l.addColorStop(.06, 'rgba(255,248,232,.9)'); l.addColorStop(.18, 'rgba(255,220,170,.22)'); l.addColorStop(.5, 'rgba(255,190,120,.05)'); l.addColorStop(1, 'rgba(255,180,110,0)'); g.fillStyle = l; g.fillRect(0, 0, 256, 256); return new THREE.CanvasTexture(c); })();
  const glow = (col) => new THREE.Sprite(new THREE.SpriteMaterial({ map: glowT, color: col, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false }));
  const sunS = glow(0xffffff); sunS.scale.setScalar(26); const mark = glow(0xffffff); mark.material.depthTest = true; B.add(stars, sunS, earth, atm, mark);
  /* трасса */
  const ALT = 1.13, M = 700, tp = new Float32Array(M * 3), tt = new Float32Array(M); for (let i = 0; i < M; i++) { const t = i / (M - 1) * T.land, g = ground(t), a = 1 + .13 * altK(t); const v = vec(g.lat, g.lon); tp.set(v.map((x) => x * Math.max(a, 1.004)), i * 3); tt[i] = t; }
  function altK(t) { return ss(0, 900, t) * (1 - ss(T.retro, 5900, t)); }
  const trackU = { t: { value: 0 }, o: { value: 0 } }, track = new THREE.Line(new THREE.BufferGeometry().setAttribute('position', new THREE.BufferAttribute(tp, 3)).setAttribute('q', new THREE.BufferAttribute(tt, 1)), new THREE.ShaderMaterial({ transparent: true, uniforms: trackU, vertexShader: 'attribute float q;varying float k;void main(){k=q;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: 'uniform float t,o;varying float k;void main(){float d=step(k,t);float a=d>.5?1.:step(.5,fract(k/38.))*.5;gl_FragColor=vec4(d>.5?vec3(1.,.31,.21):vec3(.9,.87,.89),a*o);}' })); B.add(track);
  /* корабль */
  const ship = new THREE.Group(), ball = makeBall(), mod = makeModule(); ship.add(ball, mod); F.add(ship); const S = .011; ship.scale.setScalar(S);
  const fSun = new THREE.DirectionalLight(0xfff2e0, 3.4), fEarth = new THREE.DirectionalLight(0x7fa6e0, .5), fRim = new THREE.DirectionalLight(0x9fb6e6, .4); F.add(fSun, fSun.target, fEarth, fEarth.target, fRim, fRim.target);
  const burnU = { clk: uni.clk, k: { value: 0 } }, burn = new THREE.Mesh(new THREE.ConeGeometry(1, 1, 32, 12, true).translate(0, -.5, 0), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, uniforms: burnU, vertexShader: 'varying float y,f;void main(){y=-position.y;float s=.2+y*1.1;vec3 p=vec3(normalize(position.xz+1e-5)*s,0.).xzy;p.y=position.y;vec4 m=modelViewMatrix*vec4(p,1.);vec3 n=normalize(normalMatrix*vec3(p.x,0.,p.z));f=abs(dot(n,normalize(-m.xyz)));gl_Position=projectionMatrix*m;}', fragmentShader: `uniform float clk,k;varying float y,f;void main(){float i=pow(1.-y,2.6)*pow(f,2.2)*(.9+.1*sin(clk*40.));gl_FragColor=vec4(mix(vec3(1.,.42,.16),vec3(1.,.86,.68),i)*i*k*.62,1.);${TM}}` })); burn.rotation.x = Math.PI / 2; burn.position.z = -3.15; burn.scale.set(.95, 5.5, .95); burn.frustumCulled = false; mod.add(burn);
  const burnG = glow(0xffc48a); burnG.position.z = -3.2; burnG.scale.setScalar(3.4); mod.add(burnG);
  /* плазма: ударная волна и хвост; ось z сферы — против потока */
  const plU = { clk: uni.clk, k: { value: 0 } }, pl = new THREE.Group(), plM = (f) => new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, uniforms: plU, vertexShader: f[0], fragmentShader: `uniform float clk,k;varying vec3 P;varying float f;${NOISE}void main(){${f[1]}${TM}}` });
  const VS = (d) => `varying vec3 P;varying float f;void main(){P=position;vec3 p=position;${d}vec4 m=modelViewMatrix*vec4(p,1.);vec3 n=normalize(normalMatrix*normal);f=abs(dot(n,normalize(-m.xyz)));gl_Position=projectionMatrix*m;}`;
  pl.add(new THREE.Mesh(new THREE.SphereGeometry(1.32, 64, 48), plM([VS(''), 'float fr=smoothstep(-.75,1.1,P.z/1.32);float n=fb(P.xy*3.+vec2(0.,clk*3.));float i=(pow(1.-f,2.2)*1.5+fr*.12)*fr*(.6+.8*n);gl_FragColor=vec4(mix(vec3(1.,.3,.1),vec3(1.,.8,.62),fr*n*1.5)*i*k*.8,1.);'])));
  for (const [r0, L, a] of [[1.25, 9, 1], [1.6, 15, .5], [.8, 6, 1.2]]) pl.add(new THREE.Mesh(new THREE.CylinderGeometry(1, 1, 1, 48, 30, true).translate(0, .5, 0).rotateX(-Math.PI / 2), plM([VS(`float y=-p.z;float s=${r0.toFixed(2)}*mix(1.,.28,pow(y,.7));p=vec3(p.xy*s,-y*${L.toFixed(1)}+.35);`), `float y=-P.z;float n=fb(vec2(atan(P.y,P.x)*2.2,y*5.-clk*4.5));float i=pow(1.-y,2.)*smoothstep(0.,.1,y)*smoothstep(0.,.75,f)*(.25+1.2*n*n);gl_FragColor=vec4(mix(vec3(1.,.24,.06),vec3(1.,.66,.4),n)*i*k*${(a * .8).toFixed(2)},1.);`])));
  pl.children.forEach((m) => { m.frustumCulled = false; }); F.add(pl); pl.scale.setScalar(S); const plL = new THREE.PointLight(0xff7a34, 0, 0, 0); F.add(plL);

  /* ═ зал ═ */
  const H = new THREE.Scene(); H.background = new THREE.Color(0x101214); H.environment = env; H.environmentIntensity = .16; const hBall = makeBall(); hBall.userData.burnt.visible = true; hBall.userData.fresh.visible = false; hBall.position.y = 1.5; H.add(hBall);
  const steel = new THREE.MeshStandardMaterial({ color: 0x35343a, metalness: .8, roughness: .4 }); for (let i = 0; i < 3; i++) { const a = i / 3 * Math.PI * 2 + .4, l = new THREE.Mesh(new THREE.CylinderGeometry(.035, .035, .72, 12), steel); l.position.set(Math.cos(a) * .72, .34, Math.sin(a) * .72); H.add(l); } const rg = new THREE.Mesh(new THREE.TorusGeometry(.72, .035, 10, 64).rotateX(Math.PI / 2), steel); rg.position.y = .62; H.add(rg);
  const fl = new THREE.Mesh(new THREE.CircleGeometry(40, 64).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ color: 0x1b1a1e, roughness: .55, metalness: .1, envMapIntensity: 0 })); fl.receiveShadow = true; H.add(fl); H.fog = new THREE.Fog(0x101214, 9, 20);
  r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap; const key = new THREE.SpotLight(0xffe2c2, 190, 0, .36, .8, 2); key.position.set(3.4, 7.5, 4); key.target = hBall; key.castShadow = true; key.shadow.mapSize.set(1024, 1024); key.shadow.bias = -.0008; key.shadow.radius = 6; const back = new THREE.SpotLight(0x9cc4ff, 130, 0, .5, .9, 2); back.position.set(-5, 5, -5); back.target = hBall; H.add(key, back); hBall.traverse((o) => { o.castShadow = o.isMesh; o.receiveShadow = o.isMesh; });

  const a3 = (g, a = 1) => new V(...vec(g.lat, g.lon)).multiplyScalar(a), up = new V(), fwd = new V(), side = new V(), pos = new V(), tmp = new V(), sun = new V(), look = new V(); let dirty = true;
  const shift = (x, y) => { const w = innerWidth, h = cv.clientHeight; if (narrow()) cam.setViewOffset(w, h, 0, h * (.13 + y), w, h); else cam.setViewOffset(w, h, -w * x, -h * y, w, h); };

  function drawPad(p, t, clk) {
    const land = p > .7; pad.visible = rocket.visible = plume.visible = smoke.visible = !land; drop.visible = land; const el = sunElev(land ? 51.3 : 45.9, land ? 46 : 63.3, t) * Math.PI / 180, az = land ? 1.15 : mix(-.2, -1.25, ss(-13020, 0, t));
    sun.set(Math.sin(az) * Math.cos(el), Math.sin(el), -Math.cos(az) * Math.cos(el)); if (land) sun.z *= -1; skyU.sun.value.copy(sun); skyU.el.value = el; gSun.position.copy(sun).multiplyScalar(100); const dk = ss(.02, .6, el); gSun.color.setRGB(1, mix(.6, .93, dk), mix(.34, .82, dk)); gSun.intensity = mix(2.2, 3, dk); gFill.intensity = mix(.35, .75, dk) * (land ? 1.5 : 1); G.environmentIntensity = mix(.16, .34, dk);
    cam.near = .3; cam.far = 1200; cam.up.set(0, 1, 0);
    if (!land) {
      skyU.field.value = 0; const lt = Math.max(0, t), y = .5 * 2.35 * Math.min(lt, 24) ** 2 + Math.max(0, lt - 24) * 56, km = .5 * 8.2 * (lt / 119) ** 2 * 11; // ry — видимая высота, km — для неба
      const ig = ss(-4, -.5, t); rocket.position.y = y; if (t > -4 && t < 60) rocket.position.x = Math.sin(clk * 47) * .02 * ig; const { boosters, core } = rocket.userData, s = Math.max(0, t - T.sep1);
      boosters.forEach((b) => { const o = b.userData.b, k = Math.min(s, 60); o.position.set(2.42 + k * .7 + k * k * .012, -k * .9 - k * k * .06, 0); o.rotation.z = .062 - k * .035; o.visible = s < 60; });
      rocket.rotation.y = .4; rocket.rotation.z = -ss(20, 140, t) * .42; rocket.rotation.x = -ss(20, 140, t) * .12;
      pad.visible = y < 700; pad.userData.arms.forEach((a) => { a.rotation.z = -ss(-.4, 3.2, t) * .62; }); pad.userData.tower.rotation.z = ss(-900, -200, t) * .5; pad.userData.tower.position.x = -7.2 - ss(-900, -200, t) * 7;
      plume.position.copy(rocket.position); plume.quaternion.copy(rocket.quaternion); tmp.set(0, -.9, 0).applyQuaternion(rocket.quaternion); plume.position.add(tmp); const wide = ss(40, 119, t); flameU.k.value = ig * mix(1, .3, wide) * (s > 0 ? .5 : 1); flameU.w.value = wide * .8; plume.scale.set(s > 0 ? .5 : 1, mix(8, 34, ig * ss(-1, 9, t)) * (1 + wide * .7) * (1 + .03 * Math.sin(clk * 31)), s > 0 ? .5 : 1);
      fireL.position.set(rocket.position.x, y - 6, 0); fireL.intensity = ig * 9000 * (.9 + .1 * Math.sin(clk * 37)); skyU.glow.value = ig * (1 - ss(5, 20, t));
      smokeU.t.value = t + 2; smoke.visible = t > -5 && y < 1500; smokeU.fire.value = ig; smokeU.lit.value.setRGB(mix(.55, .74, dk), mix(.45, .71, dk), mix(.38, .67, dk)); smokeU.shade.value.setRGB(.13, .135, .155);
      const up1 = ss(6, 30, t), orb = ss(-13020, 40, t); // камера: снизу у стола → вслед за ракетой
      const hi = ss(26, 110, t), cy = mix(4.2, y + mix(-4, 34, hi), ss(3, 14, t)), dist = mix(narrow() ? 112 : 77, narrow() ? 116 : 92, up1), an = mix(.42, -.1, ss(-13020, 0, t)) + ss(20, 175, t) * .7;
      cam.position.set(Math.sin(an) * dist, cy, Math.cos(an) * dist); cam.fov = narrow() ? 46 : 38; look.set(0, y + mix(15, 13, up1), 0); cam.lookAt(look); skyU.h.value = .003 + km; skyU.off.value.set(cam.position.x / 1000, cam.position.z / 1000);
      const tremble = ig * (1 - ss(10, 40, t)) * .012; cam.rotation.z += Math.sin(clk * 53) * tremble * .12; cam.position.y += Math.sin(clk * 61) * tremble * 6; shift(mix(.2, .11, hi), narrow() ? mix(.085, 0, up1) : mix(-.015, 0, up1));
    } else {
      const k = ss(.785, .885, p), y = 1.15 + (1 - k) * 420, sw = Math.sin(clk * .7) * .05 * (1 - ss(.98, 1, k)); drop.position.set(0, y - .02, 0); drop.rotation.z = sw; skyU.field.value = 1; skyU.h.value = y / 1000 + .001; chute.scale.setScalar(1);
      const d = mix(74, narrow() ? 30 : 17, ss(.8, .885, p)), lk = mix(14, 1.6, ss(.83, .885, p)); cam.position.set(d * .72, Math.max(1.3, y + mix(6, .3, k)), d * .7); cam.fov = 36; look.set(0, y + lk, 0); cam.lookAt(look); skyU.off.value.set(12 + cam.position.x / 1000, 8 + cam.position.z / 1000); shift(.17, 0); flameU.k.value = 0; skyU.glow.value = 0; fireL.intensity = 0;
    }
    cam.updateProjectionMatrix(); r.clear(); r.render(G, cam);
  }
  function drawOrbit(p, t, clk) {
    const g0 = ground(t), g1 = ground(t + 20), c = camAt(p), alt = 1.13 + .0 * t; pos.copy(a3(g0, alt)); up.copy(pos).normalize(); fwd.copy(a3(g1, alt)).sub(pos); fwd.addScaledVector(up, -fwd.dot(up)).normalize(); side.crossVectors(fwd, up).normalize();
    const sp0 = sunPoint(t); sun.set(...vec(sp0.lat, sp0.lon)); uni.sun.value.copy(sun);
    /* ориентация: нос по полёту, к торможению — двигателем вперёд, затем кувыркание связки */
    const turn = ss(3000, 4500, t) * Math.PI, tum = Math.max(0, t - 4775) * .011 * (1 - ss(5340, 5480, t)), spin = clk * .035; const m = new THREE.Matrix4().makeBasis(side, up, fwd.clone().negate()).multiply(new THREE.Matrix4().makeRotationY(Math.PI)); ship.quaternion.setFromRotationMatrix(m); ship.quaternion.multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(tum * 1.7 + Math.sin(spin) * .05, turn, tum + spin * .6)));
    ship.position.copy(pos); const sepK = Math.max(0, t - T.split), burnt = ss(5380, 5700, t); mod.position.z = -sepK * .035; mod.position.x = sepK * .012; mod.visible = sepK < 420; ball.userData.fresh.visible = burnt < .35; ball.userData.burnt.visible = burnt >= .35;
    const bk = ss(4724, 4728, t) * (1 - ss(4768, 4771, t)); burnU.k.value = bk; burnG.material.opacity = bk * (.85 + .15 * Math.sin(clk * 33)); burn.visible = burnG.visible = bk > .01;
    const pk = ss(5400, 5600, t) * (1 - ss(5790, 5830, t)); plU.k.value = pk; pl.visible = pk > .01; pl.position.copy(pos); tmp.copy(fwd).addScaledVector(up, -.35).normalize(); pl.quaternion.setFromUnitVectors(new V(0, 0, 1), tmp); plL.position.copy(pos).addScaledVector(tmp, S * 3); plL.intensity = pk * 3;
    const vis = ss(-.34, -.2, up.dot(sun)); fSun.position.copy(pos).add(sun); fSun.target.position.copy(pos); fSun.intensity = 3.6 * vis; fEarth.position.copy(pos).addScaledVector(up, -1); fEarth.target.position.copy(pos); fEarth.intensity = .1 + 1.1 * Math.max(0, up.dot(sun)); fRim.position.copy(pos).addScaledVector(up, .7).addScaledVector(fwd, .5).addScaledVector(side, -.6); fRim.target.position.copy(pos); fRim.intensity = .35 + .55 * (1 - vis); F.environmentIntensity = .07 + .2 * vis;
    /* камера: рядом с кораблём ↔ весь шар */
    const f = narrow() ? 1.55 : 1; look.copy(pos); tmp.copy(pos).addScaledVector(side, c[1] * S * f).addScaledVector(up, c[2] * S * f).addScaledVector(fwd, c[3] * S * f); const k = c[6], sr = ss(.51, .535, p) * (1 - ss(.565, .597, p));
    if (sr > 0) { const sh = sun.clone().addScaledVector(up, -sun.dot(up)).normalize(), sd2 = new V().crossVectors(sh, up); const alt2 = pos.clone().addScaledVector(sh, -9.5 * S * f).addScaledVector(sd2, 3.2 * S * f).addScaledVector(up, 3.7 * S * f); tmp.lerp(alt2, sr); }
    if (k > 0) { const far = up.clone().multiplyScalar(.62).addScaledVector(sun, .5).addScaledVector(side, -.3).normalize().multiplyScalar(narrow() ? 5.6 : 4.5), kk = Math.pow(k, 2.2); const dir = tmp.clone().normalize().lerp(far.clone().normalize(), ss(0, 1, k)).normalize(); const l0 = tmp.length() - 1; tmp.copy(dir).multiplyScalar(Math.exp(mix(Math.log(l0), Math.log(far.length() - 1), kk)) + 1); look.lerp(new V(), ss(.0, .8, k)); }
    cam.position.copy(tmp); cam.up.copy(up).lerp(new V(0, 1, 0), ss(.3, 1, k)).normalize(); cam.fov = narrow() ? 44 : 36; cam.lookAt(look); shift(c[4], c[5]);
    if (pk > 0) { cam.rotation.z += Math.sin(clk * 41) * .004 * pk; cam.rotation.x += Math.sin(clk * 57) * .0025 * pk; }
    stars.position.copy(cam.position); stars.material.opacity = mix(.35, 1, 1 - vis); sunS.position.copy(cam.position).addScaledVector(sun, 38); trackU.t.value = t; trackU.o.value = ss(.35, .8, k); track.visible = k > .3; mark.position.copy(pos); mark.scale.setScalar(.34 * k); mark.material.opacity = ss(.5, .9, k); mark.visible = k > .4; ship.visible = k < .85;
    cam.near = .02; cam.far = 90; cam.updateProjectionMatrix(); r.clear(); r.render(B, cam); r.clearDepth(); cam.near = .004; cam.far = 8; cam.updateProjectionMatrix(); r.render(F, cam);
  }
  function drawHall(p, t, clk) { const k = ss(.895, 1, p), a = mix(.1, .62, k) + clk * .012, d = narrow() ? 11.4 : mix(5.6, 6.4, k); cam.near = .1; cam.far = 60; cam.up.set(0, 1, 0); cam.position.set(Math.sin(a) * d, mix(1.2, 1.9, k), Math.cos(a) * d); cam.fov = 34; look.set(0, 1.4, 0); cam.lookAt(look); shift(.2, narrow() ? .1 : 0); cam.updateProjectionMatrix(); r.clear(); r.render(H, cam); }
  for (const s of [G, B, F, H]) r.compile(s, cam);
  let dpr = Math.min(devicePixelRatio, narrow() ? 1.6 : 1.75);
  return {
    slower() { if (dpr > .8) { dpr *= .8; this.size(); } },
    size() { const h = cv.clientHeight, w = cv.clientWidth; r.setPixelRatio(dpr); r.setSize(w, h, false); cam.aspect = w / h; cam.updateProjectionMatrix(); },
    draw(p, clk) { uni.clk.value = clk; const t = timeAt(p); if (p < .2575) drawPad(p, t, clk); else if (p < .7875) drawOrbit(p, t, clk); else if (p < .8925) drawPad(p, t, clk); else drawHall(p, t, clk); dirty = false; return t; },
    get dirty() { return dirty; },
    cuts: [.2575, .7875, .8925], renderer: r,
  };
}
