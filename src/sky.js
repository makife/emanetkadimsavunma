// Atmosfer: Rayleigh + Mie tek saçılım, ozon soğurması ve sirrus katmanı. Eş-dikdörtgensel HDR haritaya bir kez yazılır.
import * as THREE from 'three';
// Mekân başına gök ve ışık. mode: 0 altın saat, 1 fırtınalı gün batımı, 2 mehtap
export const SKIES = [
  { sun: new THREE.Vector3(-0.87, 0.30, 0.36).normalize(), col: new THREE.Vector3(1.0, 0.63, 0.34).multiplyScalar(8.5), exp: 1.12 },
  { sun: new THREE.Vector3(0.80, 0.26, 0.54).normalize(), col: new THREE.Vector3(1.0, 0.47, 0.22).multiplyScalar(8.0), exp: 1.18 },
  { sun: new THREE.Vector3(-0.50, 0.62, 0.60).normalize(), col: new THREE.Vector3(0.50, 0.66, 1.0).multiplyScalar(2.6), exp: 2.15 },
  { sun: new THREE.Vector3(-0.62, 0.66, 0.42).normalize(), col: new THREE.Vector3(1.0, 0.90, 0.72).multiplyScalar(8.2), exp: .92 },   // 3 bahar günü
  { sun: new THREE.Vector3(0.72, 0.34, -0.42).normalize(), col: new THREE.Vector3(1.0, 0.72, 0.56).multiplyScalar(2.8), exp: 1.75 },  // 4 karlı akşam
  { sun: new THREE.Vector3(-0.50, 0.78, 0.36).normalize(), col: new THREE.Vector3(1.0, 0.82, 0.56).multiplyScalar(11), exp: 1.55, mode: 3 },
  { sun: new THREE.Vector3(-0.78, 0.24, -0.46).normalize(), col: new THREE.Vector3(1.0, 0.55, 0.30).multiplyScalar(6.5), exp: 1.50, mode: 1 },  // 6 tersane
  { sun: new THREE.Vector3(0.42, 0.86, 0.30).normalize(), col: new THREE.Vector3(1.0, 0.92, 0.76).multiplyScalar(11), exp: 1.75, mode: 3 },   // 7 hamam
  { sun: new THREE.Vector3(0.58, 0.62, 0.52).normalize(), col: new THREE.Vector3(1.0, 0.86, 0.62).multiplyScalar(10), exp: .84, mode: 6 },    // 8 çöl
  { sun: new THREE.Vector3(-0.62, 0.70, -0.30).normalize(), col: new THREE.Vector3(1.0, 0.80, 0.52).multiplyScalar(11), exp: 1.85, mode: 3 },   // 9 kütüphane
  { sun: new THREE.Vector3(0.40, 0.80, 0.42).normalize(), col: new THREE.Vector3(0.45, 0.62, 1.0).multiplyScalar(2.8), exp: 2.4, mode: 2 },    // 10 zindan
  { sun: new THREE.Vector3(0.84, 0.28, 0.40).normalize(), col: new THREE.Vector3(1.0, 0.60, 0.38).multiplyScalar(8), exp: 1.42, mode: 0 },     // 11 kapadokya
  { sun: new THREE.Vector3(0.55, 0.52, 0.62).normalize(), col: new THREE.Vector3(0.52, 0.68, 1.0).multiplyScalar(2.8), exp: 2.5, mode: 2 },    // 12 galata
  { sun: new THREE.Vector3(-0.30, 0.90, 0.20).normalize(), col: new THREE.Vector3(0.75, 0.90, 1.0).multiplyScalar(9), exp: 2.1, mode: 3 },     // 13 sarnıç
  { sun: new THREE.Vector3(0.52, 0.76, 0.34).normalize(), col: new THREE.Vector3(1.0, 0.82, 0.55).multiplyScalar(11), exp: 1.75, mode: 3 },     // 14 taht
  { sun: new THREE.Vector3(-0.66, 0.44, 0.56).normalize(), col: new THREE.Vector3(1.0, 0.84, 0.64).multiplyScalar(6.6), exp: 1.32, mode: 3 },  // 15 yayla, 16-25: kız kulesi, tophane, göbeklitepe, pamukkale, nemrut, harran, değirmenler, köprü, darphane, erciyes
  { sun: new THREE.Vector3(-0.62, 0.50, 0.60).normalize(), col: new THREE.Vector3(0.52, 0.68, 1.0).multiplyScalar(2.8), exp: 2.5, mode: 2 },
  { sun: new THREE.Vector3(0.40, 0.82, 0.36).normalize(), col: new THREE.Vector3(1.0, 0.82, 0.60).multiplyScalar(10), exp: 1.8, mode: 3 },
  { sun: new THREE.Vector3(0.86, 0.26, 0.34).normalize(), col: new THREE.Vector3(1.0, 0.56, 0.34).multiplyScalar(8), exp: 1.35, mode: 0 },
  { sun: new THREE.Vector3(-0.52, 0.66, 0.52).normalize(), col: new THREE.Vector3(1.0, 0.92, 0.80).multiplyScalar(7.6), exp: 0.8, mode: 3 },
  { sun: new THREE.Vector3(-0.80, 0.26, 0.42).normalize(), col: new THREE.Vector3(1.0, 0.48, 0.24).multiplyScalar(8), exp: 1.35, mode: 1 },
  { sun: new THREE.Vector3(0.56, 0.60, 0.56).normalize(), col: new THREE.Vector3(1.0, 0.86, 0.64).multiplyScalar(9.5), exp: 0.86, mode: 6 },
  { sun: new THREE.Vector3(0.70, 0.50, 0.50).normalize(), col: new THREE.Vector3(1.0, 0.88, 0.70).multiplyScalar(8), exp: 0.92, mode: 3 },
  { sun: new THREE.Vector3(-0.72, 0.40, 0.50).normalize(), col: new THREE.Vector3(1.0, 0.76, 0.50).multiplyScalar(7.6), exp: 1.12, mode: 3 },
  { sun: new THREE.Vector3(-0.36, 0.86, 0.30).normalize(), col: new THREE.Vector3(1.0, 0.82, 0.55).multiplyScalar(11), exp: 1.75, mode: 3 },
  { sun: new THREE.Vector3(-0.60, 0.42, 0.52).normalize(), col: new THREE.Vector3(1.0, 0.80, 0.66).multiplyScalar(4.0), exp: 1.45, mode: 4 },
  { sun: new THREE.Vector3(-0.58, 0.58, -0.40).normalize(), col: new THREE.Vector3(1.0, 0.88, 0.68).multiplyScalar(8.4), exp: 0.96, mode: 3 },   // 26 topkapı
  { sun: new THREE.Vector3(0.80, 0.24, 0.46).normalize(), col: new THREE.Vector3(1.0, 0.52, 0.28).multiplyScalar(8), exp: 1.30, mode: 1 },      // 27 otağ
  { sun: new THREE.Vector3(0.44, 0.82, 0.34).normalize(), col: new THREE.Vector3(1.0, 0.86, 0.62).multiplyScalar(11), exp: 1.75, mode: 3 },     // 28 haritahane
  { sun: new THREE.Vector3(0.60, 0.46, 0.58).normalize(), col: new THREE.Vector3(0.52, 0.68, 1.0).multiplyScalar(2.9), exp: 2.45, mode: 2 },   // 29 haliç
  { sun: new THREE.Vector3(-0.66, 0.50, -0.44).normalize(), col: new THREE.Vector3(0.50, 0.70, 1.0).multiplyScalar(3.2), exp: 2.45, mode: 2 },   // 30 mezarlık
  { sun: new THREE.Vector3(-0.66, 0.46, 0.60).normalize(), col: new THREE.Vector3(1.0, 0.78, 0.50).multiplyScalar(8), exp: 1.05, mode: 3 },
  { sun: new THREE.Vector3(0.30, 0.88, 0.34).normalize(), col: new THREE.Vector3(1.0, 0.86, 0.64).multiplyScalar(11), exp: 1.75, mode: 3 },
  { sun: new THREE.Vector3(-0.46, 0.80, 0.40).normalize(), col: new THREE.Vector3(1.0, 0.82, 0.56).multiplyScalar(11), exp: 1.8, mode: 3 },
  { sun: new THREE.Vector3(0.80, 0.26, 0.52).normalize(), col: new THREE.Vector3(1.0, 0.60, 0.36).multiplyScalar(8), exp: 1.25, mode: 0 },
  { sun: new THREE.Vector3(0.56, 0.62, 0.54).normalize(), col: new THREE.Vector3(1.0, 0.88, 0.68).multiplyScalar(8.2), exp: 0.95, mode: 3 },
  { sun: new THREE.Vector3(-0.76, 0.22, 0.58).normalize(), col: new THREE.Vector3(1.0, 0.50, 0.26).multiplyScalar(7.6), exp: 1.35, mode: 1 },
  { sun: new THREE.Vector3(-0.58, 0.44, 0.58).normalize(), col: new THREE.Vector3(1.0, 0.82, 0.70).multiplyScalar(4.2), exp: 1.45, mode: 4 },
  { sun: new THREE.Vector3(-0.52, 0.56, 0.64).normalize(), col: new THREE.Vector3(1.0, 0.90, 0.74).multiplyScalar(8.4), exp: 0.9, mode: 3 },
  { sun: new THREE.Vector3(0.42, 0.50, 0.76).normalize(), col: new THREE.Vector3(1.0, 0.86, 0.66).multiplyScalar(9), exp: 1.35, mode: 3 },
  { sun: new THREE.Vector3(0.52, 0.58, 0.62).normalize(), col: new THREE.Vector3(0.52, 0.68, 1.0).multiplyScalar(2.6), exp: 2.3, mode: 2 }];   // 31 divriği, medrese, semahane, ishak paşa, safranbolu, çanakkale, hudut, gemi, hangar, 40 istiklal   // 30 mezarlık   // 29 haliç  // 5 çarşı: kubbe pencerelerinden süzülen ışık
