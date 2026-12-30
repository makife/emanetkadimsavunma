// Azıklar, boyalar, ışıltılar, setler ve gerçek parayla satılan akçe paketleri
import { CHARS } from './gear.js';
// tek kullanımlık: "kullan" işaretliyse sıradaki oyunda bir tane harcanır
export const AZIK = [
  { id: 'serbet', n: 'Şifa şerbeti', price: 120, r: 0, k: 7, d: 'Emanet yüzde 30’un altına inince bir kez 40 onarır.' },
  { id: 'kahve', n: 'Yemen kahvesi', price: 150, r: 0, k: 10, d: 'Yüzde 15 hızlı koşarsın, kayma yüzde 30 çabuk dolar.' },
  { id: 'iksir', n: 'Güç iksiri', price: 160, r: 1, k: 12, d: 'Enerjin dolu başlar ve yüzde 25 hızlı dolar.' },
  { id: 'macun', n: 'Kuvvet macunu', price: 180, r: 1, k: 8, d: 'Oyun boyunca yüzde 25 sert vurursun.' },
  { id: 'kese', n: 'Bereket kesesi', price: 200, r: 1, k: 9, d: 'Oyun boyunca yarı yarıya fazla akçe toplarsın.' },
  { id: 'muska', n: 'Can muskası', price: 400, r: 2, k: 11, d: 'Emanet düşerse bir kez 50 ile yeniden ayağa kalkar.' }];
// kaftan boyaları: kumaş kaynağına göre renk hesaplanır
export const BOYA = [['Lâl', 700, [.50, .02, .03]], ['Zümrüt', 700, [.02, .30, .12]], ['Lacivert', 900, [.03, .07, .34]], ['Safran', 900, [.62, .36, .03]], ['Firuze', 1200, [.03, .36, .40]], ['Erguvan', 1500, [.40, .03, .24]], ['Fildişi', 1800, [.72, .66, .52]], ['Gece siyahı', 2400, [.022, .022, .028]], ['Gümüş', 3500, [.42, .46, .52]], ['Altın', 6000, [.75, .47, .10]]].map(([n, price, c], i) => ({ n, price, c, r: i < 4 ? 0 : i < 7 ? 1 : i < 9 ? 2 : 3 }));
export const ISILTI = [['Buz', 800, [.35, .85, 1.6]], ['Kor', 800, [2, .50, .10]], ['Zehir', 1000, [.35, 1.5, .25]], ['Mor', 1200, [.95, .30, 1.8]], ['Gül', 1200, [1.9, .40, .85]], ['Ay ışığı', 1800, [1.2, 1.3, 1.5]], ['Kan', 2200, [1.9, .08, .08]], ['Derya', 2600, [.10, .55, 1.9]], ['Gün', 4000, [2.1, 1.5, .35]], ['Simurg', 7000, [2.2, .95, 1.5]]].map(([n, price, c], i) => ({ n, price, c, r: i < 3 ? 0 : i < 6 ? 1 : i < 9 ? 2 : 3 }));
// setler: karakter, silah ve eşya birlikte; sende olanlar fiyattan düşer
export const SETLER = [
  { n: 'Akıncı seti', c: 2, w: 8, e: 17 }, { n: 'Levent seti', c: 4, w: 7, e: 6 }, { n: 'Avcı seti', c: 9, w: 12, e: 1 }, { n: 'Pehlivan seti', c: 12, w: 22, e: 7 }, { n: 'Bilge seti', c: 19, w: 14, e: 21 },
  { n: 'Hatun seti', c: 23, w: 10, e: 4 }, { n: 'Yıldırım seti', c: 25, w: 28, e: 20 }, { n: 'Fatih seti', c: 26, w: 31, e: 18 }, { n: 'Kanuni seti', c: 28, w: 15, e: 24 }, { n: 'Murad seti', c: 29, w: 29, e: 8 }];
// gerçek para: fiyat mağazadan gelir, burada yazılmaz. Kimlikler App Store ve Google Play'de aynıdır.
export const PAKET = [
  { id: 'akce_avuc', n: 'Bir avuç akçe', coin: 1500, k: 0 }, { id: 'akce_kese', n: 'Akçe kesesi', coin: 5000, k: 1 }, { id: 'akce_torba', n: 'Dolu kese', coin: 12000, k: 2 },
  { id: 'akce_sandik', n: 'Akçe sandığı', coin: 28000, k: 3 }, { id: 'akce_hazine', n: 'Hazine sandığı', coin: 75000, k: 4 }, { id: 'akce_saray', n: 'Saray hazinesi', coin: 180000, k: 5 }];
export const BASLANGIC = { id: 'baslangic_paketi', n: 'Sefer başlangıç paketi', coin: 5000, c: 1, az: 2, k: 6, tek: 1 }; // hesap başına bir kez
export const REKLAMSIZ = { id: 'reklamsiz', n: 'Reklamları kaldır', coin: 0, tek: 1 }; // kalıcı ürün
const KUMAS = /^(etek\d+|kaftan|cubbe|dolama|salkim):(silk|wool)$/, WB = [.50, .045, .05];
export const boyanir = c => c.parts.split(' ').some(p => /^(etek\d+|kaftan|cubbe|dolama|salkim)$/.test(p) && !/^etek(9|1[0-3]|18|19)$/.test(p));
const dc = new Map();
export function boya(i, b) { // karakterin boyanmış kopyası (görüntü için); güçleri değişmez
  if (b === undefined || b < 0 || !BOYA[b]) return CHARS[i]; const k = i + ':' + b; if (dc.has(k)) return dc.get(k); const c = CHARS[i], t = { ...c.tint }, q = BOYA[b].c, P = c.parts.split(' '); let ana = P.find(p => /^(etek(?!9$|1[0-3]$|18$|19$)\d+|kaftan)$/.test(p));
  for (const p of P) { if (p === ana || p === 'salkim') { t[p + ':silk'] = q; if (c.tint[p + ':wool'] || /^etek(4|5|6|7|16|17)$/.test(p)) t[p + ':wool'] = q.map((v, j) => v / [.5, .1, .1][j]); } if (p === 'cubbe' || p === 'dolama') t[p + ':wool'] = q.map((v, j) => v * .62 / WB[j]); }
  const o = Object.assign(Object.create(null), c, { tint: t, asil: i }); dc.set(k, o); return o; }
