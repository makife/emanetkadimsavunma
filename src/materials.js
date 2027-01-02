// PBR malzemeler: MeshStandardMaterial BRDF'i + pişmiş GI, paralaks, ıslaklık ve düzlemsel yansıma eklentileri
import * as THREE from 'three';
import { NOISE, NZ } from './sky.js';
// Mobil yol: 17 yerine 4 örnekli gölge
THREE.ShaderChunk.shadowmap_pars_fragment = THREE.ShaderChunk.shadowmap_pars_fragment.replace('#if defined( SHADOWMAP_TYPE_PCF )', `#if defined( LITE ) || defined( NOSHAD )
 vec2 sq=shadowCoord.xy*shadowMapSize-.5, sf=fract(sq); sq=(floor(sq)+.5)/shadowMapSize; vec2 sx=1./shadowMapSize; shadow=mix(mix(texture2DCompare(shadowMap,sq,shadowCoord.z),texture2DCompare(shadowMap,sq+vec2(sx.x,0.),shadowCoord.z),sf.x),mix(texture2DCompare(shadowMap,sq+vec2(0.,sx.y),shadowCoord.z),texture2DCompare(shadowMap,sq+sx,shadowCoord.z),sf.x),sf.y);
 #elif defined( SHADOWMAP_TYPE_PCF )`);
export const G = { // tüm shader'ların paylaştığı uniform'lar
  uAmb: { value: new THREE.Vector2(.4, 2) }, uBladeCol: { value: new THREE.Color(.10, .92, .80) }, uWet: { value: 1 }, uCubeP: { value: new THREE.Vector3(0, 2.2, 0) }, uSnow: { value: 0 }, uYk: { value: 0 }, uShD: { value: null }, uGl: { value: new THREE.Vector3() }, uHA: { value: new THREE.Vector3(.62, .62, .66) }, uGrd: { value: new THREE.Vector4(.115, .105, .042, 0) }, uPl: { value: new THREE.Vector3(1, 1, 1) }, uNz: NZ, uCube: { value: null }, uTime: { value: 0 }, uCore: { value: 1 }, uCoreCol: { value: new THREE.Color(.10, .92, .80) }, uCorePos: { value: new THREE.Vector3(0, 4.1, 0) },
  uLmScale: { value: new THREE.Vector2(1, 1) }, uReflect: { value: null }, uReflOn: { value: 0 }, uRes: { value: new THREE.Vector2(1, 1) },
  uShadowMap: { value: null }, uShadowMat: { value: new THREE.Matrix4() }, uShN: { value: 1536 }, uSunDir: { value: new THREE.Vector3() }, uSunCol: { value: new THREE.Vector3() },
  uPulse: { value: new THREE.Vector4(0, 0, 0, 99) }, uPulseCol: { value: new THREE.Color(.10, .92, .80) }, uSky: { value: null }, uHero: { value: new THREE.Vector4(0, -99, 0, 0) }, uFeet: { value: new THREE.Vector3(0, -99, 0) }, uHeroC: { value: new THREE.Vector3(0, -99, 0) }, uHS: { value: null }, uHSM: { value: new THREE.Matrix4() },
};
const use = (s, names) => ['uNz', 'uAmb', 'uBladeCol', 'uWet', 'uCubeP', 'uSnow', 'uGl', 'uGrd', 'uPl', ...names].forEach(n => s.uniforms[n] = G[n]);
// mobil yansıma: sahnenin içinden bir kez yakalanan küp harita, silindir paralaks düzeltmeli
const CUBE = `uniform samplerCube uCube; uniform vec3 uCubeP; vec3 cubeRefl(vec3 p,vec3 r,float l){
#ifdef NOREFL
 return textureLod(uCube,r,5.5).rgb;
#endif
 float a=dot(r.xz,r.xz)+1e-3,b=dot(p.xz,r.xz),c=dot(p.xz,p.xz)-165.; float t=min((-b+sqrt(max(0.,b*b-a*c)))/a,60.); vec3 h=p+r*t-uCubeP; vec3 k=textureLod(uCube,h,l).rgb; float g=max(0.,dot(r,normalize(uCorePos-p))); return k+uCoreCol*uCore*(pow(g,140.)*5.+pow(g,14.)*.12); }`;
const FRAME = `
mat3 cotFrame(vec3 N,vec3 p,vec2 uv){ vec3 a=dFdx(p),b=dFdy(p); vec2 c=dFdx(uv),d=dFdy(uv); vec3 q=cross(b,N),r=cross(N,a); vec3 T=q*c.x+r*d.x,B=q*c.y+r*d.y; float m=inversesqrt(max(max(dot(T,T),dot(B,B)),1e-12)); return mat3(T*m,B*m,N); }`;
export const SHADOW = `uniform sampler2D uShadowMap; uniform mat4 uShadowMat;
float sunVis(vec3 w){ vec4 s=uShadowMat*vec4(w,1.); vec3 c=s.xyz/s.w; if(c.x<0.||c.y<0.||c.x>1.||c.y>1.||c.z>1.) return 1.; return step(c.z-.0012,unpackRGBAToDepth(texture2D(uShadowMap,c.xy))); }`;
const PULSE = `uniform vec4 uPulse; uniform vec3 uPulseCol; float pulseRing(vec3 w){ float r=distance(w.xz,uPulse.xy),t=uPulse.w; float R=t*17.; return exp(-pow((r-R)/(.25+.5*t),2.))*exp(-t*3.2)*step(t,3.); }`;

