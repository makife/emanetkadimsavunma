// Yüzler: ortak baş ağı her karakter için yeniden yontulur (kemik yapısı, ten, kıl, göz). Düz dizilerle çalışır, küçük resim üreticisi de aynı kodu kullanır.
// f: yüz genişliği, j: çene genişliği, ch: çene boyu, cf: çene öne, ck: elmacık, hl: yanak çökük(+)/dolgun(-), nl: burun öne, nw: burun kanadı, nh: kemer, nd: burun ucu aşağı(+)/kalkık(-), br: kaş kemeri, mw: ağız, lp: dudak, el: göz aralığı, ey: göz büyüklüğü, ea: kulak; milimetre
// s: ten çarpanı, h: kıl rengi, b: sakal (0 yok, 1 bıyık, 2 dolu, 3 kirli, 4 uzun, 5 keçi), m: bıyık (0 yok, 1 sade, 2 pala bıyık), kw: kaş kalınlığı, kt: kaş eğimi, i: göz rengi
const SK = { ak: [1.30, 1.34, 1.40], acik: [1.12, 1.12, 1.12], bugday: [1, .98, .94], esmer: [.80, .74, .68], koyu: [.52, .44, .38], yanik: [.95, .80, .68] };
const KIL = { siyah: [.022, .017, .015], kara: [.045, .028, .018], kestane: [.12, .058, .026], kizil: [.26, .085, .025], kumral: [.24, .145, .065], sari: [.42, .29, .13], kir: [.26, .25, .24], ak: [.66, .64, .60] };
const GOZ = { kahve: [.12, .06, .025], ela: [.16, .12, .04], yesil: [.07, .17, .08], mavi: [.08, .17, .30], gri: [.18, .21, .23], kara: [.035, .02, .012] };
const F = (o, s = 'bugday', h = 'kara', b = 2, m = 1, i = 'kahve') => ({ ...o, s, h, b, m, i });
export const FACES = [
  F({ j: 5, cf: 3, nh: 3, br: 3, kw: 1.2 }, 'bugday', 'kara', 2, 2, 'kahve'), // Serdengeçti
  F({ f: -4, j: -3, ch: 6, ck: 4, hl: 4, nl: 4, nh: 5, nd: 3, kw: .9, kt: .12 }, 'acik', 'kestane', 0, 2, 'ela'), // Yeniçeri
  F({ f: 4, ck: 8, j: 2, hl: 3, nl: -4, nw: 3, ey: -2, el: 2, br: 1, kw: .8, kt: .30 }, 'yanik', 'siyah', 5, 1, 'kara'), // Akıncı
  F({ j: 7, ch: 4, cf: 4, nl: 5, nh: 4, br: 4, hl: 2, kw: 1.4 }, 'esmer', 'siyah', 4, 1, 'kahve'), // Sipahi
  F({ f: -2, j: -4, ch: -3, nl: -2, nd: -4, lp: 2, ey: 2, hl: -2, kw: .9 }, 'yanik', 'kumral', 3, 1, 'mavi'), // Levent
  F({ f: 6, j: 9, ch: -2, hl: -7, nw: 5, nl: 2, br: 2, mw: 4, kw: 1.3 }, 'bugday', 'siyah', 0, 2, 'kahve'), // Bostancı
  F({ f: -5, j: -5, ch: 5, ck: 3, hl: 5, nl: 3, nh: 2, nd: -1, el: -1, kw: .8, kt: .10 }, 'acik', 'kizil', 5, 1, 'yesil'), // Kemankeş
  F({ f: 8, j: 10, hl: -10, nw: 6, nl: 1, nd: 2, lp: 3, ch: -3, kw: 1.2, kt: -.15 }, 'acik', 'kir', 2, 2, 'kahve'), // Mehter
  F({ f: 2, ck: 4, j: 2, nl: 1, nh: 2, lp: 2, kw: 1.2 }, 'bugday', 'kara', 0, 0, 'ela'), // Bacıyân
  F({ f: 1, ck: 7, j: -4, ch: 3, hl: 4, nl: -2, nd: -3, ey: 1, el: 1, lp: 1, kw: .9, kt: .30 }, 'yanik', 'kizil', 0, 0, 'yesil'), // Avcı Hatun
  F({ f: -4, hl: 5, ck: 3, nh: 2, br: 3, kw: 1.0, kt: .35 }, 'esmer', 'siyah', 0, 0, 'gri'), // Casus
  F({ j: 8, br: 5, nw: 4, ch: 3 }, 'bugday', 'kir', 2, 1, 'mavi'), // Cebeci
  F({ f: 5, j: 12, ch: 4, cf: 6, nw: 7, nl: 3, nh: 5, nd: 2, br: 8, mw: 5, el: -2, ey: -1, kw: 1.6, kt: .20 }, 'yanik', 'siyah', 4, 1, 'kara'), // Ayıboğan
  F({ f: -3, j: -3, ck: 3, nl: 1, nw: -3, lp: 2, ey: 2, ch: 1, kw: .85 }, 'acik', 'siyah', 3, 1, 'yesil'), // Şehzade
  F({ j: 4, ck: 6, hl: 5, ch: 5, nl: 7, nh: 6, nd: 5, br: 3, kw: 1.3, kt: .15 }, 'yanik', 'kara', 0, 2, 'ela'), // Zeybek
  F({ f: -6, j: -6, ch: 7, ck: 5, hl: 9, nl: 5, nd: 4, nh: 3, ey: 1, kw: 1.0, kt: -.25 }, 'acik', 'kir', 4, 1, 'gri'), // Derviş
  F({ f: 6, j: 11, hl: -4, cf: 4, nw: 8, nl: 2, br: 6, lp: 3, mw: 4, kw: 1.5 }, 'koyu', 'siyah', 2, 1, 'kara'), // Demirci
  F({ f: -2, j: -3, ch: -3, ck: 3, nl: -3, nd: -5, lp: 3, ey: 3, kw: 1.1, kt: .10 }, 'esmer', 'siyah', 0, 0, 'kahve'), // Efe Kızı
  F({ f: 3, j: 6, ch: 3, nl: 8, nw: 3, nh: 7, nd: 4, br: 3, hl: 2, kw: 1.3 }, 'yanik', 'kizil', 2, 2, 'mavi'), // Kaptan
  F({ f: -5, ck: 4, hl: 10, ch: 6, nl: 6, nd: 7, nh: 4, ea: 4, kw: 1.5, kt: -.20 }, 'ak', 'ak', 4, 1, 'mavi'), // Müneccim
  F({ f: 1, ck: 9, j: 3, hl: 8, ch: 5, cf: 3, nh: 5, nl: 3, br: 6, el: -2, ey: 2, kw: 1.7, kt: .45 }, 'esmer', 'siyah', 3, 2, 'yesil'), // Deli
  F({ j: 8, br: 7, nw: 5, kt: .4, kw: 1.4 }, 'koyu', 'siyah', 0, 0, 'kara'), // Cellat
  F({ f: 9, j: 13, hl: -8, ch: 2, nw: 9, nl: -3, nh: -3, br: 5, lp: 2, mw: 6, ea: 5, kw: 1.2 }, 'acik', 'kumral', 0, 2, 'ela'), // Başpehlivan
  F({ f: -2, j: -2, ck: 5, nl: 2, nw: -3, nd: -1, lp: 4, ey: 3, hl: 2, kw: .8, kt: .18 }, 'ak', 'kestane', 0, 0, 'yesil'), // Sultan Hatun
  F({ f: 2, j: 3, ck: 6, ch: 3, nl: 4, nh: 5, nd: 2, br: 4, hl: 4, kw: 1.4, kt: .15 }, 'yanik', 'siyah', 2, 2, 'kara'), // Osman Gazi
  F({ f: -2, j: 5, ck: 5, ch: 4, cf: 3, nl: 3, nh: 4, nd: 1, br: 5, el: -1, kw: 1.3, kt: .30 }, 'bugday', 'kumral', 2, 1, 'mavi'), // Yıldırım
  F({ f: -4, j: -4, ck: 4, hl: 6, ch: 5, cf: -1, nl: 9, nh: 8, nd: 8, nw: -2, lp: 2, kw: .9, kt: .12 }, 'acik', 'kestane', 2, 1, 'kahve'), // Fatih
  F({ f: 4, j: 7, ck: 5, ch: 3, cf: 5, nl: 5, nh: 5, nd: 3, br: 7, el: -1, kw: 1.6, kt: .38 }, 'bugday', 'siyah', 1, 2, 'kara'), // Yavuz
  F({ f: -6, j: -5, ck: 5, hl: 8, ch: 6, nl: 7, nh: 6, nd: 5, br: 2, kw: 1.0, kt: .05 }, 'ak', 'kir', 2, 1, 'gri'), // Kanuni
  F({ f: 7, j: 10, hl: -3, ck: 3, ch: 3, cf: 5, nw: 5, nl: 2, br: 6, mw: 3, kw: 1.5, kt: .28 }, 'esmer', 'siyah', 2, 2, 'ela')]; // IV. Murad
