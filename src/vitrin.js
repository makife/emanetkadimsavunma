// Ana sayfa ve karakter sayfasında canlı duruş: karakter salınır, kılıcına bakar, kaldırır, savurur, göğsüne vurur. Dokununca hemen bir hareket yapar
import * as THREE from 'three'; const V3 = THREE.Vector3, UP = new V3(0, 1, 0), ss = (a, b, x) => { x = Math.min(1, Math.max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x); };
// yapılan: k kol hareketi (ters kinematik), diğerleri iskelet canlandırması. d süre, a ağırlık
const HAR = { bak: { k: 1, d: 5.2, a: 3 }, kaldir: { k: 1, d: 3.6, a: 2.4 }, nara: { d: 3.6, a: 2.2 }, savur: { d: 3.5, a: 2.4 }, mcevir: { d: 1.5, a: 1.8 }, momuz: { d: 1.9, a: 1.4 }, myumruk: { d: 1.7, a: 1.2 }, mselam: { d: 1.9, a: 1.4 } };
export class Vitrin {
  constructor(g) { this.g = g; this.S = null; this.bek = 1.6; this.son = ''; this.w = 0; this.t = 0; this.q = new THREE.Quaternion(); this.m = new THREE.Matrix4(); this.ek = { sal: 1, kafa: 0, egim: 0, t: 0 }; }
  get acik() { return this.g.mode === 'title'; }
  liste() { const a = this.g.arm, kd = a.kind, L = a.tip[1], keskin = !kd && !a.two && !a.orb && !a.flail; return ['mselam', 'myumruk', ...(a.mod ? [] : ['nara', 'bak']), ...(!kd && !a.flail ? ['kaldir'] : []), ...(keskin && L < 1.9 ? ['savur', 'mcevir'] : []), ...(!a.two && !kd ? ['momuz'] : [])]; }
  oyna(ad) { const L = this.liste().filter(k => k !== this.son); let n = ad && this.liste().includes(ad) ? ad : null; if (!n) { let t = L.reduce((s, k) => s + HAR[k].a, 0) * Math.random(); n = L.find(k => (t -= HAR[k].a) < 0) || L[0]; } this.son = n; this.S = { n, C: HAR[n], t: 0, i: 0 }; }
  sifir() { this.S = null; this.bek = 1.2; }
  kare(dt) { this.t += dt; const e = this.ek; e.t = this.t; if (!this.acik) { this.S = null; this.bek = 1.2; return; } const S = this.S; if (S) { S.t += dt; if (S.t >= S.C.d) { this.S = null; this.bek = 1.6 + Math.random() * 2.2; } } else if ((this.bek -= dt) < 0 && !this.g.drag) this.oyna(); e.kafa *= Math.exp(-5 * dt); e.egim *= Math.exp(-5 * dt); }
  get poz() { const S = this.S; return S && !S.C.k ? { n: S.n, p: Math.min(1, S.t / S.C.d) } : null; }
  // kol hareketi: elin yeri ve namlunun yönü gövdeye göre hesaplanır, ağırlıkla duruştan çıkar ve duruşa döner
  kol() { const S = this.S; if (!S || !S.C.k) return null; const g = this.g, P = g.pos, f = g.face, F = new V3(Math.sin(f), 0, Math.cos(f)), R = new V3(-F.z, 0, F.x), u = S.t / S.C.d, e = this.ek, v = (r, y, i) => new V3().addScaledVector(R, r).addScaledVector(UP, y).addScaledVector(F, i); let d, kn, hw, w;
    if (S.n === 'bak') { // kılıcı göğüs hizasına alır, ağzını ışığa çevirip boydan boya süzer
      w = ss(0, .16, u) * (1 - ss(.84, 1, u)); const y = ss(.34, .56, u) * (1 - ss(.70, .84, u)), c = Math.sin(ss(.14, .44, u) * 3.1) * .8 - .5 * y; d = v(.10, .95, .20).lerp(v(-.86, .42, .26), y).normalize(); kn = F.clone().applyAxisAngle(d, c); hw = v(.20 + .06 * y, 1.16 + .10 * y, .36); e.kafa = w * (-.06 + .42 * y); e.egim = w * (.10 - .16 * (1 - y)); }
    else { // kılıcı göğe kaldırır, tepede kısa bir an tutar
      w = ss(0, .18, u) * (1 - ss(.80, 1, u)); const y = ss(.10, .34, u) * (1 - ss(.70, .90, u)), n = Math.sin(this.t * 2.2) * .02; d = v(.30, .80, .40).lerp(v(.04 + n, 1, .06), y).normalize(); kn = F.clone(); hw = v(.26, 1.18, .32).lerp(v(.22, 1.92, .10), y); e.egim = -.26 * w * y; if (y > .96 && !S.i) { S.i = 1; const a = g.arm, t = new V3(a.tip[0], a.tip[1], 0).applyMatrix4(g.sword.matrixWorld); g.fx.burst(t, 26, 1.8, [1.9, 1.5, .8], .018, UP, .8); } }
    hw.add(P); const z = d, y = new V3().crossVectors(z, kn).normalize(), x = new V3().crossVectors(y, z); this.q.setFromRotationMatrix(this.m.makeBasis(x, z, new V3().crossVectors(x, z))); return { q: this.q, d, off: 0, hw, w }; }
}