// aynı hizadaki yüzeylerde öncelik: halı en üstte, sonra çini, mermer, taş; en altta toprak. Derinlikte kararsız kalıp kırpışmazlar
const ONCE = { carpet: 5, tile: 4, gold: 4, marble: 3, wood: 3, ice: 3, lead: 2, stone: 2, cobble: 2, basalt: 2, brick: 2, roof: 2, relief: 2, mozaik: 4, celik: 2, beton: 2, asfalt: 1, kamuflaj: 2, cuval: 2, vitrin: 3, siva: 1, dirt: 0, sand: 0, lawn: 0 }, once = (m, k) => { const r = ONCE[k] ?? 1; m.polygonOffset = true; m.polygonOffsetFactor = 0; m.polygonOffsetUnits = -r * 24; return m; };
export function archMaterial(T, kind, env) {
  const m = new THREE.MeshStandardMaterial({ roughness: 1, metalness: 0, envMap: env, side: kind === 'relief' || kind === 'tile' ? THREE.FrontSide : THREE.DoubleSide });
  const kt = { lawn: 1.35, petal: 1.9, leaf: 1.7 }[kind] || 1, defs0 = { stone: '#define STONE\n#define ROCK', tile: '#define TILE', relief: '#define RELIEF\n#define ROCK', dirt: '#define ROCK', basalt: '#define ROCK', cobble: '#define ROCK' }[kind] || '#define PLAIN' + (kind === 'vitrin' ? '\n#define VITRIN' : kind === 'lamp' ? '\n#define LAMP' : kind === 'gold' ? '\n#define AUR' : ''); const defs = defs0 + '\n#define KTINT ' + kt.toFixed(2);
  m.onBeforeCompile = s => {
    use(s, ['uCube', 'uTime', 'uCore', 'uCoreCol', 'uCorePos', 'uLmScale', 'uReflect', 'uReflOn', 'uRes', 'uSunDir', 'uPulse', 'uPulseCol', 'uHero']);
    Object.assign(s.uniforms, { tA: { value: T.a }, tN: { value: T.n } });
    s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>\nattribute vec4 color; attribute vec3 _lma; attribute float _lmb; varying vec4 vC,vL; varying vec2 vU; varying vec3 vW;`)
      .replace('#include <begin_vertex>', `#include <begin_vertex>\n vC=color; vU=uv; vL=vec4(_lma*_lma,_lmb*_lmb); vW=(modelMatrix*vec4(position,1.)).xyz;`);
    s.fragmentShader = defs + '\n' + s.fragmentShader.replace('#include <common>', `#include <common>
uniform sampler2D tA,tN,uReflect; uniform vec2 uLmScale,uRes; uniform vec2 uAmb; uniform float uTime,uCore,uReflOn,uWet,uSnow; uniform vec3 uBladeCol,uGl; uniform vec3 uCoreCol,uCorePos,uSunDir; uniform vec4 uHero; varying vec4 vC,vL; varying vec2 vU; varying vec3 vW; ${NOISE} ${FRAME} ${PULSE}
#ifdef LITE
${CUBE}
#endif
vec3 gN; float gAO,gR,gM,gWet; vec2 gUV;`)
      .replace('#include <map_fragment>', `
  gN=normalize(vNormal); mat3 tbn=cotFrame(gN,-vViewPosition,vU); gUV=vU; float selfSh=1.;
  #if defined(RELIEF) && !defined(LITE)
  { vec3 V=normalize(vViewPosition)*tbn; float fade=1.-smoothstep(9.,20.,length(vViewPosition)); if(fade>.01){ float ns=mix(18.,8.,abs(V.z)); vec2 dl=-V.xy/max(.28,V.z)*.021*fade/ns; float h=1.,b=0.; vec2 q=vU;   // paralaks oklüzyon
    vec2 dx=dFdx(vU),dy=dFdy(vU); float ph=1.; for(int i=0;i<18;i++){ b=textureGrad(tN,q,dx,dy).b; if(b>=h) break; ph=b; h-=1./ns; q+=dl; }
    float a=b-h,c=(h+1./ns)-ph; q-=dl*clamp(a/max(a+c,1e-4),0.,1.); gUV=q;
    vec3 Ls=normalize((viewMatrix*vec4(uSunDir,0.)).xyz)*tbn; float hs=textureGrad(tN,q,dx,dy).b; if(Ls.z>0.){ for(int i=1;i<6;i++){ float f=float(i)*.16; selfSh=min(selfSh,1.-smoothstep(0.,.25,textureGrad(tN,q+Ls.xy/max(Ls.z,.2)*.02*f,dx,dy).b-(hs+f))); } } } }
  #endif
  vec4 alb=texture2D(tA,gUV); vec4 nx4=texture2D(tN,gUV); vec3 nx=nx4.xyz; vec3 orm=vec3(mix(.62,1.,smoothstep(.0,.5,nx.b)),alb.a,nx4.a); // dokular: renk+pürüz, normal+yükseklik+metal
  #ifdef STONE
  { float k=vn2(vW.xz*.35+vW.y*.5); 
   #ifndef LITE
   vec2 u2=gUV*.37+3.1; alb.rgb=mix(alb.rgb,texture2D(tA,u2).rgb,.35*k+.1);
   #endif
   alb.rgb*=mix(.80,1.16,vC.r); alb.rgb*=mix(vec3(1.03,1.,.95),vec3(.95,.99,1.03),fract(vC.r*7.3)); }
  #else
  alb.rgb*=mix(.86,1.08,vC.r)*KTINT;
  #endif
  float wear=vC.g*smoothstep(.15,.75,nx.b+.25*vn3(vW*9.)); alb.rgb*=mix(.88,1.10,vn3(vW*.7));
  #ifdef AUR
  orm.g*=1.-.35*wear;
  #endif
  #ifndef TILE
  alb.rgb=mix(alb.rgb,alb.rgb*1.28+.02,wear*.65); alb.rgb=mix(alb.rgb,alb.rgb*vec3(.42,.38,.30),clamp((vC.b*.75+.1)*smoothstep(.65,.15,nx.b)+vC.b*.25*vn3(vW*2.3),0.,.85));
  float up=normalize((vec4(gN,0.)*viewMatrix).xyz).y; float moss=0.;
  #ifdef ROCK
  moss=smoothstep(.52,.80,
   #ifdef LITE
   (vn3(vW*1.3)*.62+.16)
   #else
   fbm3(vW*1.1)
   #endif
   +.22*vC.b+.10*max(up,0.)-.05*vW.y*.3)*step(-.9,up);
  #endif
  alb.rgb=mix(alb.rgb,vec3(.075,.085,.032)*(.6+.9*nx.b),moss*.55); orm.g=mix(orm.g,.95,moss);
  #else
  float up=normalize((vec4(gN,0.)*viewMatrix).xyz).y;
  #endif
  // ıslaklık ve su birikintileri
  float rr=length(vW.xz); gWet=0.; float pud=0.; 
  #ifndef PLAIN
  if(uWet>.5&&vW.y<.5&&up>.7&&rr<13.5){ float n=fbm2(vW.xz*.55+4.); float near=smoothstep(8.6,4.4,rr); pud=smoothstep(.50,.585,n+.16*near-.10*(nx.b-.5)-.5*step(.2,vW.y)); gWet=max(pud,smoothstep(.36,.58,n+.22*near)*.75); }
  #endif

  #ifdef TILE
  orm.g=max(orm.g,.11); gWet=max(gWet,step(vW.y,.055));
  #endif
  alb.rgb*=mix(1.,.55,gWet); orm.g=mix(orm.g,orm.g*.45,gWet); orm.g=mix(orm.g,.045,pud);
  #ifdef TILE
  if(vW.y<.02){ float d=.06-vW.y; vec2 cu=vW.xz*2.2; float ca=0.; for(int i=0;i<3;i++){ cu+=vec2(sin(cu.y*1.3+uTime*.9),cos(cu.x*1.2-uTime*.7)); ca+=abs(sin(cu.x)*sin(cu.y)); } alb.rgb*=exp(-d*vec3(1.7,.35,.45))*(.75+.6*pow(max(0.,1.-ca/2.2),3.)); }
  #endif
  #ifndef LAMP
  if(uSnow>0.){ float sk=dot(vL.rgb,vec3(.4)); float s=uSnow*smoothstep(.42,.72,up+(vn3(vW*2.1)-.5)*.5+(nx.b-.5)*.2)*smoothstep(.05,.16,sk)*smoothstep(3.0,5.4,length(vW.xz)+vn2(vW.xz*1.7)); alb.rgb=mix(alb.rgb,vec3(.80,.85,.93),s); orm.g=mix(orm.g,.62,s); orm.b*=1.-s; nx.xy=mix(nx.xy,vec2(.5)+(nx.xy-.5)*.25,s); }
  #endif
  diffuseColor.rgb=alb.rgb; gAO=orm.r*selfSh; gR=orm.g; gM=orm.b;`)
      .replace('#include <emissivemap_fragment>', '#ifdef AUR\n totalEmissiveRadiance+=diffuseColor.rgb*uGl*uCore*(.10+.40*pow(max(0.,dot(normal,normalize(vViewPosition))),2.));\n#endif\n#ifdef VITRIN\n totalEmissiveRadiance+=diffuseColor.rgb*diffuseColor.rgb*5.5;\n#endif\n#ifdef LAMP\n totalEmissiveRadiance+=diffuseColor.rgb*diffuseColor.rgb*(1.2+7.*uCore);\n#endif\n')
      .replace('#include <roughnessmap_fragment>', 'float roughnessFactor=gR;').replace('#include <metalnessmap_fragment>', 'float metalnessFactor=gM;')
      .replace('#include <normal_fragment_maps>', `vec3 tn=nx*2.-1.; tn.z=sqrt(max(.05,1.-dot(tn.xy,tn.xy))); tn.y=-tn.y; tn.xy*=mix(1.,.06,pud)*(1.+.0*gWet);
  #ifdef TILE
  { vec2 cid=floor(vU*4.); tn.xy+=(vec2(hash12(cid+7.),hash12(cid+31.))-.5)*.20*(1.-pud); }  // her çini parçası hafif farklı eğimde
  #endif
  #if defined(STONE) && !defined(LITE)
  { vec3 d2=texture2D(tN,gUV*3.7+.3).xyz*2.-1.; tn.xy+=vec2(d2.x,-d2.y)*.32*(1.-pud)*(1.-smoothstep(3.,9.,length(vViewPosition))); }
  #endif
  normal=normalize(tbn*tn);`)
      .replace('#include <lights_fragment_maps>', `
  vec3 lm=max(vL.rgb,0.)*uLmScale.x; float lb=max(vL.a,0.)*uLmScale.y; lb/=1.+max(0.,lb-1.)*.28;
  vec3 wn=normalize((vec4(normal,0.)*viewMatrix).xyz), wg=normalize((vec4(gN,0.)*viewMatrix).xyz); vec3 D=normalize(vec3(uSunDir.x,.75,uSunDir.z)); lm*=clamp((1.05+dot(wn,D))/(1.05+dot(wg,D)),.35,2.2);
  vec3 Lc=uCorePos-vW; float dc=length(Lc); Lc/=dc; lb*=clamp((.12+max(0.,dot(wn,Lc)))/(.12+max(0.,dot(wg,Lc))),.2,2.5);
  vec3 coreIrr=uCoreCol*uCore*lb;
  #ifdef TILE
  if(vW.y<.02&&uWet>.5) lm*=1.6;
  #endif
  irradiance+=(lm+coreIrr+uAmb.x*mix(vec3(1.05,.92,.80),vec3(.92,1.,1.14),wn.y*.5+.5))*gAO;
  vec3 hd=uHero.xyz-vW; float hq=dot(hd,hd); irradiance+=uBladeCol*uHero.w*max(0.,dot(wn,hd)/sqrt(hq))/(hq+.35)*gAO;
  irradiance+=uPulseCol*pulseRing(vW)*7.;
  float so=clamp(dot(lm+coreIrr,vec3(.3333))*1.1,0.,1.); so=mix(so,1.,.12)*gAO;
  vec3 rad=getIBLRadiance(geometryViewDir,geometryNormal,material.roughness);
  if(uReflOn>.5&&gWet>.01&&vW.y<.5){ vec2 su=gl_FragCoord.xy/uRes; su+=(wn.xz-wg.xz)*vec2(.05,.12); float lod=clamp(material.roughness*9.,0.,4.5); vec3 rf=textureLod(uReflect,vec2(1.-su.x,su.y),lod).rgb; rad=mix(rad,rf,smoothstep(.42,.12,material.roughness)); so=mix(so,1.,pud); }
  #ifdef LITE
  if(gWet>.05&&vW.y<.5){ vec3 Rw=reflect(normalize(vW-cameraPosition),wn); Rw.y=abs(Rw.y); rad=mix(rad,cubeRefl(vW,Rw,material.roughness*7.),smoothstep(.42,.12,material.roughness)); so=mix(so,1.,pud); }
  if(vW.y<.5){ irradiance*=1.; }
  #endif
  radiance+=min(rad,vec3(14.))*so;`)
      .replace('#include <opaque_fragment>', `
  #ifdef TILE
  outgoingLight=min(outgoingLight,vec3(5.));
  #endif
  outgoingLight=clamp(outgoingLight,vec3(0.),vec3(26.));
  #include <opaque_fragment>`)
      .replace('#include <lights_fragment_begin>', THREE.ShaderChunk.lights_fragment_begin.replaceAll('RE_Direct( directLight', 'directLight.color*=mix(1.,selfSh,.9); RE_Direct( directLight'));
  };
  m.customProgramCacheKey = () => 'arch-' + kind; return once(m, kind);
}
export function terrainMaterial(T, env) {
  const m = new THREE.MeshStandardMaterial({ roughness: .95, envMap: env, envMapIntensity: .9 });
  m.onBeforeCompile = s => {
    use(s, ['uPulse', 'uPulseCol', 'uCoreCol']); Object.assign(s.uniforms, { tA: { value: T.a }, tN: { value: T.n } });
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vW,vWN;').replace('#include <begin_vertex>', '#include <begin_vertex>\n vW=(modelMatrix*vec4(position,1.)).xyz; vWN=normalize(mat3(modelMatrix)*objectNormal);');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>\nuniform vec2 uAmb; uniform vec4 uGrd; uniform sampler2D tA,tN; uniform vec3 uCoreCol; varying vec3 vW,vWN; ${NOISE} ${PULSE} vec3 bump; float occ;
vec4 tri(sampler2D t,vec3 p,vec3 b){ return texture2D(t,p.zy)*b.x+texture2D(t,p.xz)*b.y+texture2D(t,p.xy)*b.z; }
vec3 triN(vec3 p,vec3 b){ vec2 x=texture2D(tN,p.zy).xy*2.-1.,y=texture2D(tN,p.xz).xy*2.-1.,z=texture2D(tN,p.xy).xy*2.-1.; return vec3(0.,x.y,x.x)*b.x+vec3(y.x,0.,y.y)*b.y+vec3(z.x,z.y,0.)*b.z; }`)
      .replace('#include <map_fragment>', `vec3 bw=pow(abs(normalize(vWN)),vec3(4.)); bw/=bw.x+bw.y+bw.z; float far=smoothstep(30.,140.,length(vW.xz)); float dist=length(vViewPosition);
  
  #ifdef LITE
  vec3 c=tri(tA,vW*mix(.12,.02,step(60.,length(vW.xz))),bw).rgb; bump=triN(vW*mix(.12,.018,step(60.,length(vW.xz))),bw)*1.3;
  #else
  vec3 c=mix(tri(tA,vW*.33,bw).rgb,tri(tA,vW*.045,bw).rgb,.55); vec3 c2=tri(tA,vW*.011+.3,bw).rgb; c=mix(c,c2*1.05,far*.6);
  bump=triN(vW*.33,bw)*(1.-smoothstep(10.,40.,dist))+triN(vW*.045,bw)*1.3*(1.-far*.6)+triN(vW*.011,bw)*1.6*far;
  #endif

  float strata=vn2(vec2(vW.y*.35+fbm3(vW*.02)*6.,3.)); c*=mix(.72,1.18,strata)*mix(vec3(1.),vec3(.92,.86,.80),far);
  float g=smoothstep(.62-.3*step(1.1,uGrd.a),.88,normalize(vWN).y+.25*(fbm3(vW*.35)-.5)); c=mix(c,uGrd.rgb*(.6+.8*vn3(vW*1.7)),min(1.,g*max(mix(.75,.45,far),uGrd.a*.8))); occ=mix(.55,1.,smoothstep(.2,.7,fbm3(vW*.12))); diffuseColor.rgb=c;`)
      .replace('#include <normal_fragment_maps>', 'normal=normalize(normal+(viewMatrix*vec4(bump,0.)).xyz);')
      .replace('#include <lights_fragment_end>', 'irradiance*=occ; iblIrradiance*=occ*uAmb.y; radiance*=.4*occ; irradiance+=uPulseCol*pulseRing(vW)*3.;\n#include <lights_fragment_end>');
  }; return m;
}
export function brassMaterial(T, scale = 1) {
  const m = new THREE.MeshStandardMaterial({ roughness: 1, metalness: 1, envMapIntensity: 1.15 });
  m.onBeforeCompile = s => {
    use(s, ['uTime', 'uCore', 'uCoreCol', 'uCorePos']); Object.assign(s.uniforms, { tA: { value: T.a }, tN: { value: T.n } });
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec4 color; varying vec4 vC; varying vec2 vU; varying vec3 vW;').replace('#include <begin_vertex>', `#include <begin_vertex>\n vC=color; vU=uv*${scale.toFixed(2)}; vW=(modelMatrix*vec4(position,1.)).xyz;`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>\nuniform sampler2D tA,tN; uniform float uTime,uCore; uniform vec3 uCoreCol,uCorePos; varying vec4 vC; varying vec2 vU; varying vec3 vW; ${FRAME}`)
      .replace('#include <map_fragment>', 'vec4 bA=texture2D(tA,vU),bN=texture2D(tN,vU); vec3 orm=vec3(mix(.55,1.,smoothstep(.0,.5,bN.b)),bA.a,bN.a); vec3 bc=bA.rgb; bc=mix(bc,vec3(.80,.60,.32),vC.g*.7); diffuseColor.rgb=bc;')
      .replace('#include <roughnessmap_fragment>', 'float roughnessFactor=mix(orm.g,.22,vC.g*.6);').replace('#include <metalnessmap_fragment>', 'float metalnessFactor=orm.b;')
      .replace('#include <normal_fragment_maps>', 'vec3 tn=texture2D(tN,vU).xyz*2.-1.; tn.z=sqrt(max(.05,1.-dot(tn.xy,tn.xy))); tn.y=-tn.y; normal=normalize(cotFrame(normal,-vViewPosition,vU)*tn);')
      .replace('#include <lights_fragment_begin>', `#include <lights_fragment_begin>
  { IncidentLight dl; vec3 L=uCorePos-vW; float q=dot(L,L); dl.direction=normalize((viewMatrix*vec4(L,0.)).xyz); dl.color=uCoreCol*uCore*9./(q+.4); dl.visible=true; RE_Direct(dl,geometryPosition,geometryNormal,geometryViewDir,geometryClearcoatNormal,material,reflectedLight); }`)
      .replace('#include <lights_fragment_end>', 'radiance*=orm.r; iblIrradiance*=orm.r;\n#include <lights_fragment_end>');
  }; m.customProgramCacheKey = () => 'brass' + scale; return m;
}
export function bladeMaterial(uHeat, T) {
  const m = new THREE.MeshStandardMaterial({ color: 0xc9cfd2, roughness: .22, metalness: 1, envMapIntensity: 1.5 });
  m.onBeforeCompile = s => {
    use(s, ['uTime']); s.uniforms.uHeat = uHeat; s.uniforms.tA = { value: T.a };
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec4 color; varying vec4 vC; varying vec2 vU;').replace('#include <begin_vertex>', '#include <begin_vertex>\n vC=color; vU=uv;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>\nuniform sampler2D tA; uniform float uTime,uHeat; uniform vec3 uBladeCol; varying vec4 vC; varying vec2 vU; ${NOISE}`)
      .replace('#include <roughnessmap_fragment>', `vec4 cA=texture2D(tA,vec2(vC.b*5.,.635+.33*fract(vU.y*1.))); float dam=smoothstep(.16,.52,cA.g); float roughnessFactor=mix(.34,.15,dam)*(1.-.45*vC.r); diffuseColor.rgb*=mix(.40,1.05,dam); diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.96),vC.r*.75); diffuseColor.rgb*=1.-.80*vC.g;  // Şam çeliği: su gibi harelenen damar dokudan`)
      .replace('#include <emissivemap_fragment>', `{ float t=vC.b, vv=vU.y<.5?vU.y:1.-vU.y; vec2 s=abs(vec2(fract(t*44.)-.5,(vv-.215)*7.5)); float sd=min(max(s.x,s.y),(s.x+s.y)*.7071)-.27; float h=hash12(vec2(floor(t*44.),3.));   // oluk boyunca sekiz kollu yıldız zinciri
   float gl=smoothstep(.085,.01,abs(sd))+.8*smoothstep(-.15,-.22,sd)+.10; gl*=.65+.35*h;
   float fl=fbm2(vec2(t*7.-uTime*1.6,uTime*.5)); float e=vC.g*gl*(.10+1.2*smoothstep(.38,.72,fl))*(.30+uHeat*2.4); float ed=pow(vC.r,3.)*uHeat*(.3+fl)*1.4; totalEmissiveRadiance+=uBladeCol*(e*2.6+ed)+vec3(1.,.9,.7)*ed*.5; }`);
  }; return m;
}
export function gripMaterial(T) { // kabza: çapraz sargılı deri, sargı aralarında altın tel; doku koordinatı gövdeden çıkarılır
  const m = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 1 }); m.onBeforeCompile = s => { Object.assign(s.uniforms, { tA: { value: T.a }, tN: { value: T.n } });
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vP,vPn;').replace('#include <begin_vertex>', '#include <begin_vertex>\n vP=position; vPn=normal;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform sampler2D tA,tN; varying vec3 vP,vPn; float gR,gM; vec2 gB;').replace('#include <map_fragment>', `vec3 b=abs(normalize(vPn)); vec2 u=(b.x>b.z?vP.zy:vP.xy)*9.; vec4 a=texture2D(tA,u),n=texture2D(tN,u); float w=abs(fract((vP.y*46.+(b.x>b.z?vP.z:vP.x)*18.*sign(vPn.x+vPn.z)))-.5)*2.; float sr=sqrt(max(0.,1.-w*w)),te=smoothstep(.90,.96,w); gB=n.xy*2.-1.; gB.y+=(fract(vP.y*46.)-.5)*.5;
  diffuseColor.rgb=mix(a.rgb*vec3(.62,.30,.19)*(.35+.75*sr),vec3(.95,.70,.32),te); gR=mix(a.a,.26,te); gM=te;`).replace('#include <roughnessmap_fragment>', 'float roughnessFactor=gR;').replace('#include <metalnessmap_fragment>', 'float metalnessFactor=gM;').replace('#include <normal_fragment_maps>', 'normal=normalize(normal+vec3(gB*.45,0.));'); }; return m; }
export function huskMaterial(T) {
  const m = new THREE.MeshStandardMaterial({ color: 0x1a1719, roughness: .30, metalness: 0, envMapIntensity: 1.3, flatShading: true });
  m.onBeforeCompile = s => {
    use(s, ['uTime']); s.uniforms.tN = { value: T.n };
    s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>\nattribute vec4 color; attribute vec4 aState; attribute vec3 aCol,aBody; uniform float uTime; varying vec4 vC,vS; varying vec2 vU; varying vec3 vCol,vBody;`)
      .replace('#include <begin_vertex>', `vec3 transformed=position; vC=color; vS=aState; vU=vec2(uv.x,uv.y>9.5?mod(uv.y,10.):uv.y);
  { float mt=floor(uv.y*.1),ph=aState.x; vec3 q=transformed; // biçimlerin kendi hareketi
   if(mt>6.5) q.y-=(.5+.5*sin(ph*.7))*.13*smoothstep(-.2,.6,q.z);
   else if(mt>5.5){ float a=ph*.55; q.yz=mat2(cos(a),sin(a),-sin(a),cos(a))*q.yz; }
   else if(mt>4.5){ float a=ph*.45; q.xz=mat2(cos(a),sin(a),-sin(a),cos(a))*q.xz; }
   else if(mt>3.5){ float k=clamp(-q.y*.5+.15,0.,1.); q.x+=sin(ph*1.1+q.y*3.)*.13*k; q.z+=cos(ph*.9+q.y*2.6+q.x*2.)*.11*k; if(q.y>-.45) q.xz*=1.+.07*sin(ph*1.7+q.y*7.); }
   else if(mt>2.5){ float s=sin(ph*1.6+q.z*5.+sign(q.x)*1.6),k=smoothstep(.25,.9,abs(q.x)); q.y+=max(0.,s)*.20*k; q.z+=cos(ph*1.6+q.z*5.+sign(q.x)*1.6)*.13*k; }
   else if(mt>1.5){ float k=smoothstep(.35,-1.1,q.z)+.18; q.x+=sin(q.z*3.4+ph*.95)*.20*k; q.y+=cos(q.z*2.6+ph*.8)*.08*k; }
   else if(mt>.5){ float k=max(0.,abs(q.x)-.16),a=sin(ph)*.72+.10,b=sin(ph-.9)*.42*smoothstep(.7,1.6,k); q.y+=k*sin(a)+max(0.,k-.75)*b; q.x-=sign(q.x)*k*(1.-cos(a)); q.z-=k*.16*cos(ph); }
   transformed=q; } vCol=aCol; vBody=aBody; { vec3 d=normalize(color.rgb*2.-1.); float sd=fract(dot(d,vec3(13.7,7.1,3.3))); float br=.05+.05*sin(uTime*2.3+aState.z*9.+sd*6.); br+=aState.w*.22;
   float t=aState.y; if(t>0.){ float e=1.-exp(-t*5.); vec3 c0=d*.85; vec3 ax=normalize(cross(d,vec3(.3,1.,.2))+.01); float an=t*(4.+9.*sd); vec3 r=(transformed-c0)*max(0.,1.-t*1.25); r=r*cos(an)+cross(ax,r)*sin(an)+ax*dot(ax,r)*(1.-cos(an)); transformed=c0+r+d*e*(1.6+2.6*sd)+vec3(0.,-2.2*t*t,0.); } else transformed+=d*br; }`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>\nuniform sampler2D tN; uniform float uTime; varying vec4 vC,vS; varying vec2 vU; varying vec3 vCol,vBody; ${NOISE}`)
      .replace('#include <map_fragment>', 'diffuseColor.rgb=vBody*(.55+.6*vC.a);')
      .replace('#include <emissivemap_fragment>', `{ float inn=pow(1.-vC.a,3.7)*1.25; float n=vn2(vU*7.+vS.z*5.+uTime*.35); float vein=pow(1.-abs(vn2(vU*5.+vS.z*3.)*2.-1.),14.)*.20; float h=inn*(.6+.9*n)+vein*(1.-vC.a*.6); h*=(1.+vS.w*1.3)*mix(1.,exp(-vS.y*3.2)*1.25,step(.0001,vS.y)); totalEmissiveRadiance+=mix(vCol,mix(vCol,vec3(1.,.95,.85),.42),clamp(h,0.,1.))*min(h,1.6)*4.6; totalEmissiveRadiance+=vCol*vS.w*.30; }`)
      .replace('#include <roughnessmap_fragment>', 'float roughnessFactor=mix(.16,.5,texture2D(tN,vU).b);');
  }; return m;
}
export function plantMaterial(kind) {
  const m = new THREE.MeshStandardMaterial({ roughness: .72, side: THREE.DoubleSide, envMapIntensity: .55 });
  m.onBeforeCompile = s => {
    use(s, ['uTime', 'uSunDir', 'uSunCol', 'uHero', 'uPulse']);
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nuniform float uTime; uniform vec4 uHero; uniform vec4 uPulse; varying float vH,vR; varying vec3 vW;')
      .replace('#include <project_vertex>', `vec4 wp=instanceMatrix*vec4(transformed,1.); vH=uv.y; vR=fract(dot(instanceMatrix[3].xyz,vec3(12.98,7.23,37.7))); { float ph=dot(wp.xz,vec2(.6,.4)); float w=sin(uTime*1.5+ph)*.6+sin(uTime*3.7+ph*2.3+vR*6.)*.4; float k=${kind == 'grass' ? 'uv.y*uv.y*.10' : 'uv.y*.022'}; wp.x+=w*k; wp.z+=w*k*.6; ${kind == 'grass' ? 'vec2 d=wp.xz-uHero.xz; float q=length(d); wp.xz+=d/max(q,.1)*exp(-q*q*.9)*uv.y*.35; float pr=length(wp.xz-uPulse.xy)-uPulse.w*17.; wp.xz+=normalize(wp.xz-uPulse.xy+.001)*exp(-pr*pr*.5)*exp(-uPulse.w*2.)*uv.y*.5;' : ''} } vW=wp.xyz; vec4 mvPosition=viewMatrix*wp; gl_Position=projectionMatrix*mvPosition;`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform vec3 uSunDir,uSunCol,uPl; varying float vH,vR; varying vec3 vW;')
      .replace('#include <map_fragment>', kind == 'grass' ? 'diffuseColor.rgb=mix(vec3(.055,.060,.018),mix(vec3(.34,.27,.10),vec3(.20,.22,.06),vR),vH)*mix(.8,1.2,vR);' : 'diffuseColor.rgb=mix(vec3(.045,.085,.025),vec3(.13,.16,.04),vR*vR); if(vR>.88) diffuseColor.rgb=vec3(.23,.10,.03); diffuseColor.rgb*=mix(.5,1.1,vH);')
      .replace('#include <opaque_fragment>', `{ outgoingLight*=uPl; diffuseColor.rgb*=uPl; float sh=1.; 
   #if NUM_DIR_LIGHT_SHADOWS > 0
   DirectionalLightShadow dls=directionalLightShadows[0]; sh=getShadow(directionalShadowMap[0],dls.shadowMapSize,dls.shadowIntensity,dls.shadowBias,dls.shadowRadius,vDirectionalShadowCoord[0]);
   #endif
   vec3 V=normalize(vW-cameraPosition); float tr=pow(max(0.,dot(V,uSunDir)),2.)*.7+.12; outgoingLight+=diffuseColor.rgb*vec3(1.1,1.2,.5)*uSunCol*tr*sh*.32*vH; outgoingLight*=mix(.45,1.,vH); }
  #include <opaque_fragment>`);
  }; m.customProgramCacheKey = () => 'plant-' + kind; return m;
}
export function waterMaterial() {
  return new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, uniforms: { ...G, uRip: { value: Array.from({ length: 6 }, () => new THREE.Vector4(0, 0, 99, 0)) } },
    vertexShader: 'varying vec3 vW; void main(){ vec4 w=modelMatrix*vec4(position,1.); vW=w.xyz; gl_Position=projectionMatrix*viewMatrix*w; }',
    fragmentShader: `#include <packing>
 varying vec3 vW; uniform float uTime,uCore,uReflOn; uniform vec3 uSunDir,uSunCol,uCoreCol; uniform vec2 uRes; uniform sampler2D uReflect; uniform vec4 uRip[6]; uniform vec3 uCorePos; ${NOISE} ${SHADOW}
#ifdef LITE
${CUBE}
#endif

 float hgt(vec2 p){ return fbm2(p*2.1+vec2(uTime*.10,0.))*.6+vn2(p*5.3-vec2(uTime*.22,uTime*.13))*.25; }
 #ifdef LITE
 float hgt2(vec2 p){ return vn2(p*2.1+vec2(uTime*.10,0.))*.5+vn2(p*5.3-vec2(uTime*.22,uTime*.13))*.25; }
 #define hgt hgt2
 #endif
 float H(vec2 p){ // akış alanı: kaide çevresinde girdap; iki fazlı akış haritası
   float r=length(p); vec2 fl=vec2(-p.y,p.x)/(r*r+.8)*.9+normalize(p+.001)*.10*sin(r*2.); float a=fract(uTime*.22),b=fract(uTime*.22+.5); float h=mix(hgt(p-fl*a*1.6),hgt(p-fl*b*1.6+5.),abs(1.-2.*a));
   for(int i=0;i<6;i++){ float d=distance(p,uRip[i].xy),t=uRip[i].z; h+=uRip[i].w*sin((d-t*1.7)*15.)*exp(-pow((d-t*1.7)*2.6,2.))*exp(-t*1.5)*.6; } return h; }
 void main(){ vec2 p=vW.xz; float e=.02; float h=H(p); vec3 n=normalize(vec3(-(H(p+vec2(e,0))-h)/e*.045,1.,-(H(p+vec2(0,e))-h)/e*.045));
  vec3 V=normalize(cameraPosition-vW); float f=.02+.98*pow(1.-max(0.,dot(n,V)),5.); vec2 su=gl_FragCoord.xy/uRes+n.xz*vec2(.10,.30); vec3 rf=uReflOn>.5?textureLod(uReflect,vec2(1.-su.x,su.y),.6).rgb:vec3(.25,.3,.35);
  #ifdef LITE
  { vec3 Rw=reflect(-V,normalize(vec3(n.x*1.6,1.,n.z*1.6))); Rw.y=abs(Rw.y); rf=cubeRefl(vW,Rw,.8); }
  #endif

  vec3 Hh=normalize(V+uSunDir); float sp=pow(max(0.,dot(n,Hh)),900.)*60.*sunVis(vW); 
  float r=length(p); float edge=smoothstep(4.2,4.05,r)*smoothstep(1.25,1.45,r); float foam=(1.-edge)*smoothstep(.35,.7,vn2(p*9.+uTime*.3))*.05;
  vec3 deep=vec3(.004,.030,.034)+uCoreCol*uCore*.012; float a=clamp(f*1.25+.30,0.,1.); vec3 c=(rf*f*1.15+sp*uSunCol*f+deep*.30+foam)/a; gl_FragColor=vec4(c,a); }` });
}

