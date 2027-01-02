// Kayıt, akçe, hesap seviyesi, rütbe, görevler ve başarımlar. Her şey cihazda saklanır.
import { AZIK, BOYA, ISILTI } from './shop.js'; import { hafta, tablo, LIG, odul } from './league.js';
import { CHARS, ARMS, ITEMS, blend, grow } from './gear.js';
import { PLACES } from './levels.js';
const KEY = 'usturlap-save', L = localStorageSafe();
function localStorageSafe() { const m = {}; return { get(k) { try { return localStorage.getItem(k); } catch { return m[k] ?? null; } }, set(k, v) { m[k] = v; try { localStorage.setItem(k, v); } catch { } } }; }
export const POW = [
  { id: 'sok', n: 'Şok dalgası', price: 0, d: 'Silahı yere saplar, çevredeki herkesi geri savurur.' },
  { id: 'alev', n: 'Alev hilali', price: 500, d: 'Üç ateş hilali önündeki sırayı biçer.' },
  { id: 'yildirim', n: 'Yıldırım', price: 1200, d: 'Gökten zincirleme şimşek iner, dokuz düşmana sıçrar.' },
  { id: 'ayaz', n: 'Ayaz', price: 1800, d: 'Beş saniye dondurur. Donmuş düşman iki kat hasar alır.' },
  { id: 'yoldas', n: 'Yoldaşlar', price: 3200, d: 'Boru çalar, savaşçılar yardıma gelir. Meydandaki düşmanı silahlarıyla biçip kaybolurlar.' }];
export const RANKS = [[1, 'Çırak'], [3, 'Nefer'], [5, 'Onbaşı'], [8, 'Bölükbaşı'], [12, 'Çorbacı'], [16, 'Sancaktar'], [20, 'Alaybeyi'], [25, 'Sancakbeyi'], [30, 'Beylerbeyi'], [40, 'Vezir'], [55, 'Sadrazam'], [75, 'Gazi'], [100, 'Efsane']];
export const RAR = ['Sıradan', 'Seçkin', 'Nadir', 'Efsanevi'], MAXLV = 5; export const maxLv = () => 5 * S.dv; // her devirde beş kademe daha açılır
export const MODES = [{ n: 'Normal', hp: 1, c: 1 }, { n: 'Zor', hp: 1.8, c: 1.6 }, { n: 'Efsane', hp: 3, c: 2.4 }];
const MIS = [
  { k: 'kills', n: v => `${v} düşman parçala`, v: [60, 100, 150], r: [90, 140, 200] }, { k: 'wins', n: v => `${v} mekân savun`, v: [1, 2, 3], r: [100, 180, 260] },
  { k: 'boss', n: v => `${v} dev devir`, v: [1, 2, 3], r: [90, 160, 230] }, { k: 'pow', n: v => `${v} güç kullan`, v: [8, 15, 25], r: [80, 130, 190] },
  { k: 'combo', n: v => `${v}’lik seri yap`, v: [10, 16, 24], r: [90, 150, 220], max: 1 }, { k: 'earn', n: v => `${v} akçe topla`, v: [300, 600, 1000], r: [80, 140, 210] }];
