// Haftalık lig: oyunun kendi kahramanlarıyla yarış (çevrimdışı) ve isteğe bağlı çevrimiçi sıralama
export const LIG = [['Bakır', '#c07a4a'], ['Gümüş', '#c9d2da'], ['Altın', '#f3cf72'], ['Yakut', '#e0566a'], ['Zümrüt', '#4fc58c'], ['Elmas', '#8fd8ff']];
const AD = ['Karaca Bey', 'Demirhan', 'Akça Hatun', 'Doğan Alp', 'Nergis', 'Turgut Reis Can', 'Kara Tekin', 'Aybüke', 'Sarp Alp', 'Gülfem', 'Boran', 'Çakır Ağa', 'Elif Bacı', 'Yörük Ali', 'Şahin Bey', 'Mihri', 'Kutlu Alp', 'Bala Hatun', 'Pala Remzi', 'Ferhat Usta', 'Zeyno', 'Deli Balta', 'Gökbörü', 'Selcen'], T = [140, 260, 430, 680, 1000, 1450];
export const hafta = (d = new Date()) => { const u = Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) / 864e5; return Math.floor((u + 3) / 7); }; // pazartesi başlar
export const kalan = (d = new Date()) => { const g = (d.getDay() + 6) % 7; return (7 - g) * 24 - d.getHours(); };
const rng = s => { let q = (s * 48271 + 11) % 2147483647; q = q * 16807 % 2147483647; return () => (q = q * 16807 % 2147483647) / 2147483647; };
export function rakipler(w, t, frac) { const r = rng(w * 97 + t * 13 + 5), a = [...AD], out = []; for (let i = 0; i < 14; i++) { const n = a.splice(r() * a.length | 0, 1)[0], hedef = T[t] * (1.45 - 1.18 * i / 13) * (.90 + .2 * r()), h = .7 + r() * .7, ph = r(), g = Math.floor((frac * 21 + ph) * 1) / 21; out.push({ n, c: r() * 30 | 0, p: Math.round(hedef * Math.min(1, Math.max(0, frac >= 1 ? 1 : g)) ** h) }); } return out; }
export function tablo(L, ad, c, frac) { const R = rakipler(L.w, L.t, frac); R.push({ n: ad || 'Sen', c, p: L.p, ben: 1 }); return R.sort((a, b) => b.p - a.p || (b.ben ? 1 : 0) - (a.ben ? 1 : 0)); }
export const frac = (d = new Date()) => 1 - kalan(d) / 168;
export const nisan = (win, s, md, dv, wl) => win ? 20 + s * 10 + md * 15 + Math.min(dv - 1, 10) * 5 : wl * 3; // oyun başına nişan
export const odul = (sira, t) => (sira === 1 ? 600 : sira === 2 ? 400 : sira === 3 ? 300 : sira <= 5 ? 200 : 60) * (t + 1);
// --- çevrimiçi: sunucu adresi girilmişse çalışır (mobil/ayar.json → window.USTURLAP.sunucu)
const cagir = async (yol, b) => { const { hesap } = await import('./hesap.js'); return hesap.cagir('POST', yol, b); };
export const cevrim = { acik: () => !!window.USTURLAP?.sunucu, yaz: (kim, ad, p, dv, chain) => cagir('/skor', { id: kim.id, sir: kim.sir, ad, hafta: hafta(), puan: p, devir: dv, sefer: chain }), liste: kim => cagir('/siralama', { id: kim.id, hafta: hafta() }).then(r => r.liste) };