// ---- Mobil malzemeler: standart PBR yerine 2 doku okuması, köşeye pişmiş GI, 4 örnekli gölge
// gölge kapalı: güneş görünürlüğü köşede bir kez hesaplanır (keskin gölge yok, parça maliyeti yok)
const SHV = `\n#ifdef NOSHAD\n uniform highp sampler2DShadow uShD; varying float vSv; float shv(vec3 w,vec3 n){ float s=0.; for(int i=0;i<4;i++){ vec4 q=uShadowMat*vec4(w+n*(.06+.12*float(i)),1.); vec3 c=q.xyz/q.w; s+=c.x<0.||c.y<0.||c.x>1.||c.y>1.||c.z>1.?1.:texture(uShD,vec3(c.xy,c.z-.003)); } return s*.25; }\n#endif\n`, SHM = `\n#ifdef NOSHAD\n vSv=shv(w.xyz,vN);\n#endif\n`;
const SH4 = `\n#ifdef NOSHAD\n varying float vSv; float sh4(vec3 c){ return vSv; }\n#else\n uniform highp sampler2DShadow uShD; float sh4(vec3 c){ if(c.x<0.||c.y<0.||c.x>1.||c.y>1.||c.z>1.) return 1.; return texture(uShD,vec3(c.xy,c.z-.0011)); }\n#endif\n`;
export function archLite(T, kind) {
  return once(new THREE.ShaderMaterial({ side: kind === 'relief' || kind === 'tile' ? THREE.FrontSide : THREE.DoubleSide, defines: { ['K_' + kind.toUpperCase()]: 1 }, uniforms: { ...G, tA: { value: T.a }, tN: { value: T.n } },
    vertexShader: `attribute vec4 color; attribute vec3 _lma; attribute float _lmb; uniform mat4 uShadowMat; uniform vec2 uLmScale; uniform vec3 uCoreCol,uCorePos,uSunDir,uBladeCol; uniform float uCore; uniform vec4 uHero;
 varying highp vec3 vW; varying vec3 vN; varying vec2 vU; varying highp vec3 vS; varying vec3 vGI,vCo; varying vec4 vC;
 ${SHV} void main(){ vec4 w=modelMatrix*vec4(position,1.); vW=w.xyz; vN=normalize(mat3(modelMatrix)*normal); vU=uv; vC=color; vec4 s=uShadowMat*vec4(w.xyz+vN*.03,1.); vS=s.xyz/s.w; ${SHM}
  vGI=_lma*_lma*uLmScale.x; { float q=_lmb*_lmb*uLmScale.y; vCo=uCoreCol*uCore*q/(1.+max(0.,q-1.)*.28); } vec3 h=uHero.xyz-w.xyz; float q=dot(h,h); vCo+=uBladeCol*uHero.w*max(0.,dot(vN,h)/sqrt(q))/(q+.35); gl_Position=projectionMatrix*viewMatrix*w; }`,
    fragmentShader: `#include <packing>
 varying highp vec3 vW; varying vec3 vN; varying vec2 vU; varying highp vec3 vS; varying vec3 vGI,vCo; varying vec4 vC; uniform vec2 uAmb; uniform sampler2D tA,tN; uniform vec3 uSunDir,uSunCol,uCoreCol,uCorePos; uniform float uCore,uTime,uWet,uSnow; uniform vec3 uGl; uniform vec2 uLmScale; uniform vec3 uFeet,uHeroC; uniform sampler2D uHS; uniform mat4 uHSM;
 ${NOISE} ${SH4} ${CUBE} ${PULSE}
 void main(){ vec3 n=normalize(gl_FrontFacing?vN:-vN),V=normalize(cameraPosition-vW);
  vec3 px=dFdx(vW),py=dFdy(vW); vec2 ux=dFdx(vU),uy=dFdy(vU); float dt=ux.x*uy.y-ux.y*uy.x; vec3 Tg=(px*uy.y-py*ux.y)*sign(dt),Bt=(py*ux.x-px*uy.x)*sign(dt); float iv=inversesqrt(max(max(dot(Tg,Tg),dot(Bt,Bt)),1e-14)); 
  vec2 U=vU;
  #if defined(K_RELIEF)||defined(K_GOLD)
  { vec2 vt=vec2(dot(V,Tg),dot(V,Bt))*iv/max(.38,dot(V,n)); float k=texture2D(tN,U).z; 
   #ifdef K_RELIEF
   U=vU-vt*(1.-k)*.022; k=texture2D(tN,U).z; U=vU-vt*(1.-k)*.022;
   #else
   U=vU-vt*(1.-k)*.0035;
   #endif
  }  // oymanın derinliği bakış açısıyla kayar
  #endif
  vec4 A_=texture2D(tA,U,-.35),t=texture2D(tN,U,-.35); vec3 a=A_.rgb; float rg=A_.a,mt=t.w; vec2 d=t.xy*2.-1.; d.y=-d.y;
  float wet=0.,pud=0.; float z=vn3(vW*.9);
  #ifdef K_TILE
  a*=mix(.86,1.08,vC.r); if(vW.y<.055) wet=.8;
  if(vW.y<.02) a*=exp(-(.06-vW.y)*vec3(1.7,.35,.45));
  #else
  a*=mix(.80,1.16,vC.r);
  a*=mix(.86,1.12,z);
  #if defined(K_STONE)||defined(K_RELIEF)||defined(K_BASALT)
  float hh=smoothstep(.15,.75,t.z); a+=a*.22*vC.g*hh; a=mix(a,a*vec3(.42,.38,.30),clamp(vC.b*.75*(1.-hh)+vC.b*.12,0.,.85)); a=mix(a,vec3(.075,.085,.032)*(.6+.9*t.z),.5*smoothstep(.62,.90,z+.18*vC.b+.08*max(n.y,0.)-.012*vW.y));
  #else
  a=mix(a,a*vec3(.45,.40,.34),vC.b*.6);
  #if defined(K_WOOD)||defined(K_GOLD)||defined(K_MARBLE)||defined(K_LEAD)
  a+=a*.45*vC.g; rg*=1.-.30*vC.g;  // ellenen kenarlar parlar
  #endif
  #endif
  #endif
  float rr=dot(vW.xz,vW.xz);
  #ifndef K_LAMP
  if(uSnow>0.){ float sk=dot(vGI,vec3(.4))/uLmScale.x; float s=uSnow*smoothstep(.42,.72,n.y+(z-.5)*.5+(t.z-.5)*.2)*smoothstep(.05,.16,sk)*smoothstep(3.0,5.4,sqrt(rr)+vn2(vW.xz*1.7)); a=mix(a,vec3(.80,.85,.93),s); d*=1.-.75*s; rg=mix(rg,.62,s); mt*=1.-s; }
  #endif
  #if (defined(K_STONE)||defined(K_TILE)||defined(K_COBBLE)||defined(K_BASALT)||defined(K_ASFALT)||defined(K_BETON)||defined(K_CELIK))&&!defined(NOREFL)
  if(uWet>.5&&vW.y<.2&&n.y>.7&&rr<182.){ float q=vn2(vW.xz*.55+4.)*.62+vn2(vW.xz*1.3)*.3+.04,nr=smoothstep(74.,20.,rr); pud=smoothstep(.50,.585,q+.16*nr-.10*(t.z-.5)); wet=max(wet,max(pud,.75*smoothstep(.36,.58,q+.22*nr))); }
  #endif

  vec3 N=normalize(n+(Tg*d.x+Bt*d.y)*iv*(1.-.94*pud)); a*=1.-.45*wet; rg=mix(mix(rg,rg*.5,wet),.05,pud); float ao=mix(.62,1.,smoothstep(.0,.5,t.z));
  vec3 D=normalize(vec3(uSunDir.x,.75,uSunDir.z)); float dv=clamp((1.05+dot(N,D))/(1.05+dot(n,D)),.4,2.); float nl=max(0.,dot(N,uSunDir)); float sh=nl>0.?sh4(vS):0.;
  #ifndef NOSHAD
  { float al=dot(uHeroC-vW,uSunDir); if(al>-.9&&al<14.&&sh>0.){ vec3 q=(uHSM*vec4(vW,1.)).xyz; if(q.x>0.&&q.y>0.&&q.x<1.&&q.y<1.) sh*=1.-textureLod(uHS,q.xy,clamp(al*.55,0.,4.)).r*smoothstep(-.9,-.5,al); } }  // savaşçının yumuşak gölgesi
  #endif
  #ifdef K_LAWN
  a=mix(vec3(dot(a,vec3(.33,.5,.17))),a,.78)*vec3(1.42,1.30,1.25);
  #endif
  #ifdef K_PETAL
  a*=1.5;
  #endif
  #ifdef K_LEAF
  a*=1.5;
  #endif
  vec3 co=vCo;
  #ifdef K_GOLD
  co=vCo/(1.+dot(vCo,vec3(.9))*3.); a*=.82;
  #endif
  vec3 isk=vGI*dv+uAmb.x*mix(vec3(1.05,.92,.80),vec3(.92,1.,1.14),N.y*.5+.5)+co+uPulseCol*pulseRing(vW)*7.;
  vec3 c=a*(1.-mt*.92)*.3183*(isk*ao+uSunCol*nl*sh);
  // yansıma: pürüz ve metal dokudan gelir; mat yüzeyde küp harita hiç okunmaz
  float nv=max(0.,dot(N,V)),ky=pow(1.-nv,5.); vec3 F0=mix(vec3(.04),a,mt),F=F0+(max(vec3(1.-rg),F0)-F0)*ky; float yk=max(smoothstep(.74,.42,rg),mt);
  if(yk>.02){ vec3 R=reflect(-V,N); if(vW.y<.2) R.y=abs(R.y); vec3 rf=cubeRefl(vW,R,rg*6.2)+isk*.05*mt; float oc=clamp(dot(isk,vec3(.42)),.12,1.); c+=rf*F*yk*ao*mix(oc,1.,max(pud,.35)); }
  if(nl*sh>.001){ float a2=max(rg*rg,.006); a2*=a2; float nh=max(0.,dot(N,normalize(V+uSunDir))),q=nh*nh*(a2-1.)+1.; c+=uSunCol*nl*sh*F*min(a2/(3.1416*q*q)*.25/max(.25,nv+.2),9.); }
  #ifdef K_GOLD
  c+=a*uGl*uCore*(.10+.40*nv*nv);
  #endif
  #if defined(K_PETAL)||defined(K_LEAF)
  c+=a*.3183*(vGI*.5+uSunCol*sh4(vS)*(.16+.30*max(0.,-dot(N,uSunDir))));
  #endif
  #if defined(K_CANVAS)||defined(K_TENT)
  c+=a*uSunCol*sh4(vS)*max(0.,-dot(N,uSunDir))*.10+a*vCo*.10;
  #endif
  #ifdef K_LAMP
  c+=a*a*(1.2+7.*uCore);
  #endif
  #ifdef K_VITRIN
  c+=a*a*5.5;
  #endif
  { vec3 b=vW-uFeet; c*=1.-.55*exp(-dot(b.xz,b.xz)*7.)*step(abs(b.y),.35); }
  gl_FragColor=vec4(clamp(c,0.,26.),1.); }` }), kind);
}
export function terrainLite(T) {
  return new THREE.ShaderMaterial({ uniforms: { ...G, tA: { value: T.a }, tN: { value: T.n } }, vertexShader: `uniform mat4 uShadowMat; varying highp vec3 vW; varying vec3 vN; varying highp vec3 vS; ${SHV} void main(){ vec4 w=modelMatrix*vec4(position,1.); vW=w.xyz; vN=normalize(mat3(modelMatrix)*normal); vec4 s=uShadowMat*vec4(w.xyz+vN*.04,1.); vS=s.xyz/s.w; ${SHM} gl_Position=projectionMatrix*viewMatrix*w; }`,
    fragmentShader: `#include <packing>
 varying highp vec3 vW; varying vec3 vN; varying highp vec3 vS; uniform vec2 uAmb; uniform sampler2D tA,tN; uniform vec3 uSunDir,uSunCol,uCoreCol; uniform vec4 uGrd; ${NOISE} ${SH4} ${PULSE}
 void main(){ vec3 n=normalize(vN),b=abs(n); float fr=step(3600.,dot(vW.xz,vW.xz)); vec2 u=(b.y>b.x&&b.y>b.z?vW.xz:b.x>b.z?vW.zy:vW.xy)*mix(uGrd.a>.9&&uGrd.a<1.1?.42:.14,.02,fr); vec3 a=texture2D(tA,u,-.2).rgb; vec3 t=texture2D(tN,u,-.1).xyz*2.-1.;
  a*=mix(.72,1.18,vn2(vec2(vW.y*.35+vn3(vW*.03)*5.,3.)))*mix(vec3(1.),vec3(.92,.86,.80),fr); a=mix(a,uGrd.rgb*(.6+.8*vn3(vW*1.7)),min(1.,smoothstep(.62-.3*step(1.1,uGrd.a),.88,n.y)*max(mix(.75,.45,fr),uGrd.a*.8))); vec3 N=normalize(n+vec3(t.x,0.,t.y)*(uGrd.a>.9?.35:1.2));
  float nl=max(0.,dot(N,uSunDir)); vec3 c=a*.3183*(uSunCol*nl*(nl>0.?sh4(vS):0.)+uAmb.y*mix(vec3(.42,.36,.32),vec3(.62,.78,1.05),N.y*.5+.5)+uPulseCol*pulseRing(vW)*3.); gl_FragColor=vec4(c,1.); }` });
}