// haftalık görevler: gün içindekilerden büyük, ödülü de
const HAF = [{ k: 'kills', n: v => `${v} düşman parçala`, v: 700, r: 900 }, { k: 'wins', n: v => `${v} mekân savun`, v: 10, r: 1100 }, { k: 'boss', n: v => `${v} dev devir`, v: 10, r: 900 }, { k: 'pow', n: v => `${v} güç kullan`, v: 90, r: 750 }, { k: 'combo', n: v => `${v}’lik seri yap`, v: 40, r: 1000, max: 1 }, { k: 'earn', n: v => `${v} akçe topla`, v: 6000, r: 900 }];
// yedi günlük hediye takvimi: gün kaçınca sıfırlanmaz, kaldığın yerden sürer
export const TAKVIM = [{ c: 150 }, { c: 100, a: 'serbet' }, { c: 300 }, { c: 150, a: 'macun' }, { c: 450 }, { c: 200, a: 'kese' }, { c: 1500, a: 'muska' }];
export const ACH = [
  { k: 'kills', v: 100, n: 'İlk yüz', r: 150 }, { k: 'kills', v: 1000, n: 'Bin taş', r: 600 }, { k: 'kills', v: 5000, n: 'Taş ustası', r: 2000 }, { k: 'boss', v: 10, n: 'Dev avcısı', r: 400 }, { k: 'boss', v: 50, n: 'Dev kıran', r: 1500 },
  { k: 'wins', v: 5, n: 'Emin eller', r: 300 }, { k: 'wins', v: 30, n: 'Emanetçi', r: 1500 }, { k: 'combo', v: 25, n: 'Durdurulamaz', r: 500, max: 1 }, { k: 'pow', v: 200, n: 'Kudretli', r: 700 },
  { k: 'stars', v: 24, n: 'Yarım gökyüzü', r: 1000 }, { k: 'stars', v: 78, n: 'Bütün yıldızlar', r: 5000 }, { k: 'own', v: 25, n: 'Koleksiyoncu', r: 1500 }, { k: 'dv', v: 2, n: 'İkinci devir', r: 3000 }, { k: 'dv', v: 5, n: 'Zamanı aşan', r: 12000 }, { k: 'dv', v: 10, n: 'Ebedi bekçi', r: 40000 }, { k: 'chain', v: 5, n: 'Uzun sefer', r: 1200 }, { k: 'chain', v: 15, n: 'Dinlenmeyen', r: 6000 }, { k: 'stars', v: 90, n: 'Gökkubbe', r: 8000 }, { k: 'own', v: 60, n: 'Hazinedar', r: 10000 }];
const day = () => { const d = new Date(); return d.getFullYear() * 10000 + (d.getMonth() + 1) * 100 + d.getDate(); };
const fresh = () => ({ v: 1, dv: 1, dp: -1, coin: 150, xp: 0, lv: 1, c: { 0: 1 }, w: { 0: 1 }, p: { sok: 1 }, e: {}, gift: 0, pl: { 0: { s: [0, 0, 0], b: 0 } }, sel: { c: 0, w: 0, p: 0, m: 0, d: 1, e: [-1, -1, -1, -1], b: {}, g: -1, at: -1 }, st: { kills: 0, boss: 0, wins: 0, pow: 0, combo: 0, earn: 0, plays: 0, chain: 0, best: 0, time: 0 }, ach: {}, ms: null, set: { q: 'auto', fps: 60, vol: 8, mus: 7, sens: 5, shake: 1, vib: 1, left: 0, show: 0, isik: 5, fr: 1, fs: 1, fb: 1, fv: 1, fo: 1, fn: 0 }, az: {}, azOn: {}, dy: {}, gl: {}, gs: 0, wk: null, lg: null, ad: '', kim: null, rk: null });
export const S = fresh();
{ const j = L.get(KEY); let o = null; try { o = j && JSON.parse(j); } catch { } const def = fresh();
  if (o) { Object.assign(S, def, o); for (const k of ['sel', 'st', 'set']) S[k] = { ...def[k], ...o[k] }; }
  else { let g = null; try { g = JSON.parse(L.get('usturlap-gear')); } catch { } // 1.6 kaydı: açılmış karakter, silah ve mekânlar korunur
    if (g?.m) { [1, 2, 4, 6].forEach((lv, i) => { if (lv <= g.m) S.c[i] = 1; }); for (let i = 0; i < 6; i++) { if (i < g.m) S.w[i] = 1; S.pl[i] ||= { s: [0, 0, 0], b: 0 }; } for (const p of POW) S.p[p.id] = 1; S.coin = 1000; S.sel.c = S.c[g.c] ? g.c : 0; S.sel.w = S.w[g.w] ? g.w : 0; } }
  duzelt(); }
function duzelt() {
  if (S.dv === 1 && S.pl[PLACES.length - 1]?.s.some(x => x > 0)) S.dv = 2; S.sel.d = Math.min(Math.max(1, S.sel.d || 1), S.dv);
  if (S.pl[15]?.s.some(x => x > 0)) S.pl[16] ||= { s: [0, 0, 0], b: 0 };
  if (S.pl[25]?.s.some(x => x > 0)) S.pl[26] ||= { s: [0, 0, 0], b: 0 };
  if (S.pl[29]?.s.some(x => x > 0)) S.pl[30] ||= { s: [0, 0, 0], b: 0 };
  if (!S.c[S.sel.c]) S.sel.c = 0; if (!S.w[S.sel.w]) S.sel.w = 0; if (!S.pl[S.sel.p]) S.sel.p = 0;
  if (ARMS[S.sel.w]?.mod) { S.sel.at = S.sel.w; S.sel.w = Object.keys(S.w).map(Number).filter(i => S.w[i] && !ARMS[i].mod).sort((a, b) => ARMS[b].price - ARMS[a].price)[0] ?? 0; } S.sel.at ??= -1; }