export const FSQ = `varying vec2 vUv; void main(){ vUv=uv; gl_Position=vec4(position.xy,0.,1.); }`;
const NOISE_HQ = `
float hash12(vec2 p){ vec3 q=fract(vec3(p.xyx)*.1031); q+=dot(q,q.yzx+33.33); return fract((q.x+q.y)*q.z); }
float hash13(vec3 p){ p=fract(p*.1031); p+=dot(p,p.zyx+31.32); return fract((p.x+p.y)*p.z); }
float vn2(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(hash12(i),hash12(i+vec2(1,0)),f.x),mix(hash12(i+vec2(0,1)),hash12(i+1.),f.x),f.y); }
float vn3(vec3 p){ vec3 i=floor(p),f=fract(p); f=f*f*(3.-2.*f);
 return mix(mix(mix(hash13(i),hash13(i+vec3(1,0,0)),f.x),mix(hash13(i+vec3(0,1,0)),hash13(i+vec3(1,1,0)),f.x),f.y),
            mix(mix(hash13(i+vec3(0,0,1)),hash13(i+vec3(1,0,1)),f.x),mix(hash13(i+vec3(0,1,1)),hash13(i+vec3(1,1,1)),f.x),f.y),f.z); }
float fbm2(vec2 p){ float s=0.,a=.5; mat2 m=mat2(.8,.6,-.6,.8); for(int i=0;i<5;i++){ s+=a*vn2(p); p=m*p*2.03+7.1; a*=.5; } return s; }
float fbm3(vec3 p){ float s=0.,a=.5; for(int i=0;i<4;i++){ s+=a*vn3(p); p=p*2.02+3.7; a*=.5; } return s; }`;
// Tek doku okumasıyla değer gürültüsü (eskiden örnek başına 4-8 hash hesabı vardı)
export const NZ = { value: null };
{ const n = 256, g = new Float32Array(n * n), d = new Uint16Array(n * n * 4); let s = 1234567; for (let i = 0; i < n * n; i++) { s = (Math.imul(s, 1103515245) + 12345) >>> 0; g[i] = ((s >>> 8) & 0xffff) / 65535; }
  const at = (x, y) => g[(y & 255) * n + (x & 255)], h = THREE.DataUtils.toHalfFloat; for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { const o = (y * n + x) * 4; d[o] = h(at(x + 37, y + 17)); d[o + 1] = h(at(x, y)); d[o + 3] = h(1); }
  const t = NZ.value = new THREE.DataTexture(d, n, n, THREE.RGBAFormat, THREE.HalfFloatType); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.magFilter = t.minFilter = THREE.LinearFilter; t.needsUpdate = true; }
