// Cloud Run girişi. Ayarlar ortam değişkenlerinden gelir, kurulum: KURULUM.md
import pg from 'pg'; import { sunucu, kur } from './sunucu.mjs';
const E = process.env; if (!E.DATABASE_URL) { console.error('DATABASE_URL yok: Neon bağlantı adresini Cloud Run ortam değişkenlerine ekle'); process.exit(1); }
const havuz = new pg.Pool({ connectionString: E.DATABASE_URL, max: 5, idleTimeoutMillis: 10000, connectionTimeoutMillis: 10000 }); havuz.on('error', e => console.error('veritabanı', e.message));
const db = { sorgu: async (m, d) => (await havuz.query(m, d)).rows, betik: s => havuz.query(s) }; await kur(db);
// OTURUM_SIRRI verilmezse gizli bağlantı adresinden türetilir
const s = sunucu(db, { gizli: E.OTURUM_SIRRI || E.DATABASE_URL, google: E.GOOGLE_CLIENT_ID, apple: E.APPLE_CLIENT_ID || 'com.ergan.emanetkadimsavunma', appleTakim: E.APPLE_TEAM_ID, appleAnahtarNo: E.APPLE_KEY_ID, appleAnahtar: E.APPLE_KEY_P8 });
s.listen(+E.PORT || 8080, () => console.log('sunucu hazır')); process.on('SIGTERM', () => s.close(() => havuz.end().then(() => process.exit(0))));
