// AAB dosyasını Google Play'e yükler: PLAY_HESAP=<hizmet hesabı JSON> PLAY_KANAL=internal node play.mjs app.aab
import fs from 'fs'; import crypto from 'crypto';
const PAKET = 'com.ergan.emanetkadimsavunma', KOK = process.env.PLAY_API || 'https://androidpublisher.googleapis.com', h = JSON.parse(process.env.PLAY_HESAP), kanal = process.env.PLAY_KANAL || 'internal', aab = fs.readFileSync(process.argv[2]);
const b = o => Buffer.from(JSON.stringify(o)).toString('base64url'), t = Math.floor(Date.now() / 1000), uri = h.token_uri || 'https://oauth2.googleapis.com/token';
const g = `${b({ alg: 'RS256', typ: 'JWT' })}.${b({ iss: h.client_email, scope: 'https://www.googleapis.com/auth/androidpublisher', aud: uri, iat: t, exp: t + 3000 })}`, jwt = `${g}.${crypto.sign('RSA-SHA256', Buffer.from(g), h.private_key).toString('base64url')}`;
const oku = async (r, ne) => { const m = await r.text(); if (!r.ok) { const e = Error(`${ne}: ${r.status} ${m.slice(0, 600)}`); e.metin = m; throw e; } return m ? JSON.parse(m) : {}; };
const { access_token } = await oku(await fetch(uri, { method: 'POST', headers: { 'content-type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams({ grant_type: 'urn:ietf:params:oauth:grant-type:jwt-bearer', assertion: jwt }) }), 'Google girişi');
const ist = async (yol, ne, yontem = 'POST', govde, tip = 'application/json') => oku(await fetch(KOK + yol, { method: yontem, headers: { authorization: 'Bearer ' + access_token, ...(govde ? { 'content-type': tip } : {}) }, body: govde }), ne);
const gonder = async durum => { // her deneme yeni bir düzenleme açar; onaylanmayan düzenleme yayına geçmez
  const e = '/androidpublisher/v3/applications/' + PAKET + '/edits', { id } = await ist(e, 'Düzenleme açma');
  const { versionCode } = await ist(`/upload${e}/${id}/bundles?uploadType=media`, 'AAB yükleme', 'POST', aab, 'application/octet-stream');
  await ist(`${e}/${id}/tracks/${kanal}`, 'Kanala koyma', 'PUT', JSON.stringify({ track: kanal, releases: [{ versionCodes: [String(versionCode)], status: durum }] }));
  await ist(`${e}/${id}:commit`, 'Onaylama'); console.log(`Google Play: ${versionCode} numaralı derleme "${kanal}" kanalında (${durum === 'draft' ? 'taslak, Play Console\'dan bir kez elle başlat' : 'testçilere açık'}).`);
};
try { await gonder('completed'); } catch (e) { if (!/draft app/i.test(e.metin || '')) { console.error(e.message); process.exit(1); } await gonder('draft').catch(x => { console.error(x.message); process.exit(1); }); }
