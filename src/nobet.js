// Nöbetçi yeniçeriler: mekânın kapılarında ve duvar diplerinde duran muhafızlar. Tek örneklenmiş çizim; nefes, ağırlık değiştirme ve
// başın yaklaşan düşmana dönmesi köşe gölgelendiricide yapılır. Yürünebilir alanda gövdeleri silindir olarak çarpışır.
import * as THREE from 'three';
import { heroMaterial } from './hero.js';
// yalnız üç mekânda, ikişer muhafız: Sahil Kalesi, Taht Odası, Topkapı Avlusu
export const NOBET = { 1: [[-11.69, -5.9], [11.69, -5.9]], 14: [[-8.4, -10.38], [8.13, -10.38]], 26: [[-3.1, -9.9], [3.1, -9.9]] };
const N = 2, BOY = 1.06, AYAK = .952, wrap = a => Math.atan2(Math.sin(a), Math.cos(a));
export class Nobet {
  constructor(gltf, T) {
    let m0; gltf.scene.updateMatrixWorld(true); gltf.scene.traverse(o => { if (o.isMesh) m0 = o; }); const s = m0.geometry, g = new THREE.BufferGeometry(), n = s.attributes.position.count, P = new Float32Array(n * 3), Nn = new Float32Array(n * 3), U = new Float32Array(n * 2), C = new Float32Array(n * 4), v = new THREE.Vector3();
    for (let i = 0; i < n; i++) { v.fromBufferAttribute(s.attributes.position, i).applyMatrix4(m0.matrixWorld).toArray(P, i * 3); P[i * 3 + 1] += AYAK; v.fromBufferAttribute(s.attributes.normal, i).transformDirection(m0.matrixWorld).toArray(Nn, i * 3); U[i * 2] = s.attributes.uv.getX(i); U[i * 2 + 1] = s.attributes.uv.getY(i); C[i * 4] = C[i * 4 + 1] = C[i * 4 + 2] = .53; C[i * 4 + 3] = .55 + .45 * Math.min(1, P[i * 3 + 1] / .5); }
    [['position', P, 3], ['normal', Nn, 3], ['uv', U, 2], ['color', C, 4]].forEach(([k, a, q]) => g.setAttribute(k, new THREE.BufferAttribute(a, q))); g.setIndex(s.index); this.bas = new THREE.InstancedBufferAttribute(new Float32Array(N * 4), 4).setUsage(THREE.DynamicDrawUsage); g.setAttribute('aNb', this.bas); // baş açısı, eğim, evre, ton
    const m = heroMaterial(T, 'wool'), eski = m.onBeforeCompile; this.uT = { value: 0 }; m.onBeforeCompile = (sh, r) => {
      eski(sh, r); sh.uniforms.uNt = this.uT; const V = sh.vertexShader;
      sh.vertexShader = V.replace('#include <common>', '#include <common>\nattribute vec4 aNb; uniform float uNt; varying float vTn; float bW(vec3 p){ float r=length(p.xz-vec2(0.,-.01)); return max(smoothstep(1.535,1.60,p.y),smoothstep(.105,.13,r)*smoothstep(1.500,1.515,p.y)); } vec3 bas(vec3 p,float w){ float c=cos(aNb.x*w),s=sin(aNb.x*w),c2=cos(aNb.y*w),s2=sin(aNb.y*w); p.yz=mat2(c2,s2,-s2,c2)*p.yz; return vec3(c*p.x+s*p.z,p.y,-s*p.x+c*p.z); }')
        .replace('#include <beginnormal_vertex>', '#include <beginnormal_vertex>\n objectNormal=bas(objectNormal,bW(position));')
        .replace('#include <begin_vertex>', `#include <begin_vertex>\n vTn=aNb.w; { vec3 p=transformed; float w=bW(position),t=uNt*1.45+aNb.z,nf=sin(t)*.5+.5; p=bas(p-vec3(0.,1.56,-.01),w)+vec3(0.,1.56,-.01);
 float go=smoothstep(.98,1.20,p.y)*smoothstep(1.56,1.36,p.y); p.z+=go*nf*.010*(p.z>-.02?1.:.25); p.x*=1.+go*nf*.012; p.y+=smoothstep(1.05,1.45,p.y)*nf*.005; // nefes
 float sl=sin(uNt*.42+aNb.z*2.); p.x+=sl*.010*smoothstep(.12,1.0,p.y); // ağırlık bir ayaktan ötekine
 float et=smoothstep(.95,.42,p.y)*smoothstep(.33,.37,p.y)*smoothstep(.10,.17,length(p.xz)); p.xz+=et*vec2(sin(uNt*1.1+p.z*5.+aNb.z),cos(uNt*.9+p.x*5.+aNb.z))*.010; transformed=p; }`)
        .replace('vW=(modelMatrix*vec4(transformed,1.)).xyz;', 'vW=(modelMatrix*instanceMatrix*vec4(transformed,1.)).xyz;');
      sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying float vTn;').replace('diffuseColor.rgb=vC.rgb*1.6;', '{ float d=length(vViewPosition); if(d<1.5){ float h=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715)))); if(h>smoothstep(.75,1.5,d)) discard; } } diffuseColor.rgb=vC.rgb*1.6*vTn;'); // kamera içine girerken erir
    }; m.customProgramCacheKey = () => 'nobet'; m.metalness = 0; this.mat = m;
    this.m = new THREE.InstancedMesh(g, m, N); this.m.castShadow = this.m.receiveShadow = true; this.m.frustumCulled = false; this.m.count = 0; this.m.visible = false; this.m.name = 'nobet'; this.y = []; this.lod = null; this._m = new THREE.Matrix4(); this._q = new THREE.Quaternion(); this._u = new THREE.Vector3(0, 1, 0);
  }
  kur(i, P, W) { const O = this.y = (NOBET[i] || []).map(([x, z]) => ({ x, y: W.floor(x, z), z })).map((o, k) => ({ ...o, f: Math.atan2(-o.x, -o.z), b: 0, e: 0, bk: k * 1.7, bh: 0 })); O.forEach((o, k) => { const s = BOY * (.985 + .012 * (k * 7 % 4)); this._m.compose(new THREE.Vector3(o.x, o.y - .01, o.z), this._q.setFromAxisAngle(this._u, o.f), new THREE.Vector3(s, s, s)); this.m.setMatrixAt(k, this._m); this.bas.setXYZW(k, 0, 0, k * 2.1, .94 + .03 * (k * 5 % 4)); }); this.m.count = O.length; this.m.visible = O.length > 0; this.m.instanceMatrix.needsUpdate = this.bas.needsUpdate = true; W.nb = O; }
  step(dt, g) { if (!this.m.visible) return; this.uT.value += dt; const sd = Math.min(1, dt * 5);
    this.y.forEach((o, k) => { let h = null, en = 11, hy = 1.5; for (const e of g.pool) if (e.on) { const d = Math.hypot(e.p.x - o.x, e.p.z - o.z); if (d < en) { en = d; h = e.p; } } if (!h && g.pos && Math.hypot(g.pos.x - o.x, g.pos.z - o.z) < 4) { h = g.pos; hy = 0; }
      let b, eg = 0; if (h) { b = wrap(Math.atan2(h.x - o.x, h.z - o.z) - o.f); if (Math.abs(b) > 1.9) b = 0; b = Math.max(-.85, Math.min(.85, b)); eg = Math.max(-.22, Math.min(.16, -Math.atan2(h.y + (hy ? 0 : 1.6) - o.y - 1.65, Math.max(1, Math.hypot(h.x - o.x, h.z - o.z))) * .5)); } else { if ((o.bk -= dt) < 0) { o.bk = 2.5 + Math.random() * 4; o.bh = (Math.random() - .5) * 1.1; } b = o.bh; }
      o.b += (b - o.b) * sd * (h ? 1 : .5); o.e += (eg - o.e) * sd; this.bas.setX(k, o.b); this.bas.setY(k, o.e); }); this.bas.needsUpdate = true; }
}