export const NOISE = `
uniform highp sampler2D uNz;
float hash12(vec2 p){ vec3 q=fract(vec3(p.xyx)*.1031); q+=dot(q,q.yzx+33.33); return fract((q.x+q.y)*q.z); }
float vn2(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return textureLod(uNz,(mod(i,256.)+f+.5)/256.,0.).g; }
float vn3(vec3 p){ vec3 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); vec2 r=textureLod(uNz,(mod(i.xy+vec2(37.,17.)*i.z,256.)+f.xy+.5)/256.,0.).gr; return mix(r.x,r.y,f.z); }
#ifdef LITE
#define OCT 2
#else
#define OCT 5
#endif
float fbm2(vec2 p){ float s=0.,a=.5; mat2 m=mat2(.8,.6,-.6,.8); for(int i=0;i<OCT;i++){ s+=a*vn2(p); p=m*p*2.03+7.1; a*=.5; } return s+a*.98; }
float fbm3(vec3 p){ float s=0.,a=.5; for(int i=0;i<min(OCT,4);i++){ s+=a*vn3(p); p=p*2.02+3.7; a*=.5; } return s+a*.94; }`;
const SKY = `precision highp float; varying vec2 vUv; uniform vec3 uSun; uniform float uMode; ${NOISE_HQ}
const float RE=6371e3, RA=6451e3, HR=8000., HM=1400.; const vec3 BR=vec3(5.8e-6,13.0e-6,31.e-6), BO=vec3(.65e-6,1.88e-6,.085e-6); const float BM=1.15e-5;
float exitT(vec3 o,vec3 d){ float b=dot(o,d),c=dot(o,o)-RA*RA; return -b+sqrt(max(0.,b*b-c)); }
vec3 sky(vec3 d){
  vec3 ap=normalize(vec3(uSun.x,uSun.y*.27,uSun.z));            // sıcak renk için bir miktar alçaltılmış güneş
  vec3 dd=normalize(vec3(d.x,max(d.y,.004)+.006,d.z)), o=vec3(0,RE+900.,0); float tm=exitT(o,dd); const int N=28; vec3 L=vec3(0),M=vec3(0); float oR=0.,oM=0.,t0=0.;
  for(int i=0;i<N;i++){ float a=float(i+1)/float(N); float t1=tm*a*a; float dt=t1-t0; vec3 p=o+dd*(t0+dt*.5); t0=t1; float h=length(p)-RE; float r=exp(-h/HR)*dt,m=exp(-h/HM)*dt; oR+=r;oM+=m;
    float ts=exitT(p,ap),sR=0.,sM=0.; for(int j=0;j<6;j++){ vec3 q=p+ap*ts*(float(j)+.5)/6.; float hh=max(0.,length(q)-RE); sR+=exp(-hh/HR)*ts/6.; sM+=exp(-hh/HM)*ts/6.; }
    vec3 T=exp(-(BR+BO)*(oR+sR)-BM*1.1*(oM+sM)); L+=T*r; M+=T*m; }
  float mu=dot(d,uSun),g=.76; float pR=.0597*(1.+mu*mu), pM=.1194*((1.-g*g)*(1.+mu*mu))/((2.+g*g)*pow(1.+g*g-2.*g*mu,1.5));
  vec3 c=(L*BR*pR+M*BM*pM)*24.; c+=vec3(.012,.034,.085)*(.4+.6*max(0.,d.y));  // çoklu saçılım payı
  return c; }
void main(){ float ph=(vUv.x-.5)*6.2831853, th=(vUv.y-.5)*3.14159265; vec3 d=vec3(cos(th)*cos(ph),sin(th),cos(th)*sin(ph));
  float mu=dot(d,uSun); vec3 c;
  if(uMode>5.5){ // çöl: tozlu ufuk, yakıcı gök
   float h=max(d.y,0.); c=mix(vec3(.98,.80,.56),vec3(.16,.33,.62),pow(h,.42)); c+=vec3(1.,.80,.50)*(pow(max(0.,mu),8.)*.45+pow(max(0.,mu),90.)*1.2); vec2 p=d.xz/(h+.10); float n=fbm2(p*vec2(.7,2.6)); c=mix(c,vec3(1.05,.92,.76),smoothstep(.55,.85,n)*smoothstep(.02,.2,h)*.35); }
  else if(uMode>2.5&&uMode<3.5){ // bahar günü: berrak mavi, küme bulutlar
   float h=max(d.y,0.); c=mix(vec3(.62,.74,.86),vec3(.085,.21,.52),pow(h,.55)); c+=vec3(1.,.82,.55)*(pow(max(0.,mu),6.)*.28+pow(max(0.,mu),60.)*.8);
   if(d.y>.01){ vec2 p=d.xz/(d.y+.22)*1.15; vec2 w=vec2(fbm2(p*1.3),fbm2(p*1.3+5.)); float n=fbm2(p*1.25+w*.9),n2=fbm2((p+uSun.xz*.16)*1.25+w*.9); float cv=smoothstep(.50,.66,n)*smoothstep(.02,.16,d.y); float li=clamp(.62+(n-n2)*3.2,0.,1.); vec3 cc=mix(vec3(.50,.56,.68),vec3(1.55,1.42,1.25),li); c=mix(c,cc,cv*.95); } c*=.92; }
  else if(uMode>3.5){ // kar bulutu: soğuk örtü, ufukta solgun akşam
   float h=max(d.y,0.); c=mix(vec3(.30,.33,.42),vec3(.15,.19,.29),pow(h,.6)); vec2 p=d.xz/(max(d.y,0.)+.25); float n=fbm2(p*1.3+fbm2(p*.8)*1.5); c*=.72+.60*n; c+=vec3(.95,.48,.28)*(pow(max(0.,mu),5.)*.42+pow(max(0.,mu),40.)*.6)*(.5+n)*exp(-h*1.2); }
  else if(uMode>1.5){ // mehtap: ay, yıldızlar, samanyolu, ince bulut
   float h=max(d.y,0.); c=mix(vec3(.060,.085,.135),vec3(.006,.012,.036),pow(h,.45)); c+=vec3(.10,.14,.22)*pow(max(0.,mu),18.)*.55+vec3(.030,.040,.070)*pow(max(0.,mu),3.);
   vec2 g=vUv*vec2(900.,450.); vec2 id=floor(g); float r=hash12(id),b=hash12(id+91.); vec2 o=fract(g)-.5; float st=step(.988,r)*exp(-dot(o,o)*22.)*(.25+pow(b,6.)*3.); float mw=fbm2(vec2(dot(d,normalize(vec3(.6,.3,-.7)))*7.,d.y*3.))*exp(-pow(dot(d,normalize(vec3(.5,-.62,.6)))*3.4,2.)); c+=mix(vec3(.7,.8,1.),vec3(1.,.85,.7),hash12(id+7.))*st*smoothstep(.02,.35,d.y)*.9+vec3(.055,.060,.095)*mw*smoothstep(.1,.5,d.y);
   if(d.y>.01){ vec2 p=d.xz/(d.y+.14); float n=fbm2(p*vec2(1.1,2.3)+fbm2(p)*1.4); float cv=smoothstep(.50,.80,n)*smoothstep(.02,.2,d.y); c=mix(c,vec3(.030,.040,.068)+vec3(.20,.26,.38)*pow(max(0.,mu),7.),cv*.75); } }
  else { c=sky(d);
  if(uMode>.5){ c*=vec3(.62,.60,.66); if(d.y>.005){ vec2 p=d.xz/(d.y+.16); vec2 w=vec2(fbm2(p*1.1),fbm2(p*1.1+9.)); float n=fbm2(p*vec2(1.1,1.5)+w*2.2),n2=fbm2(p*vec2(1.1,1.5)+w*2.2+uSun.xz*.22); float cov=smoothstep(.30,.60,n)*smoothstep(.0,.10,d.y); float lit=clamp(.30+(n-n2)*3.4,0.,1.); vec3 cc=mix(vec3(.060,.070,.100),vec3(1.05,.42,.20)*(.35+1.3*pow(max(0.,mu*.5+.5),3.)),lit*lit); c=mix(c,cc,cov*.93); } }
  else if(d.y>.01){ vec2 p=d.xz/(d.y+.12); vec2 w=vec2(fbm2(p*1.3),fbm2(p*1.3+9.)); float n=fbm2(p*vec2(.9,2.6)+w*1.6); float cov=smoothstep(.50,.86,n)*smoothstep(.02,.22,d.y);
    float n2=fbm2(p*vec2(.9,2.6)+w*1.6+uSun.xz*.12); float lit=clamp(.55+(n-n2)*3.,0.,1.); vec3 cc=mix(vec3(.30,.29,.36),vec3(1.5,.92,.58),lit)*(.55+.9*pow(max(0.,mu*.5+.5),4.)); c=mix(c,cc,cov*.75); }
  float st=hash12(floor(vUv*vec2(1400.,700.))); c+=vec3(.7,.8,1.)*step(.9996,st)*smoothstep(.6,.98,d.y)*.12;
  if(d.y<0.) c=mix(c,vec3(.17,.15,.15),smoothstep(0.02,-.25,d.y));
  }
  if(uMode>.5&&d.y<0.) c=mix(c,uMode>5.5?vec3(.42,.31,.19):uMode>3.5?vec3(.30,.33,.40):uMode>2.5?vec3(.10,.12,.06):uMode>1.5?vec3(.012,.014,.020):vec3(.045,.055,.070),smoothstep(0.02,-.25,d.y));
  gl_FragColor=vec4(c,1.); }`;
export function fsPass(frag, uniforms = {}, extra = {}) {
  uniforms.uNz = NZ;
  const m = new THREE.ShaderMaterial({ vertexShader: FSQ, fragmentShader: frag, uniforms, depthTest: false, depthWrite: false, toneMapped: false, ...extra });
  const mesh = new THREE.Mesh(fsPass.geo ||= new THREE.PlaneGeometry(2, 2), m); mesh.frustumCulled = false;
  const scene = new THREE.Scene(); scene.add(mesh); const cam = fsPass.cam ||= new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
  return { m, u: m.uniforms, render(r, target) { r.setRenderTarget(target || null); r.render(scene, cam); } };
}
export function bakeSky(renderer, w = 2048, type = THREE.HalfFloatType, mode = 0) {
  const rt = new THREE.WebGLRenderTarget(w, w / 2, { type, depthBuffer: false, wrapS: THREE.RepeatWrapping, generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter });
  rt.texture.mapping = THREE.EquirectangularReflectionMapping;
  const p = fsPass(SKY, { uSun: { value: SKIES[mode].sun }, uMode: { value: SKIES[mode].mode ?? mode } }); p.render(renderer, rt); renderer.setRenderTarget(null); p.m.dispose(); return rt;
}
