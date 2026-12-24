// Planning studio: place furniture on a 2D plan and see it in the 3D walkthrough.
// Fit checks use the unit's own model: walls and built-ins (wardrobes, kitchen, bathrooms) from the exported
// 5 cm grid, door openings, wardrobe fronts, other furniture and access to every room.
// Coordinates: three.js world metres, x east, z south (plan y down), y up. Rotation in degrees, clockwise on the plan.
import * as THREE from 'three/webgpu';
import { attribute, color, pmremTexture, texture, uv } from 'three/tsl';

// ---------- catalogue: type, name, group, width, depth, height (m), colour, shape, lift (m)
const CAT = [
  ['sofa3', '3-seat sofa', 'Living', 2.10, .90, .82, '#c9bfae', 'sofa'], ['sofa2', '2-seat sofa', 'Living', 1.60, .88, .82, '#bdb5a6', 'sofa'],
  ['sectional', 'L-shaped sofa', 'Living', 2.70, 1.60, .82, '#a99f90', 'sectional'], ['armchair', 'Armchair', 'Living', .80, .82, .80, '#b3ae9c', 'armchair'],
  ['coffee', 'Coffee table', 'Living', 1.10, .60, .40, '#b2926e', 'table'], ['side', 'Side table', 'Living', .45, .45, .50, '#a88b6a', 'round'],
  ['console', 'TV console', 'Living', 1.80, .40, .45, '#b7a489', 'cabinet'], ['tv55', '55-inch TV', 'Living', 1.23, .07, .72, '#202326', 'tv', .45],
  ['tv65', '65-inch TV', 'Living', 1.45, .07, .84, '#202326', 'tv', .45], ['shelf', 'Bookshelf', 'Living', .80, .32, 1.80, '#c2ac8c', 'shelf'],
  ['sideboard', 'Sideboard, modular', 'Living', 1.60, .45, .80, '#a8907a', 'sideboard'], ['tvwall', 'TV wall storage, full height', 'Living', 3.00, .45, 2.40, '#cdbfa9', 'tvwall'],
  ['sbtop', 'Sideboard with wall cabinets', 'Dining', 1.80, .45, 2.10, '#c9b79c', 'sbtop'], ['wallcab', 'Wall cabinets', 'Storage', 1.80, .35, .70, '#d3c6b2', 'wallcab', 1.50], ['lamp', 'Floor lamp', 'Living', .40, .40, 1.60, '#cdbb9c', 'lamp'],
  ['plant', 'Potted plant', 'Living', .45, .45, 1.20, '#5f7d5c', 'plant'], ['rug', 'Area rug', 'Living', 2.00, 1.40, .01, '#cfc2b0', 'rug'],
  ['dining4', 'Dining table, 4 seats', 'Dining', 1.40, .80, .75, '#b39b7b', 'table'], ['dining6', 'Dining table, 6 seats', 'Dining', 1.80, .90, .75, '#ab9272', 'table'],
  ['round', 'Round dining table', 'Dining', 1.10, 1.10, .75, '#bfa885', 'round'], ['chair', 'Dining chair', 'Dining', .46, .52, .84, '#b5a690', 'chair'],
  ['bench', 'Dining bench', 'Dining', 1.30, .38, .45, '#a88f72', 'bench'], ['stool', 'Counter stool', 'Dining', .40, .40, .65, '#8d7a66', 'stool'],
  ['single', 'Single bed', 'Bedroom', 1.00, 2.00, .90, '#b9ad9c', 'bed'], ['ssingle', 'Super single bed', 'Bedroom', 1.15, 2.05, .90, '#b4a897', 'bed'],
  ['queen', 'Queen bed', 'Bedroom', 1.60, 2.10, 1.00, '#b5ab97', 'bed'], ['king', 'King bed', 'Bedroom', 1.90, 2.10, 1.00, '#ada28f', 'bed'],
  ['bunk', 'Bunk bed', 'Bedroom', 1.05, 2.00, 1.60, '#c8b79d', 'bunk'], ['night', 'Bedside table', 'Bedroom', .45, .40, .50, '#bfa98d', 'cabinet'],
  ['dresser', 'Dresser', 'Bedroom', 1.00, .45, .78, '#bca78e', 'cabinet'], ['wardrobe', 'Freestanding wardrobe', 'Bedroom', 1.20, .60, 2.00, '#c4b5a1', 'wardrobe'],
  ['crib', 'Baby cot', 'Bedroom', .70, 1.30, .95, '#e6ddcf', 'crib'],
  ['desk', 'Study desk', 'Work', 1.20, .60, .75, '#b29e82', 'desk'], ['office', 'Office chair', 'Work', .62, .62, 1.05, '#5d5f5c', 'office'],
  ['fridge', 'Fridge, 2 doors', 'Kitchen and laundry', .70, .72, 1.80, '#b9bfbf', 'fridge'], ['fridgeL', 'Fridge, side by side', 'Kitchen and laundry', .91, .74, 1.79, '#b0b6b6', 'fridge'],
  ['dryer', 'Tumble dryer', 'Kitchen and laundry', .60, .65, .85, '#e4e3df', 'appliance'], ['dispenser', 'Water dispenser', 'Kitchen and laundry', .32, .36, 1.05, '#e2e2df', 'box'],
  ['ochair', 'Outdoor lounge chair', 'Balcony', .72, .75, .78, '#b9a385', 'armchair'], ['otable', 'Bistro table', 'Balcony', .60, .60, .72, '#3d3a36', 'round'],
  ['shoe', 'Shoe cabinet', 'Storage', 1.00, .35, 1.00, '#cbbba5', 'cabinet'], ['mirror', 'Floor mirror', 'Storage', .60, .05, 1.70, '#c9c3b8', 'mirror'],
  ['piano', 'Upright piano', 'Music', 1.50, .60, 1.25, '#1d1b1c', 'piano'], ['pbench', 'Piano bench', 'Music', .76, .36, .50, '#1d1b1c', 'bench'], ['dpiano', 'Digital piano', 'Music', 1.36, .40, .85, '#2b2a2c', 'dpiano'],
  ['massage', 'Massage chair', 'Living', .85, 1.35, 1.15, '#5b4b43', 'massage'], ['recliner', 'Recliner', 'Living', .90, .95, 1.02, '#8a7766', 'armchair'], ['pouf', 'Pouf', 'Living', .50, .50, .42, '#c9b8a0', 'pouf'],
  ['aquarium', 'Aquarium on stand', 'Living', 1.20, .45, 1.35, '#3b3a3a', 'aquarium'], ['fan', 'Standing fan', 'Living', .42, .40, 1.25, '#efefec', 'fan'], ['purifier', 'Air purifier', 'Living', .32, .32, .70, '#e9e9e6', 'purifier'],
  ['altar', 'Altar cabinet', 'Living', 1.20, .50, 1.05, '#7b4a32', 'altar'], ['mahjong', 'Mahjong table', 'Dining', .90, .90, .76, '#7d6450', 'mahjong'],
  ['vanity', 'Dressing table with mirror', 'Bedroom', 1.00, .45, 1.45, '#d9cdbd', 'vanity'], ['playpen', 'Baby playpen', 'Bedroom', 1.25, 1.25, .65, '#e9e4dc', 'playpen'],
  ['washer', 'Washing machine', 'Kitchen and laundry', .60, .62, .85, '#ecebe7', 'appliance'], ['drying', 'Clothes drying rack', 'Kitchen and laundry', 1.50, .60, 1.05, '#c8cdd0', 'drying'],
  ['treadmill', 'Treadmill', 'Fitness and hobbies', .80, 1.80, 1.40, '#2a2b2e', 'treadmill'], ['bike', 'Bicycle', 'Fitness and hobbies', 1.70, .55, 1.00, '#33536f', 'bicycle'],
  ['cattree', 'Cat tree', 'Pets', .60, .60, 1.50, '#e1d6c6', 'cattree'], ['crate', 'Dog crate', 'Pets', .92, .60, .66, '#2d2d30', 'crate'], ['rack', 'Coat stand', 'Storage', .50, .50, 1.75, '#4a3a30', 'rack'],
];
const BYTYPE = Object.fromEntries(CAT.map(c => [c[0], c]));
const TVW_TOP = .62;   // TV wall: top of the floating console, where the TV stands
const SHAPES = { box: 'Box', sofa: 'Sofa', armchair: 'Armchair', table: 'Table', round: 'Round table', chair: 'Chair', bed: 'Bed', cabinet: 'Cabinet', wardrobe: 'Wardrobe', shelf: 'Shelf', desk: 'Desk', tv: 'TV', fridge: 'Fridge', appliance: 'Appliance', rug: 'Rug', plant: 'Plant', lamp: 'Lamp', mirror: 'Mirror' };
const WALLISH = new Set(['piano', 'dpiano', 'aquarium', 'altar', 'vanity', 'massage', 'sofa', 'sectional', 'bed', 'bunk', 'cabinet', 'wardrobe', 'shelf', 'desk', 'fridge', 'appliance', 'mirror', 'crib', 'sideboard', 'sbtop', 'wallcab', 'tvwall']);
const LOW_WALK = new Set(['rug']);
const PAINTS = [['Developer white', '#f3f1ed'], ['Warm white', '#f1ebe0'], ['Linen', '#e8dfd0'], ['Greige', '#d8d0c4'], ['Sage', '#c9d1bf'], ['Mist blue', '#c8d3da'], ['Blush', '#ead6cf'], ['Clay', '#c9a990'], ['Olive', '#8f9473'], ['Charcoal', '#5b5a57']];
const FLOORS = [['Developer vinyl', '#ffffff'], ['Natural oak', '#f0dcc0'], ['Smoked oak', '#c9b8a6'], ['Ash grey', '#d9d8d5'], ['Walnut', '#9c7a62']];
const DRY = new Set(['living', 'dining', 'corridor', 'master', 'bed2', 'bed3', 'bed4', 'bed5', 'jmaster', 'study', 'balcony']);
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const rad = d => d * Math.PI / 180, norm = d => ((Math.round(d) % 360) + 360) % 360;
const cm = m => Math.round(m * 100);
const safeURL = u => { try { const x = new URL(u); return /^https?:$/.test(x.protocol) ? x.href : ''; } catch { return ''; } };

// ---------- pasted product sizes: "W210 x D88 x H83 cm", "Width: 160cm", JSON from a chatbot; returns metres
const UNIT_M = { mm: .001, cm: .01, m: 1, metre: 1, metres: 1, meter: 1, meters: 1, in: .0254, inch: .0254, inches: .0254, '"': .0254, '″': .0254, ft: .3048, feet: .3048 };
const toM = (v, u) => { const n = parseFloat(String(v).replace(',', '.')); const k = UNIT_M[String(u || '').toLowerCase()]; return Number.isFinite(n) && k ? +(n * k).toFixed(3) : null; };
export function parseSize(text) {
  const t = String(text || '').replace(/(\d),(\d{3})(?=\s*mm\b)/gi, '$1$2'), o = { w: null, d: null, h: null, name: '', price: null };
  try {
    const j = JSON.parse(t.replace(/^\s*```(?:json)?\s*/i, '').replace(/\s*```\s*$/, '')), u = j.unit || j.units || 'cm', D = j.dimensions || j;
    o.name = String(j.name || j.product_name || j.title || '');
    o.w = toM(D.width_cm ?? D.width ?? D.w, D.width_cm != null ? 'cm' : u); o.d = toM(D.depth_cm ?? D.depth ?? D.d ?? D.length, D.depth_cm != null ? 'cm' : u); o.h = toM(D.height_cm ?? D.height ?? D.h, D.height_cm != null ? 'cm' : u);
    o.price = j.price_sgd ?? j.price ?? null; if (o.w || o.d || o.h) return o;
  } catch { }
  const U = '(mm|cm|metres?|meters?|m|inches|inch|in|ft|feet|["″])', N = '(\\d+(?:[.,]\\d+)?)';
  const order = t.match(new RegExp('\\b([wdh])\\s*[x×]\\s*([wdh])\\s*[x×]\\s*([wdh])\\b[)\\]]?\\s*(?:\\((mm|cm|m)\\))?\\s*[:=]?\\s*' + N + '\\s*[x×]\\s*' + N + '\\s*[x×]\\s*' + N + '\\s*(mm|cm|m)?', 'i'));
  if (order && new Set(order.slice(1, 4).map(k => k.toLowerCase())).size === 3 && (order[4] || order[8])) { for (let k = 1; k <= 3; k++) o[order[k].toLowerCase()] = toM(order[4 + k], order[8] || order[4]); return o; }
  const lab = { w: 'width|wide|\\bW\\b', d: 'depth|deep|length|\\bD\\b|\\bL\\b', h: 'height|high|tall|\\bH\\b' };
  for (const k in lab) { const a = t.match(new RegExp('(?:' + lab[k] + ')\\s*[:=–-]?\\s*' + N + '\\s*' + U + '?', 'i')); if (a && a[2]) o[k] = toM(a[1], a[2]); if (!o[k]) { const b = t.match(new RegExp(N + '\\s*' + U + '\\s*(?:' + lab[k] + ')', 'i')); if (b) o[k] = toM(b[1], b[2]); } }
  const tri = t.match(new RegExp('(?:\\bW\\s*)?' + N + '\\s*' + U + '?\\s*[×xX*]\\s*(?:\\b[DL]\\s*)?' + N + '\\s*' + U + '?\\s*[×xX*]\\s*(?:\\bH\\s*)?' + N + '\\s*' + U, 'i'));
  if (tri && !(o.w && o.d && o.h)) { const u = tri[6] || tri[4] || tri[2]; const w = toM(tri[1], tri[2] || u), d = toM(tri[3], tri[4] || u), h = toM(tri[5], tri[6] || u); o.w ??= w; o.d ??= d; o.h ??= h; }
  const p = t.match(/(?:S\$|SGD\s?|\$)\s*(\d[\d,]*(?:\.\d+)?)/i); if (p) o.price = +p[1].replace(/,/g, '');
  return o;
}

// ---------- a whole design packed into a link: short rows, compressed, in the part of the address that browsers never send to the server
const b64 = u => { let t = ''; for (const c of u) t += String.fromCharCode(c); return btoa(t).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, ''); };
const un64 = s => Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/')), c => c.charCodeAt(0));
const flow = async (u, T) => new Uint8Array(await new Response(new Blob([u]).stream().pipeThrough(T)).arrayBuffer());
const KEYS = ['type', 'model', 'shape', 'name', 'w', 'd', 'h', 'x', 'z', 'rot', 'lift', 'color', 'price', 'url'], MM = new Set(['w', 'd', 'h', 'x', 'z', 'lift']);
export async function packDesign(st) {
  const raw = new TextEncoder().encode(JSON.stringify([1, st.items.map(i => KEYS.map(k => MM.has(k) ? Math.round(i[k] * 1000) : k === 'rot' ? Math.round(i.rot * 10) / 10 : i[k] || (i[k] === 0 ? 0 : ''))), st.paint, st.floor, ...(st.walls.length ? [st.walls] : [])]));
  return typeof CompressionStream === 'undefined' ? 'j' + b64(raw) : 'z' + b64(await flow(raw, new CompressionStream('deflate-raw')));
}
export async function unpackDesign(s) { // null when the link is damaged; the studio still cleans every value it reads from here
  try {
    if (s.length > 60000) return null; const u = un64(s.slice(1)), raw = s[0] === 'z' ? await flow(u, new DecompressionStream('deflate-raw')) : u, [v, rows, paint, floor, walls] = JSON.parse(new TextDecoder().decode(raw));
    if (v !== 1 || !Array.isArray(rows)) return null;
    return { v: 1, items: rows.map((r, n) => ({ id: 'i' + (n + 1), ...Object.fromEntries(KEYS.map((k, c) => [k, MM.has(k) ? r[c] / 1000 : r[c]])) })), paint, floor, walls };
  } catch { return null; }
}