// buluttan gelen kayıt: cihaza özgü ayarlar yerinde kalır
export function yukle(o) { const set = S.set, d = fresh(); for (const k in S) delete S[k]; Object.assign(S, d, o, { set }); for (const k of ['sel', 'st']) S[k] = { ...d[k], ...o[k] }; duzelt(); clearTimeout(tm); L.set(KEY, JSON.stringify(S)); }
export const bos = () => !S.st.plays && !S.gs && S.lv === 1 && S.coin <= 150, kanca = { f: null };
let tm = 0; export const save = () => { L.set(KEY, JSON.stringify(S)); kanca.f?.(); }, soon = () => { clearTimeout(tm); tm = setTimeout(save, 600); };
export const need = lv => 100 + 70 * (lv - 1), rank = lv => RANKS.filter(r => r[0] <= lv).pop()[1], stars = () => Object.values(S.pl).reduce((a, p) => a + p.s.reduce((x, y) => Math.max(x, y), 0), 0);
// --- görevler: her gün üç yeni görev
export function missions() { const d = day(); if (S.ms?.d !== d) { let r = d % 2147483647; const rn = () => (r = r * 16807 % 2147483647) / 2147483647; const pool = [...MIS.keys()], l = []; for (let i = 0; i < 3; i++) l.push({ i: pool.splice(rn() * pool.length | 0, 1)[0], t: i, n: 0, done: 0 }); S.ms = { d, l }; soon(); } return S.ms.l.map(m => { const M = MIS[m.i]; return { m, text: M.n(M.v[m.t]), goal: M.v[m.t], n: Math.min(m.n, M.v[m.t]), r: M.r[m.t], ok: m.n >= M.v[m.t] }; }); }
const val = k => k === 'stars' ? stars() : k === 'dv' ? S.dv : k === 'own' ? Object.keys(S.c).length + Object.keys(S.w).length + Object.keys(S.e).length : S.st[k];
export const achs = () => ACH.map((a, i) => ({ a, i, n: Math.min(val(a.k), a.v), ok: val(a.k) >= a.v, done: !!S.ach[i] }));
export const claims = () => missions().filter(x => x.ok && !x.m.done).length + weekly().filter(x => x.ok && !x.m.done).length + (dayGift().ok && !dayGift().done ? 1 : 0) + achs().filter(x => x.ok && !x.done).length;
export function claimM(m) { if (m.done) return 0; m.done = 1; const M = MIS[m.i], r = M.r[m.t]; S.coin += r; save(); return r; }
export function claimA(i) { if (S.ach[i]) return 0; S.ach[i] = 1; S.coin += ACH[i].r; save(); return ACH[i].r; }
// haftalıklar ve günün tamamlama hediyesi
export function weekly() { const h = hafta(); if (S.wk?.w !== h) { let q = h * 7919 % 2147483647 || 1; const rn = () => (q = q * 16807 % 2147483647) / 2147483647, p = [...HAF.keys()], l = []; rn(); for (let i = 0; i < 3; i++) l.push({ i: p.splice(rn() * p.length | 0, 1)[0], n: 0, done: 0 }); S.wk = { w: h, l }; soon(); } return S.wk.l.map(m => { const M = HAF[m.i]; return { m, text: M.n(M.v.toLocaleString('tr-TR')), goal: M.v, n: Math.min(m.n, M.v), r: M.r, ok: m.n >= M.v }; }); }
export function claimW(m) { if (m.done) return 0; m.done = 1; const r = HAF[m.i].r; S.coin += r; save(); return r; }
export const dayGift = () => { const A = AZIK[day() % 5]; return { a: A, c: 250, ok: missions().every(x => x.m.done), done: !!S.ms.b }; };
export function claimD() { const g = dayGift(); if (!g.ok || g.done) return null; S.ms.b = 1; S.coin += g.c; S.az[g.a.id] = (S.az[g.a.id] || 0) + 1; save(); return g; }
// haftalık lig
export function lig() { const h = hafta(); S.lg ||= { w: h, t: 0, p: 0 }; if (S.lg.w !== h) { const L = S.lg, T = tablo(L, S.ad, S.sel.c, 1), s = T.findIndex(x => x.ben) + 1, oyn = L.p > 0, up = oyn && s <= 5 && L.t < LIG.length - 1, dn = s >= 12 && L.t > 0; S.lg = { w: h, t: L.t + (up ? 1 : dn ? -1 : 0), p: 0, son: oyn ? { s, t: L.t, r: odul(s, L.t), up, dn } : null }; save(); } return S.lg; }
export function claimL() { const x = S.lg.son; if (!x) return 0; S.lg.son = null; S.coin += x.r; save(); return x.r; }
export function ligPuan(n) { lig(); S.lg.p += n; soon(); return n; }
// azık, boya, ışıltı, set
export function buyA(id, n = 1) { const a = AZIK.find(x => x.id === id), c = a.price * n; if (S.coin < c) return false; S.coin -= c; S.az[id] = (S.az[id] || 0) + n; S.azOn[id] ??= 1; save(); return true; }
export function kullan() { const o = {}; for (const a of AZIK) if (S.azOn[a.id] && S.az[a.id] > 0) { S.az[a.id]--; o[a.id] = 1; } return o; }
export function buyK(k, i) { const L = k === 'dy' ? BOYA : ISILTI; if (S[k][i]) return true; if (S.coin < L[i].price) return false; S.coin -= L[i].price; S[k][i] = 1; save(); return true; }
export const setBilgi = s => { const P = [['c', s.c], ['w', s.w], ['e', s.e]].filter(([k, i]) => !own(k, i)), t = P.reduce((a, [k, i]) => a + LIST[k][i].price, 0); return { P, tam: t, fiyat: Math.round(t * .75 / 10) * 10 }; };
export function buySet(s) { const b = setBilgi(s); if (!b.P.length || S.coin < b.fiyat) return false; S.coin -= b.fiyat; for (const [k, i] of b.P) S[k][i] = 1; save(); return true; }
export function ver(u) { S.coin += u.coin || 0; if (u.c !== undefined) S.c[u.c] ||= 1; if (u.az) for (const a of AZIK) S.az[a.id] = (S.az[a.id] || 0) + u.az; save(); } // satın alınan paket
export function stat(k, n, max) { weekly().forEach(({ m }) => { if (HAF[m.i].k === k && !m.done) m.n = max ? Math.max(m.n, n) : m.n + n; }); S.st[k] = max ? Math.max(S.st[k], n) : S.st[k] + n; missions().forEach(({ m }) => { if (MIS[m.i].k === k && !m.done) m.n = max ? Math.max(m.n, n) : m.n + n; }); }
// reklam izleyerek akçe: günde sınırlı hak
export const izleHak = n => S.rk?.d === day() ? Math.max(0, n - S.rk.n) : n;
export function izledi(akce) { if (S.rk?.d !== day()) S.rk = { d: day(), n: 0 }; S.rk.n++; S.coin += akce; stat('earn', akce); save(); }
export function earn(n) { S.coin += n; stat('earn', n); soon(); }
export function xp(n) { S.xp += n; let up = 0; while (S.xp >= need(S.lv)) { S.xp -= need(S.lv); S.lv++; up++; S.coin += 50 + S.lv * 10; } soon(); return up; }
// --- market
const LIST = { c: CHARS, w: ARMS, p: POW, e: ITEMS }, id = (k, i) => k === 'p' ? POW[i].id : i;
export const own = (k, i) => S[k][id(k, i)] || 0, upCost = (k, i) => Math.round(Math.max(120, LIST[k][i].price * .22) * own(k, i) / 10) * 10, placePrice = i => 250 + 150 * i;
// günün fırsatı: her gün bir karakter, bir silah, bir eşya yüzde 30 indirimli
export function deals() { let q = day() * 7919 % 2147483647; const rn = () => (q = q * 16807 % 2147483647) / 2147483647, out = []; rn(); for (const k of ['c', 'w', 'e', 'c', 'w', 'e']) { const L = LIST[k].map((x, i) => i).filter(i => LIST[k][i].price >= 600 && !out.some(d => d.k === k && d.i === i)); out.push({ k, i: L[rn() * L.length | 0] }); } return out; }
export const price = (k, i) => { const p = LIST[k][i].price; return deals().some(d => d.k === k && d.i === i) ? Math.round(p * .07) * 10 : p; };
export const giftReady = () => S.gift !== day(); export const giftOf = i => ({ c: TAKVIM[i].c + 10 * Math.min(20, S.lv), a: TAKVIM[i].a }); export function gift() { if (!giftReady()) return null; const g = giftOf(S.gs % 7); S.gift = day(); S.gs++; S.coin += g.c; if (g.a) { S.az[g.a] = (S.az[g.a] || 0) + 1; S.azOn[g.a] ??= 1; } save(); return g; }
export function wearE(i) { const s = ITEMS[i].s; S.sel.e[s] = S.sel.e[s] === i ? -1 : i; save(); }
export const kit = (c, tryE = -1) => { const L = [...S.sel.e]; if (tryE >= 0) L[ITEMS[tryE].s] = tryE; return L.filter(i => i >= 0); }, mods = c => blend(grow(CHARS[c].m, Math.max(1, S.c[c] || 1)), kit(c).map(i => [ITEMS[i], Math.max(1, S.e[i] || 1)]), CHARS[c].g);
export function buy(k, i) { const it = LIST[k][i], o = own(k, i), c = o ? upCost(k, i) : price(k, i); if (o >= maxLv() || S.coin < c) return false; S.coin -= c; S[k][id(k, i)] = o + 1; save(); return true; }
export function buyPlace(i) { const c = placePrice(i); if (S.pl[i] || S.coin < c) return false; S.coin -= c; S.pl[i] = { s: [0, 0, 0], b: 0 }; save(); return true; }
export const placeOpen = (i, d = S.sel.d) => d === 1 ? !!S.pl[i] : d < S.dv || i <= S.dp + 1;
export const modeOpen = (i, m) => S.sel.d > 1 ? placeOpen(i) : !!S.pl[i] && (m === 0 || S.pl[i].s[m - 1] > 0), kOf = (k, i, r) => 1 + r * (Math.max(1, own(k, i)) - 1);
// --- mekân bitti: yıldız, ilk kez alınan yıldız ödülü, sıradaki mekân
export function finish(i, m, hp, score, dv = 1, chain = 0) { S.st.chain = Math.max(S.st.chain, chain + 1); const last = i === PLACES.length - 1; let nd = 0; if (last && dv === S.dv) { S.dv++; S.dp = -1; S.sel.d = S.dv; nd = S.dv; } else if (dv > 1 && dv === S.dv) S.dp = Math.max(S.dp, i); S.pl[i] ||= { s: [0, 0, 0], b: 0 }; const p = S.pl[i], s = hp >= 85 ? 3 : hp >= 55 ? 2 : 1, nw = Math.max(0, s - p.s[m]); p.s[m] = Math.max(p.s[m], s); p.b = Math.max(p.b, score); const next = i + 1 < PLACES.length && !S.pl[i + 1] ? i + 1 : -1; if (next > 0) S.pl[next] = { s: [0, 0, 0], b: 0 }; const c = Math.round((60 + 22 * (i + 1)) * MODES[m].c * (1 + .35 * (dv - 1)) * (1 + .10 * chain)) + nw * 40; earn(c); stat('wins', 1); S.st.best = Math.max(S.st.best, score); const x = 60 + 18 * (i + 1) + s * 15, up = xp(Math.round(x * MODES[m].c)); save(); return { s, c, x: Math.round(x * MODES[m].c), next, up, nd }; }
export function openAll() { AZIK.forEach(a => S.az[a.id] = (S.az[a.id] || 0) + 5); BOYA.forEach((_, i) => S.dy[i] = 1); ISILTI.forEach((_, i) => S.gl[i] = 1); CHARS.forEach((_, i) => S.c[i] ||= 1); ARMS.forEach((_, i) => S.w[i] ||= 1); ITEMS.forEach((_, i) => S.e[i] ||= 1); POW.forEach(p => S.p[p.id] ||= 1); PLACES.forEach((_, i) => S.pl[i] ||= { s: [0, 0, 0], b: 0 }); S.coin += 50000; save(); }
export function wipe() { const set = S.set; Object.assign(S, fresh(), { set, kim: S.kim, ad: S.ad }); save(); }
