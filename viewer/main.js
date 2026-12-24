import * as THREE from 'three/webgpu';
import { texture, uv, attribute, vec3, vec4, float, color, uniform, normalWorld, positionWorld, positionViewDirection, normalView, cameraPosition, reflect, normalize, mix, pow, smoothstep, luminance, sin, fwidth, abs, max, min, clamp, atan, acos, positionLocal, pass, pmremTexture, reflector, roughness, getParallaxCorrectNormal, cross, dot, materialColor, faceDirection, reflectVector } from 'three/tsl';
import { mat3, exp2, sqrt, mrt, output, screenUV, screenSize, perspectiveDepthToViewZ, cameraNear, cameraFar, vec2, Fn } from 'three/tsl';
import { bloom } from 'three/addons/tsl/display/BloomNode.js';
import { UNITS } from './units.js';
import { initStudio, unpackDesign } from './studio.js';

const $ = s => document.querySelector(s), LMMAX = 8, Q = new URLSearchParams(location.search);
// lighting: the ray-traced light map when the unit file says it matches the geometry (lm.py sets lit after a bake; export.py clears it),
// otherwise light the rooms live in the browser (a sun with shadows and a sky fill). ?live=1 or ?baked=1 force one or the other.
let LIVE = true;
// layout variant: m = mirror (left and right reversed), p = PES (ground floor: the balcony becomes a private enclosed space with no railing)
const VAR = ['m', 'p', 'pm'].includes(Q.get('v')) ? Q.get('v') : '', MIR = VAR.includes('m'), PES = VAR.includes('p');
const VNAME = [MIR && 'mirror', PES && 'PES'].filter(Boolean).join(', ');
// opened from inside the estate model (its page puts this one in a frame): it sends the real view from this unit's balcony, we open in design mode and report back
const EST = Q.has('estate') && window.parent !== window, tell = (t, x) => { if (EST) window.parent.postMessage({ src: 'aot-home', t, ...x }, '*'); };
let gotView; const viewP = new Promise(r => { gotView = r; });
if (EST) { document.documentElement.classList.add('est'); addEventListener('message', e => { const m = e.data; if (e.source !== window.parent || !m || m.src !== 'aot-estate') return; if (m.t === 'view') gotView(m); }); tell('hello'); }
const ui = { bar: $('#bar i'), msg: $('#msg') };
const fail = e => { console.error(e); tell('fail'); $('#load').hidden = false; ui.msg.textContent = 'This browser could not start the 3D view. Try a recent Chrome, Edge or Safari.'; $('#err').textContent = String(e && e.message || e); };

// ---------- download with real byte progress
const SIZES = __SIZES__, TEX = __TEX__; let total = 1, got = 0;
async function grab(u, type) {
  const r = await fetch(u); if (!r.ok) throw new Error(u + ' ' + r.status);
  const rd = r.body.getReader(), ch = []; let n = 0;
  for (;;) { const { done, value } = await rd.read(); if (done) break; ch.push(value); n += value.length; got += value.length; const f = Math.min(1, got / total); ui.bar.style.width = f * 90 + '%'; tell('progress', { f: f * .8 }); ui.msg.textContent = `Loading the unit, ${(got / 1e6).toFixed(1)} of ${(total / 1e6).toFixed(1)} MB`; }
  return new Blob(ch, { type });
}
const tick = () => new Promise(r => setTimeout(r, 0));