export function initStudio(ctx) {
  const { uid, U, meta, scene, probeT, RN, el, S } = ctx, $ = s => document.querySelector(s);
  const A = meta.studio, G = meta.nav, W = G.w, H = G.h, CS = G.cs;
  const unb = s => { const b = atob(s), o = new Uint8Array(W * H); for (let i = 0; i < o.length; i++) o[i] = b.charCodeAt(i >> 3) >> (7 - (i & 7)) & 1; return o; };
  const inside = ctx.open, fix = unb(A.fix), baseNav = ctx.nav.slice();
  const cellOf = (x, z) => { const i = Math.floor(x / CS), j = Math.floor(-z / CS); return i < 0 || j < 0 || i >= W || j >= H ? -1 : j * W + i; };
  // rooms: rectangles in plan space (x0, z0, x1, z1)
  const AREAS = Object.fromEntries(Object.entries(A.areas).map(([k, L]) => [k, L.map(([a, b, c, d]) => [a, -d, c, -b])]));
  const name = r => RN[r] || r;
  const roomAt = (x, z) => { for (const [k, L] of Object.entries(AREAS)) for (const [a, b, c, d] of L) if (x >= a && x <= c && z >= b && z <= d) return k; return null; };
  const bigRect = r => AREAS[r].reduce((m, q) => (q[2] - q[0]) * (q[3] - q[1]) > (m[2] - m[0]) * (m[3] - m[1]) ? q : m);
  const roomBox = r => { const L = AREAS[r]; return [Math.min(...L.map(q => q[0])), Math.min(...L.map(q => q[1])), Math.max(...L.map(q => q[2])), Math.max(...L.map(q => q[3]))]; };
  const HK = ctx.hack, HID = new Set(HK ? HK.walls.map(w => w.id) : []), wallName = w => w.rooms.map(r => r === 'corridor' ? 'corridor' : name(r)).join(' and ');
  const DOORS = A.doors.map(([a, b, c, d]) => { const x0 = a, z0 = -d, x1 = c, z1 = -b, along = x1 - x0 > z1 - z0, wd = along ? x1 - x0 : z1 - z0; return { x0, z0, x1, z1, along, wd, zone: along ? [x0, z0 - wd, x1, z1 + wd] : [x0 - wd, z0, x1 + wd, z1] }; });
  const WARDS = A.wards.map(([a, b, c, d, nx, ny]) => { const x0 = a, z0 = -d, x1 = c, z1 = -b, nz = -ny, D = .55; const zone = nx > .5 ? [x1, z0, x1 + D, z1] : nx < -.5 ? [x0 - D, z0, x0, z1] : nz > .5 ? [x0, z1, x1, z1 + D] : [x0, z0 - D, x1, z0]; return { x0, z0, x1, z1, zone }; });
  const START = (() => { const s = U.spots.entry || U.spots[U.start]; return ctx.PX(s[1], s[2]); })();

  // ---------- state, history, storage
  const KEY = 'aot-studio:' + uid + (ctx.variant ? ':' + ctx.variant : '');   // each orientation and PES keeps its own design
  let st = { v: 1, items: [], paint: {}, floor: '#ffffff', walls: [] }, sel = null, past = [], future = [], seq = 1, ver = 0;
  const HEX = /^#[0-9a-f]{6}$/i, load = o => ({ v: 1, items: o.items.filter(ok).slice(0, 400).map(clean).filter((i, k, L) => L.findIndex(j => j.id === i.id) === k), paint: Object.fromEntries(Object.entries(o.paint && typeof o.paint === 'object' ? o.paint : {}).filter(([k, v]) => AREAS[k] && HEX.test(v))), floor: HEX.test(o.floor) ? o.floor : '#ffffff', walls: Array.isArray(o.walls) ? [...new Set(o.walls)].filter(w => HID.has(w)).sort() : [] });
  try { const o = JSON.parse(localStorage.getItem(KEY) || 'null'); if (o && Array.isArray(o.items)) st = load(o); } catch { }
  // a design opened from a link is shown without touching the visitor's own; it is saved straight away only if they have none for this unit
  let mine = null; if (ctx.shared) { const own = st; st = load(ctx.shared); if (own.items.length || Object.keys(own.paint).length || own.walls.length) mine = own; }
  for (const i of st.items) seq = Math.max(seq, +String(i.id).replace(/\D/g, '') + 1 || seq);
  function ok(i) { return i && Number.isFinite(+i.x) && Number.isFinite(+i.z) && +i.w > 0 && +i.d > 0 && +i.h >= 0; }
  function clean(i) { const id = String(i.id || '').replace(/[^\w-]/g, '').slice(0, 24); return { id: id || 'i' + seq++, type: String(i.type || 'box').slice(0, 24), model: /^[\w-]{1,32}$/.test(i.model) ? i.model : null, shape: SHAPES[i.shape] || ['sectional', 'stool', 'bench', 'bunk', 'crib', 'office'].includes(i.shape) ? i.shape : BYTYPE[i.type]?.[7] || 'box', name: String(i.name || 'Item').slice(0, 80), w: +i.w, d: +i.d, h: +i.h, x: +i.x, z: +i.z, rot: norm(+i.rot || 0), lift: Math.max(0, +i.lift || 0), color: /^#[0-9a-f]{6}$/i.test(i.color) ? i.color : '#bbb2a4', price: i.price === '' || i.price == null || !Number.isFinite(+i.price) ? null : +i.price, url: safeURL(i.url || '') }; }
  const save = () => { if (mine) return; try { localStorage.setItem(KEY, JSON.stringify(st)); } catch { } };
  const snap = () => { past.push(JSON.stringify(st)); if (past.length > 80) past.shift(); future = []; };
  function commit() { ver++; save(); refresh(); }
  function undo() { if (!past.length) return; future.push(JSON.stringify(st)); st = JSON.parse(past.pop()); if (!item(sel)) sel = null; ver++; save(); applyFinishes(); refresh(); }
  function redo() { if (!future.length) return; past.push(JSON.stringify(st)); st = JSON.parse(future.pop()); if (!item(sel)) sel = null; ver++; save(); applyFinishes(); refresh(); }
  const item = id => st.items.find(i => i.id === id);

  // ---------- geometry
  function corners(i, pad = 0) { const c = Math.cos(rad(i.rot)), s = Math.sin(rad(i.rot)), w = i.w / 2 + pad, d = i.d / 2 + pad; return [[-w, -d], [w, -d], [w, d], [-w, d]].map(([u, v]) => [i.x + u * c - v * s, i.z + u * s + v * c]); }
  const local = (i, x, z) => { const c = Math.cos(rad(i.rot)), s = Math.sin(rad(i.rot)), dx = x - i.x, dz = z - i.z; return [dx * c + dz * s, -dx * s + dz * c]; };
  const within = (i, x, z, pad = 0) => { const [u, v] = local(i, x, z); return Math.abs(u) <= i.w / 2 + pad && Math.abs(v) <= i.d / 2 + pad; };
  function overlap(P, Q) { for (const poly of [P, Q]) for (let k = 0; k < 4; k++) { const a = poly[k], b = poly[(k + 1) % 4], nx = b[1] - a[1], nz = a[0] - b[0]; let p0 = 1e9, p1 = -1e9, q0 = 1e9, q1 = -1e9; for (const p of P) { const t = p[0] * nx + p[1] * nz; p0 = Math.min(p0, t); p1 = Math.max(p1, t); } for (const q of Q) { const t = q[0] * nx + q[1] * nz; q0 = Math.min(q0, t); q1 = Math.max(q1, t); } if (p1 <= q0 + 1e-6 || q1 <= p0 + 1e-6) return false; } return true; }
  const rectPoly = ([a, b, c, d]) => [[a, b], [c, b], [c, d], [a, d]];
  // a chair or stool may tuck under a table or desk as long as its centre stays outside the table's footprint
  const TUCK = new Set(['chair', 'stool', 'office', 'bench']), UNDER = new Set(['table', 'round', 'desk']);
  const tucks = (a, b) => TUCK.has(a.shape) && UNDER.has(b.shape) && !within(b, a.x, a.z);
  const band = (a, b) => (a.lift || 0) < (b.lift || 0) + b.h - .005 && (b.lift || 0) < (a.lift || 0) + a.h - .005;
  function cells(i, pad = 0) { const P = corners(i, pad), xs = P.map(p => p[0]), zs = P.map(p => p[1]), out = []; for (let x = Math.min(...xs) + CS / 2; x < Math.max(...xs); x += CS) for (let z = Math.min(...zs) + CS / 2; z < Math.max(...zs); z += CS) if (within(i, x, z, pad)) out.push(cellOf(x, z)); return out; }

  // ---------- access: can every room still be reached from the front door?
  const reachCache = new Map();
  function reach(skip, extra) { // rooms reachable from the entrance, leaving out one piece or adding a trial one
    const key = ver + '|' + (skip || ''); if (!extra && reachCache.has(key)) return reachCache.get(key); if (reachCache.size > 40) reachCache.clear();
    let free = walkable(skip); if (extra && blocks(extra)) { free = free.slice(); for (const c of cells(extra, .14)) if (c >= 0) free[c] = 0; }
    const seen = new Uint8Array(W * H), q = new Int32Array(W * H); let top = 0; const s0 = nearestFree(free, START[0], START[1]); if (s0 >= 0) { seen[s0] = 1; q[top++] = s0; }
    while (top) { const c = q[--top], x = c % W; if (x > 0 && free[c - 1] && !seen[c - 1]) { seen[c - 1] = 1; q[top++] = c - 1; } if (x < W - 1 && free[c + 1] && !seen[c + 1]) { seen[c + 1] = 1; q[top++] = c + 1; } if (c >= W && free[c - W] && !seen[c - W]) { seen[c - W] = 1; q[top++] = c - W; } if (c + W < W * H && free[c + W] && !seen[c + W]) { seen[c + W] = 1; q[top++] = c + W; } }
    const rooms = new Set(); for (const [k, L] of Object.entries(AREAS)) for (const [a, b, c, d] of L) { for (let x = a + CS / 2; x < c && !rooms.has(k); x += CS) for (let z = b + CS / 2; z < d; z += CS) { const n = cellOf(x, z); if (n >= 0 && seen[n]) { rooms.add(k); break; } } }
    if (!extra) reachCache.set(key, rooms); return rooms;
  }
  const gridCache = new Map();   // per version of the design: walkable floor and solid cells, leaving out one piece
  function walkable(skip) { const k = 'w' + ver + '|' + (skip || ''); if (!gridCache.has(k)) { if (gridCache.size > 20) gridCache.clear(); const f = baseNav.slice(); for (const i of st.items) if (i.id !== skip && blocks(i)) for (const c of cells(i, .14)) if (c >= 0) f[c] = 0; gridCache.set(k, f); } return gridCache.get(k); }
  function solidGrid(skip) { const k = 's' + ver + '|' + (skip || ''); if (!gridCache.has(k)) { if (gridCache.size > 20) gridCache.clear(); const g = new Uint8Array(W * H); for (let c = 0; c < W * H; c++) g[c] = !inside[c] || fix[c] ? 1 : 0; for (const i of st.items) if (i.id !== skip && blocks(i)) for (const c of cells(i)) if (c >= 0) g[c] = 1; gridCache.set(k, g); } return gridCache.get(k); }
  function fastRay(g, x, z, dx, dz, max) { for (let t = 0; t <= max; t += .025) { const c = cellOf(x + dx * t, z + dz * t); if (c < 0 || g[c]) return t; } return max; }
  function nearestFree(free, x, z) { const c = cellOf(x, z); if (c >= 0 && free[c]) return c; for (let r = 1; r < 30; r++) for (let dj = -r; dj <= r; dj++) for (let di = -r; di <= r; di++) { if (Math.max(Math.abs(di), Math.abs(dj)) !== r) continue; const n = c + di + dj * W; if (n >= 0 && n < W * H && free[n]) return n; } return -1; }
  const blocks = i => !LOW_WALK.has(i.shape) && (i.lift || 0) < .5;

  // ---------- fit check
  function check(i, fast = false) {
    const errors = [], warnings = [], P = corners(i);
    let wall = 0, fit = 0, n = 0; for (const c of cells(i, -.01)) { n++; if (c < 0 || !inside[c]) wall++; else if (fix[c]) fit++; }
    if (wall > 0) errors.push(wall > n * .6 ? 'Outside the unit' : 'Crosses a wall');
    else if (fit > 0 && i.shape !== 'rug' && (i.lift || 0) < 1.7) errors.push('Hits a built-in fitting');
    if (i.shape !== 'rug') {
      const hit = st.items.filter(o => o.id !== i.id && o.shape !== 'rug' && !(i.shape === 'tv' && o.shape === 'tvwall') && !(o.shape === 'tv' && i.shape === 'tvwall') && !tucks(i, o) && !tucks(o, i) && band(i, o) && overlap(P, corners(o)));
      if (hit.length) errors.push('Overlaps ' + hit[0].name + (hit.length > 1 ? ` and ${hit.length - 1} more` : ''));
      if ((i.lift || 0) < 1.9) { const d = DOORS.filter(q => overlap(P, rectPoly(q.zone))); if (d.length) errors.push(d.some(q => overlap(P, rectPoly([q.x0, q.z0, q.x1, q.z1]))) ? 'Blocks a doorway' : 'In the door clearance'); }
      if ((i.lift || 0) < 1.9 && WARDS.some(q => overlap(P, rectPoly(q.zone)))) warnings.push('Less than 55 cm in front of wardrobe doors');
    }
    if (i.lift > 0 && i.shape !== 'tv' && i.shape !== 'wallcab') warnings.push(`Raised ${cm(i.lift)} cm: check support`);
    if (!fast && !errors.length && blocks(i)) { const all = reach(), wo = reach(i.id), lost = [...wo].filter(r => !all.has(r)); if (lost.length) warnings.push('Blocks the way into ' + lost.map(name).join(', ')); }
    return { errors, warnings, level: errors.length ? 'bad' : warnings.length ? 'warn' : 'good', title: errors.length ? 'Does not fit' : warnings.length ? 'Fits with caution' : 'Fits' };
  }

  // ---------- door clearance: nothing that stands on the floor may enter it
  const inDoor = i => i.shape !== 'rug' && (i.lift || 0) < 1.9 && DOORS.some(q => overlap(corners(i), rectPoly(q.zone)));
  const CLEAR_TIP = 'Keep the door clearance free: the shaded area in front of each door.';
  function keepClear(i, prev) { // a move into a door clearance slides along its edge or stops; a piece already inside may move out freely
    if (!inDoor(i) || inDoor({ ...i, ...prev })) return false;
    const to = { x: i.x, z: i.z, rot: i.rot };
    for (const t of [{ x: to.x, z: prev.z, rot: to.rot }, { x: prev.x, z: to.z, rot: to.rot }, prev]) { Object.assign(i, t); if (!inDoor(i)) break; }
    $('#stip').textContent = CLEAR_TIP; return true;
  }

  // ---------- distance from a point to the nearest wall, fitting or furniture along a direction
  const solid = (x, z, skip) => { const c = cellOf(x, z); if (c < 0 || !inside[c] || fix[c]) return true; for (const o of st.items) if (o.id !== skip && blocks(o) && within(o, x, z)) return true; return false; };
  function ray(x, z, dx, dz, max = 9, skip) { for (let t = 0; t <= max; t += .01) if (solid(x + dx * t, z + dz * t, skip)) return t; return max; }

  // ---------- placement: best spot in a room, wall pieces backed onto a wall
  function bestSpot(spec, r) {
    if (!AREAS[r]) return null; const [a, b, c, d] = roomBox(r), [ca, cb, cc, cd] = bigRect(r), cx = (ca + cc) / 2, cz = (cb + cd) / 2, wallish = WALLISH.has(spec.shape), out = [];
    if (spec.shape === 'tv') for (const k of st.items.filter(o => (o.type === 'console' || o.shape === 'tvwall') && roomAt(o.x, o.z) === r)) { const t = { ...spec, x: k.x - Math.sin(rad(k.rot)) * (-k.d / 2 + .12), z: k.z + Math.cos(rad(k.rot)) * (-k.d / 2 + .12), rot: k.rot, lift: k.shape === 'tvwall' ? TVW_TOP : k.h }; if (!check(t, true).errors.length) return t; }
    const rots = [0, 90, 180, 270], G = solidGrid(spec.id);
    for (const rot of rots) {
      const t = { ...spec, rot, x: 0, z: 0 }, P = corners(t), ex = Math.max(...P.map(p => Math.abs(p[0]))), ez = Math.max(...P.map(p => Math.abs(p[1])));
      for (let x = a + ex + .01; x <= c - ex; x += .1) for (let z = b + ez + .01; z <= d - ez; z += .1) {
        const q = { ...t, x, z }; if (roomAt(x, z) !== r) continue; let score = Math.hypot(x - cx, z - cz) * .15;
        if (wallish) { const bx = Math.sin(rad(rot)), bz = -Math.cos(rad(rot)); score += fastRay(G, x + bx * (spec.d / 2 + .01), z + bz * (spec.d / 2 + .01), bx, bz, 1) * 4 + (fastRay(G, x - bx * (spec.d / 2 + .01), z - bz * (spec.d / 2 + .01), -bx, -bz, .7) < .7 ? 2 : 0); }
        out.push([score, q]);
      }
    }
    out.sort((p, q) => p[0] - q[0]); let caution = null;
    const now = reach(), cuts = q => blocks(q) && [...now].some(r => !reach(null, q).has(r)); let tries = 0;
    for (const [, c] of out.slice(0, 900)) { const q = snapWall(c), f = check(q, true); if (f.errors.length) continue; if (tries++ > 160) break; if (cuts(q)) continue; if (!f.warnings.length) return q; caution ??= q; }
    return caution;
  }
  function snapWall(i) { // slide flush against anything within 6 cm, for square-on pieces
    if (i.rot % 90) return i; const o = { ...i }, ex = i.rot % 180 ? i.d / 2 : i.w / 2, ez = i.rot % 180 ? i.w / 2 : i.d / 2;
    for (const [dx, dz, e, f] of [[1, 0, ex, ez], [-1, 0, ex, ez], [0, 1, ez, ex], [0, -1, ez, ex]]) {
      let g = 9; for (const s of [-.8, 0, .8]) { const px = o.x + dx * (e + .002) + (dz ? s * f : 0), pz = o.z + dz * (e + .002) + (dx ? s * f : 0); g = Math.min(g, ray(px, pz, dx, dz, .07, o.id)); }
      if (g > .004 && g < .07) { o.x += dx * (g - .004); o.z += dz * (g - .004); }
    }
    return o;
  }

  // ---------- 3D furniture
  const group = new THREE.Group(); group.name = 'studio'; scene.add(group);
  const matCache = new Map();
  // ---------- show-flat pieces: index, geometry on demand, materials lit by the room's reflections and baked contact shading
  let CATI = {}, CATM = {}; const CATP = fetch('cat/index.json').then(r => r.ok ? r.json() : null).then(j => { if (j) { CATM = j.mats; for (const e of j.pieces) { const body = e.parts.filter(p => p.ao), big = (body.length ? body : e.parts).reduce((a, b) => b.v > a.v ? b : a); /* colour from the piece itself, not the props on it */ CATI[e.id] = { ...e, color: CATM[big.m]?.col || '#bbb2a4', shape: shapeOf(e.id) }; } } }).catch(() => { });
  // a design saved earlier can be drawn before the show-flat catalogue arrives: redraw its pieces as soon as it does (pieces take their colour from the catalogue)
  CATP.then(() => { if (!st.items.some(i => i.model)) return; for (const i of st.items) if (i.model && CATI[i.model]) i.color = CATI[i.model].color; refresh(); });
  function shapeOf(id) { for (const [re, s] of [[/^(sofa|banquette|armchair|lounge)/, 'sofa'], [/^(bed|loft)/, 'bed'], [/^(chair|tub)/, 'chair'], [/^stool/, 'stool'], [/^(dining-round|coffee-round|side|pouf)/, 'round'], [/^(dining|coffee|bistro|foosball)/, 'table'], [/^(desk|console)/, 'desk'], [/^(sideboard|cabinet|shelf|tall|night|bar)/, 'cabinet'], [/^(plant|tree|planter)/, 'plant'], [/^bench/, 'bench']]) if (re.test(id)) return s; return 'box'; }
  const fromPiece = (id, extra = {}) => { const e = CATI[id]; return { type: 'piece', model: id, name: e.name, w: e.w, d: e.d, h: e.h, color: e.color, shape: e.shape, lift: 0, ...extra }; };
  const texCache = new Map(), TL = new THREE.TextureLoader();
  const tex = (url, srgb) => { if (!texCache.has(url)) { const t = TL.load(url, () => ctx.dirty()); t.flipY = false; t.wrapS = t.wrapT = srgb ? THREE.RepeatWrapping : THREE.ClampToEdgeWrapping; if (srgb) t.colorSpace = THREE.SRGBColorSpace; else t.generateMipmaps = false, t.minFilter = THREE.LinearFilter; t.anisotropy = 4; texCache.set(url, t); } return texCache.get(url); };
  const geoCache = new Map();
  function loadModel(id) {
    if (!geoCache.has(id)) geoCache.set(id, (document.documentElement.classList.contains('est') ? fetch(`cat/${id}.json`).then(r => { if (!r.ok) throw new Error(id); return r.json(); }).then(j => Uint8Array.from(atob(j.data), c => c.charCodeAt(0)).buffer) : fetch(`cat/${id}.bin`).then(r => { if (!r.ok) throw new Error(id); return r.arrayBuffer(); }))   /* inside the estate page the shapes come as text, since its host won't serve .bin to public visitors */.then(buf => CATI[id].parts.map(p => {
      let o = p.o; const Q = new Uint16Array(buf, o, p.v * 4); o += p.v * 8; const N = new Int8Array(buf, o, p.v * 4); o += p.v * 4; const U = new Float32Array(buf, o, p.v * 2); o += p.v * 8; const L = new Uint16Array(buf, o, p.v * 2); o += p.v * 4;
      const I = p.w === 2 ? new Uint16Array(buf, o, p.i) : new Uint32Array(buf, o, p.i), e = CATI[id], k = e.span / 65535, a = new Float32Array(p.v * 3), n = new Float32Array(p.v * 3), l = new Float32Array(p.v * 2);
      for (let v = 0; v < p.v; v++) { for (let c = 0; c < 3; c++) { a[v * 3 + c] = e.lo[c] + Q[v * 4 + c] * k; n[v * 3 + c] = N[v * 4 + c] / 127; } l[v * 2] = L[v * 2] / 65534; l[v * 2 + 1] = L[v * 2 + 1] / 65534; }
      const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(a, 3)); g.setAttribute('normal', new THREE.BufferAttribute(n, 3)); g.setAttribute('uv', new THREE.BufferAttribute(U.slice(), 2)); g.setAttribute('uv1', new THREE.BufferAttribute(l, 2)); g.setIndex(new THREE.BufferAttribute(I.slice(), 1)); g.computeBoundingSphere();
      return { g, m: p.m, ao: p.ao };
    })));
    return geoCache.get(id);
  }
  function pieceMat(name, r, ao) {
    const k = 'p|' + name + '|' + r + '|' + ao; if (matCache.has(k)) return matCache.get(k); const d = CATM[name] || { col: '#bbbbbb' }; let m;
    if (d.emis) { m = new THREE.MeshBasicNodeMaterial(); m.colorNode = color(d.col).mul(Math.min(d.emis, 3)); m.userData.d = { col: d.col, emis: Math.min(d.emis, 3) }; }
    else {
      m = new THREE.MeshStandardNodeMaterial({ roughness: d.mirror ? .04 : d.glass ? .05 : d.rough ?? .6, metalness: d.mirror ? 1 : d.metal || 0, side: d.dbl || d.glass ? THREE.DoubleSide : THREE.FrontSide });
      m.colorNode = d.tex ? texture(tex(`t/${d.tex}.webp`, true), uv()).rgb.mul(color(d.col)) : color(d.col);
      if (d.glass) { m.transparent = true; m.opacity = .3; m.depthWrite = false; }
      if (probeT[r]) m.envNode = pmremTexture(probeT[r]);
      if (ao) m.aoNode = texture(tex('cat/ao.webp', false), attribute('uv1')).r;
      m.userData.d = { tex: d.tex, col: d.col, rough: m.roughness, metal: m.metalness, glass: d.glass ? .3 : 0, ao: !!ao };
    }
    matCache.set(k, m); return m;
  }
  function mat(hex, r, rough = .72, metal = 0) { const k = hex + r + rough + metal; if (matCache.has(k)) return matCache.get(k); const m = new THREE.MeshStandardNodeMaterial({ color: hex, roughness: rough, metalness: metal }); m.userData.d = { col: hex, rough, metal }; if (probeT[r]) m.envNode = pmremTexture(probeT[r]); matCache.set(k, m); return m; }
  const shade = (hex, f) => { const c = new THREE.Color(hex); c.offsetHSL(0, 0, f); return '#' + c.getHexString(); };
  const shTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 64; const g = c.getContext('2d'), d = g.createImageData(64, 64); for (let y = 0; y < 64; y++) for (let x = 0; x < 64; x++) { const u = Math.max(0, Math.abs(x - 31.5) / 32 * 1.25 - .25), v = Math.max(0, Math.abs(y - 31.5) / 32 * 1.25 - .25), a = Math.max(0, 1 - Math.hypot(u, v) * 1.6); d.data.set([255 * a * a, 0, 0, 255], (y * 64 + x) * 4); } g.putImageData(d, 0, 0); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.NoColorSpace; return t; })();
  const shMat = new THREE.MeshBasicNodeMaterial({ transparent: true, depthWrite: false }); shMat.colorNode = color(0x000000); shMat.opacityNode = texture(shTex).r.mul(.42); shMat.userData.d = { shadow: 1 };
  const BOX = new THREE.BoxGeometry(1, 1, 1), CYL = new THREE.CylinderGeometry(1, 1, 1, 28), SPH = new THREE.IcosahedronGeometry(1, 2), PLANE = new THREE.PlaneGeometry(1, 1);
  // rounded box of a given size (metres) with edge radius r, cached; the simple shapes are built from these so they read as soft furniture, not blocks
  const RBG = new Map(), RSEG = 3;
  function rboxGeo(sx, sy, sz, r) {
    r = Math.max(0, Math.min(r, sx / 2 - .0005, sy / 2 - .0005, sz / 2 - .0005)); const key = [sx, sy, sz, r].map(v => v.toFixed(3)).join('|'); if (RBG.has(key)) return RBG.get(key);
    const n = 2 * RSEG + 1, g = new THREE.BoxGeometry(1, 1, 1, n, n, n), P = g.attributes.position, N = g.attributes.normal, S = [sx, sy, sz], c = [0, 0, 0];
    for (let v = 0; v < P.count; v++) {
      for (let a = 0; a < 3; a++) { const h = S[a] / 2, k = Math.round((P.getComponent(v, a) + .5) * n); c[a] = k <= RSEG ? -h + r * k / RSEG : k >= n - RSEG ? h - r * (n - k) / RSEG : -h + r + (2 * h - 2 * r) * (k - RSEG) / (n - 2 * RSEG); }
      let dx = 0, dy = 0, dz = 0; const q = c.map((x, a) => { const h = S[a] / 2 - r, cl = Math.max(-h, Math.min(h, x)); return [cl, x - cl]; }); [dx, dy, dz] = q.map(t => t[1]); const l = Math.hypot(dx, dy, dz) || 1;
      if (r > 0) { P.setXYZ(v, q[0][0] + dx / l * r, q[1][0] + dy / l * r, q[2][0] + dz / l * r); N.setXYZ(v, dx / l, dy / l, dz / l); } else P.setXYZ(v, c[0], c[1], c[2]);
    }
    g.computeBoundingSphere(); RBG.set(key, g); return g;
  }
  const TCY = new Map(); const tcyGeo = (r0, r1) => { const k = (r1 / Math.max(r0, 1e-4)).toFixed(2); if (!TCY.has(k)) TCY.set(k, new THREE.CylinderGeometry(+k, 1, 1, 24)); return TCY.get(k); };   // tapered cylinder, unit bottom radius
  const TOR = new THREE.TorusGeometry(1, .06, 8, 32);
  function build(i, r) {
    if (i.model && CATI[i.model]) {
      const g = new THREE.Group(), e = CATI[i.model], inner = new THREE.Group(); inner.scale.set(i.w / e.w, Math.max(i.h, .01) / Math.max(e.h, .01), i.d / e.d); g.add(inner);
      loadModel(i.model).then(parts => { for (const p of parts) { const o = new THREE.Mesh(p.g, pieceMat(p.m, r, p.ao)); o.userData.sid = i.id; if (CATM[p.m]?.glass) o.renderOrder = 3; inner.add(o); } ctx.dirty(); }).catch(() => { });
      const s = new THREE.Mesh(PLANE, shMat); s.rotation.x = -Math.PI / 2; s.scale.set(i.w + .25, i.d + .25, 1); s.position.y = .004; s.renderOrder = 1; g.add(s);
      g.position.set(i.x, i.lift || 0, i.z); g.rotation.y = -rad(i.rot); g.traverse(o => { o.userData.sid = i.id; }); return g;
    }
    const g = new THREE.Group(), w = i.w, d = i.d, h = i.h, C = i.color;
    // materials: the piece's own colour for the body, a lighter tone for cushions and fronts, walnut and black metal for legs and handles
    const M = mat(C, r, .82), L = mat(shade(C, .06), r, .9), A = mat(shade(C, -.16), r, .88), D = mat('#5a4334', r, .5), Wt = mat('#eeeae3', r, .92), Lin = mat('#e4ddd1', r, .95),
      K = mat('#1f1f22', r, .35, .4), St = mat('#c9ccce', r, .28, .8), F = mat(shade(C, .03), r, .6);
    const bx = (m, sx, sy, sz, x, y, z, ry = 0) => { const o = new THREE.Mesh(BOX, m); o.scale.set(Math.max(sx, .002), Math.max(sy, .002), Math.max(sz, .002)); o.position.set(x, y + sy / 2, z); o.rotation.y = ry; g.add(o); return o; };
    const rb = (m, sx, sy, sz, x, y, z, rr = .01, rx = 0) => { const o = new THREE.Mesh(rboxGeo(Math.max(sx, .004), Math.max(sy, .004), Math.max(sz, .004), rr), m); o.position.set(x, y + sy / 2, z); o.rotation.x = rx; g.add(o); return o; };
    const cy = (m, rr, hh, x, y, z) => { const o = new THREE.Mesh(CYL, m); o.scale.set(rr, hh, rr); o.position.set(x, y + hh / 2, z); g.add(o); return o; };
    const tc = (m, r0, r1, hh, x, y, z) => { const o = new THREE.Mesh(tcyGeo(r0, r1), m); o.scale.set(r0, hh, r0); o.position.set(x, y + hh / 2, z); g.add(o); return o; };
    const ring = (m, rr, x, y, z, flat = true) => { const o = new THREE.Mesh(TOR, m); o.scale.setScalar(rr); o.position.set(x, y, z); if (flat) o.rotation.x = Math.PI / 2; g.add(o); return o; };
    const legs = (hh, ins = .07, r0 = .022, m = D) => { for (const sx of [-1, 1]) for (const sz of [-1, 1]) tc(m, r0 * .65, r0, hh, sx * (w / 2 - ins), 0, sz * (d / 2 - ins)); };   // tapered, narrow at the floor
    const pull = (x, y, z, len = .12, vert = true) => vert ? rb(K, .012, len, .018, x, y - len / 2, z, .005) : rb(K, len, .012, .018, x, y, z, .005);
    const doors = (n, y0, y1, handles = true) => { const dw = w / n; for (let k = 0; k < n; k++) { const x = -w / 2 + dw * (k + .5); rb(F, dw - .008, y1 - y0 - .012, .016, x, y0 + .006, d / 2 + .002, .004); if (handles) pull(x + (k % 2 ? -1 : 1) * (dw / 2 - .05) * (n === 1 ? 1 : k < n / 2 ? 1 : -1), Math.min(y1 - .1, y0 + (y1 - y0) * .62), d / 2 + .018, Math.min(.16, (y1 - y0) * .3)); } };
    const drawers = (rows, cols, y0, y1) => { const dh = (y1 - y0) / rows, dw = w / cols; for (let a = 0; a < rows; a++) for (let b = 0; b < cols; b++) { const x = -w / 2 + dw * (b + .5), y = y0 + dh * a; rb(F, dw - .008, dh - .01, .016, x, y + .005, d / 2 + .002, .004); pull(x, y + dh / 2, d / 2 + .018, Math.min(.16, dw * .35), false); } };
    switch (i.shape) {
      case 'sofa': case 'armchair': case 'sectional': {
        const arm = Math.min(.17, w * .19), back = Math.min(.22, d * .26), seatD = i.shape === 'sectional' ? Math.min(.95, d) : d, zc = -d / 2 + seatD / 2, lh = .1, ah = Math.min(.62, h - .08);
        for (const sx of [-1, 1]) for (const sz of [-1, 1]) tc(D, .014, .022, lh, sx * (w / 2 - .07), 0, -d / 2 + seatD / 2 + sz * (seatD / 2 - .07));
        rb(M, w, .2, seatD, 0, lh, zc, .035);
        for (const s of [-1, 1]) rb(M, arm, ah - lh, seatD, s * (w / 2 - arm / 2), lh, zc, .06);
        rb(M, w - 2 * arm + .02, h - lh, back, 0, lh, -d / 2 + back / 2, .06);
        const n = i.shape === 'armchair' ? 1 : w > 1.9 ? 3 : 2, cw = (w - 2 * arm) / n, sd = seatD - back - .02;
        for (let k = 0; k < n; k++) { const x = -w / 2 + arm + cw * (k + .5); rb(L, cw - .012, .15, sd, x, lh + .18, -d / 2 + back + sd / 2 + .01, .055); rb(L, cw - .02, h - lh - .36, .17, x, lh + .33, -d / 2 + back + .08, .07, -.14); }
        if (i.shape === 'sectional') { const cw2 = Math.min(.95, w * .4), ext = d - seatD, ze = d / 2 - ext / 2; for (const sx of [-1, 1]) tc(D, .014, .022, lh, w / 2 - cw2 / 2 + sx * (cw2 / 2 - .07), 0, d / 2 - .07); rb(M, cw2, .2, ext + .05, w / 2 - cw2 / 2, lh, ze - .025, .035); rb(L, cw2 - arm - .015, .15, ext, w / 2 - arm - (cw2 - arm) / 2, lh + .18, ze, .055); rb(M, arm, ah - lh, ext + .05, w / 2 - arm / 2, lh, ze - .025, .06); }
        if (i.shape !== 'armchair') for (const s of [-1, 1]) { const o = rb(A, .4, .38, .13, s * (w / 2 - arm - .26), lh + .3, -d / 2 + back + .2, .06, -.25); o.rotation.y = s * .25; o.rotation.z = s * .08; }
        break;
      }
      case 'table': case 'desk': {
        const t = .035; rb(M, w, t, d, 0, h - t, 0, .012);
        if (i.shape === 'desk') { for (const s of [-1, 1]) rb(D, .035, h - t, d - .08, s * (w / 2 - .04), 0, 0, .008); rb(D, w - .1, .02, .02, 0, .18, -d / 2 + .08, .006); rb(F, .42, .14, d - .1, w / 2 - .29, h - t - .14, 0, .008); pull(w / 2 - .29, h - t - .07, d / 2 - .03, .1, false); rb(M, w - .1, .08, .02, 0, h - t - .08, -d / 2 + .05, .004); }
        else { rb(M, w - .16, .07, d - .16, 0, h - t - .07, 0, .006); legs(h - t, .08, .025, D); }
        break;
      }
      case 'round': { const rr = Math.min(w, d) / 2, big = rr > .4; cy(M, rr, .035, 0, h - .035, 0); ring(M, rr - .002, 0, h - .0175, 0); if (big) { tc(D, .05, .035, h - .035, 0, 0, 0); tc(D, rr * .45, rr * .42, .025, 0, 0, 0); } else { tc(K, .018, .018, h - .035, 0, 0, 0); tc(K, rr * .6, rr * .55, .015, 0, 0, 0); } break; }
      case 'chair': { legs(.43, .05, .018); rb(M, w, .045, d * .86, 0, .43, d * .05, .015); rb(L, w - .04, .04, d * .8, 0, .47, d * .07, .02); for (const s of [-1, 1]) tc(D, .012, .012, h - .45, s * (w / 2 - .05), .45, -d / 2 + .05); const bk = rb(M, w * .92, Math.min(.3, h * .35), .035, 0, h - Math.min(.3, h * .35), -d / 2 + .04, .015, -.1); bk.position.z -= .01; break; }
      case 'stool': { const rr = w / 2; cy(L, rr, .05, 0, h - .05, 0); ring(L, rr - .003, 0, h - .025, 0); for (let k = 0; k < 4; k++) { const a = k * Math.PI / 2 + Math.PI / 4, o = tc(K, .011, .013, h - .05, Math.cos(a) * rr * .62, 0, Math.sin(a) * rr * .62); o.rotation.set(Math.sin(a) * .1, 0, -Math.cos(a) * .1); } ring(K, rr * .62, 0, h * .32, 0).scale.setScalar(rr * .66); break; }
      case 'bench': { rb(M, w, .045, d, 0, h - .045, 0, .012); rb(L, w - .06, .04, d - .04, 0, h, 0, .018); for (const s of [-1, 1]) { rb(D, .04, h - .045, d * .86, s * (w / 2 - .12), 0, 0, .008); } rb(D, w - .28, .03, .03, 0, .12, 0, .006); break; }
      case 'bed': case 'crib': {
        if (i.shape === 'crib') { const mh = .3; legs(.08, .04, .02, M); rb(M, w, .05, d, 0, .08, 0, .01); rb(Wt, w - .06, .1, d - .06, 0, .13, 0, .035); for (const sx of [-1, 1]) for (const sz of [-1, 1]) rb(M, .04, h, .04, sx * (w / 2 - .02), 0, sz * (d / 2 - .02), .01);
          for (const sz of [-1, 1]) rb(M, w, .035, .035, 0, h - .035, sz * (d / 2 - .02), .01); for (const sx of [-1, 1]) rb(M, .035, .035, d, sx * (w / 2 - .02), h - .035, 0, .01);
          for (let x = -w / 2 + .08; x < w / 2 - .05; x += .075) for (const sz of [-1, 1]) cy(M, .009, h - mh, x, mh, sz * (d / 2 - .02)); for (let z = -d / 2 + .08; z < d / 2 - .05; z += .075) for (const sx of [-1, 1]) cy(M, .009, h - mh, sx * (w / 2 - .02), mh, z); break; }
        const mh = .32, hb = .1;
        legs(.07, .08, .025); rb(M, w, mh - .07 - .1, d - hb, 0, .07, hb / 2, .02);
        rb(Wt, w - .05, .22, d - hb - .04, 0, mh - .1, hb / 2, .05);
        rb(Lin, w + .04, .16, (d - hb) * .68, 0, mh - .03, d / 2 - (d - hb) * .34 + .01, .05);   // duvet draped over the mattress edge
        rb(A, w + .06, .03, .42, 0, mh + .12, d / 2 - .34, .015);
        rb(M, w + .02, h, hb, 0, 0, -d / 2 + hb / 2, .04); rb(L, w - .08, h - mh - .12, .05, 0, mh + .02, -d / 2 + hb + .02, .035);
        const np = w > 1.3 ? 2 : 1, pw = Math.min(.7, w / np - .1); for (let k = 0; k < np; k++) rb(Wt, pw, .16, .36, -w / 2 + w / np * (k + .5), mh + .1, -d / 2 + hb + .22, .07, -.45);
        break;
      }
      case 'bunk': {
        for (const sx of [-1, 1]) for (const sz of [-1, 1]) rb(M, .06, h, .06, sx * (w / 2 - .03), 0, sz * (d / 2 - .03), .012);
        for (const yy of [.18, h - .62]) { for (const sx of [-1, 1]) rb(M, .04, .12, d - .1, sx * (w / 2 - .02), yy, 0, .01); for (const sz of [-1, 1]) rb(M, w - .1, .12, .04, 0, yy, sz * (d / 2 - .02), .01); rb(Wt, w - .1, .15, d - .12, 0, yy + .1, 0, .045); rb(Lin, w - .08, .05, (d - .12) * .6, 0, yy + .24, d / 2 - (d - .12) * .3 - .06, .025); rb(Wt, w - .3, .12, .3, 0, yy + .26, -d / 2 + .25, .05, -.4); }
        for (const s of [-1, 1]) rb(M, .03, .03, d - .1, s * (w / 2 - .015), h - .16, 0, .01); for (const sz of [-1, 1]) rb(M, w - .1, .03, .03, 0, h - .16, sz * (d / 2 - .02), .01);
        const lx = w / 2 + .03, z0 = d / 2 - .5; for (const zz of [z0, z0 + .38]) rb(M, .035, h - .25, .035, lx, 0, zz, .01); for (let y = .35; y < h - .35; y += .28) rb(M, .03, .025, .38, lx, y, z0 + .19, .01);
        break;
      }
      case 'cabinet': case 'wardrobe': case 'fridge': case 'appliance': case 'box': {
        if (i.shape === 'fridge') { const Mf = mat(C, r, .25, .55); rb(Mf, w, h, d, 0, 0, 0, .025); bx(K, w + .002, .006, d * .98, 0, h * .64, .002); if (w > .85) { bx(K, .006, h - .02, .004, 0, .01, d / 2 + .002); for (const sx of [-1, 1]) rb(St, .02, h * .45, .03, sx * .045, h * .3, d / 2 + .03, .008); } else for (const yy of [h * .66, h * .12]) rb(St, .02, h * .26, .03, -w / 2 + .07, yy + .04, d / 2 + .03, .008); break; }
        if (i.shape === 'appliance') { rb(M, w, h, d, 0, 0, 0, .02); rb(mat(shade(C, -.08), r, .5), w - .02, .1, .01, 0, h - .13, d / 2, .004); const rr = Math.min(w, h) * .3, y = h * .44; ring(St, rr, 0, y, d / 2 + .005, false).scale.set(rr, rr, rr * 1.5); const gl = cy(mat('#2a3136', r, .05, .3), rr * .88, .012, 0, y, d / 2); gl.rotation.x = Math.PI / 2; gl.position.set(0, y, d / 2 + .004); cy(K, .02, .015, w / 2 - .1, h - .085, d / 2).rotation.x = Math.PI / 2; break; }
        if (i.shape === 'box') { rb(M, w, h * .72, d, 0, 0, 0, .02); rb(K, w * .5, .12, .02, 0, h * .5, d / 2, .01); const bt = mat('#9fc3d6', r, .05, .1); bt.transparent = true; bt.opacity = .55; cy(bt, Math.min(w, d) * .38, h * .26, 0, h * .72, 0); cy(bt, .03, .03, 0, h * .98 - .03, 0); break; }
        const tall = i.shape === 'wardrobe' || h > 1.2, base = i.shape === 'wardrobe' ? .06 : h < 1.2 ? .1 : .05;
        if (h < 1.2) legs(base, .06, .02, D); else rb(D, w - .06, base, d - .06, 0, 0, -.02, .006);
        rb(M, w, h - base, d, 0, base, 0, .01);
        if (i.shape === 'wardrobe') { doors(2, base + .02, h - .02, false); for (const s of [-1, 1]) rb(K, .014, .5, .02, s * .04, h * .42, d / 2 + .02, .006); }
        else if (i.type === 'dresser' || i.type === 'night') drawers(i.type === 'night' ? 2 : 3, i.type === 'night' ? 1 : w > .9 ? 2 : 1, base + .02, h - .03);
        else doors(Math.max(1, Math.round(w / .5)), base + .02, h - .03);
        if (!tall) rb(F, w + .01, .02, d + .01, 0, h - .02, 0, .006);
        break;
      }
      // generative storage: the number of modules follows the width typed in (about 50-60 cm each)
      case 'sideboard': case 'sbtop': case 'wallcab': case 'tvwall': {
        const n = (span, t = .5) => Math.max(1, Math.round(span / t)), T = .018;
        const pairDoors = k => Array.from({ length: k }, (_, j) => k === 1 ? 'doorL' : j < k / 2 ? 'doorL' : 'doorR');   // handles meet at the centre
        // one run of modules across [x0,x1], y0..y1, dd deep from the back z0: a carcass per module (hollow when open) and its front
        const run = (x0, x1, y0, y1, dd, kinds, z0 = -d / 2) => {
          const k = kinds.length, mw = (x1 - x0) / k, z = z0 + dd, fh = y1 - y0 - .008;
          kinds.forEach((t, j) => {
            const a = x0 + mw * j, cx = a + mw / 2, fw = mw - .008;
            if (t === 'open') {
              rb(M, mw, T, dd, cx, y0, z0 + dd / 2, .004); rb(M, mw, T, dd, cx, y1 - T, z0 + dd / 2, .004); rb(A, mw - .004, y1 - y0, .01, cx, y0, z0 + .005, .002);
              for (const s of [-1, 1]) rb(M, T, y1 - y0, dd, cx + s * (mw / 2 - T / 2), y0, z0 + dd / 2, .004);
              const nS = Math.max(1, Math.round((y1 - y0) / .36)), sh = (y1 - y0 - T) / nS;
              for (let q = 0; q < nS; q++) { const yb = y0 + T + sh * q; if (q) rb(M, mw - 2 * T, T, dd - .02, cx, yb - T / 2, z0 + dd / 2, .004);
                const room = sh - T - .03; if (room < .1) continue;
                if ((j + q) % 2) { tc(mat('#e2dbcf', r, .4), .05, .035, Math.min(.22, room), cx - mw * .12, yb + .002, z0 + dd / 2); rb(mat('#6f6a5e', r, .7), .12, .025, .1, cx + mw * .18, yb, z0 + dd / 2, .006); }
                else for (let b = 0; b < Math.min(7, Math.floor((mw - .1) / .032)); b++) rb(mat(['#7a5c48', '#c8b8a0', '#435263', '#a3473a', '#e3dccf'][(b + j + q) % 5], r, .8), .026, Math.min(.24, room) - (b % 3) * .025, dd * .6, a + .06 + b * .032, yb, z0 + dd / 2, .003); }
              return;
            }
            rb(M, mw, y1 - y0, dd - .02, cx, y0, z0 + (dd - .02) / 2, .006);
            if (t === 'drawers') { const rows = fh > .55 ? 3 : fh > .3 ? 2 : 1; for (let q = 0; q < rows; q++) { const yy = y0 + .004 + fh * q / rows; rb(F, fw, fh / rows - .008, .016, cx, yy, z - .018 + .008, .004); pull(cx, yy + fh / rows / 2, z + .004, Math.min(.16, fw * .4), false); } return; }
            rb(F, fw, fh, .016, cx, y0 + .004, z - .01, .004);
            if (t === 'flip') { pull(cx, y0 + .05, z + .004, Math.min(.2, fw * .4), false); return; }
            const side = t === 'doorL' ? 1 : -1, len = Math.min(fh > 1.4 ? .6 : .16, fh * .3), yc = fh > 1.4 ? 1.05 : y1 > 1.4 ? y0 + .06 + len / 2 : y1 - .05 - len / 2;   // wall cabinets: handle low; base: high
            pull(cx + side * (fw / 2 - .04), yc + len / 2, z + .004, len);
          });
        };
        const led = (x0, x1, y, z) => { const o = new THREE.Mesh(BOX, new THREE.MeshBasicNodeMaterial({ color: '#ffe9c4' })); o.scale.set(x1 - x0 - .04, .006, .012); o.position.set((x0 + x1) / 2, y, z); g.add(o); };
        const topSlab = (x0, x1, y, dd) => rb(F, x1 - x0 + .01, .025, dd, (x0 + x1) / 2, y - .025, -d / 2 + dd / 2, .006);
        if (i.shape === 'sideboard') {
          const base = h < 1.2 ? .14 : .08, k = n(w), kinds = pairDoors(k); if (k >= 3) kinds[Math.floor(k / 2)] = 'drawers'; if (k >= 5) kinds[Math.floor(k / 2) - 1] = 'drawers';
          legs(base, .07, .02, D); run(-w / 2, w / 2, base, h - .025, d, kinds); topSlab(-w / 2, w / 2, h, d);
        }
        if (i.shape === 'wallcab') {
          const k = n(w), kinds = pairDoors(k); if (k >= 3) kinds[k - 1] = 'open';
          run(-w / 2, w / 2, 0, h, d, h < .5 ? kinds.map(t => t === 'open' ? t : 'flip') : kinds); led(-w / 2, w / 2, -.004, -d / 2 + .08);
        }
        if (i.shape === 'sbtop') {
          const lowH = Math.min(.86, h * .42), dt = Math.min(.35, d * .8), th = Math.max(0, Math.min(.72, h - lowH - .55)), base = .12, k = n(w);
          const lk = pairDoors(k); if (k >= 3) lk[Math.floor(k / 2)] = 'drawers'; legs(base, .07, .02, D); run(-w / 2, w / 2, base, lowH - .025, d, lk); topSlab(-w / 2, w / 2, lowH, d);
          if (th > .2) { const tk = pairDoors(k); if (k >= 3) tk[Math.floor(k / 2)] = 'open'; run(-w / 2, w / 2, h - th, h, dt, tk); led(-w / 2, w / 2, h - th - .004, -d / 2 + .08); }
        }
        if (i.shape === 'tvwall') {
          // tall cupboards at the ends (the inner ones open shelves on wide walls), a floating console and a bridge of flip-up cabinets over the TV, a slatted panel behind it
          const s = w < 1.9 ? 0 : w >= 4 ? 2 : 1, sw = s ? Math.min(.6, (w - 1.35) / (2 * s)) : 0, xm = w / 2 - s * sw, pl = .08, bH = Math.min(.5, Math.max(.3, (h - TVW_TOP) * .3)), bridge = h - TVW_TOP > .9;
          for (const sd of [-1, 1]) for (let j = 0; j < s; j++) {
            const x0 = sd < 0 ? -w / 2 + j * sw : w / 2 - (j + 1) * sw;
            rb(D, sw - .03, pl, d - .06, x0 + sw / 2, 0, -.02, .004); run(x0, x0 + sw, pl, h, d, [s === 2 && j === 1 ? 'open' : sd < 0 ? 'doorL' : 'doorR']);
          }
          const cm_ = n(2 * xm, .6); run(-xm, xm, .2, TVW_TOP, d, Array(cm_).fill(TVW_TOP - .2 < .5 ? 'drawers' : 'drawers'));
          if (bridge) { run(-xm, xm, h - bH, h, d, Array(cm_).fill('flip')); led(-xm, xm, h - bH - .004, -d / 2 + .1); }
          const top = bridge ? h - bH : h, Sl = mat(shade(C, -.12), r, .6); rb(A, 2 * xm, top - TVW_TOP, .015, 0, TVW_TOP, -d / 2 + .0075, .002);
          for (let x = -xm + .03; x < xm - .02; x += .045) rb(Sl, .022, top - TVW_TOP - .01, .018, x, TVW_TOP + .005, -d / 2 + .024, .004);
        }
        break;
      }
      // household items
      case 'piano': {   // upright: tall case at the back, keyboard shelf on two legs, music desk, pedals
        const P = mat(C, r, .16, .05), cd = d * .55, kz = -d / 2 + cd, ky = .72;
        rb(P, w, h, cd, 0, 0, -d / 2 + cd / 2, .015); rb(P, w, .07, d - cd, 0, ky - .07, kz + (d - cd) / 2, .01);
        for (const s of [-1, 1]) { rb(P, .07, .17, d - cd + .01, s * (w / 2 - .035), ky - .05, kz + (d - cd) / 2, .01); tc(P, .03, .035, ky - .07, s * (w / 2 - .09), 0, d / 2 - .07); rb(P, .1, .04, .14, s * (w / 2 - .09), 0, d / 2 - .1, .01); }
        const kw = w - .16, nW = 52, ww = kw / nW; rb(Wt, kw, .022, .15, 0, ky, d / 2 - .1, .003);
        for (let k = 0; k < nW - 1; k++) { const n7 = k % 7; if (n7 === 2 || n7 === 6) continue; rb(K, ww * .55, .018, .09, -kw / 2 + ww * (k + 1), ky + .02, d / 2 - .13, .002); }
        rb(P, w - .16, .14, .02, 0, ky + .12, kz + .01, .004, -.12); rb(P, w, .03, cd + .02, 0, h - .03, -d / 2 + cd / 2, .01);
        for (let k = -1; k <= 1; k++) rb(St, .03, .015, .07, k * .07, .04, kz + .05, .004);
        break;
      }
      case 'dpiano': {
        const P = mat(C, r, .3, .1), ky = h - .14; rb(P, w, .13, d, 0, ky, 0, .015);
        const kw = w - .1, nW = 52, ww = kw / nW; rb(Wt, kw, .02, .14, 0, ky + .1, d / 2 - .09, .003);
        for (let k = 0; k < nW - 1; k++) { const n7 = k % 7; if (n7 === 2 || n7 === 6) continue; rb(K, ww * .55, .016, .085, -kw / 2 + ww * (k + 1), ky + .115, d / 2 - .115, .002); }
        rb(K, w - .3, .04, .01, 0, ky + .1, -d / 2 + .1, .003);
        for (const s of [-1, 1]) rb(P, .03, ky, d - .06, s * (w / 2 - .05), 0, 0, .006); rb(P, w - .1, ky * .7, .015, 0, .06, -d / 2 + .06, .004); rb(P, w * .35, .03, .2, 0, .02, .02, .006);
        break;
      }
      case 'massage': {
        const base = .12; rb(K, w * .8, base, d * .7, 0, 0, -.05, .03);
        for (const s of [-1, 1]) rb(M, .2, .62, d * .62, s * (w / 2 - .1), base, -.1, .08);
        rb(L, w - .38, .22, d * .45, 0, base + .2, -.08, .07);
        const bk = rb(L, w - .36, h - .3, .3, 0, .25, -d / 2 + .25, .1, -.42); bk.position.z += .05;
        rb(Wt, w - .5, .16, .14, 0, h - .3, -d / 2 + .02, .06, -.42);
        const lr = rb(M, w - .44, .48, .24, 0, .02, d / 2 - .2, .08, .55); lr.position.y = .2;
        break;
      }
      case 'pouf': { cy(L, Math.min(w, d) / 2, h - .02, 0, .01, 0); ring(L, Math.min(w, d) / 2 - .01, 0, h - .03, 0).scale.set(Math.min(w, d) / 2 - .01, Math.min(w, d) / 2 - .01, .6); cy(M, Math.min(w, d) / 2 - .01, .02, 0, 0, 0); break; }
      case 'aquarium': {
        const sh = .75; legs(.08, .05, .02, D); rb(M, w, sh - .08, d, 0, .08, 0, .008); for (let k = 0; k < 2; k++) rb(F, w / 2 - .01, sh - .1, .016, -w / 4 + k * w / 2, .09, d / 2 + .002, .004);
        for (const s of [-1, 1]) pull(s * .05, sh * .6, d / 2 + .018, .14);
        const Gl = mat('#cfe2e4', r, .04, 0); Gl.transparent = true; Gl.opacity = .22; Gl.depthWrite = false; const Wa = mat('#5fa3b5', r, .1, 0); Wa.transparent = true; Wa.opacity = .35; Wa.depthWrite = false;
        const th = h - sh - .06; rb(K, w, .02, d, 0, sh, 0, .004); rb(Wa, w - .02, th * .85, d - .02, 0, sh + .02, 0, .002); rb(Gl, w, th, d, 0, sh + .02, 0, .003); rb(K, w + .01, .05, d + .01, 0, h - .05, 0, .006);
        rb(mat('#cbb994', r, 1), w - .03, .04, d - .03, 0, sh + .02, 0, .004);
        for (let k = 0; k < 9; k++) { const o = new THREE.Mesh(SPH, mat(k % 2 ? '#4d7a46' : '#6c9a4f', r, .8)); o.scale.set(.03, .12 + (k % 3) * .06, .03); o.position.set(-w / 2 + .1 + k * (w - .2) / 8, sh + .1 + (k % 3) * .04, -d / 4 + (k % 2) * .08); g.add(o); }
        for (let k = 0; k < 3; k++) { const o = new THREE.Mesh(SPH, mat('#e8863a', r, .5)); o.scale.set(.03, .015, .008); o.position.set(-.2 + k * .22, sh + th * (.4 + k * .12), .02); g.add(o); }
        break;
      }
      case 'fan': {
        cy(M, Math.min(w, d) * .42, .03, 0, 0, 0); tc(St, .015, .015, h - .3, 0, .03, 0); const hy = h - .17, rr = Math.min(w, .4) * .5 - .02;
        const mo = new THREE.Mesh(SPH, M); mo.scale.set(.07, .07, .1); mo.position.set(0, hy, -.06); g.add(mo);
        ring(M, rr, 0, hy, .03, false).scale.set(rr, rr, rr * .4); for (let k = 0; k < 9; k++) { const a = k * Math.PI / 9; const o = rb(M, rr * 2 - .01, .004, .004, 0, hy - .002, .03, .001); o.rotation.z = a; }
        for (let k = 0; k < 3; k++) { const o = new THREE.Mesh(SPH, mat('#bfd0d8', r, .3)); o.scale.set(rr * .42, .05, .006); const p = new THREE.Group(); p.position.set(0, hy, .02); p.rotation.z = k * Math.PI * 2 / 3; o.position.x = rr * .45; p.add(o); g.add(p); }
        break;
      }
      case 'purifier': { rb(M, w, h, d, 0, 0, 0, Math.min(w, d) * .3); cy(mat(shade(C, -.25), r, .6), Math.min(w, d) * .34, .01, 0, h - .004, 0); rb(mat(shade(C, -.1), r, .7), w * .7, h * .5, .004, 0, h * .15, d / 2, .002); rb(K, .05, .015, .004, 0, h - .1, d / 2 + .001, .002); break; }
      case 'altar': {
        const lowH = h * .78; rb(D, w - .04, .08, d - .04, 0, 0, 0, .004); rb(M, w, lowH - .08, d, 0, .08, 0, .01);
        for (let k = 0; k < 2; k++) rb(F, w / 2 - .02, lowH - .14, .016, -w / 4 + k * w / 2, .11, d / 2 + .002, .004); for (const s of [-1, 1]) rb(mat('#b89a5a', r, .35, .8), .05, .05, .012, s * .06, lowH * .55, d / 2 + .014, .01);
        rb(F, w + .04, .035, d + .02, 0, lowH, 0, .008); rb(M, w * .86, h - lowH - .035, d * .38, 0, lowH + .035, -d / 2 + d * .2, .01); rb(F, w * .9, .02, d * .42, 0, h - .02, -d / 2 + d * .21, .006);
        for (const s of [-1, 1]) tc(mat('#b89a5a', r, .35, .8), .025, .02, .14, s * w * .3, lowH + .035, d * .15);
        break;
      }
      case 'mahjong': {
        rb(M, w, .045, d, 0, h - .045, 0, .012); bx(mat('#2f6a4a', r, .95), w - .1, .002, d - .1, 0, h, 0);
        for (let k = 0; k < 4; k++) { const a = k * Math.PI / 2, o = rb(F, .26, .07, .02, Math.sin(a) * (d / 2 - .01), h - .12, Math.cos(a) * (d / 2 - .01), .004); o.rotation.y = a; }
        rb(M, w - .1, .08, d - .1, 0, h - .125, 0, .006); legs(h - .045, .07, .028, D); break;
      }
      case 'vanity': {
        const th = .75, t = .03; for (const s of [-1, 1]) tc(D, .016, .022, th - t, s * (w / 2 - .06), 0, d / 2 - .06), tc(D, .016, .022, th - t, s * (w / 2 - .06), 0, -d / 2 + .06);
        rb(M, w, t, d, 0, th - t, 0, .01); rb(F, w * .45, .12, d - .06, w * .2, th - t - .12, 0, .006); pull(w * .2, th - t - .06, d / 2 - .015, .1, false);
        const mh = Math.max(.3, h - th - .05), mw = Math.min(w * .6, mh * .8); rb(M, mw, mh, .025, 0, th, -d / 2 + .04, Math.min(mw, mh) * .45); rb(mat('#dfe4e6', r, .03, 1), mw - .04, mh - .04, .004, 0, th + .02, -d / 2 + .055, Math.min(mw, mh) * .43);
        for (const s of [-1, 1]) tc(mat('#e7dfd3', r, .3), .022, .018, .09, s * w * .35, th, 0);
        break;
      }
      case 'playpen': {
        const Pn = mat('#f3f1ec', r, .9); Pn.transparent = true; Pn.opacity = .55; Pn.depthWrite = false;
        for (const sx of [-1, 1]) for (const sz of [-1, 1]) rb(M, .04, h, .04, sx * (w / 2 - .02), 0, sz * (d / 2 - .02), .015);
        for (const sz of [-1, 1]) { rb(M, w, .035, .035, 0, h - .035, sz * (d / 2 - .02), .015); rb(Pn, w - .06, h - .1, .006, 0, .05, sz * (d / 2 - .02), .002); }
        for (const sx of [-1, 1]) { rb(M, .035, .035, d, sx * (w / 2 - .02), h - .035, 0, .015); rb(Pn, .006, h - .1, d - .06, sx * (w / 2 - .02), .05, 0, .002); }
        rb(mat('#d9cfe0', r, .95), w - .08, .04, d - .08, 0, 0, 0, .015); break;
      }
      case 'cattree': {
        const Si = mat('#cdb48a', r, 1), mw = Math.min(w, d); rb(L, w, .04, d, 0, 0, 0, .015);
        cy(Si, .05, h * .55, -w * .22, .04, -d * .18); cy(Si, .05, h - .1, w * .22, .04, d * .15); cy(Si, .045, h * .32, -w * .2, .04, d * .22);
        rb(L, mw * .55, .03, mw * .5, -w * .18, h * .33, d * .18, .02); rb(L, mw * .6, .03, mw * .55, -w * .15, h * .58, -d * .15, .02);
        rb(L, mw * .6, .12, mw * .55, w * .15, h - .12, d * .12, .05); rb(M, mw * .5, .06, mw * .45, w * .15, h - .06, d * .12, .04);
        rb(L, mw * .42, .26, mw * .36, w * .2, .04, -d * .25, .06); cy(K, .06, .002, w * .2, .14, -d * .25 + mw * .18 + .001).rotation.x = Math.PI / 2;
        break;
      }
      case 'crate': {
        const Wi = mat(C, r, .4, .6); for (const sz of [-1, 1]) for (let x = -w / 2; x <= w / 2 + .001; x += w / Math.round(w / .05)) cy(Wi, .003, h, x, 0, sz * d / 2);
        for (const sx of [-1, 1]) for (let z = -d / 2; z <= d / 2 + .001; z += d / Math.round(d / .05)) cy(Wi, .003, h, sx * w / 2, 0, z);
        for (const y of [0, h * .33, h * .66, h - .004]) { rb(Wi, w, .006, .006, 0, y, d / 2, .002); rb(Wi, w, .006, .006, 0, y, -d / 2, .002); rb(Wi, .006, .006, d, w / 2, y, 0, .002); rb(Wi, .006, .006, d, -w / 2, y, 0, .002); }
        for (let x = -w / 2; x <= w / 2 + .001; x += .1) rb(Wi, .004, .004, d, x, h - .004, 0, .001); rb(mat('#b8a58c', r, .95), w - .04, .05, d - .04, 0, 0, 0, .02); break;
      }
      case 'treadmill': {
        rb(K, w, .2, d, 0, 0, 0, .04); rb(mat('#2c2d30', r, .9), w - .16, .01, d - .3, 0, .2, .05, .004);
        for (const s of [-1, 1]) { rb(K, .07, .04, d - .25, s * (w / 2 - .04), .2, .04, .015); const u = rb(K, .06, h - .15, .06, s * (w / 2 - .05), .15, -d / 2 + .1, .02, -.12); }
        rb(M, w, .08, .25, 0, h - .1, -d / 2 + .1, .03, .5); rb(K, w * .5, .006, .14, 0, h - .03, -d / 2 + .14, .004, .5);
        for (const s of [-1, 1]) rb(St, .035, .035, .4, s * (w / 2 - .05), h - .3, -d / 2 + .38, .015);
        break;
      }
      case 'bicycle': {
        const V3 = THREE.Vector3, rr = Math.min(.34, h * .34), y = rr, xa = -w / 2 + rr, xb = w / 2 - rr, Fr = mat(C, r, .3, .5), Ti = K;
        const rod = (a, b, t, m = Fr) => { const A_ = new V3(...a), B_ = new V3(...b), o = new THREE.Mesh(CYL, m), L_ = A_.distanceTo(B_); o.scale.set(t, L_, t); o.position.copy(A_).add(B_).multiplyScalar(.5); o.quaternion.setFromUnitVectors(new V3(0, 1, 0), B_.clone().sub(A_).normalize()); g.add(o); };
        for (const x of [xa, xb]) { const o = ring(Ti, rr, x, y, 0, false); o.scale.set(rr, rr, rr * 3.5); const hub = cy(St, .03, .08, x, y, -.04); hub.rotation.x = Math.PI / 2; hub.position.set(x, y, 0); for (let k = 0; k < 8; k++) rod([x, y, 0], [x + Math.cos(k * .785) * rr * .95, y + Math.sin(k * .785) * rr * .95, 0], .0015, St); }
        const bb = [-.05, y * .95, 0], seat = [-.18, y + .55, 0], head = [xb - .1, y + .5, 0];
        rod([xa, y, 0], bb, .012); rod(bb, seat, .016); rod(seat, [xa, y, 0], .011); rod(bb, head, .018); rod([seat[0] + .03, seat[1] - .05, 0], head, .016); rod(head, [xb, y, 0], .014);
        rb(K, .26, .05, .12, seat[0] - .02, seat[1] + .02, 0, .025); rod([head[0], head[1], 0], [head[0] - .03, head[1] + .1, 0], .014); rod([head[0] - .03, head[1] + .1, -.24], [head[0] - .03, head[1] + .1, .24], .012, K);
        cy(St, .07, .015, bb[0], bb[1], -.01).rotation.x = Math.PI / 2; break;
      }
      case 'drying': {
        const V3 = THREE.Vector3, Wi = mat(C, r, .3, .7); const rod = (a, b, t) => { const A_ = new V3(...a), B_ = new V3(...b), o = new THREE.Mesh(CYL, Wi), L_ = A_.distanceTo(B_); o.scale.set(t, L_, t); o.position.copy(A_).add(B_).multiplyScalar(.5); o.quaternion.setFromUnitVectors(new V3(0, 1, 0), B_.clone().sub(A_).normalize()); g.add(o); };
        for (const sx of [-1, 1]) { rod([sx * w / 2, 0, -d / 2], [sx * w / 2, h, -.03], .012); rod([sx * w / 2, 0, d / 2], [sx * w / 2, h, .03], .012); rod([sx * w / 2, h * .45, -d / 4], [sx * w / 2, h * .45, d / 4], .01); }
        for (let k = -3; k <= 3; k++) rod([-w / 2, h - .02 - Math.abs(k) * .12, k * d / 8], [w / 2, h - .02 - Math.abs(k) * .12, k * d / 8], .006);
        const Cl = ['#e9e4da', '#8aa4b8', '#d9b18e']; for (let k = 0; k < 3; k++) rb(mat(Cl[k], r, .95), .38, .45, .01, -w / 3 + k * w / 3, h - .5 - (k % 2) * .1, (k - 1) * d / 8 + .02, .004);
        break;
      }
      case 'rack': {
        cy(M, Math.min(w, d) * .34, .025, 0, 0, 0); tc(M, .016, .02, h - .025, 0, .025, 0); cy(M, .03, .03, 0, h - .03, 0);
        for (let k = 0; k < 6; k++) { const a = k * Math.PI / 3, o = rb(M, .14, .015, .015, Math.cos(a) * .07, h - .14 - (k % 2) * .08, Math.sin(a) * .07, .006); o.rotation.y = -a; o.rotation.z = .5; }
        rb(mat('#7c8a7a', r, .95), .34, .55, .08, .12, h - .7, 0, .03); break;
      }
      case 'shelf': {
        for (const s of [-1, 1]) rb(M, .025, h, d, s * (w / 2 - .0125), 0, 0, .006); bx(M, w, h, .01, 0, 0, -d / 2 + .005);
        const n = Math.max(2, Math.round(h / .36)), step = (h - .02) / n, BK = ['#7a5c48', '#c8b8a0', '#435263', '#a3473a', '#e3dccf', '#5b6b52', '#2f3033', '#c59a54'];
        for (let k = 0; k <= n; k++) { const y = Math.min(h - .025, k * step); rb(M, w - .05, .025, d - .01, 0, y, .005, .004);
          if (k < n) { let x = -w / 2 + .05, j = k * 7; while (x < w / 2 - .1) { j++; const bw = .02 + (j * 37 % 5) * .006, bh = Math.min(step - .05, .17 + (j * 53 % 7) * .016); if ((j * 13) % 9 === 0) { x += .08; continue; } rb(mat(BK[j % BK.length], r, .8), bw, bh, d * .7, x + bw / 2, y + .025, .01, .003); x += bw + .003; if ((j * 29) % 11 === 0 && x < w / 2 - .2) { tc(mat('#d8d2c8', r, .4), .045, .03, .14, x + .07, y + .025, 0); x += .16; } } } }
        break;
      }
      case 'office': {
        for (let k = 0; k < 5; k++) { const a = k * Math.PI * 2 / 5, o = rb(K, .3, .025, .045, Math.cos(a) * .15, .05, Math.sin(a) * .15, .01); o.rotation.y = -a; const c = new THREE.Mesh(SPH, K); c.scale.setScalar(.025); c.position.set(Math.cos(a) * .29, .025, Math.sin(a) * .29); g.add(c); }
        tc(St, .025, .025, .36, 0, .07, 0); rb(M, w * .82, .08, d * .78, 0, .44, .02, .035);
        rb(K, .05, .05, .2, 0, .44, -d * .32, .015); rb(M, w * .76, h - .6, .07, 0, .6, -d * .37, .035, -.08);
        for (const s of [-1, 1]) { rb(K, .025, .2, .025, s * (w * .41), .5, .02, .008); rb(K, .05, .025, .24, s * (w * .41), .69, .02, .01); }
        break;
      }
      case 'tv': { const t = Math.min(d, .045); rb(K, w, h, t, 0, 0, 0, .006); bx(mat('#0b0c0f', r, .06), w - .016, h - .016, .002, 0, .008, t / 2 + .001); if (!(i.lift > 0)) { rb(K, .32, .015, .2, 0, 0, 0, .006); rb(K, .06, .1, .03, 0, 0, -.02, .008); } break; }
      case 'rug': { const t = Math.max(h, .01); rb(M, w, t, d, 0, 0, 0, Math.min(.005, t / 2)); bx(L, w - .16, .002, d - .16, 0, t, 0); bx(M, w - .26, .0025, d - .26, 0, t, 0); break; }
      case 'plant': {
        const pr = Math.min(w, d) * .36, ph = Math.min(.36, h * .3); tc(mat('#d6cfc3', r, .7), pr * .75, pr, ph, 0, 0, 0); ring(mat('#d6cfc3', r, .7), pr, 0, ph, 0).scale.setScalar(pr); cy(mat('#4a3a2c', r, 1), pr * .92, .01, 0, ph - .02, 0);
        const lf = [mat(C, r, .75), mat(shade(C, .06), r, .75), mat(shade(C, -.06), r, .75)], top = h - ph, nL = 22;
        for (let k = 0; k < nL; k++) { const a = k * 2.399, t = k / nL, len = top * (.32 + .3 * ((k * 7) % 5) / 4), tilt = .25 + .9 * (1 - t) * .6 + (k % 3) * .12;
          const o = new THREE.Mesh(SPH, lf[k % 3]); o.scale.set(Math.min(w, d) * .09, len / 2, .012); const p = new THREE.Group(); p.position.set(0, ph, 0); p.rotation.set(0, -a, 0); const q = new THREE.Group(); q.rotation.z = tilt; o.position.y = len / 2; q.add(o); p.add(q); q.position.y = top * .1 * t; g.add(p); }
        break;
      }
      case 'lamp': { cy(K, .15, .022, 0, 0, 0); tc(K, .011, .011, h - .3, 0, .022, 0); const sh = new THREE.Mesh(new THREE.CylinderGeometry(.13, .19, .3, 32, 1, true), mat('#f4ecdc', r, .95)); sh.material.side = THREE.DoubleSide; sh.position.y = h - .15; g.add(sh); ring(St, .13, 0, h - .001, 0); const bl = new THREE.Mesh(SPH, new THREE.MeshBasicNodeMaterial({ color: '#fff3d6' })); bl.scale.setScalar(.04); bl.position.y = h - .17; g.add(bl); break; }
      case 'mirror': { rb(D, w, h, d, 0, 0, 0, .012); bx(mat('#dfe4e6', r, .03, 1), w - .05, h - .05, .002, 0, .025, d / 2 + .001); break; }
      default: rb(M, w, h, d, 0, 0, 0, .012);
    }
    if (i.shape !== 'rug') { const s = new THREE.Mesh(PLANE, shMat); s.rotation.x = -Math.PI / 2; s.scale.set(w + .3, d + .3, 1); s.position.y = .004; s.renderOrder = 1; g.add(s); }
    g.position.set(i.x, i.lift || 0, i.z); g.rotation.y = -rad(i.rot); g.traverse(o => { o.userData.sid = i.id; });
    return g;
  }
  const built = new Map(); let box3 = null;
  function sync3D() {
    const keep = new Set();
    for (const i of st.items) { const r = roomAt(i.x, i.z) || 'living', k = JSON.stringify([i.model && CATI[i.model] ? i.model : i.shape, i.w, i.d, i.h, i.color, i.lift, r]); keep.add(i.id); let b = built.get(i.id); if (!b || b.k !== k) { if (b) group.remove(b.g); b = { k, g: build(i, r) }; built.set(i.id, b); group.add(b.g); } b.g.position.set(i.x, i.lift || 0, i.z); b.g.rotation.y = -rad(i.rot); }
    for (const [id, b] of built) if (!keep.has(id)) { group.remove(b.g); built.delete(id); }
    if (box3) { group.remove(box3); box3 = null; } const s = item(sel);
    if (s && design) { const f = check(s, true), e = new THREE.LineSegments(new THREE.EdgesGeometry(BOX), new THREE.LineBasicNodeMaterial({ color: f.level === 'bad' ? 0xec5f52 : f.level === 'warn' ? 0xf0913c : 0xf2c14e, depthTest: false, transparent: true })); e.scale.set(s.w + .02, Math.max(s.h, .02) + .02, s.d + .02); e.position.set(s.x, (s.lift || 0) + Math.max(s.h, .02) / 2, s.z); e.rotation.y = -rad(s.rot); e.renderOrder = 9; box3 = e; group.add(e); }
    // walking avoids furniture
    ctx.nav.set(baseNav); for (const i of st.items) if (blocks(i)) for (const c of cells(i, .14)) if (c >= 0) ctx.nav[c] = 0;
    ctx.dirty();
  }

  // ---------- everything placed, as plain arrays joined by finish and room, for the estate model to stand in its own scene
  async function pack3D() {
    await CATP; await Promise.all(st.items.filter(i => i.model && CATI[i.model]).map(i => loadModel(i.model).catch(() => { }))); await new Promise(r => setTimeout(r, 0)); group.updateMatrixWorld(true);
    const by = new Map(), v = new THREE.Vector3(), nm = new THREE.Matrix3();
    for (const i of st.items) { const b = built.get(i.id), q = roomAt(i.x, i.z), r = q && probeT[q] ? q : 'living'; b?.g.traverse(o => { if (!o.isMesh) return; const m = o.material, d = { ...(m.userData.d || { col: '#' + m.color.getHexString(), emis: 1 }) }; if (m.side === THREE.DoubleSide) d.dbl = 1; const k = JSON.stringify([d, r]); if (!by.has(k)) by.set(k, { d, r, L: [], n: 0, c: 0 }); const e = by.get(k), g = o.geometry; e.L.push(o); e.n += g.attributes.position.count; e.c += g.index ? g.index.count : g.attributes.position.count; }); }
    const meshes = [...by.values()].map(e => { const p = new Float32Array(e.n * 3), n = new Float32Array(e.n * 3), u = new Float32Array(e.n * 2), u1 = e.d.ao ? new Float32Array(e.n * 2) : null, ix = new Uint32Array(e.c); let a = 0, c = 0;
      for (const o of e.L) { const { position: P, normal: N, uv: U, uv1: L } = o.geometry.attributes, I = o.geometry.index; nm.getNormalMatrix(o.matrixWorld);
        for (let k = 0; k < P.count; k++) { v.fromBufferAttribute(P, k).applyMatrix4(o.matrixWorld).toArray(p, (a + k) * 3); v.fromBufferAttribute(N, k).applyMatrix3(nm).normalize().toArray(n, (a + k) * 3); if (U) { u[(a + k) * 2] = U.getX(k); u[(a + k) * 2 + 1] = U.getY(k); } if (u1 && L) { u1[(a + k) * 2] = L.getX(k); u1[(a + k) * 2 + 1] = L.getY(k); } }
        const t = I ? I.count : P.count; for (let k = 0; k < t; k++) ix[c + k] = a + (I ? I.getX(k) : k); a += P.count; c += t; }
      return { d: e.d, r: e.r, p, n, u, u1, ix }; });
    return { uid, meshes, paint: { ...st.paint }, floor: st.floor, walls: st.walls.slice(), nav: ctx.nav.slice(), gaps: HK ? HK.cells.filter(c => c.ids.every(i => st.walls.includes(i))).map(c => c.r) : [], items: st.items.map(i => [i.x, i.z, i.w, i.d, i.rot, i.color]) };
  }

  // ---------- finishes: wall paint per room, floor tone
  // ---------- hackable walls: st.walls lists the ones taken out. Rooms, doors, built-ins and the walkable floor follow
  const AREAS0 = { ...AREAS }, DOORS0 = DOORS.slice(), WARDS0 = WARDS.slice(); let wallKey = '';
  function applyWalls() {
    if (!HK || st.walls.join() === wallKey) return; wallKey = st.walls.join(); const out = ids => ids.length > 0 && ids.every(i => st.walls.includes(i));
    fix.set(ctx.setWalls(st.walls)); baseNav.set(ctx.nav);
    for (const r of Object.keys(AREAS)) AREAS[r] = AREAS0[r].concat(HK.cells.filter(c => c.room === r && out(c.ids)).map(({ r: [a, b, c, d] }) => [a, -d, c, -b]));
    DOORS.splice(0, DOORS.length, ...DOORS0.filter((_, i) => !out(HK.doors[i]))); WARDS.splice(0, WARDS.length, ...WARDS0.filter((_, i) => !out(HK.wards[i])));
    ver++; gridCache.clear(); reachCache.clear(); drawPlan();
  }
  function toggleWall(id) {
    const w = HK.walls.find(k => k.id === id), off = !st.walls.includes(id); if (!w) return; snap(); const was = st.items.filter(i => check(i, true).level === 'bad').length;
    st.walls = off ? [...st.walls, id].sort() : st.walls.filter(k => k !== id); applyFinishes(); commit(); if (off && !mine) ctx.relight();
    const bad = st.items.filter(i => check(i, true).level === 'bad').length - was, with_ = takes(w);
    $('#stip').textContent = off ? `Wall between ${wallName(w)} removed${with_ ? `, with its ${with_}` : ''}.` : `Wall between ${wallName(w)} is back.${bad > 0 ? ` ${bad} piece${bad > 1 ? 's are' : ' is'} now in the way.` : ''}`;
  }
  const takes = w => { const L = [w.door && 'door', w.ward && 'wardrobe', w.ac && 'air-con'].filter(Boolean); return L.length > 1 ? L.slice(0, -1).join(', ') + ' and ' + L.at(-1) : L[0] || ''; };
  function renderWalls() {
    $('#swall').innerHTML = `<h4>Walls you could hack</h4><p class="note">Tap a wall here or on the plan to take it out or put it back.</p>${HK.walls.map(w => { const off = st.walls.includes(w.id), t = takes(w), [a, b, c, d] = w.r; return `<button class="li wl" data-wall="${w.id}" aria-pressed="${off}"><span>${esc(wallName(w))}<small>${Math.max(c - a, d - b).toFixed(1)} m long${t ? `. Its ${t} ${off ? 'went' : 'would go'} with it` : ''}</small></span><em>${off ? 'Removed' : 'Standing'}</em></button>`; }).join('')}
      <div class="btns"><button id="wback"${st.walls.length ? '' : ' disabled'}>Put all walls back</button></div>
      <p class="note">${U.hackNote || `These are the walls the developer's plan does not mark as "not allowed to be hacked or altered".`} The thicker part by the windows is structural and always stays.</p><p class="note">For planning only. Hacking needs approval and a licensed contractor, and a wall may hide wiring or pipes. Check with the building's management first.</p>`;
    $('#swall').onclick = e => { const b = e.target.closest('[data-wall]'); if (b) toggleWall(b.dataset.wall); };
    $('#wback').onclick = () => { snap(); st.walls = []; applyFinishes(); commit(); $('#stip').textContent = 'All walls are back.'; };
  }
  function drawWalls() { $('#swalls').innerHTML = HK && tab === 'wall' ? HK.walls.map(w => { const [a, b, c, d] = w.r, off = st.walls.includes(w.id); return `<g class="hw${off ? ' off' : ''}" data-w="${w.id}"><rect class="hit" x="${a - .15}" y="${-d - .15}" width="${c - a + .3}" height="${d - b + .3}"/><rect class="hb" x="${a}" y="${-d}" width="${c - a}" height="${d - b}"/></g>`; }).join('') : ''; }

  function applyFinishes() { applyWalls(); for (const [r, u] of Object.entries(ctx.paint)) u.value.set(st.paint[r] || ctx.paintBase); ctx.floor.value.set(st.floor || '#ffffff'); ctx.dirty(); }

  // ---------- UI shell
  const root = document.createElement('div'); root.id = 'studio'; root.innerHTML = `
  <section id="splan" aria-label="Floor plan editor"><div class="pbar"><b>Plan</b><span id="sroom"></span><span class="sp"></span>
    <button id="sundo" title="Undo (Ctrl+Z)">Undo</button><button id="sredo" title="Redo (Ctrl+Y)">Redo</button><button id="smeasure" aria-pressed="false" title="Show clear floor widths under the pointer">Measure</button><button id="sfit" title="Fit the whole plan">Fit</button></div>
    <svg id="ssvg" tabindex="0"><g id="sbg"></g><g id="sitems"></g><g id="swalls"></g><g id="sover"></g></svg><p id="stip"></p></section>
  <aside id="spanel"><nav class="tabs" role="tablist"><button data-tab="add" role="tab">Add</button><button data-tab="item" role="tab">Item</button><button data-tab="list" role="tab">List</button><button data-tab="finish" role="tab">Finishes</button>${HK ? '<button data-tab="wall" role="tab">Walls</button>' : ''}<button id="sflip" class="narrow" aria-pressed="false">Plan</button></nav>
    <div data-pane="add"><div id="sempty"><p class="note">The unit is empty. Start from a furnished layout you can move and swap, or pick pieces one by one below.</p><button class="main" id="astart">Suggest a layout for the whole unit</button></div><input id="sq" type="search" placeholder="Search furniture" aria-label="Search furniture"><p class="note">Sizes are W × D × H in cm. Choose one to place it in <b id="sinto">the living room</b>, then drag it on the plan.</p><div id="scat"></div>
      <details id="scustom"><summary>Add your own piece</summary><label>Paste the product's size details<textarea id="cpaste" rows="3" placeholder="e.g. W210 x D88 x H83 cm, or Width 160 cm Depth 75 cm Height 74 cm"></textarea></label><button id="cparse" class="ghost">Read sizes</button><p id="cmsg" class="note"></p>
        <label>Name<input id="cname" placeholder="e.g. Linen 3-seater sofa"></label><label>Shape<select id="cshape">${Object.entries(SHAPES).map(([k, v]) => `<option value="${k}">${v}</option>`).join('')}</select></label>
        <div class="row3"><label>W cm<input id="cw" type="number" min="1" inputmode="decimal"></label><label>D cm<input id="cd" type="number" min="1" inputmode="decimal"></label><label>H cm<input id="ch" type="number" min="0" inputmode="decimal"></label></div>
        <div class="row2"><label>Colour<input id="ccol" type="color" value="#b9ab98"></label><label>Price S$<input id="cprice" type="number" min="0" inputmode="decimal"></label></div><label>Product page<input id="curl" type="url" placeholder="https://"></label><button id="cadd" class="main">Add and find a spot</button></details></div>
    <div data-pane="item"><div id="sinsp"></div></div>
    <div data-pane="list"><div id="slist"></div></div>
    <div data-pane="finish"><div id="sfin"></div></div>
    <div data-pane="wall"><div id="swall"></div></div>
  </aside>`;
  document.body.append(root);
  const svg = $('#ssvg'), bg = $('#sbg'), lay = $('#sitems'), over = $('#sover'), NS = 'http://www.w3.org/2000/svg';
  let design = false, tab = 'add', vb = null, measure = false, target = 'living';

  // static plan: floor, walls, fittings, doors, wardrobe fronts, room labels
  function drawPlan() {
    const cv = document.createElement('canvas'); cv.width = W; cv.height = H; const g = cv.getContext('2d'), im = g.createImageData(W, H), near = new Uint8Array(W * H), R = 7;
    for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) if (inside[j * W + i]) for (let dj = -R; dj <= R; dj++) for (let di = -R; di <= R; di++) { const a = i + di, b = j + dj; if (a >= 0 && b >= 0 && a < W && b < H) near[b * W + a] = 1; }
    for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) { const c = j * W + i, o = ((H - 1 - j) * W + i) * 4; const v = inside[c] ? (fix[c] ? [196, 184, 168, 255] : [249, 246, 240, 255]) : near[c] ? [74, 66, 60, 255] : [0, 0, 0, 0]; im.data.set(v, o); }
    g.putImageData(im, 0, 0);
    let s = `<image href="${cv.toDataURL()}" x="0" y="${-H * CS}" width="${W * CS}" height="${H * CS}" preserveAspectRatio="none" style="image-rendering:pixelated"/>`;
    for (const q of WARDS) s += `<rect class="wz" x="${q.zone[0]}" y="${q.zone[1]}" width="${q.zone[2] - q.zone[0]}" height="${q.zone[3] - q.zone[1]}"/><rect class="wr" x="${q.x0}" y="${q.z0}" width="${q.x1 - q.x0}" height="${q.z1 - q.z0}"/>`;
    for (const q of DOORS) { s += `<rect class="dz" x="${q.zone[0]}" y="${q.zone[1]}" width="${q.zone[2] - q.zone[0]}" height="${q.zone[3] - q.zone[1]}"/><rect class="dr" x="${q.x0}" y="${q.z0}" width="${q.x1 - q.x0}" height="${q.z1 - q.z0}"/>`; }
    for (const r of Object.keys(AREAS)) { const [a, b, c, d] = bigRect(r), sz = (c - a > .9 && d - b > .9) ? `<tspan x="${(a + c) / 2}" dy=".2">${(c - a).toFixed(2)} × ${(d - b).toFixed(2)} m</tspan>` : ''; s += `<text class="rl" x="${(a + c) / 2}" y="${(b + d) / 2 - (sz ? .08 : 0)}">${esc(name(r))}${sz}</text>`; }
    bg.innerHTML = s;
  }
  drawPlan();
  const full = (() => { let x0 = 1e9, z0 = 1e9, x1 = -1e9, z1 = -1e9; for (const L of Object.values(AREAS)) for (const [a, b, c, d] of L) { x0 = Math.min(x0, a); z0 = Math.min(z0, b); x1 = Math.max(x1, c); z1 = Math.max(z1, d); } return [x0 - .5, z0 - .5, x1 - x0 + 1, z1 - z0 + 1]; })();
  const setVB = v => { vb = v; svg.setAttribute('viewBox', v.join(' ')); };
  function fitView() { const r = svg.getBoundingClientRect(); if (!r.width) return; const [x, z, w, h] = full, k = Math.max(w / r.width, h / r.height); setVB([x + w / 2 - r.width * k / 2, z + h / 2 - r.height * k / 2, r.width * k, r.height * k]); }
  const toPlan = e => { const p = svg.createSVGPoint(); p.x = e.clientX; p.y = e.clientY; const q = p.matrixTransform(svg.getScreenCTM().inverse()); return [q.x, q.y]; };

  // items on the plan
  function drawItems() {
    const s = item(sel); let out = '', labels = '';
    for (const i of [...st.items].sort((a, b) => (a.shape === 'rug' ? -1 : 0) - (b.shape === 'rug' ? -1 : 0) || (a.lift || 0) - (b.lift || 0))) {
      const f = check(i, true), w = i.w, d = i.d, on = i.id === sel; let deco = '';
      if (i.shape === 'bed' || i.shape === 'bunk') deco = `<rect class="ln" x="${-w / 2 + .06}" y="${-d / 2 + .1}" width="${w - .12}" height=".3" rx=".05"/><line class="ln" x1="${-w / 2}" y1="${-d / 2 + d * .4}" x2="${w / 2}" y2="${-d / 2 + d * .4}"/>`;
      else if (/sofa|armchair|sectional/.test(i.shape)) { const a = Math.min(.16, w * .18), b = Math.min(.2, d * .24); deco = `<path class="ln" d="M${-w / 2 + a} ${d / 2}V${-d / 2 + b}H${w / 2 - a}V${d / 2}"/>`; }
      else if (/^(sideboard|sbtop|wallcab|tvwall)$/.test(i.shape)) {   // module divisions along the front, as built in 3D
        let xs = []; if (i.shape === 'tvwall') { const sn = w < 1.9 ? 0 : w >= 4 ? 2 : 1, sw = sn ? Math.min(.6, (w - 1.35) / (2 * sn)) : 0; for (let j = 1; j <= sn; j++) xs.push(-w / 2 + j * sw, w / 2 - j * sw); }
        else { const k = Math.max(1, Math.round(w / .5)); for (let j = 1; j < k; j++) xs.push(-w / 2 + w * j / k); }
        deco = xs.map(x => `<line class="ln" x1="${x}" y1="${d / 2 - Math.min(.12, d * .35)}" x2="${x}" y2="${d / 2}"/>`).join('') + `<line class="ln" x1="${-w / 2}" y1="${d / 2 - .02}" x2="${w / 2}" y2="${d / 2 - .02}"/>`;
      }
      else if (i.shape === 'wardrobe') deco = `<path class="ln" d="M${-w / 2} ${-d / 2}L${w / 2} ${d / 2}M${w / 2} ${-d / 2}L${-w / 2} ${d / 2}"/>`;
      else if (i.shape === 'chair' || i.shape === 'office') deco = `<line class="ln" x1="${-w / 2}" y1="${-d / 2 + .06}" x2="${w / 2}" y2="${-d / 2 + .06}"/>`;
      const body = /round|stool|plant|lamp|pouf|fan|rack/.test(i.shape) ? `<ellipse class="body" rx="${w / 2}" ry="${d / 2}"/>` : `<rect class="body" x="${-w / 2}" y="${-d / 2}" width="${w}" height="${d}" rx="${i.shape === 'rug' ? .02 : .03}"/>`;
      const fs = Math.max(.07, Math.min(.13, Math.min(w, d) * .22));
      const vert = (i.rot % 180 === 90) !== (w < d), lab = Math.min(w, d) > .32 || on ? `<text class="nm" x="${i.x}" y="${i.z}" dy="${fs * .35}" style="font-size:${fs}px" transform="rotate(${vert ? -90 : 0} ${i.x} ${i.z})">${esc(i.name.length > 18 && Math.max(w, d) < 1 ? i.name.slice(0, 16) + '…' : i.name)}</text>` : '';
      labels += lab;
      out += `<g class="it ${f.level}${on ? ' sel' : ''}${i.shape === 'rug' ? ' rug' : ''}" data-id="${i.id}" transform="translate(${i.x} ${i.z}) rotate(${i.rot})" style="--c:${i.color}">${body}${deco}<path class="front" d="M${-.06} ${d / 2 - .002}L0 ${d / 2 + .06}L.06 ${d / 2 - .002}Z"/>${on ? `<line class="hl" x1="0" y1="${-d / 2}" x2="0" y2="${-d / 2 - .3}"/><circle class="rot" cx="0" cy="${-d / 2 - .34}" r=".07"/>` : ''}</g>`;
    }
    lay.innerHTML = out + `<g class="labels">${labels}</g>`;
    if (s) { const f = check(s, true), P = corners(s), zs = P.map(p => p[1]); over.innerHTML = `<text class="dim" x="${s.x}" y="${Math.max(...zs) + .2}">${cm(s.w)} × ${cm(s.d)} cm · ${f.title}</text>`; } else if (!measure) over.innerHTML = '';
  }

  // ---------- plan interaction
  let drag = null;
  svg.addEventListener('pointerdown', e => {
    if (e.button > 0) return; svg.setPointerCapture(e.pointerId); const [x, z] = toPlan(e), g = e.target.closest('.it'), rotH = e.target.classList.contains('rot');
    if (rotH && sel) { snap(); drag = { kind: 'rot', id: sel }; return; }
    if (g) { const i = item(g.dataset.id); select(i.id); snap(); drag = { kind: 'move', id: i.id, dx: i.x - x, dz: i.z - z, moved: false }; return; }
    drag = { kind: 'pan', wall: e.target.closest('.hw')?.dataset.w, x: e.clientX, y: e.clientY, vb: vb.slice(), moved: false }; const r = roomAt(x, z); if (r) setTarget(r);
  });
  svg.addEventListener('pointermove', e => {
    const [x, z] = toPlan(e);
    if (!drag) { if (measure) showMeasure(x, z); return; }
    if (drag.kind === 'pan') { const r = svg.getBoundingClientRect(), k = vb[2] / r.width; if (Math.abs(e.clientX - drag.x) + Math.abs(e.clientY - drag.y) > 3) drag.moved = true; setVB([drag.vb[0] - (e.clientX - drag.x) * k, drag.vb[1] - (e.clientY - drag.y) * k, vb[2], vb[3]]); return; }
    const i = item(drag.id); if (!i) return; const prev = { x: i.x, z: i.z, rot: i.rot };
    if (drag.kind === 'rot') { const a = Math.atan2(x - i.x, -(z - i.z)) * 180 / Math.PI; i.rot = norm(e.altKey ? a : Math.round(a / 15) * 15); }
    else { drag.moved = true; i.x = x + drag.dx; i.z = z + drag.dz; if (!e.altKey) Object.assign(i, snapWall(i)); }
    keepClear(i, prev); drawItems(); sync3D(); if (measure) showMeasure(x, z);
  });
  const endDrag = () => { if (!drag) return; const d = drag; drag = null; if (d.kind === 'pan') { if (!d.moved) { if (d.wall) toggleWall(d.wall); else select(null); } return; } if (d.kind === 'move' && !d.moved) { past.pop(); return; } commit(); };
  svg.addEventListener('pointerup', endDrag); svg.addEventListener('pointercancel', endDrag);
  svg.addEventListener('wheel', e => { e.preventDefault(); const [x, z] = toPlan(e), k = Math.exp(Math.sign(e.deltaY) * .12), w = Math.min(full[2] * 3, Math.max(1, vb[2] * k)), f = w / vb[2]; setVB([x - (x - vb[0]) * f, z - (z - vb[1]) * f, vb[2] * f, vb[3] * f]); }, { passive: false });
  function showMeasure(x, z) {
    const c = cellOf(x, z); if (c < 0 || !inside[c] || fix[c]) { over.innerHTML = ''; return; } let s = '';
    const l = ray(x, z, -1, 0), r = ray(x, z, 1, 0), u = ray(x, z, 0, -1), d = ray(x, z, 0, 1);
    s += `<line class="ms" x1="${x - l}" y1="${z}" x2="${x + r}" y2="${z}"/><line class="ms" x1="${x}" y1="${z - u}" x2="${x}" y2="${z + d}"/>`;
    s += `<text class="mt" x="${x + (r - l) / 2}" y="${z - .06}">${cm(l + r)} cm</text><text class="mt" x="${x + .06}" y="${z + (d - u) / 2}" style="text-anchor:start">${cm(u + d)} cm</text>`;
    over.innerHTML = s;
  }

  // ---------- selection, editing
  function select(id) { sel = id; if (id) setTab('item'); refresh(); }
  function setTarget(r) { if (!AREAS[r]) return; target = r; $('#sinto').textContent = name(r).toLowerCase().startsWith('bed') || /room|kitchen|balcony/i.test(name(r)) ? 'the ' + name(r).toLowerCase() : name(r); $('#sroom').textContent = name(r); }
  function add(spec, r = target) {
    snap(); const i = clean({ ...spec, id: 'i' + seq++, x: 0, z: 0, rot: 0 }); const p = bestSpot(i, r);
    if (p) Object.assign(i, p); else { const [a, b, c, d] = bigRect(r); i.x = (a + c) / 2; i.z = (b + d) / 2; }
    st.items.push(i); sel = i.id; setTab('item'); commit(); return i;
  }
  const fromCat = (t, extra = {}) => { const c = BYTYPE[t]; return { type: t, name: c[1], w: c[3], d: c[4], h: c[5], color: c[6], shape: c[7], lift: c[8] || 0, ...extra }; };
  function mutate(f, history = true) {
    const i = item(sel); if (!i) return; if (history) snap(); const before = { ...i }, was = inDoor(i); f(i); Object.assign(i, clean(i));
    if (!was && inDoor(i)) { for (const k of Object.keys(i)) if (!(k in before)) delete i[k]; Object.assign(i, before); if (history) past.pop(); $('#stip').textContent = CLEAR_TIP; refresh(); return; }
    commit();
  }
  function remove(id = sel) { if (!item(id)) return; snap(); st.items = st.items.filter(i => i.id !== id); if (sel === id) sel = null; commit(); }
  function duplicate() { const i = item(sel); if (!i) return; const c = { ...i }; delete c.id; const n = add(c, roomAt(i.x, i.z) || target); if (n) { } }
  function lookAt(i) { // stand in the same room, in front of the piece if there is space, and look at it
    const r = roomAt(i.x, i.z), want = Math.max(1.5, Math.max(i.w, i.d) * 1.1); let best = null;
    for (let k = 0; k < 16; k++) {
      const a = rad(i.rot) + k * Math.PI / 8, dx = -Math.sin(a), dz = Math.cos(a), e = Math.abs(i.w / 2 * Math.cos(k * Math.PI / 8)) + Math.abs(i.d / 2 * Math.sin(k * Math.PI / 8)) + .05;
      const free = ray(i.x + dx * e, i.z + dz * e, dx, dz, want + .4, i.id) - .35; if (free < .4) continue; const t = Math.min(free, want), px = i.x + dx * (e + t), pz = i.z + dz * (e + t);
      const score = t - (k === 0 ? 0 : k === 1 || k === 15 ? .15 : .5) - (roomAt(px, pz) === r ? 0 : 1); if (!best || score > best[0]) best = [score, px, pz];
    }
    if (best) ctx.look(best[1], best[2], i.x, i.z, (i.lift || 0) + Math.min(i.h, 1) / 2);
  }

  // ---------- panel content
  function setTab(t) { tab = t; for (const b of root.querySelectorAll('[data-tab]')) b.setAttribute('aria-selected', b.dataset.tab === t); for (const p of root.querySelectorAll('[data-pane]')) p.hidden = p.dataset.pane !== t; }
  root.querySelector('.tabs').addEventListener('click', e => { const t = e.target.dataset.tab; if (t) { setTab(t); refresh(); } });
  function renderCat() {
    const q = $('#sq').value.trim().toLowerCase(), groups = {}, pg = {};
    for (const e of Object.values(CATI)) if (!q || (e.name + ' ' + e.group).toLowerCase().includes(q)) (pg[e.group] ||= []).push(e);
    const pieces = Object.entries(pg).map(([g, L]) => `<h4>${esc(g)}</h4><div class="cards pics">${L.map(e => `<button data-piece="${esc(e.id)}"><img src="cat/${esc(e.id)}.webp" alt="" loading="lazy" width="64" height="64"><span>${esc(e.name)}<small>${cm(e.w)} × ${cm(e.d)} × ${cm(e.h)}</small></span></button>`).join('')}</div>`).join('');
    for (const c of CAT) if (!q || (c[1] + ' ' + c[2]).toLowerCase().includes(q)) (groups[c[2]] ||= []).push(c);
    const basic = Object.entries(groups).map(([g, L]) => `<h4>${g}</h4><div class="cards pics">${L.map(c => `<button data-add="${c[0]}"><img src="cat/s/${c[0]}.webp" alt="" loading="lazy" width="64" height="64"><span>${esc(c[1])}<small>${cm(c[3])} × ${cm(c[4])} × ${cm(c[5])}</small></span></button>`).join('')}</div>`).join('');
    $('#scat').innerHTML = (pieces ? `<p class="kicker">From the show flats</p>${pieces}` : '') + (basic ? `<p class="kicker">Simple shapes, any size</p>${basic}` : '') || '<p class="note">Nothing matches. Add your own piece below.</p>';
  }
  $('#sq').addEventListener('input', renderCat); CATP.then(renderCat);
  $('#scat').addEventListener('click', e => { const b = e.target.closest('[data-add],[data-piece]'); if (!b) return; const i = add(b.dataset.piece ? fromPiece(b.dataset.piece) : fromCat(b.dataset.add)); flash(i); });
  function flash(i) { const f = check(i); $('#stip').textContent = f.level === 'bad' ? `No clear spot for ${i.name} in ${name(target)}. It is placed in the middle: move it, or try another room.` : `${i.name} placed in ${name(roomAt(i.x, i.z) || target)}. Drag to move it; R rotates, Delete removes.`; }

  function renderInspector() {
    const i = item(sel), P = $('#sinsp');
    if (!i) { P.innerHTML = '<p class="note">Select a piece on the plan or in the 3D view to change its size, position, rotation or colour.</p>'; return; }
    const f = check(i), r = roomAt(i.x, i.z);
    P.innerHTML = `<div class="fit ${f.level}"><b>${f.title}</b>${[...f.errors, ...f.warnings].map(t => `<span>${esc(t)}</span>`).join('')}</div>
      <label>Name<input id="iname" value="${esc(i.name)}" maxlength="80"></label>
      <div class="row3"><label>W cm<input id="iw" type="number" min="1" value="${cm(i.w)}"></label><label>D cm<input id="id" type="number" min="1" value="${cm(i.d)}"></label><label>H cm<input id="ih" type="number" min="0" value="${cm(i.h)}"></label></div>
      <div class="row2"><label>Raised cm<input id="ilift" type="number" min="0" value="${cm(i.lift || 0)}"></label><label>Rotation °<input id="irot" type="number" value="${i.rot}"></label></div>
      <div class="btns"><button data-r="-15">↶ 15°</button><button data-r="15">↷ 15°</button><button data-r="90">Turn 90°</button></div>
      <div class="row2">${i.model ? `<p class="note">Show-flat piece from ${esc((CATI[i.model]?.from || '').toUpperCase())}. Changing the size stretches it.</p>` : `<label>Colour<input id="icol" type="color" value="${i.color}"></label>`}<label>Price S$<input id="iprice" type="number" min="0" value="${i.price ?? ''}"></label></div>
      <label>Product page<input id="iurl" type="url" value="${esc(i.url)}" placeholder="https://"></label>${i.url ? `<a class="ext" href="${esc(i.url)}" target="_blank" rel="noopener noreferrer">Open product page ↗</a>` : ''}
      <label>Room<select id="iroom">${Object.keys(AREAS).filter(k => AREAS[k].length).map(k => `<option value="${k}"${k === r ? ' selected' : ''}>${esc(name(k))}</option>`).join('')}</select></label>
      <div class="btns"><button id="ibest">Find best spot</button><button id="ilook">Show in 3D</button></div>
      <div class="btns"><button id="idup">Duplicate</button><button id="idel" class="danger">Delete</button></div>
      <p class="note">${i.model ? 'Shown as the show-flat piece at the size you give.' : 'Shapes are simple stand-ins at the size you give, not the maker\'s model.'} Measure on site before you buy.</p>`;
    const num = (id, k, s = .01) => P.querySelector(id).addEventListener('change', e => { const v = parseFloat(e.target.value); if (Number.isFinite(v) && v >= 0) mutate(i => { i[k] = k === 'rot' ? norm(v) : Math.max(k === 'lift' || k === 'h' ? 0 : .02, v * s); }); else renderInspector(); });
    num('#iw', 'w'); num('#id', 'd'); num('#ih', 'h'); num('#ilift', 'lift'); num('#irot', 'rot', 1);
    P.querySelector('#iname').addEventListener('change', e => mutate(i => { i.name = e.target.value.trim() || i.name; }));
    P.querySelector('#icol')?.addEventListener('input', e => { const i = item(sel); i.color = e.target.value; sync3D(); drawItems(); });
    P.querySelector('#icol')?.addEventListener('change', e => mutate(i => { i.color = e.target.value; }, false));
    P.querySelector('#iprice').addEventListener('change', e => mutate(i => { i.price = e.target.value === '' ? null : +e.target.value; }));
    P.querySelector('#iurl').addEventListener('change', e => mutate(i => { i.url = safeURL(e.target.value.trim()); }));
    P.querySelector('#iroom').addEventListener('change', e => { const r = e.target.value, p = bestSpot(i, r); mutate(i => { if (p) Object.assign(i, p); else { const [a, b, c, d] = bigRect(r); i.x = (a + c) / 2; i.z = (b + d) / 2; } }); });
    for (const b of P.querySelectorAll('[data-r]')) b.onclick = () => mutate(i => { i.rot = norm(i.rot + +b.dataset.r); });
    P.querySelector('#ibest').onclick = () => { const p = bestSpot({ ...i }, r || target); if (p) mutate(i => Object.assign(i, p)); else $('#stip').textContent = 'No clear spot in this room at this size.'; };
    P.querySelector('#ilook').onclick = () => lookAt(i); P.querySelector('#idup').onclick = duplicate; P.querySelector('#idel').onclick = () => remove();
  }

  function renderList() {
    const by = {}; for (const i of st.items) (by[roomAt(i.x, i.z) || 'other'] ||= []).push(i);
    const known = st.items.filter(i => i.price != null), total = known.reduce((a, i) => a + i.price, 0);
    $('#slist').innerHTML = `<div class="sum"><div><b>${st.items.length}</b>pieces</div><div><b>S$${total.toLocaleString('en-SG', { maximumFractionDigits: 0 })}</b>${known.length < st.items.length ? `known prices (${known.length} of ${st.items.length})` : 'total'}</div></div>
      ${Object.entries(by).map(([r, L]) => `<h4>${esc(r === 'other' ? 'Not in a room' : name(r))}</h4>${L.map(i => { const f = check(i, true); return `<button class="li ${f.level}${i.id === sel ? ' on' : ''}" data-sel="${i.id}"><i style="background:${i.color}"></i><span>${esc(i.name)}<small>${cm(i.w)} × ${cm(i.d)} × ${cm(i.h)} cm${f.level !== 'good' ? ' · ' + f.title : ''}</small></span><em>${i.price != null ? 'S$' + i.price.toLocaleString('en-SG') : ''}</em></button>`; }).join('')}`).join('') || '<p class="note">Nothing placed yet. Add pieces from the Add tab, or start from a suggested layout.</p>'}
      <div class="btns"><button id="lstart">Suggested layout</button><button id="lcopy"${st.items.length ? '' : ' disabled'}>Copy list</button><button id="lcsv"${st.items.length ? '' : ' disabled'}>Download CSV</button></div>
      <div class="btns"><button id="lshare" class="main"${st.items.length ? '' : ' disabled'}>Share link</button></div>
      <div class="btns"><button id="lexp"${st.items.length ? '' : ' disabled'}>Export design</button><button id="limp">Import design</button><button id="lclr" class="danger"${st.items.length ? '' : ' disabled'}>Remove all</button></div>
      <p class="note">Your design is saved in this browser only. A share link holds a copy of it as it is now, prices and product links included; later changes need a new link.</p>`;
    const L = $('#slist');
    L.onclick = e => { const b = e.target.closest('[data-sel]'); if (b) select(b.dataset.sel); };
    $('#lstart').onclick = starter; $('#lclr').onclick = () => { if (confirm('Remove all placed furniture from this unit?')) { snap(); st.items = []; sel = null; commit(); } };
    const rows = () => [['Room', 'Item', 'Width cm', 'Depth cm', 'Height cm', 'Price S$', 'Link'], ...st.items.map(i => [name(roomAt(i.x, i.z) || ''), i.name, cm(i.w), cm(i.d), cm(i.h), i.price ?? '', i.url])];
    $('#lcopy').onclick = () => navigator.clipboard?.writeText(rows().map(r => r.join('\t')).join('\n')).then(() => { $('#stip').textContent = 'Shopping list copied.'; });
    $('#lcsv').onclick = () => download(`${uid}-shopping-list.csv`, rows().map(r => r.map(v => /[",\n]/.test(String(v)) ? `"${String(v).replace(/"/g, '""')}"` : v).join(',')).join('\n'), 'text/csv');
    $('#lshare').onclick = share;
    $('#lexp').onclick = () => download(`${uid}-design.json`, JSON.stringify({ unit: uid, ...st }, null, 1), 'application/json');
    $('#limp').onclick = () => { const f = document.createElement('input'); f.type = 'file'; f.accept = '.json,application/json'; f.onchange = async () => { try { const o = JSON.parse(await f.files[0].text()); if (!Array.isArray(o.items)) throw 0; if (o.unit && o.unit !== uid && !confirm(`This design was made for ${o.unit.toUpperCase()}. Load it into ${uid.toUpperCase()} anyway?`)) return; snap(); st = load(o); sel = null; applyFinishes(); commit(); } catch { alert('That file is not a design exported from this studio.'); } }; f.click(); };
  }
  function download(n, text, type) { const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([text], { type })); a.download = n; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 2000); }
  // put a piece at a spot relative to another: u across, v forward (towards the anchor's front), extra rotation
  const rel = (a, u, v, dr = 0) => { const c = Math.cos(rad(a.rot)), s = Math.sin(rad(a.rot)); return { x: a.x + u * c - v * s, z: a.z + u * s + v * c, rot: norm(a.rot + dr) }; };
  const fits = i => !check(i, true).errors.length, clear = i => check(i, true).level === 'good';   // clear: fits and leaves room in front of wardrobe doors
  function put(t, r, at, strict = false) { // place next to something if that fits, otherwise (unless strict) the best free spot in the room
    const i = clean({ ...(CATI[t] ? fromPiece(t) : fromCat(t)), id: 'i' + seq++, x: 0, z: 0 });
    for (const p of at || []) { Object.assign(i, p); if (roomAt(i.x, i.z) === r && fits(i)) { st.items.push(i); return i; } }
    if (strict) return null; const p = bestSpot(i, r); if (!p || check(p, true).errors.length) return null; Object.assign(i, p); st.items.push(i); return i;
  }
  // a unit's own anchors for the suggested layout (units.js layout), turned into candidate spots near each anchor
  const LAY0 = U.layout || {};
  const anchor = p => { const [x, z] = ctx.PX(p[0], p[1]); return { x, z, rot: ctx.mirror ? (360 - (p[2] || 0)) % 360 : (p[2] || 0) }; };
  const near = (a, step = .1, n = 6) => { const L = []; for (let k = 0; k <= n; k++) for (const s of k ? [1, -1] : [1]) { const c = Math.cos(rad(a.rot)), sn = Math.sin(rad(a.rot)); L.push({ x: a.x + s * k * step * c, z: a.z + s * k * step * sn, rot: a.rot }); } return L; };   // slide along the anchor's own across direction
  // an anchor on a wall that has been hacked away is left out, so the piece looks for another wall
  const backed = p => { const a = anchor(p), q = rel(a, 0, -.06); return solid(q.x, q.z); }, LAY = { ...LAY0, get tv() { return [LAY0.tv, LAY0.tv2].find(p => p && backed(p)) || null; }   /* tv2: the wall to use once the first has been hacked */, get desk() { return LAY0.desk && backed(LAY0.desk) ? LAY0.desk : null; } };
  const depth = t => (CATI[t] ? fromPiece(t) : fromCat(t)).d;
  const onWall = (t, p) => { const a = anchor(p), d = depth(t); return [.02, .06, .1].flatMap(g => near(rel(a, 0, d / 2 + g), .1, 8)); };   // a few cm off the wall too: the fittings grid is coarse
  const around = (p) => { const a = anchor(p), L = []; for (const [u, v] of [[0, 0], [.1, 0], [-.1, 0], [0, .1], [0, -.1], [.2, 0], [-.2, 0], [0, .2], [0, -.2], [.2, .2], [-.2, -.2], [.2, -.2], [-.2, .2], [.3, 0], [-.3, 0], [0, .3], [0, -.3]]) L.push(rel(a, u, v)); return L; };
  // a desk with its chair: find room for both together (the chair in front), then place them
  function deskSet(r, at, did = pick0('desk-walnut', 'desk'), cid = pick0('chair-mustard', 'office'), both = false) {   // both: place nothing unless the chair fits too
    const cd = depth(cid) + .06, d0 = clean({ ...(CATI[did] ? fromPiece(did) : fromCat(did)), id: 'tmp', x: 0, z: 0 }), big = { ...d0, d: d0.d + cd };
    let p = null; for (const q of at || []) { const c = { ...big, ...rel(q, 0, cd / 2) }; if (roomAt(c.x, c.z) === r && clear(c)) { p = c; break; } }
    if (!p) { const b = bestSpot(big, r); if (b && clear(b)) p = b; }
    if (!p) return both ? null : put(did, r);
    const d = put(did, r, [rel(p, 0, -cd / 2)], true); if (d) put(cid, r, [rel(d, 0, d.d / 2 + depth(cid) / 2 + .03, 180)], true); return d;
  }
  // bedside tables on both sides, sliding the bed along its wall if that makes room; a side with no clear space goes without
  function bedsides(b, r) {
    const t = pick0('side-white', 'night'), n = st.items.length, home = { x: b.x, z: b.z }; let best = null;
    for (const [q, k] of [0, .1, -.1, .2, -.2, .3, -.3, .4, -.4, .5, -.5, .6, -.6].map((u, k) => [rel({ ...b, ...home }, u, 0), k])) {
      b.x = q.x; b.z = q.z; st.items.length = n; if (k && !clear(b)) continue;
      const got = []; for (const s of [-1, 1]) for (const g of [.25, .27]) { const i = clean({ ...(CATI[t] ? fromPiece(t) : fromCat(t)), id: 'i' + seq++, ...rel(b, s * (b.w / 2 + g), -b.d / 2 + .21) }); if (roomAt(i.x, i.z) === r && clear(i)) { st.items.push(i); got.push(i); break; } }
      if (!best || got.length > best.got.length) best = { x: q.x, z: q.z, got }; if (got.length === 2) break;
    }
    st.items.length = n; b.x = best.x; b.z = best.z; st.items.push(...best.got);
  }
  const pick0 = (id, alt) => CATI[id] ? id : alt;
  async function starter() {
    await CATP; const pick = (id, alt) => CATI[id] ? id : alt;
    if (st.items.length && !confirm('Add a suggested layout on top of what is placed?')) return;
    $('#stip').textContent = 'Placing furniture…'; document.body.style.cursor = 'progress'; await new Promise(r => setTimeout(r, 40)); document.body.style.cursor = '';
    snap(); const n0 = st.items.length, has = r => AREAS[r] && AREAS[r].length;
    if (has('living')) {
      const tv = put('console', 'living', LAY.tv && onWall('console', LAY.tv));
      if (tv) { put('tv55', 'living', [{ ...rel(tv, 0, -tv.d / 2 + .12), lift: tv.h }], true);
        const sofa = put(pick('sofa-cream', 'sofa3'), 'living', (LAY.tv ? LAY.sofa || [2.7, 2.6, 2.5, 2.4, 2.3, 2.2, 2.1] : [3.1, 3, 2.9, 2.8, 2.7, 2.6, 2.5, 2.4, 2.3, 2.2, 2.1]).map(v => rel(tv, 0, v, 180)));
        if (sofa) { const gap = Math.hypot(sofa.x - tv.x, sofa.z - tv.z), mid = (tv.d / 2 + gap - sofa.d / 2) / 2; put(pick('coffee-oval', 'coffee'), 'living', [rel(tv, 0, mid), rel(tv, 0, mid + .1)], true); } }
      else put(pick('sofa-cream', 'sofa3'), 'living');
      const dr = has('dining') ? 'dining' : 'living', tb = put(pick('dining-glass', 'dining4'), dr, LAY.dining && around(LAY.dining));
      if (LAY.desk) { const did = pick0('desk-walnut', 'desk'); deskSet('living', onWall(did, LAY.desk).map(q => rel(q, 0, 0)), did); }
      if (tb) { const cid = pick('chair-white', 'chair'), cd = depth(cid) / 2; for (const [u, v, a] of [[-.35, -1, 0], [.35, -1, 0], [-.35, 1, 180], [.35, 1, 180]]) put(cid, dr, [.02, .06, .12].map(g => rel(tb, u, v * (tb.d / 2 + cd + g), a)), true); }   // chairs just clear of the table edge
    }
    for (const r of ['master', 'jmaster']) if (has(r)) { const b = put(pick('bed-queen', 'queen'), r); if (b) bedsides(b, r); }
    for (const r of ['bed2', 'bed3', 'bed4', 'bed5']) if (has(r)) {   // desk and chair first so they get a wall; if the bed then has no room, the bed wins
      const n = st.items.length, ok = b => b && check(b, true).level === 'good';
      deskSet(r, null, undefined, undefined, true); const b1 = put(pick('bed-double', 'ssingle'), r);
      if (!ok(b1)) { st.items.length = n; const b2 = put(pick('bed-double', 'ssingle'), r); deskSet(r, null, undefined, undefined, true);
        if (b1 && !ok(b2)) { st.items.length = n; deskSet(r, null, undefined, undefined, true); put(pick('bed-double', 'ssingle'), r); } }
    }
    if (has('study')) deskSet('study', null, 'desk', 'office');
    if (has('kitchen')) put('fridge', 'kitchen');
    if (has('balcony') && CATI.bistro) put('bistro', 'balcony'); else if (has('balcony')) { const t = put('otable', 'balcony'); if (t) for (const s of [-1, 1]) put('ochair', 'balcony', [rel(t, s * .62, 0, s * 90), rel(t, 0, s * .62, s > 0 ? 180 : 0)]); }
    sel = null; commit(); setTab('list'); refresh(); $('#stip').textContent = `Placed ${st.items.length - n0} pieces where they fit. Move or swap anything; Undo takes the whole layout away.`;
  }

  async function share() {
    const url = `${location.origin}${location.pathname}${ctx.variant ? '?v=' + ctx.variant : ''}#${uid}~${await packDesign(st)}`, tip = t => { $('#stip').textContent = t; };
    if (matchMedia('(pointer:coarse)').matches && navigator.share) { try { await navigator.share({ title: `${U.name} design`, url }); return; } catch (e) { if (e.name === 'AbortError') return; } }
    try { await navigator.clipboard.writeText(url); tip('Link copied. Anyone who opens it sees this design.'); $('#lshare') && ($('#lshare').textContent = 'Link copied'); setTimeout(() => { if ($('#lshare')) $('#lshare').textContent = 'Share link'; }, 2500); } catch { prompt('Copy this link:', url); }
  }
  // the bar shown while someone else's design is open
  function leaveShared(keep) {
    if (keep) { mine = null; save(); } else { st = mine; mine = null; past = []; future = []; sel = null; applyFinishes(); commit(); }
    history.replaceState(null, '', location.pathname + location.search + '#' + uid); $('#shared').hidden = true; refresh();
  }
  if (ctx.shared || ctx.badLink) {
    $('#shared span').textContent = ctx.badLink ? 'This shared link is incomplete, so the design could not be opened.' : `Shared design, ${st.items.length} pieces. ${mine ? 'Your own design is untouched.' : 'Saved as yours to change.'}`;
    $('#skeep').hidden = $('#smine').hidden = !mine; $('#sclose').hidden = !!mine; $('#shared').hidden = false;
    $('#skeep').onclick = () => { if (confirm('Replace your own design for this unit with the shared one?')) leaveShared(true); }; $('#smine').onclick = () => leaveShared(false);
    $('#sclose').onclick = () => { $('#shared').hidden = true; }; if (ctx.shared && !mine) save();
    if (!mine) history.replaceState(null, '', location.pathname + location.search + '#' + uid);
  }

  function renderFinishes() {
    const rooms = Object.keys(AREAS).filter(r => DRY.has(r) && ctx.paint[r]), r = rooms.includes(target) ? target : rooms[0];
    $('#sfin').innerHTML = `<h4>Wall paint</h4><label>Room<select id="froom">${rooms.map(k => `<option value="${k}"${k === r ? ' selected' : ''}>${esc(name(k))}</option>`).join('')}</select></label>
      <div class="sw">${PAINTS.map(([n, c]) => `<button data-paint="${c}" title="${n}" aria-label="${n}" style="background:${c}"${(st.paint[r] || PAINTS[0][1]) === c ? ' aria-pressed="true"' : ''}></button>`).join('')}<label class="cc" title="Custom colour"><input id="fcustom" type="color" value="${st.paint[r] || PAINTS[0][1]}"></label></div>
      <div class="btns"><button id="fall">Use on every room</button><button id="freset">Back to developer white</button></div>
      <h4>Floor tone</h4><div class="sw">${FLOORS.map(([n, c]) => `<button data-floor="${c}" title="${n}" aria-label="${n}" style="background:${c === '#ffffff' ? '#d3c6b4' : c}"${(st.floor || '#ffffff') === c ? ' aria-pressed="true"' : ''}></button>`).join('')}</div>
      <p class="note">Colours preview on the existing lighting, so deep colours look brighter than they will on site. Kitchen and bathroom tiles stay as the developer supplies them.</p>`;
    const F = $('#sfin'), cur = () => F.querySelector('#froom').value;
    F.querySelector('#froom').onchange = e => { target = e.target.value; renderFinishes(); };
    const paint = (rs, c) => { snap(); for (const k of rs) { if (c === PAINTS[0][1]) delete st.paint[k]; else st.paint[k] = c; } applyFinishes(); commit(); };
    for (const b of F.querySelectorAll('[data-paint]')) b.onclick = () => paint([cur()], b.dataset.paint);
    F.querySelector('#fcustom').onchange = e => paint([cur()], e.target.value);
    F.querySelector('#fall').onclick = () => paint(rooms, st.paint[cur()] || PAINTS[0][1]); F.querySelector('#freset').onclick = () => paint(rooms, PAINTS[0][1]);
    for (const b of F.querySelectorAll('[data-floor]')) b.onclick = () => { snap(); st.floor = b.dataset.floor; applyFinishes(); commit(); };
  }

  // custom pieces
  $('#cparse').onclick = () => { const o = parseSize($('#cpaste').value); if (o.name) $('#cname').value = o.name.slice(0, 80); for (const [k, id] of [['w', '#cw'], ['d', '#cd'], ['h', '#ch']]) if (o[k]) $(id).value = Math.round(o[k] * 1000) / 10; if (o.price != null) $('#cprice').value = o.price; const got = ['w', 'd', 'h'].filter(k => o[k]); $('#cmsg').textContent = got.length ? `Read ${got.map(k => ({ w: 'width', d: 'depth', h: 'height' })[k]).join(', ')}. Check the order and units against the product page.` : 'No sizes found. Type them in below.'; };
  $('#cadd').onclick = () => { const w = +$('#cw').value, d = +$('#cd').value, h = +$('#ch').value; if (!(w > 0 && d > 0 && h >= 0)) { $('#cmsg').textContent = 'Enter the width, depth and height in cm.'; return; } const shape = $('#cshape').value, i = add({ type: 'custom', shape, name: $('#cname').value.trim() || SHAPES[shape], w: w / 100, d: d / 100, h: h / 100, color: $('#ccol').value, price: $('#cprice').value === '' ? null : +$('#cprice').value, url: $('#curl').value.trim(), lift: shape === 'tv' ? .45 : 0 }); flash(i); };

  // ---------- 3D picking and dragging (design mode only)
  const rc = new THREE.Raycaster(), m2 = new THREE.Vector2(); let drag3 = null;
  function pick3(e) { const r = el.getBoundingClientRect(); m2.set((e.clientX - r.left) / r.width * 2 - 1, -(e.clientY - r.top) / r.height * 2 + 1); rc.setFromCamera(m2, ctx.cam); const h = rc.intersectObjects(group.children, true).find(x => x.object.userData.sid && x.object.type === 'Mesh' && x.object.material !== shMat); return h ? h.object.userData.sid : null; }
  function floor3(e) { const r = el.getBoundingClientRect(); m2.set((e.clientX - r.left) / r.width * 2 - 1, -(e.clientY - r.top) / r.height * 2 + 1); rc.setFromCamera(m2, ctx.cam); const d = rc.ray.direction, o = rc.ray.origin; if (d.y > -.01) return null; const t = -o.y / d.y; return [o.x + d.x * t, o.z + d.z * t]; }
  const view = $('#view');
  view.addEventListener('pointerdown', e => { if (!design || e.button > 0) return; const id = pick3(e); if (!id) return; e.stopPropagation(); select(id); const p = floor3(e), i = item(id); if (!p) return; snap(); drag3 = { id, dx: i.x - p[0], dz: i.z - p[1], moved: false, pid: e.pointerId }; view.setPointerCapture(e.pointerId); }, true);
  view.addEventListener('pointermove', e => { if (!drag3) return; e.stopPropagation(); const p = floor3(e), i = item(drag3.id); if (!p || !i) return; drag3.moved = true; const prev = { x: i.x, z: i.z, rot: i.rot }; i.x = p[0] + drag3.dx; i.z = p[1] + drag3.dz; if (!e.altKey) Object.assign(i, snapWall(i)); keepClear(i, prev); sync3D(); drawItems(); }, true);
  const up3 = e => { if (!drag3) return; e.stopPropagation(); const d = drag3; drag3 = null; if (!d.moved) past.pop(); else commit(); }; view.addEventListener('pointerup', up3, true); view.addEventListener('pointercancel', up3, true);

  // ---------- keyboard
  addEventListener('keydown', e => {
    if (!design || e.target.closest?.('input,textarea,select')) return; const k = e.key;
    if ((e.ctrlKey || e.metaKey) && k.toLowerCase() === 'z') { e.preventDefault(); e.shiftKey ? redo() : undo(); return; }
    if ((e.ctrlKey || e.metaKey) && k.toLowerCase() === 'y') { e.preventDefault(); redo(); return; }
    if (!sel || e.ctrlKey || e.metaKey || e.altKey) return;
    if (k === 'Delete' || k === 'Backspace') { e.preventDefault(); remove(); }
    else if (k === 'r' || k === 'R') { e.preventDefault(); e.stopImmediatePropagation(); mutate(i => { i.rot = norm(i.rot + (e.shiftKey ? -90 : 90)); }); }
    else if (k === 'Escape') select(null);
    else if (document.activeElement === svg && k.startsWith('Arrow')) { e.preventDefault(); e.stopImmediatePropagation(); const s = e.shiftKey ? .1 : .01; mutate(i => { if (k === 'ArrowLeft') i.x -= s; if (k === 'ArrowRight') i.x += s; if (k === 'ArrowUp') i.z -= s; if (k === 'ArrowDown') i.z += s; }); }
  }, true);
  $('#sundo').onclick = undo; $('#sredo').onclick = redo; $('#sfit').onclick = fitView;
  $('#smeasure').onclick = () => { measure = !measure; $('#smeasure').setAttribute('aria-pressed', measure); if (!measure) over.innerHTML = ''; $('#stip').textContent = measure ? 'Move the pointer over the floor to see the clear width and length, up to walls, built-ins and furniture.' : ''; };
  $('#sflip').onclick = () => { const p = document.body.classList.toggle('plan3d'); $('#sflip').setAttribute('aria-pressed', p); if (p) requestAnimationFrame(fitView); ctx.size(); };

  // ---------- refresh everything after a change
  $('#astart').onclick = () => starter();
  function refresh() {
    drawItems(); sync3D(); $('#sundo').disabled = !past.length; $('#sredo').disabled = !future.length;
    if (tab === 'item') renderInspector(); if (tab === 'list') renderList(); if (tab === 'finish') renderFinishes(); if (tab === 'wall') renderWalls(); drawWalls();
    $('#dcount').textContent = st.items.length ? st.items.length : ''; $('#sempty').hidden = !!st.items.length;
  }
  function setDesign(on) {
    design = on; document.body.classList.toggle('design', on); $('#design').setAttribute('aria-pressed', on); ctx.size();
    if (on) { setTarget(AREAS[ctx.room()] ? ctx.room() : 'living'); requestAnimationFrame(() => { if (!vb || vb[2] < .5) fitView(); }); renderCat(); setTab(st.items.length ? 'list' : 'add'); }
    else { sel = null; } refresh();
  }
  $('#design').onclick = () => setDesign(!design);
  addEventListener('resize', () => { if (design && vb) { const r = svg.getBoundingClientRect(), k = vb[2] / (svg._w || r.width); svg._w = r.width; setVB([vb[0], vb[1], r.width * k, r.height * k]); } });
  setTarget('living'); applyFinishes(); renderCat(); setTab('add'); refresh();
  return { setDesign, pack3D, share: () => packDesign(st), get items() { return st.items; }, check, bestSpot, add: (t, r) => add(fromCat(t), r), select, state: () => st };
}