const ss = (a, b, x) => { x = Math.min(1, Math.max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x); };
// bileşenlere ayır: yüz, iki göz, kaş, bıyık, sakal tutamları (ağ başına bir kez)
export function parts(P, C, I, n) { const par = new Int32Array(n), f = x => { while (par[x] !== x) x = par[x] = par[par[x]]; return x; }, H = new Map(), W = new Int32Array(n); for (let i = 0; i < n; i++) par[i] = i; for (let i = 0; i < n; i++) { const k = Math.round(P[i * 3] * 5000) + ',' + Math.round(P[i * 3 + 1] * 5000) + ',' + Math.round(P[i * 3 + 2] * 5000), h = H.get(k); if (h === undefined) { H.set(k, i); W[i] = i; } else { W[i] = h; par[f(i)] = f(h); } } for (let i = 0; i < I.length; i += 3) { const a = f(I[i]); par[f(I[i + 1])] = a; par[f(I[i + 2])] = a; }
  const M = new Map(); for (let i = 0; i < n; i++) { const r = f(i); let m = M.get(r); if (!m) M.set(r, m = { v: [], x: 0, y: 0, z: 0, c: 0 }); m.v.push(i); m.x += P[i * 3]; m.y += P[i * 3 + 1]; m.z += P[i * 3 + 2]; m.c += C[i * 3]; } const L = [...M.values()]; L.forEach(m => { const q = m.v.length; m.x /= q; m.y /= q; m.z /= q; m.c /= q; }); L.sort((a, b) => b.v.length - a.v.length); const face = L[0], eyes = L.filter(m => m !== face && m.c > .2).slice(0, 2), E = (eyes[0].y + eyes[1].y) / 2, ex = Math.abs(eyes[0].x), lip = E - .070; let zF = -9; for (const i of face.v) zF = Math.max(zF, P[i * 3 + 2]); for (const m of L) { if (m === face) m.t = 'yuz'; else if (eyes.includes(m)) m.t = 'goz'; else if (m.y > E + .008) m.t = 'kas'; else if (Math.abs(m.x) < .046 && m.y > lip - .002 && m.z > zF - .045) m.t = 'biyik'; else m.t = 'sakal'; let b = m.v[0]; for (const i of m.v) if (m.t === 'biyik' ? Math.abs(P[i * 3]) < Math.abs(P[b * 3]) : P[i * 3 + 1] > P[b * 3 + 1]) b = i; m.r = b; } return { L, W, E, ex, lip, zF, n }; }
