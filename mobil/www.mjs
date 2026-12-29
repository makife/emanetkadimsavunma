// Oyunu kaynaktan www klasörüne kurar ve mağaza ayarlarını işler: node www.mjs
// Ayarlar ayar.json'dan gelir; aynı adlı ortam değişkenleri varsa onlar geçerli olur (GitHub Actions böyle verir).
import fs from 'fs'; import { execFileSync } from 'child_process'; import path from 'path'; import { fileURLToPath } from 'url';
const D = path.dirname(fileURLToPath(import.meta.url)), W = path.join(D, 'www'), E = process.env;
execFileSync(process.execPath, [path.join(D, '../tools/www.mjs'), W], { stdio: 'inherit' }); fs.copyFileSync(path.join(D, 'node_modules/@capacitor/core/dist/capacitor.js'), path.join(W, 'capacitor.js'));
const a = JSON.parse(fs.readFileSync(path.join(D, 'ayar.json'), 'utf8')); a.revenuecat.ios = E.REVENUECAT_IOS || a.revenuecat.ios; a.revenuecat.android = E.REVENUECAT_ANDROID || a.revenuecat.android; a.siralama.url = E.SUPABASE_URL || a.siralama.url; a.siralama.anahtar = E.SUPABASE_ANON_KEY || a.siralama.anahtar;
const h = path.join(W, 'index.html'); let s = fs.readFileSync(h, 'utf8'); s = s.replace(/<head([^>]*)>/i, m => m + `<script>window.USTURLAP=${JSON.stringify(a).replace(/</g, '\\u003c')}</script><script src="capacitor.js"></script>`); fs.writeFileSync(h, s);
console.log('iOS satın alma anahtarı', a.revenuecat.ios ? 'var' : 'YOK', '| Android satın alma anahtarı', a.revenuecat.android ? 'var' : 'YOK', '| sıralama', a.siralama.url ? 'var' : 'YOK');