async function main(uid) {
  const U = UNITS[uid], T1 = performance.now(); total = Object.entries(SIZES).reduce((a, [k, v]) => a + (k.startsWith(uid + '/') || k === 'outdoor.webp' || TEX[uid].includes(k) ? v : 0), 0);
  $('#load h1').textContent = U.name; $('#load p').textContent = `${U.beds}, ${U.area}, built to the floor plan.`; $('#unit').textContent = U.name + (VNAME ? `, ${VNAME}` : ''); $('#size').textContent = `, ${U.area.split(' /')[0]}`; document.title = `${U.name} walkthrough`; $('#load').hidden = false;
  // ---------- renderer: WebGPU, with automatic WebGL 2 fallback
  const renderer = new THREE.WebGPURenderer({ antialias: true, powerPreference: 'high-performance', forceWebGL: Q.has('webgl') });
  await renderer.init();
  const gpu = !!renderer.backend.isWebGPUBackend; window.__backend = gpu ? 'WebGPU' : 'WebGL 2';
  $('#api').textContent = window.__backend; $('#where').title = `Drawn with ${window.__backend}`;
  renderer.toneMapping = THREE.AgXToneMapping; renderer.toneMappingExposure = +(Q.get('ex') || 1.36);
  $('#view').append(renderer.domElement); renderer.domElement.id = 'gl';
  const aniso = Math.min(8, renderer.getMaxAnisotropy());

  const meta = JSON.parse(await (await grab(uid + '/unit.json', 'application/json')).text());
  const data = sharedData(), shared = data ? await unpackDesign(data) : null;
  // a light map only fits the walls it was baked with: a design with a wall removed is lit live
  const cut = d => !!(meta.hack && d && Array.isArray(d.walls) && d.walls.length), mineCut = () => { try { return cut(JSON.parse(localStorage.getItem('aot-studio:' + uid + (VAR ? ':' + VAR : '')))); } catch { return false; } };
  LIVE = Q.has('live') || (shared ? cut(shared) : mineCut()) || !(meta.lit || Q.has('baked')); if (LIVE) total -= SIZES[uid + '/lm.webp'] || 0;
  $('#load p').textContent = `${U.beds}, ${U.area}, built to the floor plan and ${LIVE ? 'lit live in your browser' : 'lit by ray tracing'}.`;
  const Wm = meta.nav.w * meta.nav.cs, mx = x => MIR ? Wm - x : x; if (MIR) mirrorMeta(meta, Wm);
  const bitmap = async (u) => createImageBitmap(await grab(u, 'image/webp'), { colorSpaceConversion: 'none', premultiplyAlpha: 'none' });
  const texs = {}, names = [...new Set(Object.values(meta.mats).map(m => m.tex).filter(Boolean))];
  const mk = (img, srgb) => { const t = new THREE.Texture(img); t.flipY = false; t.wrapS = t.wrapT = THREE.RepeatWrapping; if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = aniso; t.needsUpdate = true; return t; };
  const [bin, lmImg, outImg] = await Promise.all([grab(uid + '/geometry.json', 'application/json').then(b => b.text()).then(t => { const g = JSON.parse(t), s = atob(g.data), o = new Uint8Array(g.bytes); for (let i = 0; i < o.length; i++) o[i] = s.charCodeAt(i); return o.buffer; }), (LIVE ? createImageBitmap(new ImageData(new Uint8ClampedArray([255, 255, 255, 255]), 1, 1)) : bitmap(uid + '/lm.webp')), (EST ? Promise.race([viewP, new Promise(r => setTimeout(r, 60000))]).then(v => v?.faces ? v : bitmap('outdoor.webp')) : bitmap('outdoor.webp')), ...names.map(async n => { texs[n] = mk(await bitmap(`t/${n}.webp`), true); })]);
  const lm = mk(lmImg, false); lm.wrapS = lm.wrapT = THREE.ClampToEdgeWrapping; lm.anisotropy = 4; lm.generateMipmaps = false; lm.minFilter = THREE.LinearFilter;
  const view = outImg.faces ? outImg : null, out = view ? null : mk(outImg, true); if (out) { out.generateMipmaps = false; out.minFilter = THREE.LinearFilter; }
  ui.msg.textContent = 'Placing furniture'; await tick();

  const scene = new THREE.Scene(); scene.background = new THREE.Color(0xdfe8ee);
  const cam = new THREE.PerspectiveCamera(66, 1, .03, 140);

  // ---------- geometry (source is z-up metres; three is y-up)
  const HK = meta.hack || null, shows = (p, gone) => (!p.go || p.go.every(i => gone.has(i))) && (!p.st || !p.st.every(i => gone.has(i)));   // pieces tied to hackable walls: go = only once those walls are gone, st = until they are
  const parts = meta.parts.filter(p => !(PES && (p.m === 'railg' || p.m === 'railk'))).map(p => {   // a PES has no balcony railing, only the low kerb
    const s = meta.span / 65535, [lx, ly, lz] = meta.lo; let o = p.o;
    const P = new Uint16Array(bin, o, p.v * 4); o += p.v * 8; const N = new Int8Array(bin, o, p.v * 4); o += p.v * 4; const U = new Float32Array(bin, o, p.v * 2); o += p.v * 8; const L = new Uint16Array(bin, o, p.v * 2); o += p.v * 4;
    const I = p.w === 2 ? new Uint16Array(bin, o, p.i) : new Uint32Array(bin, o, p.i);
    const a = new Float32Array(p.v * 3), n = new Float32Array(p.v * 3), l = new Float32Array(p.v * 2);
    for (let i = 0; i < p.v; i++) { a[i * 3] = mx(P[i * 4] * s + lx); a[i * 3 + 1] = P[i * 4 + 2] * s + lz; a[i * 3 + 2] = -(P[i * 4 + 1] * s + ly); n[i * 3] = (MIR ? -N[i * 4] : N[i * 4]) / 127; n[i * 3 + 1] = N[i * 4 + 2] / 127; n[i * 3 + 2] = -N[i * 4 + 1] / 127; l[i * 2] = L[i * 2] / 65535; l[i * 2 + 1] = L[i * 2 + 1] / 65535; }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(a, 3)); g.setAttribute('normal', new THREE.BufferAttribute(n, 3)); g.setAttribute('uv', new THREE.BufferAttribute(U.slice(), 2)); g.setAttribute('uv1', new THREE.BufferAttribute(l, 2)); const ix = I.slice(); if (MIR) for (let i = 0; i < ix.length; i += 3) { const t = ix[i + 1]; ix[i + 1] = ix[i + 2]; ix[i + 2] = t; } g.setIndex(new THREE.BufferAttribute(ix, 1)); g.computeBoundingSphere(); g.computeBoundingBox();
    return { ...p, g, def: meta.mats[p.m] };
  });
  const rooms = {}; for (const [k, r] of Object.entries(meta.rooms)) rooms[k] = { id: k, min: new THREE.Vector3(r.lo[0], 0, -r.hi[1]), max: new THREE.Vector3(r.hi[0], r.hi[2], -r.lo[1]), probe: new THREE.Vector3(r.p[0], r.p[2], -r.p[1]) };

  // ---------- materials
  const EVN = view && view.night > .02 ? vec3(1 - .30 * view.night, 1 - .42 * view.night, 1 - .58 * view.night) : vec3(1);
  const lmE = LIVE ? mix(vec3(.22, .21, .2), vec3(.52, .53, .55), normalWorld.y.mul(.5).add(.5)).mul(mix(.8, 1.05, smoothstep(0, 2.6, positionWorld.y))).mul(+(Q.get('amb') || 1)) : pow(texture(lm, attribute('uv1')).rgb, vec3(2.2)).mul(LMMAX).mul(EVN);
  const albedo = d => { const c = color(d.col); return d.tex ? texture(texs[d.tex], uv()).rgb.mul(c) : c; };
  const probeT = {}; const boxDir = (dir, room) => { const r = rooms[room], size = r.max.clone().sub(r.min), c = r.min.clone().add(r.max).multiplyScalar(.5); const pos = positionWorld, d = normalize(dir), sd = mix(d, vec3(1e-4), vec3(abs(d).lessThan(1e-4))); const hi = vec3(r.max.x + .05, r.max.y + .02, r.max.z + .05), lo = vec3(r.min.x - .05, -.02, r.min.z - .05); const t1 = hi.sub(pos).div(sd), t2 = lo.sub(pos).div(sd), m = max(t1, t2); const t = max(min(min(m.x, m.y), m.z), 0.02); return pos.add(d.mul(t)).sub(vec3(r.probe.x, r.probe.y, r.probe.z)); };
  class BakedLight extends THREE.LightingNode {            // baked GI + box projected room reflections
    static get type() { return 'BakedLight'; }
    constructor(room, spec) { super(); this.room = room; this.spec = spec; }
    setup(b) { const e = lmE.toVar(); b.context.irradiance.addAssign(e.mul(Math.PI)); const occ = smoothstep(0, .5, luminance(e)).mul(.9).add(.1); b.context.radiance.addAssign(pmremTexture(probeT[this.room], boxDir(reflectVector, this.room), roughness).mul(this.spec).mul(occ)); }
  }
  class BakedMaterial extends THREE.MeshStandardNodeMaterial { static get type() { return 'BakedMaterial'; } setupEnvironment() { return this.envNode; } setupLightMap() { return null; } }
  const glassy = [];
  const V = normalize(cameraPosition.sub(positionWorld));
  const cheap = new Map(), final = new Map(), PAINT = '#f3f1ed', paint = {}, floorTone = uniform(new THREE.Color('#ffffff'));
  function emissive(d) { const m = new THREE.MeshBasicNodeMaterial(); m.colorNode = color(d.col).mul(d.emis); if (d.emis === 1 || d.emis === 1.1) m.colorNode = m.colorNode.mul(mix(.55, .95, smoothstep(.8, 2.2, positionWorld.y))).mul(sin(positionWorld.z.add(positionWorld.x).mul(7)).mul(.05).add(1)); return m; }
  function sheer(d) {
    const m = new THREE.MeshBasicNodeMaterial({ transparent: true, side: THREE.DoubleSide, depthWrite: false }); const nv = abs(dot(normalize(normalWorld), V)).max(.22), fold = abs(normalWorld.z).max(abs(normalWorld.x).mul(.35));
    const weave = sin(uv().x.mul(900)).mul(sin(uv().y.mul(2600))).mul(.03).mul(float(1).sub(smoothstep(.3, 1.2, fwidth(uv().x.mul(900)))));
    m.colorNode = color(d.col).mul(fold.mul(.42).add(.56).add(weave)).mul(mix(.72, 1.12, smoothstep(0, 2.3, positionWorld.y))); m.opacityNode = clamp(float(1).sub(pow(float(1 - d.sheer), float(1).div(nv))).add(weave), 0, .97); return m;
  }
  function cheapMat(p) { const d = p.def, k = p.m; if (cheap.has(k)) return cheap.get(k); let m; if (d.emis) m = emissive(d); else if (d.sheer) m = sheer(d); else if (d.lm) { m = new THREE.MeshBasicNodeMaterial(); m.colorNode = albedo(d).mul(lmE); } else if (d.glass && !p.m.startsWith('p_')) { m = new THREE.MeshBasicNodeMaterial({ transparent: true, depthWrite: false }); m.colorNode = vec3(.1); m.opacityNode = float(d.glass * .5); } else { m = new THREE.MeshBasicNodeMaterial(); m.colorNode = color(d.col).mul(d.flute ? .42 : d.mirror ? .5 : .5); } cheap.set(k, m); return m; }
  function finalMat(p) {
    const d = p.def, key = d.emis || d.sheer ? p.m : p.m + '|' + p.r; if (d.emis || d.sheer) return cheapMat(p); if (final.has(key) && !d.mirror) return final.get(key); let m;
    const env = (dir, r) => pmremTexture(probeT[p.r], boxDir(dir, p.r), float(r));
    if (d.lm) { m = new BakedMaterial(); m.colorNode = albedo(d); if (p.m === 'wallw') m.colorNode = (paint[p.r] ||= uniform(new THREE.Color(PAINT))); if (p.m.startsWith('vinyl')) m.colorNode = m.colorNode.mul(floorTone); m.roughness = d.rough; m.metalness = 0; m.envNode = new BakedLight(p.r, d.spec ?? 1); }
    else if (d.flute) { // reeded bronze glass: horizontally smeared reflection with fine ribs
      m = new THREE.MeshBasicNodeMaterial(); const R = reflect(V.negate(), normalWorld), h = vec3(0, 0, 1); let c = vec3(0); for (const [o, w] of [[-.55, .14], [-.26, .22], [0, .28], [.26, .22], [.55, .14]]) c = c.add(env(R.add(h.mul(o)), .16).mul(w));
      const ph = positionWorld.z.mul(2 * Math.PI / .011), rib = sin(ph).mul(.16).mul(float(1).sub(smoothstep(.6, 2.6, fwidth(ph)))); m.colorNode = c.mul(color(d.col)).mul(rib.add(1.12)).add(color('#4a3c30').mul(.16)); }
    else if (d.mirror) { m = new THREE.MeshBasicNodeMaterial(); m.colorNode = env(reflect(V.negate(), normalWorld), 0).mul(color(d.col)); }
    else if (d.glass && !p.m.startsWith('p_')) { m = new THREE.MeshBasicNodeMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide }); const nv = abs(dot(normalWorld, V)), fr = pow(float(1).sub(nv), 5).mul(.96).add(.045), R = env(reflect(V.negate(), normalWorld.mul(faceDirection)), .02); const a = max(fr, float(d.glass > .3 ? d.glass : .05)); m.colorNode = R.mul(fr).add(color(d.col).mul(d.glass > .3 ? .1 : .03)).div(a); m.opacityNode = a; }
    else { m = new THREE.MeshStandardNodeMaterial({ color: d.col, roughness: d.rough, metalness: d.metal, side: d.dbl ? THREE.DoubleSide : THREE.FrontSide }); m.envNode = pmremTexture(probeT[p.r]); if (d.dbl) m.emissiveNode = color(d.col).mul(.10); }
    final.set(key, m); return m;
  }

  // ---------- garden backdrop
  // The estate's pictures are finished colours. Undo this page's grading, exposure and AgX curve first, so they come out of the pipeline unchanged.
  const asShown = Fn(([t]) => { const c = mat3(vec3(.62741, .06912, .01642), vec3(.32926, .91955, .08805), vec3(.04327, .01132, .89562)).mul(t).max(0), y = sqrt(clamp(mat3(vec3(.8998, .11142, .11142), vec3(.0872, .87558, .0872), vec3(.013, .013, .80138)).mul(pow(c, vec3(1 / 2.2))), .0076, .9)).toVar();
    const x = y.mul(8.65096).sub(23.80938).mul(y).add(25.84495).mul(y).sub(13.74493).mul(y).add(4.19866).mul(y).sub(.20218), l = mat3(vec3(2.11451, -.37054, -.16595), vec3(-1.02747, 1.55299, -.25469), vec3(-.08711, -.18233, 1.42063)).mul(exp2(x.mul(16.499999).sub(12.47393))).div(renderer.toneMappingExposure).max(0);
    const g = pow(l.div(.2), vec3(1 / 1.17)).mul(.2).toVar(); return mix(vec3(luminance(g)), g, 1 / 1.16).max(0); });
  let sky; if (view) { // six square pictures taken from this balcony in the estate model, set up around the same point
    sky = new THREE.Group(); const D = 42, q = new THREE.Euler(0, 0, 0, 'YXZ'), H = Math.PI / 2, b = meta.rooms.balcony;
    view.faces.forEach((im, i) => { const t = new THREE.Texture(im); t.colorSpace = THREE.SRGBColorSpace; t.flipY = false; t.generateMipmaps = false; t.minFilter = THREE.LinearFilter; t.needsUpdate = true; const g = new THREE.PlaneGeometry(2 * D * 1.0015, 2 * D * 1.0015), u = g.attributes.uv; for (let k = 0; k < u.count; k++) u.setY(k, 1 - u.getY(k));
      const m = new THREE.Mesh(g, new THREE.MeshBasicNodeMaterial({ depthWrite: false })); m.material.colorNode = asShown(texture(t).rgb); q.set([0, 0, 0, 0, H, -H][i], [0, -H, Math.PI, H, 0, 0][i], 0); m.quaternion.setFromEuler(q); m.position.set(0, 0, -D).applyQuaternion(m.quaternion); m.renderOrder = -1; m.frustumCulled = false; sky.add(m); });
    sky.position.set((b.lo[0] + b.hi[0]) / 2, 1.5, -(b.lo[1] + b.hi[1]) / 2);
  } else { sky = new THREE.Mesh(new THREE.SphereGeometry(80, 48, 32), new THREE.MeshBasicNodeMaterial({ side: THREE.BackSide, depthWrite: false }));
  { const d = normalize(positionLocal), u = atan(d.x, d.z.negate()).div(2 * Math.PI).add(.5), v = acos(clamp(d.y, -1, 1)).div(Math.PI); sky.material.colorNode = texture(out, vec3(u, v, 0).xy).rgb.mul(1.55); } sky.position.set(mx(U.centre[0]), 1.5, U.centre[2] - 2.2); sky.renderOrder = -1; } scene.add(sky);

  const mirrors = []; const meshes = [];
  for (const p of parts) { const m = new THREE.Mesh(p.g, cheapMat(p)); m.visible = shows(p, new Set()); m.matrixAutoUpdate = false; m.userData = p; if (p.def.sheer) m.renderOrder = 2; if (p.def.glass && !p.m.startsWith('p_')) m.renderOrder = 3; scene.add(m); meshes.push(m); if (p.def.mirror) mirrors.push(m); }

  // ---------- capture one reflection probe per room from the baked scene
  const pm = new THREE.PMREMGenerator(renderer); const tm = renderer.toneMapping; renderer.toneMapping = THREE.NoToneMapping; let k = 0; const nR = Object.keys(rooms).length;
  for (const r of Object.values(rooms)) { ui.msg.textContent = 'Capturing room reflections'; const rt = pm.fromScene(scene, 0, .05, 120, { size: 256, position: r.probe }); probeT[r.id] = rt.texture; ui.bar.style.width = 90 + (++k / nR) * 7 + '%'; tell('progress', { f: .8 + k / nR * .18 }); await tick(); }
  renderer.toneMapping = tm;
  for (const m of meshes) m.material = finalMat(m.userData);
  if (LIVE) { // a sun through the windows, shadows from walls, fins and ledges
    renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
    const bb = new THREE.Box3(); for (const m of meshes) { const d = m.userData.def, solid = !(d.glass && !m.userData.m.startsWith('p_')) && !d.sheer && !d.emis; m.castShadow = solid; m.receiveShadow = true; m.updateMatrix(); bb.union(m.geometry.boundingBox); }
    const c = bb.getCenter(new THREE.Vector3()), R = bb.getSize(new THREE.Vector3()).length() / 2 + 2, sun = new THREE.DirectionalLight(0xfff2e0, +(Q.get('sun') || 3.2));
    sun.position.copy(c).add(new THREE.Vector3(-.45, .62, -.64).normalize().multiplyScalar(R)); sun.target.position.copy(c); sun.castShadow = true; { const n = Math.min(innerWidth, innerHeight) < 700 ? 2048 : 4096; sun.shadow.mapSize.set(n, n); } sun.shadow.bias = -.0004; sun.shadow.normalBias = .02;
    Object.assign(sun.shadow.camera, { left: -R, right: R, top: R, bottom: -R, near: .1, far: R * 2 }); sun.shadow.camera.updateProjectionMatrix(); scene.add(sun, sun.target);
  }

  // planar mirrors: the closest visible ones get true reflections, others use the room probe
  const V3 = THREE.Vector3;
  for (const m of mirrors) {
    const p = m.userData, n = new V3().fromBufferAttribute(p.g.attributes.normal, 0).normalize(), c = p.g.boundingSphere.center.clone(), area = p.g.boundingBox.getSize(new V3()); m.userData.n = n; m.userData.c = c; m.userData.big = Math.max(area.x, area.z) * area.y; m.userData.soft = m.material;
    const hold = new THREE.Object3D(); hold.position.copy(c); hold.lookAt(c.clone().add(n)); scene.add(hold); hold.updateMatrixWorld();
    const rf = reflector({ resolutionScale: .85, bounces: false, generateMipmaps: false, samples: 4 }); rf.target.position.copy(c); rf.target.quaternion.copy(hold.quaternion); scene.add(rf.target); rf.target.updateMatrixWorld();
    const mm = new THREE.MeshBasicNodeMaterial(); mm.colorNode = rf.rgb.mul(color(p.def.col)); m.userData.hard = mm;
  }

  // ---------- post
  // two versions of the same picture: the plain one, and the sketch one, which also needs each pixel's normal and depth. The sketch one is built the first time it is switched on
  const grade = sc => { const c = sc.rgb.add(bloom(sc, .07, .4, 1.6).rgb).max(0), l = luminance(c), s = mix(vec3(l), c, 1.16).max(0); return pow(s.div(.2), vec3(1.17)).mul(.2); };
  const post = new THREE.RenderPipeline(renderer); post.outputNode = vec4(grade(pass(scene, cam, { samples: 4 }).getTextureNode()), 1);
  const SKW = uniform(1); let sketch = false, sketchPost = null;
  function makeSketch() { // a dark line wherever the surface turns (normals) or steps in depth (inverse depth is flat across any plane, so floors seen at a low angle stay clean)
    const sp = pass(scene, cam, { samples: 4 }); sp.setMRT(mrt({ output, nrm: vec4(normalView, 1) })); const nT = sp.getTextureNode('nrm'), dT = sp.getTextureNode('depth');
    const edge = Fn(() => {
      const t = vec2(SKW).div(screenSize), u0 = screenUV, n0 = nT.sample(u0).xyz, w = q => float(1).div(perspectiveDepthToViewZ(dT.sample(q).x, cameraNear, cameraFar).negate().max(1e-3));
      const w0 = w(u0), e = float(0).toVar();
      for (const o of [[1, 0], [0, 1], [1, 1], [1, -1]]) {
        const d = t.mul(vec2(o[0], o[1])), ua = u0.add(d), ub = u0.sub(d);
        e.assign(max(e, smoothstep(.12, .3, float(1).sub(dot(n0, nT.sample(ua).xyz)))));
        e.assign(max(e, smoothstep(.04, .12, abs(w(ua).add(w(ub)).sub(w0.mul(2))).div(w0))));
      }
      return e;
    });
    const o = new THREE.RenderPipeline(renderer); o.outputNode = vec4(mix(grade(sp.getTextureNode('output')), vec3(.004, .004, .005), edge().mul(.9)), 1); return o;   // mixed in linear light, where .004 shows as near-black
  }

  // ---------- navigation grids
  const G = meta.nav, unb = s => { const b = atob(s), o = new Uint8Array(G.w * G.h); for (let i = 0; i < o.length; i++) o[i] = b.charCodeAt(i >> 3) >> (7 - (i & 7)) & 1; return o; }, nav = unb(G.b), open = unb(G.wall), open0 = open.slice(), fix0 = HK && unb(HK.fix);
  const cell = (x, z) => { const i = Math.floor(x / G.cs), j = Math.floor(-z / G.cs); return i < 0 || j < 0 || i >= G.w || j >= G.h ? -1 : j * G.w + i; }, ok = (x, z) => { const c = cell(x, z); return c >= 0 && nav[c] === 1; };
  const centre = c => new V3((c % G.w + .5) * G.cs, 0, -(Math.floor(c / G.w) + .5) * G.cs);
  function nearest(x, z, R = 1.2) { if (ok(x, z)) return cell(x, z); let best = -1, bd = R * R; const n = Math.ceil(R / G.cs), ci = Math.floor(x / G.cs), cj = Math.floor(-z / G.cs); for (let j = -n; j <= n; j++) for (let i = -n; i <= n; i++) { const a = ci + i, b = cj + j; if (a < 0 || b < 0 || a >= G.w || b >= G.h || !nav[b * G.w + a]) continue; const d = (i * i + j * j) * G.cs * G.cs; if (d < bd) { bd = d; best = b * G.w + a; } } return best; }
  function route(a, b) { // A* with clearance-free string pulling
    const g = new Float64Array(G.w * G.h).fill(1e9), from = new Int32Array(G.w * G.h).fill(-1), bx = b % G.w, by = Math.floor(b / G.w), heap = [[0, a]], h = c => Math.hypot(c % G.w - bx, Math.floor(c / G.w) - by); g[a] = 0;
    const push = e => { heap.push(e); let i = heap.length - 1; while (i && heap[i][0] < heap[(i - 1) >> 1][0]) { const q = (i - 1) >> 1;[heap[i], heap[q]] = [heap[q], heap[i]]; i = q; } }, pop = () => { const t = heap[0], l = heap.pop(); if (heap.length) { heap[0] = l; let i = 0; for (;;) { let q = 2 * i + 1; if (q >= heap.length) break; if (q + 1 < heap.length && heap[q + 1][0] < heap[q][0]) q++; if (heap[q][0] >= heap[i][0]) break;[heap[i], heap[q]] = [heap[q], heap[i]]; i = q; } } return t; };
    while (heap.length) { const [f, c] = pop(); if (c === b) break; if (f > g[c] + h(c) + 1e-6) continue; for (const [dx, dy, w] of [[1, 0, 1], [-1, 0, 1], [0, 1, 1], [0, -1, 1], [1, 1, 1.414], [1, -1, 1.414], [-1, 1, 1.414], [-1, -1, 1.414]]) { const n = c + dx + dy * G.w; if (!nav[n] || (dx && dy && (!nav[c + dx] || !nav[c + dy * G.w]))) continue; const t = g[c] + w; if (t < g[n]) { g[n] = t; from[n] = c; push([t + h(n), n]); } } }
    if (from[b] < 0) return null; const P = [centre(b)]; for (let c = b; from[c] >= 0; c = from[c]) P.unshift(centre(from[c]));
    const see = (p, q) => { const d = p.distanceTo(q), n = Math.ceil(d / .03); for (let i = 0; i <= n; i++) if (!ok(p.x + (q.x - p.x) * i / n, p.z + (q.z - p.z) * i / n)) return false; return true; }; const o = [P[0]]; let i = 0; while (i < P.length - 1) { let j = Math.min(P.length - 1, i + 60); while (j > i + 1 && !see(P[i], P[j])) j--; o.push(P[j]); i = j; } return o;
  }

  // ---------- hackable walls: show or hide what belongs to them and work out the floor again. Returns the grid of fixed fittings
  let gone = new Set();
  function setWalls(ids) {
    gone = new Set(ids); const w = G.w, h = G.h; for (const m of meshes) m.visible = shows(m.userData, gone) && !(m.userData.def.sheer && S.mode === 'doll');
    open.set(open0); for (const c of HK.cells) if (c.ids.every(i => gone.has(i))) { const [a, b, x, y] = c.r.map(v => Math.round(v / G.cs)); for (let j = b; j < y; j++) open.fill(1, j * w + a, j * w + x); }
    const fix = fix0.slice(); for (const c of HK.col) if (shows(c, gone)) for (const i of c.i) fix[i] = 1;
    // walkable: open floor, a body's width from anything solid, joined to the start (as export.py does)
    const free = i => open[i] && !fix[i], er = new Uint8Array(w * h); nav.fill(0);
    for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { let k = 1; for (let v = -2; v <= 2 && k; v++) for (let u = -2; u <= 2; u++) { if (Math.abs(v) === 2 && u) continue; const a = i + u, b = j + v; if (a >= 0 && b >= 0 && a < w && b < h && !free(b * w + a)) { k = 0; break; } } er[j * w + i] = k; }
    const q = [Math.floor(HK.start[1] / G.cs) * w + Math.floor(HK.start[0] / G.cs)]; if (er[q[0]]) nav[q[0]] = 1; else q.pop();
    while (q.length) { const c = q.pop(), x = c % w; for (const n of [x > 0 ? c - 1 : -1, x < w - 1 ? c + 1 : -1, c - w, c + w]) if (n >= 0 && n < w * h && er[n] && !nav[n]) { nav[n] = 1; q.push(n); } }
    gaps(); if (S.mode === 'walk' && !ok(S.x, S.z)) { const c = nearest(S.x, S.z); if (c >= 0) { const p = centre(c); S.x = p.x; S.z = p.z; } } S.path = null; S.dirty = 3; return fix;
  }
  // on the small plan: cover the two wall lines where a wall is gone
  function gaps() { $('#gaps').innerHTML = HK.cells.filter(c => c.ids.every(i => gone.has(i))).map(({ r: [a, b, c, d] }) => { const w = (c - a) * PPM, h = (d - b) * PPM, e = 1.4, n = w < h ? [e, 0] : [0, e]; return `<rect x="${a * PPM + 320 - n[0]}" y="${U.oy - d * PPM - n[1]}" width="${w + 2 * n[0]}" height="${h + 2 * n[1]}"/>`; }).join(''); }

  // ---------- state
  const EYE = 1.5, S = { x: 0, z: 0, yaw: 0, pitch: 0, path: null, mode: 'walk', dirty: 3, tyaw: null, tp: null };
  const PPM = U.s || 42, PX = (x, y) => [mx((x - 320) / PPM), -(U.oy - y) / PPM], CP = 640 + PPM * Wm, px = x => MIR ? CP - x : x;   // px: plan pixel column in the shown orientation
  const pesName = n => PES ? n.replace(/Balcony/g, 'PES') : n;
  const SPOTS = Object.fromEntries(Object.entries(U.spots).map(([k, v]) => [k, [pesName(v[0]), ...v.slice(1)]]));
  const aim = (x, z, tx, tz) => Math.atan2(-(tx - x), -(tz - z));
  function go(id, fade = true) { const s = SPOTS[id]; if (!s) return; const f = () => { const [x, z] = PX(s[1], s[2]), c = nearest(x, z, 1), p = c >= 0 ? centre(c) : new V3(x, 0, z), [tx, tz] = PX(s[3], s[4]); S.x = p.x; S.z = p.z; S.yaw = aim(p.x, p.z, tx, tz); S.pitch = s[5]; S.path = null; S.tyaw = null; setMode('walk'); S.dirty = 3; }; if (!fade) return f(); $('#fade').classList.add('on'); setTimeout(() => { f(); setTimeout(() => $('#fade').classList.remove('on'), 60); }, 190); }

  // ---------- floor marker
  const ring = new THREE.Mesh(new THREE.RingGeometry(.13, .165, 48), new THREE.MeshBasicNodeMaterial({ color: 0xffffff, transparent: true, opacity: .85, depthTest: true, depthWrite: false })); ring.rotation.x = -Math.PI / 2; ring.position.y = .03; ring.visible = false; ring.renderOrder = 5; scene.add(ring);
  const ray = new THREE.Raycaster(), m2 = new THREE.Vector2();
  function floorAt(e) { const r = renderer.domElement.getBoundingClientRect(); m2.set((e.clientX - r.left) / r.width * 2 - 1, -(e.clientY - r.top) / r.height * 2 + 1); ray.setFromCamera(m2, cam); const d = ray.ray.direction, o = ray.ray.origin; if (d.y > -.02) return null; const t = -o.y / d.y, n = Math.ceil(t * Math.hypot(d.x, d.z) / .04); let L = t; for (let i = 1; i <= n; i++) { const q = t * i / n, c = cell(o.x + d.x * q, o.z + d.z * q); if (c < 0 || !open[c]) { L = t * (i - 1) / n; break; } } return { x: o.x + d.x * L, z: o.z + d.z * L, floor: L === t }; }

  // ---------- input
  const el = renderer.domElement, keys = new Set(), ptr = new Map(); let moved = 0, down = 0, pinch = 0;
  el.addEventListener('pointerdown', e => { el.setPointerCapture(e.pointerId); ptr.set(e.pointerId, [e.clientX, e.clientY]); moved = 0; down = performance.now(); el.focus(); hint(); });
  el.addEventListener('pointermove', e => {
    const q = ptr.get(e.pointerId); if (!q) { if (S.mode === 'walk' && e.pointerType === 'mouse') { const f = floorAt(e), c = f && f.floor ? nearest(f.x, f.z, .12) : -1, was = ring.visible; ring.visible = c >= 0; if (c >= 0) { ring.position.x = f.x; ring.position.z = f.z; } if (was || ring.visible) S.dirty = Math.max(S.dirty, 1); } return; }
    const dx = e.clientX - q[0], dy = e.clientY - q[1]; q[0] = e.clientX; q[1] = e.clientY; moved += Math.abs(dx) + Math.abs(dy); ring.visible = false;
    if (ptr.size === 2) { const [a, b] = [...ptr.values()], d = Math.hypot(a[0] - b[0], a[1] - b[1]); if (pinch) zoom((pinch - d) * .004); pinch = d; return; }
    if (S.mode === 'doll') { doll.th -= dx * .006; doll.ph = Math.min(1.45, Math.max(.12, doll.ph - dy * .005)); } else { const k = cam.fov * Math.PI / 180 / el.clientHeight; S.yaw += dx * k * 1.15; S.pitch = Math.max(-1.35, Math.min(1.35, S.pitch + dy * k * 1.15)); S.tyaw = null; } S.dirty = 3;
  });
  const up = e => { const had = ptr.delete(e.pointerId); if (ptr.size < 2) pinch = 0; if (had && e.type === 'pointerup' && moved < 8 && performance.now() - down < 450 && ptr.size === 0) click(e); }; el.addEventListener('pointerup', up); el.addEventListener('pointercancel', up);
  const zoom = d => { if (S.mode === 'doll') doll.r = Math.min(26, Math.max(6, doll.r * (1 + d))); else { fov = Math.min(80, Math.max(35, fov * (1 + d * .6))); size(); } S.dirty = 3; };
  el.addEventListener('wheel', e => { e.preventDefault(); zoom(Math.sign(e.deltaY) * .08); }, { passive: false });
  function click(e) { const f = S.mode === 'doll' ? dollPick(e) : floorAt(e); if (!f) return; const c = nearest(f.x, f.z, 1.3); if (c < 0) return; if (S.mode === 'doll') { const p = centre(c); S.x = p.x; S.z = p.z; S.pitch = -.08; setMode('walk'); return; } const a = nearest(S.x, S.z, .6); const P = a >= 0 && route(a, c); if (P && P.length > 1) { S.path = P.slice(1); S.tp = null; } }
  function dollPick(e) { const r = el.getBoundingClientRect(); m2.set((e.clientX - r.left) / r.width * 2 - 1, -(e.clientY - r.top) / r.height * 2 + 1); ray.setFromCamera(m2, cam); const d = ray.ray.direction, o = ray.ray.origin, t = -o.y / d.y; return t > 0 ? { x: o.x + d.x * t, z: o.z + d.z * t } : null; }
  const KM = { KeyW: 'f', ArrowUp: 'f', KeyS: 'b', ArrowDown: 'b', KeyA: 'l', KeyD: 'r', ArrowLeft: 'tl', ArrowRight: 'tr', KeyQ: 'tl', KeyE: 'tr', ShiftLeft: 'run', ShiftRight: 'run' };
  addEventListener('keydown', e => { if (e.ctrlKey || e.metaKey || e.altKey) return; const k = KM[e.code]; if (k) { if (e.target.closest?.('button') && e.code.startsWith('Arrow')) return; keys.add(k); hint(); if (e.code.startsWith('Arrow')) e.preventDefault(); } }); addEventListener('keyup', e => keys.delete(KM[e.code])); addEventListener('blur', () => keys.clear());
  for (const b of document.querySelectorAll('[data-k]')) { const k = b.dataset.k; b.addEventListener('pointerdown', e => { e.preventDefault(); b.setPointerCapture(e.pointerId); keys.add(k); hint(); }); for (const t of ['pointerup', 'pointercancel', 'lostpointercapture']) b.addEventListener(t, () => keys.delete(k)); b.addEventListener('contextmenu', e => e.preventDefault()); }
  const hint = () => $('#hint').classList.add('off');

  // ---------- dollhouse
  const doll = { th: .5, ph: .62, r: U.far }; let fov = 66;
  function setMode(m) { S.mode = m; $('#doll').setAttribute('aria-pressed', m === 'doll'); document.body.classList.toggle('doll', m === 'doll'); sky.visible = m !== 'doll'; scene.background.set(m === 'doll' ? 0x1f2326 : 0xdfe8ee); ring.visible = false; S.path = null; for (const q of meshes) if (q.userData.def.sheer) q.visible = m !== 'doll' && shows(q.userData, gone); size(); S.dirty = 3; }
  $('#doll').onclick = () => setMode(S.mode === 'doll' ? 'walk' : 'doll');
  // sketch view toggle, remembered between visits
  const setSketch = on => { sketch = on; if (on) sketchPost ||= makeSketch(); $('#sketch').setAttribute('aria-pressed', on); try { localStorage.setItem('aot-sketch', on ? '1' : ''); } catch { } S.dirty = 3; };
  $('#sketch').onclick = () => setSketch(!sketch); try { if (localStorage.getItem('aot-sketch')) setSketch(true); } catch { }
  $('#full').onclick = () => { const d = document; (d.fullscreenElement ? d.exitFullscreen() : d.documentElement.requestFullscreen()).catch?.(() => { $('#full').hidden = true; }); };

  // ---------- plan
  const pl = $('#plan svg'), NS = 'http://www.w3.org/2000/svg';
  const RP = U.plan, LBL = U.labels, vb = U.view.split(/\s+/).map(Number); pl.setAttribute('viewBox', MIR ? [CP - vb[0] - vb[2], vb[1], vb[2], vb[3]].join(' ') : U.view);
  pl.innerHTML = `<g${MIR ? ` transform="matrix(-1 0 0 1 ${CP} 0)"` : ''}>` + Object.entries(RP).map(([i, d]) => `<path data-r="${i}" d="${d}"/>`).join('') + '</g><g id="gaps"></g>' + Object.values(LBL).map(l => `<text x="${px(l[1])}" y="${l[2]}">${pesName(l[0])}</text>`).join('') + '<g id="me"><path d="M0 0L-26 -46A53 53 0 0 1 26 -46Z"/><circle r="8"/></g>'; const me = $('#me');
  pl.addEventListener('click', e => { const r = e.target.dataset?.r; if (r) go(r); });
  const nav_ = $('#rooms'); nav_.innerHTML = Object.keys(SPOTS).map(i => `<button data-go="${i}">${SPOTS[i][0]}</button>`).join(''); nav_.addEventListener('click', e => { const i = e.target.dataset.go; if (i) { go(i); el.focus({ preventScroll: true }); } });
  $('#planb').onclick = () => { const h = document.body.classList.toggle('noplan'); $('#planb').setAttribute('aria-pressed', !h); }; if (innerWidth < 620) { document.body.classList.add('noplan'); $('#planb').setAttribute('aria-pressed', false); }
  const inR = (x, z) => { for (const [k, q] of Object.entries(U.zones || {})) { const [a, b] = PX(q[0], q[1]), [c, d] = PX(q[2], q[3]); if (x >= Math.min(a, c) && x <= Math.max(a, c) && z >= b && z <= d) return k; } for (const i of ['balcony', 'wc', 'hs', 'kitchen', 'dry', 'mbath', 'bath2', 'jbath', 'bed2', 'bed3', 'bed4', 'bed5', 'jmaster', 'study', 'corridor', 'master', 'living']) { const r = rooms[i]; if (r && x >= r.min.x - .06 && x <= r.max.x + .06 && z >= r.min.z - .06 && z <= r.max.z + .06) return i; } return cur; }; let cur = 'living';
  const RN = { ...Object.fromEntries(Object.entries(SPOTS).map(([k, v]) => [k, v[0]])), balcony: PES ? 'PES' : 'Balcony', living: 'Living room', hs: 'Store', study: U.zones ? 'Flexi space' : 'Study' };

  // ---------- size + adaptive resolution
  let dpr = Math.min(devicePixelRatio || 1, 2), maxD = dpr; if (Q.has('dpr')) dpr = maxD = +Q.get('dpr');
  function size() { const vr = $('#view').getBoundingClientRect(), w = Math.round(vr.width) || innerWidth, h = Math.round(vr.height) || innerHeight; renderer.setPixelRatio(dpr); renderer.setSize(w, h); cam.aspect = w / h; const f = S.mode === 'doll' ? 38 : w < h ? Math.min(84, fov * 1.2) : fov; cam.fov = f; cam.updateProjectionMatrix(); S.dirty = 3; } addEventListener('resize', size);

  const fr = new THREE.Frustum(), pmx = new THREE.Matrix4();
  function pickMirrors() { // at most two live mirrors at a time
    if (S.mode === 'doll') { for (const m of mirrors) m.material = m.userData.soft; return; }
    pmx.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse); fr.setFromProjectionMatrix(pmx); const c = [];
    for (const m of mirrors) { const u = m.userData, v = cam.position.clone().sub(u.c), d = v.length(); u.want = false; if (m.visible && v.dot(u.n) > .02 && d < 6 && fr.intersectsObject(m)) { const p = u.c, n = Math.ceil(d / .06); let vis = true; for (let i = 1; i < n; i++) { const a = cell(p.x + u.n.x * .08 + v.x * i / n, p.z + u.n.z * .08 + v.z * i / n); if (a >= 0 && !open[a]) { vis = false; break; } } if (vis) c.push([d / Math.sqrt(u.big), u]); } }
    c.sort((a, b) => a[0] - b[0]); for (const x of c.slice(0, 2)) x[1].want = true; for (const m of mirrors) { const w = m.userData.want ? m.userData.hard : m.userData.soft; if (m.material !== w) m.material = w; }
  }
  let last = performance.now(), acc = 0, cnt = 0;
  function step(dt) {
    if (S.mode === 'doll') { if (keys.has('tl') || keys.has('l')) { doll.th -= dt; S.dirty = 2; } if (keys.has('tr') || keys.has('r')) { doll.th += dt; S.dirty = 2; } if (keys.has('f')) zoom(-dt); if (keys.has('b')) zoom(dt); return; }
    const t = (keys.has('tl') ? 1 : 0) - (keys.has('tr') ? 1 : 0); if (t) { S.yaw += t * 1.6 * dt; S.dirty = 2; S.tyaw = null; }
    let f = (keys.has('f') ? 1 : 0) - (keys.has('b') ? 1 : 0), r = (keys.has('r') ? 1 : 0) - (keys.has('l') ? 1 : 0); const sp_ = keys.has('run') ? 2.8 : 1.5;
    if (f || r) { S.path = null; const n = Math.hypot(f, r), s = Math.sin(S.yaw), c = Math.cos(S.yaw), d = sp_ * dt / n, dx = (-s * f + c * r) * d, dz = (-c * f - s * r) * d; const N = Math.max(1, Math.ceil(Math.hypot(dx, dz) / .03)); for (let i = 0; i < N; i++) { const ax = dx / N, az = dz / N; if (ok(S.x + ax, S.z + az)) { S.x += ax; S.z += az; } else if (ok(S.x + ax, S.z)) S.x += ax; else if (ok(S.x, S.z + az)) S.z += az; else if (!ok(S.x, S.z)) { const q = nearest(S.x, S.z, .6); if (q >= 0) { const p = centre(q); S.x = p.x; S.z = p.z; } } } S.dirty = 3; }
    else if (S.path) { let d = 2.1 * dt; while (d > 0 && S.path) { const p = S.path[0], L = Math.hypot(p.x - S.x, p.z - S.z); if (L > .25 && S.path.length > 0) { const w = aim(S.x, S.z, p.x, p.z); let e = ((w - S.yaw + Math.PI) % (2 * Math.PI) + 2 * Math.PI) % (2 * Math.PI) - Math.PI; if (S.path.length > 1 || S.turn) S.yaw += e * Math.min(1, dt * 3.2); S.turn = S.path.length > 1; } if (L <= d) { S.x = p.x; S.z = p.z; d -= L; S.path.shift(); if (!S.path.length) { S.path = null; S.turn = false; } } else { S.x += (p.x - S.x) / L * d; S.z += (p.z - S.z) / L * d; d = 0; } } S.dirty = 3; }
  }
  function place() {
    if (S.mode === 'doll') { const c = new V3(mx(U.centre[0]), U.centre[1], U.centre[2]), w = innerWidth < innerHeight ? 2.2 : 1; cam.position.set(c.x + (MIR ? -1 : 1) * Math.sin(doll.th) * Math.sin(doll.ph) * doll.r * w, c.y + Math.cos(doll.ph) * doll.r * w, c.z + Math.cos(doll.th) * Math.sin(doll.ph) * doll.r * w); cam.up.set(0, 1, 0); cam.lookAt(c); }
    else { cam.position.set(S.x, EYE, S.z); cam.rotation.set(S.pitch, S.yaw, 0, 'YXZ'); const n = inR(S.x, S.z); if (n !== cur || !place.did) { cur = n; place.did = true; $('#room').textContent = RN[n]; for (const p of pl.querySelectorAll('path[data-r]')) p.classList.toggle('on', p.dataset.r === n); for (const b of nav_.children) { const on = b.dataset.go === n; b.setAttribute('aria-current', on); if (on) b.scrollIntoView?.({ block: 'nearest', inline: 'nearest' }); } } }
    cam.updateMatrixWorld(); me.setAttribute('transform', `translate(${S.x * PPM + 320} ${U.oy + S.z * PPM}) rotate(${-S.yaw * 180 / Math.PI})`);
  }
  function frame() { place(); pickMirrors(); if (sketch) { SKW.value = Math.max(1, Math.round(renderer.getPixelRatio() * .75)); sketchPost.render(); } else post.render(); }
  function loop() {
    const now = performance.now(), dt = Math.min(.05, (now - last) / 1000), raw = now - last; last = now; step(dt); if (S.dirty > 0) { S.dirty--; frame(); if (S.run && raw < 400) { acc += raw; if (++cnt === 24) { const a = acc / cnt; if (a > 30 && dpr > .6) { dpr = Math.max(.6, dpr * .85); size(); } else if (a < 13 && dpr < maxD) { dpr = Math.min(maxD, dpr * 1.1); size(); } acc = cnt = 0; } } S.run = true; } else S.run = false;
  }
  // ---------- start
  ui.msg.textContent = 'Polishing surfaces'; await tick();
  const [, at] = parse(); go(at in SPOTS ? at : U.start, false); size(); place(); addEventListener('hashchange', () => { const [u, r] = parse(); if (u !== uid || (sharedData() && sharedData() !== data)) location.reload(); else if (r) go(r); });
  // the PES options need unit files exported with the railing as its own material
  const vs = $('#variant'), canPes = meta.parts.some(p => p.m === 'railg'); for (const o of vs.options) if (o.value.includes('p')) o.hidden = o.disabled = !canPes; vs.value = VAR; vs.onchange = () => { const q = new URLSearchParams(location.search); if (vs.value) q.set('v', vs.value); else q.delete('v'); if (sharedData()) history.replaceState(null, '', location.pathname + location.search + '#' + uid); location.search = q.toString(); };
  if (EST) { $('#estate').hidden = false; $('#units').hidden = $('#variant').hidden = true; 
    const hand = async () => { try { const d = await studio.pack3D(); window.parent.postMessage({ src: 'aot-home', t: 'design', d }, '*', [d.nav.buffer, ...d.meshes.flatMap(m => [m.p.buffer, m.n.buffer, m.u.buffer, m.ix.buffer, ...(m.u1 ? [m.u1.buffer] : [])])]); } catch (e) { console.error(e); } };
    $('#estate').onclick = async () => { await hand(); tell('exit'); }; document.addEventListener('visibilitychange', () => { if (document.hidden && studio) hand(); }); }
  $('#units').onclick = () => { try { history.pushState(null, '', location.pathname + location.search); } catch { } location.reload(); };
  addEventListener('popstate', () => { if (!parse()[0]) location.reload(); });
  const look = (px, pz, x, z, y) => { const c = nearest(px, pz, .5); if (c < 0) return; const p = centre(c); S.x = p.x; S.z = p.z; S.yaw = aim(p.x, p.z, x, z); S.pitch = -Math.atan2(EYE - y, Math.hypot(x - p.x, z - p.z)); S.path = null; setMode('walk'); };
  const studio = meta.studio ? initStudio({ hack: HK, setWalls, relight: () => { if (LIVE) return; try { sessionStorage.setItem('aot-back', JSON.stringify([uid, S.x, S.z, S.yaw, S.pitch])); } catch { } location.reload(); }, shared, badLink: !!data && !shared, uid, variant: VAR, mirror: MIR, U, meta, scene, probeT, RN, el, S, cam, nav, open, PX, size, look, paint, paintBase: PAINT, floor: floorTone, room: () => cur, dirty: () => { S.dirty = 3; } }) : null; $('#design').hidden = !studio;
  // back from relight's reload: same spot, still on the Walls tab
  let back = null; try { back = JSON.parse(sessionStorage.getItem('aot-back')); sessionStorage.removeItem('aot-back'); } catch { } if (!back || back[0] !== uid) back = null;
  if (back) { [, S.x, S.z, S.yaw, S.pitch] = back; place(); }
  if ((Q.has('design') || wantDesign || back) && studio) studio.setDesign(true);
  if (back && studio) document.querySelector('[data-tab=wall]').click();
  window.__t = { setWalls, nav, get sketch() { return { on: sketch, built: !!sketchPost }; }, setSketch, studio, RT: THREE.RenderTarget, S, go, frame, doll, setMode, cam, renderer, mirrors, pickMirrors, size, post, scene, meshes, route, nearest, cell, ok };
  if (Q.has('still')) { frame(); } else { frame(); renderer.setAnimationLoop(loop); }
  ui.bar.style.width = '100%'; $('#load').classList.add('done'); setTimeout(() => { $('#load').hidden = true; }, 700); document.body.classList.add('ready'); window.__ready = performance.now() - T1; tell('progress', { f: 1 }); if (EST && !document.body.classList.contains('design')) $('#design').click(); tell('ready');
}

