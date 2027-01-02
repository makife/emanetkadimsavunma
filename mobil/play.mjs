// AAB dosyasını Google Play'e yükler: PLAY_HESAP=<hizmet hesabı JSON> PLAY_KANAL=internal,alpha node play.mjs app.aab
import fs from 'fs'; import crypto from 'crypto';
const PAKET = 'com.ergan.emanetkadimsavunma', KOK = process.env.PLAY_API || 'https://androidpublisher.googleapis.com', h = JSON.parse(process.env.PLAY_HESAP), kanallar = (process.env.PLAY_KANAL || 'internal,alpha').split(',').map(x => x.trim()).filter(Boolean), aab = fs.readFileSync(process.argv[2]);
const b = o => Buffer.from(JSON.stringify(o)).toString('base64url'), t = Math.floor(Date.now() / 1000), uri = h.token_uri || 'https://oauth2.googleapis.com/token';
const g = `${b({ alg: 'RS256', typ: 'JWT' })}.${b({ iss: h.client_email, scope: 'https://www.googleapis.com/auth/androidpublisher', aud: uri, iat: t, exp: t + 3000 })}`, jwt = `${g}.${crypto.sign('RSA-SHA256', Buffer.from(g), h.private_key).toString('base64url')}`;
const oku = async (r, ne) => { const m = await r.text(); if (!r.ok) { const e = Error(`${ne}: ${r.status} ${m.slice(0, 600)}`); e.metin = m; throw e; } return m ? JSON.parse(m) : {}; };
const { access_token } = await oku(await fetch(uri, { method: 'POST', headers: { 'content-type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams({ grant_type: 'urn:ietf:params:oauth:grant-type:jwt-bearer', assertion: jwt }) }), 'Google girişi');
const ist = async (yol, ne, yontem = 'POST', govde, tip = 'application/json') => oku(await fetch(KOK + yol, { method: yontem, headers: { authorization: 'Bearer ' + access_token, ...(govde ? { 'content-type': tip } : {}) }, body: govde }), ne);
const E = '/androidpublisher/v3/applications/' + PAKET + '/edits'; let kod = 0; // alpha: Play Console'daki varsayılan kapalı test kanalı
const onayla = async id => { try { await ist(`${E}/${id}:commit`, 'Onaylama'); return ''; } catch (e) { if (!/changesNotSentForReview/i.test(e.metin || '')) throw e; await ist(`${E}/${id}:commit?changesNotSentForReview=true`, 'Onaylama'); return ', incelemeye Play Console > Yayınlamaya genel bakış sayfasından gönder'; } };
// her kanal kendi düzenlemesiyle gider: biri reddedilirse öteki etkilenmez. Onaylanmayan düzenleme yayına geçmez, yüklenen AAB de onunla gider
const gonder = async (kanal, durum) => {
  const { id } = await ist(E, 'Düzenleme açma'); let v = kod;
  if (!v) v = (await ist(`/upload${E}/${id}/bundles?uploadType=media`, 'AAB yükleme', 'POST', aab, 'application/octet-stream')).versionCode;
  const t = await ist(`${E}/${id}/tracks`, 'Kanalları okuma', 'GET').catch(() => 0); if (t) console.log('Kanallar: ' + (t.tracks || []).map(x => x.track).join(', '));
  await ist(`${E}/${id}/tracks/${encodeURIComponent(kanal)}`, `${kanal} kanalına koyma`, 'PUT', JSON.stringify({ track: kanal, releases: [{ versionCodes: [String(v)], status: durum }] }));
  const ek = await onayla(id); kod = v; console.log(`Google Play: ${v} numaralı derleme "${kanal}" kanalında (${durum === 'draft' ? 'taslak, Play Console\'dan bir kez elle başlat' : 'tamamlandı'}${ek}).`);
};
let hata = 0;
for (const k of kanallar) try { try { await gonder(k, 'completed'); } catch (e) { if (!/draft app/i.test(e.metin || '')) throw e; await gonder(k, 'draft'); } } catch (e) { hata++; console.error(`::error::Google Play ${k}: ${e.message}`.replace(/\s*\n\s*/g, ' ')); }
process.exit(hata ? 1 : 0);
