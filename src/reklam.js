// Reklamlar (Google AdMob). Yalnız mağaza sürümünde ve reklam kimlikleri girilmişse çalışır.
// Geçiş reklamı: dev yenilip mekân bitince, sonuç ekranından önce. Ödüllü reklam: yalnız oyuncu isterse.
// "Reklamları kaldır" alındıysa reklam SDK'sı hiç başlatılmaz, ödüller reklamsız verilir.
import { satis } from './native.js'; import * as ST from './store.js';
const ARA = 150e3, OMUR = 50 * 6e4, OLAY = { gecis: ['prepareInterstitial', 'showInterstitial', 'interstitialAdShowed', 'interstitialAdDismissed', 'interstitialAdFailedToShow'], odul: ['prepareRewardVideoAd', 'showRewardVideoAd', 'onRewardedVideoAdShowed', 'onRewardedVideoAdDismissed', 'onRewardedVideoAdFailedToShow'] };
export const GUNLUK = 5, IZLE = 100, KAT_SINIR = 1500;
export const reklam = { P: null, dolu: { gecis: 0, odul: 0 }, yuk: {}, bek: {}, son: 0, bitir: null, izin: false, onDegis: null,
  ayar() { const cap = window.capacitorExports?.Capacitor; return cap?.isNativePlatform?.() ? window.USTURLAP?.reklam?.[cap.getPlatform()] || null : null; },
  kaldirildi: () => satis.aldiMi('reklamsiz'),
  odulVar() { return this.kaldirildi() || !!this.P && !!this.ayar()?.odul && Date.now() - this.dolu.odul < OMUR; }, // düğme ancak reklam hazırsa görünür
  acik() { return this.kaldirildi() || !!this.ayar()?.odul; },
  async ac() { const c = this.ayar(); if (!c || this.P || this.kaldirildi() || !(c.gecis || c.odul)) return; try { const P = window.capacitorExports.registerPlugin('AdMob'); let i = await P.requestConsentInfo().catch(() => null); if (i?.isConsentFormAvailable && i.status === 'REQUIRED') i = await P.showConsentForm(); this.izin = i?.privacyOptionsRequirementStatus === 'REQUIRED'; this.A = P; if (!i?.canRequestAds && !c.deneme) return; await P.initialize({ maxAdContentRating: 'Teen' });
      for (const t of ['gecis', 'odul']) { const [, , ac, kap, hata] = OLAY[t]; P.addListener(ac, () => { if (this.bitir?.t === t) this.bitir.acildi = 1; }); P.addListener(kap, () => { if (this.bitir?.t === t) this.bitir.son(); }); P.addListener(hata, () => { if (this.bitir?.t === t) this.bitir.son('yok'); }); } P.addListener('onRewardedVideoAdReward', () => { if (this.bitir?.t === 'odul') this.bitir.kazandi = 1; });
      this.P = P; this.yukle('gecis'); this.yukle('odul'); } catch (e) { console.warn('reklam açılamadı', e?.message); } },
  async yukle(t) { const id = this.ayar()?.[t]; if (!this.P || !id || this.yuk[t] || this.kaldirildi()) return; clearTimeout(this.bek[t]); this.yuk[t] = 1; let ok = 0; try { await this.P[OLAY[t][0]]({ adId: id, npa: true, immersiveMode: true }); ok = 1; } catch { } this.yuk[t] = 0; this.dolu[t] = ok ? Date.now() : 0; this.sayi = ok ? 0 : (this.sayi || 0) + 1; this.bek[t] = setTimeout(() => this.yukle(t), ok ? OMUR : Math.min(3e5, 2e4 * 2 ** Math.min(4, this.sayi))); this.onDegis?.(); },
  // döner: izlendi, kapandi, yok
  goster(t) { if (!this.P || this.bitir || !this.dolu[t]) return Promise.resolve('yok'); return new Promise(ok => { const B = this.bitir = { t, son: (z) => { if (this.bitir !== B) return; this.bitir = null; clearTimeout(B.s); this.dolu[t] = 0; window.gamePause?.(false); if (B.acildi) this.son = Date.now(); this.yukle(t); ok(z || (t === 'gecis' || B.kazandi ? 'izlendi' : 'kapandi')); } }; B.s = setTimeout(() => { if (!B.acildi) B.son('yok'); }, 8000); window.gamePause?.(true); this.P[OLAY[t][1]]().catch(() => B.son('yok')); }); },
  // ilk iki zaferde ve son reklamdan sonraki iki buçuk dakikada gösterilmez
  gecis() { if (this.kaldirildi() || ST.S.st.wins <= 2 || Date.now() - this.son < ARA || Date.now() - this.dolu.gecis > OMUR) return Promise.resolve('yok'); return this.goster('gecis'); },
  async odul() { return this.kaldirildi() ? 'izlendi' : this.goster('odul'); } };