// ---------- mirror: reverse left and right (x) in everything the unit file describes, about the middle of its walk grid
function mirrorMeta(meta, W) {
  const f = x => +(W - x).toFixed(3), rect = q => [f(q[2]), q[1], f(q[0]), q[3], ...q.slice(4)];
  for (const r of Object.values(meta.rooms)) { const a = r.lo[0]; r.lo[0] = f(r.hi[0]); r.hi[0] = f(a); r.p[0] = f(r.p[0]); }
  const g = meta.nav, flip = s => { const b = atob(s), n = g.w * g.h, o = new Uint8Array(Math.ceil(n / 8)); for (let j = 0; j < g.h; j++) for (let i = 0; i < g.w; i++) { const k = j * g.w + i; if (b.charCodeAt(k >> 3) >> (7 - (k & 7)) & 1) { const m = j * g.w + g.w - 1 - i; o[m >> 3] |= 128 >> (m & 7); } } let t = ''; for (const c of o) t += String.fromCharCode(c); return btoa(t); };
  g.b = flip(g.b); g.wall = flip(g.wall);
  if (meta.hack) { const h = meta.hack; h.fix = flip(h.fix); h.start[0] = f(h.start[0]); for (const c of [...h.walls, ...h.cells]) c.r = rect(c.r); for (const c of h.col) c.i = c.i.map(k => k - k % g.w + g.w - 1 - k % g.w); }
  const st = meta.studio; if (!st) return;
  st.fix = flip(st.fix); for (const k of Object.keys(st.areas)) st.areas[k] = st.areas[k].map(rect); st.doors = st.doors.map(rect); st.wards = st.wards.map(q => { const o = rect(q); o[4] = -q[4]; return o; });
}