// P,N: konum/normal, C: renk (0-1, 3'lü, doğrusal), I: üçgenler. Döner: yeni üçgen listesi
export function sculpt(A, P, N, C, I, a, woman) { const { L, W, E, ex, lip, zF, n } = A, mm = .001, q = (k, d = 0) => (a[k] ?? d), P0 = P.slice(); const g = (x, c, s) => Math.exp(-(((x - c) / s) ** 2));
  const T = [ // [x yönü, y yönü, z yönü, miktar, merkez(|x|,y,z), yarıçap]
    [1, 0, 0, q('f') * .7, .070, E - .02, .06, .035, .075, .09], [1, 0, 0, q('j'), .055, E - .085, .065, .035, .034, .07], [0, -1, .15, q('ch'), 0, E - .115, zF - .02, .040, .026, .05], [0, 0, 1, q('cf'), 0, E - .108, zF - .02, .030, .024, .05],
    [.8, 0, .5, q('ck'), .050, E - .024, zF - .055, .020, .017, .04], [-.8, 0, -.65, q('hl') * .8, .045, E - .058, zF - .055, .020, .024, .045],
    [0, 0, 1, q('nl'), 0, E - .036, zF, .015, .016, .035], [1, 0, 0, q('nw') * .62, .014, E - .040, zF - .018, .010, .012, .024], [0, .1, 1, q('nh'), 0, E - .010, zF - .02, .010, .013, .03], [0, -1, 0, q('nd') * .8, 0, E - .036, zF, .014, .014, .022],
    [0, -.15, 1, q('br') * .75, .024, E + .020, zF - .03, .026, .010, .03], [1, 0, 0, q('mw') * .6, .024, lip, zF - .028, .016, .013, .03], [0, 0, 1, q('lp') * .7, 0, lip, zF - .02, .020, .010, .03], [1, 0, 0, q('el') * .8, ex, E, zF - .05, .022, .020, .05], [1, .15, -.3, q('ea'), .088, E - .015, .04, .018, .04, .035]];
  const lpU = q('lp') * .35 * mm, put = (i, x, y, z) => { const ax = Math.abs(x), sx = x < 0 ? -1 : 1; let dx = 0, dy = 0, dz = 0; for (const t of T) { if (!t[3]) continue; const w = g(ax, t[4], t[7]) * g(y, t[5], t[8]) * g(z, t[6], t[9]) * t[3] * mm; dx += t[0] * w; dy += t[1] * w; dz += t[2] * w; } dy += lpU * Math.sign(y - lip) * g(ax, 0, .02) * g(y, lip, .012) * g(z, zF - .02, .03) * Math.min(1, Math.abs(y - lip) / .004); P[i * 3] = x + sx * dx * Math.min(1, ax / .006); P[i * 3 + 1] = y + dy; P[i * 3 + 2] = z + dz; };
  for (let i = 0; i < n; i++) put(i, P0[i * 3], P0[i * 3 + 1], P0[i * 3 + 2]);
  // kıl tutamları kökünden ölçeklenir
  const drop = new Uint8Array(n), sc = (m, kx, ky, kz) => { const r = m.r, x = P[r * 3], y = P[r * 3 + 1], z = P[r * 3 + 2]; for (const i of m.v) { P[i * 3] = x + (P[i * 3] - x) * kx; P[i * 3 + 1] = y + (P[i * 3 + 1] - y) * ky; P[i * 3 + 2] = z + (P[i * 3 + 2] - z) * kz; } }, hc = KIL[a.h], col = (m, c) => { for (const i of m.v) { const k = Math.min(1.7, .55 + C[i * 3] * 16); for (let u = 0; u < 3; u++) C[i * 3 + u] = c[u] * k; } };
  for (const m of L) { const ax = Math.abs(m.x);
    if (m.t === 'goz') { const e = q('ey'), k = 1 + e * .035; for (const i of m.v) { for (let u = 0; u < 3; u++) { const c = [m.x, m.y, m.z][u] + (P[m.v[0] * 3 + u] - P0[m.v[0] * 3 + u]); P[i * 3 + u] = c + (P0[i * 3 + u] - [m.x, m.y, m.z][u]) * (u === 2 ? 1 : k); } const r = C[i * 3], b = C[i * 3 + 2]; if (r > .035 && r < .24 && r > b * 2.2) { const v = GOZ[a.i]; for (let u = 0; u < 3; u++) C[i * 3 + u] = v[u] * 1.25; } } continue; }
    if (m.t === 'kas') { let cy = 0, cz = 0; for (const i of m.v) { cy += P[i * 3 + 1]; cz += P[i * 3 + 2]; } cy /= m.v.length; const kw = q('kw', 1), tl = q('kt') * .55, dy = (ax - .030) * tl + (cy - (E + .023)) * (kw - 1) * .7; for (const i of m.v) { P[i * 3 + 1] = cy + (P[i * 3 + 1] - cy) * (1 + (kw - 1) * 1.2) + dy + (Math.abs(P[i * 3]) - ax) * tl; } col(m, hc); continue; }
    if (m.t === 'biyik') { if (!a.m) { for (const i of m.v) drop[i] = 1; continue; } if (a.m === 2) { sc(m, 1.28, 1.15, 1.12); for (const i of m.v) { const x = Math.abs(P[i * 3]), k = Math.max(0, x - .026); const u = Math.min(k, .016); P[i * 3 + 1] += u * u * 34 - Math.max(0, k - .016) * .35; P[i * 3] -= Math.sign(P[i * 3]) * Math.max(0, k - .010) * .45; P[i * 3 + 2] += k * .12; } } else if (a.b === 3) sc(m, .8, .75, .8); col(m, hc); continue; }
    if (m.t === 'sakal') { const chin = ax < .022, off = a.b === 0 || a.b === 1 || a.b === 5 && !chin; if (off) { for (const i of m.v) drop[i] = 1; continue; } if (a.b === 3) sc(m, .55, .34, .55); if (a.b === 4) { const k = 1.55 + .9 * (1 - Math.min(1, ax / .045)); sc(m, .92, k, 1.05); } if (a.b === 5) sc(m, .8, 1.25, 1); col(m, hc); } }
  // yüz normalleri: eski ve yeni ağın farkı eklenir
  { const f0 = new Float32Array(n * 3), f1 = new Float32Array(n * 3), add = (Q, O) => { for (let t = 0; t < I.length; t += 3) { const [x, y, z] = [I[t] * 3, I[t + 1] * 3, I[t + 2] * 3], ax = Q[y] - Q[x], ay = Q[y + 1] - Q[x + 1], az = Q[y + 2] - Q[x + 2], bx = Q[z] - Q[x], by = Q[z + 1] - Q[x + 1], bz = Q[z + 2] - Q[x + 2], nx = ay * bz - az * by, ny = az * bx - ax * bz, nz = ax * by - ay * bx; for (const v of [I[t], I[t + 1], I[t + 2]]) { const w = W[v] * 3; O[w] += nx; O[w + 1] += ny; O[w + 2] += nz; } } }; add(P0, f0); add(P, f1); for (const i of L[0].v) { const w = W[i] * 3, a0 = Math.hypot(f0[w], f0[w + 1], f0[w + 2]) || 1, a1 = Math.hypot(f1[w], f1[w + 1], f1[w + 2]) || 1; let x = N[i * 3] + f1[w] / a1 - f0[w] / a0, y = N[i * 3 + 1] + f1[w + 1] / a1 - f0[w + 1] / a0, z = N[i * 3 + 2] + f1[w + 2] / a1 - f0[w + 2] / a0; const l = Math.hypot(x, y, z) || 1; N[i * 3] = x / l; N[i * 3 + 1] = y / l; N[i * 3 + 2] = z / l; } }
  // ten rengi; sakalsızda sakal gölgesi silinir, kirli sakalda kıl rengine döner
  const sk = SK[a.s], base = [.50, .295, .19], dk = [.05, .035, .028]; for (const i of L[0].v) { const y = P0[i * 3 + 1], z = P0[i * 3 + 2], bd = woman ? 0 : .62 * ss(lip + .035, lip - .005, y) * ss(zF - .105, zF - .05, z); for (let u = 0; u < 3; u++) { let c = C[i * 3 + u]; if (bd > 0) { const now = base[u] * (1 - bd) + dk[u] * bd, k = a.b === 0 || a.b === 1 ? .10 : a.b === 5 ? .22 : a.b === 3 ? .95 : 1.1, b2 = Math.min(.8, bd * k), want = base[u] * (1 - b2) + (hc[u] * .8 + .01) * b2; c *= want / now; } C[i * 3 + u] = Math.min(1, c * sk[u]); } }
  const J = []; for (let t = 0; t < I.length; t += 3) if (!drop[I[t]]) J.push(I[t], I[t + 1], I[t + 2]); return J; }
export const tone = a => SK[a.s];