export function flagMaterial(tex, yanmaz = false, sakin = 0) { // yanmaz: Türk bayrağı hiçbir durumda yanmaz, yıpranmaz; // sancak: rüzgârda dalgalanan kumaş, emanet zayıfladıkça kenarından yanar
  const m = new THREE.MeshStandardMaterial({ map: tex, side: THREE.DoubleSide, roughness: .7, envMapIntensity: 1.4 });
  m.onBeforeCompile = s => { use(s, ['uTime', 'uCore']); const W = `vec3 wv(vec2 u){ float k=pow(u.x,.8)*${sakin ? '.16' : '1.'}; float a=sin(u.x*7.-uTime*4.6+u.y*1.3)*.17*k+sin(u.x*13.-uTime*7.3+u.y*3.)*.06*k; return vec3(u.x*2.9*(1.-.05*k),(u.y-1.)*1.95-.22*u.x*u.x+sin(u.x*5.-uTime*4.)*.05*k,a*1.5); }`;
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nuniform float uTime; varying vec2 vF; ' + W).replace('#include <beginnormal_vertex>', 'vec3 p0=wv(uv),px=wv(uv+vec2(.01,0.)),py=wv(uv+vec2(0.,.01)); vec3 objectNormal=normalize(cross(px-p0,py-p0)); vF=uv;').replace('#include <begin_vertex>', 'vec3 transformed=p0;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>\nuniform float uTime,uCore; varying vec2 vF; ${NOISE}`).replace('#include <map_fragment>', `#include <map_fragment>\n float bn=vn2(vF*vec2(9.,6.))*.6+vn2(vF*vec2(24.,16.))*.3; float bk=(1.-vF.x)*.9+bn*.5-(1.-clamp(uCore,0.,1.))*1.15; ${yanmaz ? 'bk=1.;' : ''} if(bk<.0) discard; diffuseColor.rgb*=smoothstep(.0,.16,bk);`).replace('#include <emissivemap_fragment>', 'totalEmissiveRadiance+=diffuseColor.rgb*vec3(.16,.13,.12)+vec3(1.,.32,.05)*smoothstep(.09,.0,bk)*step(uCore,.85)*5.;');
  }; return m; }