// ---------- start: pick a unit, or open the one named in the address (#d3f, #d3f-kitchen)
// #unit, #unit-room, or #unit~design for a shared design (the design is packed into the link itself)
const sharedData = () => { const h = location.hash, i = h.indexOf('~'); return i < 0 ? '' : h.slice(i + 1); };
function parse() { const h = location.hash.slice(1).split('~')[0].toLowerCase(), i = h.indexOf('-'), u = i < 0 ? h : h.slice(0, i); return u in UNITS ? [u, i < 0 ? '' : h.slice(i + 1)] : [null, '']; }
function open(id) { $('#pick').hidden = true; main(id).catch(fail); }
let wantDesign = false;
for (const b of document.querySelectorAll('[data-unit]')) b.onclick = () => { wantDesign = !!b.dataset.design; try { history.pushState(null, '', '#' + b.dataset.unit); } catch { } open(b.dataset.unit); };
$('#beds').onclick = e => { const v = e.target.closest('[data-b]')?.dataset.b; if (v == null) return; for (const b of $('#beds').children) b.setAttribute('aria-pressed', b.dataset.b === v); for (const c of document.querySelectorAll('.u')) c.hidden = !!v && c.dataset.beds !== v; };
{ const [u] = parse(); if (u) open(u); else { $('#pick').hidden = false; addEventListener('hashchange', function f() { const [v] = parse(); if (v && !$('#pick').hidden) { removeEventListener('hashchange', f); open(v); } }); } }
window.__picked = true;
