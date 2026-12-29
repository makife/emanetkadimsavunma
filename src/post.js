// HDR işlem hattı: hacimsel ışık, bulut denizi, AO, distorsiyon, bloom, ACES, renk düzenleme, FXAA
import * as THREE from 'three';
import { fsPass, NOISE } from './sky.js';
import { G, SHADOW } from './materials.js';
const HF = THREE.HalfFloatType, SMALL = { format: THREE.RGBFormat, internalFormat: 'R11F_G11F_B10F' }; // 64 yerine 32 bit HDR hedef
const WPOS = `uniform sampler2D tDepth; uniform mat4 uInvVP; uniform vec3 uCam; vec3 wpos(vec2 uv,float d){ vec4 p=uInvVP*vec4(uv*2.-1.,d*2.-1.,1.); return p.xyz/p.w; }`;
export class Post {
  constructor(r, small) {
    const rt = (o = {}) => new THREE.WebGLRenderTarget(4, 4, { type: HF, depthBuffer: false, ...(small && !o.type && !o.full ? SMALL : {}), ...o }); this.small = small; this.black = new THREE.DataTexture(new Float32Array(4), 1, 1, THREE.RGBAFormat, THREE.FloatType); this.black.needsUpdate = true;
    this.r = r; this.cam = { uInvVP: { value: new THREE.Matrix4() }, uCam: { value: new THREE.Vector3() }, tDepth: { value: null }, uNear: { value: .08 }, uFar: { value: 2500 }, uPx: { value: new THREE.Vector2() }, uFrame: { value: 0 }, uProj: { value: new THREE.Matrix4() }, uView: { value: new THREE.Matrix4() } };
    this.main = null; this.comp = rt(); this.vol = rt({ full: 1 }); this.ao = rt({ type: THREE.UnsignedByteType }); this.dist = rt({ full: 1 }); this.bl = Array.from({ length: 6 }, () => rt()); this.up = Array.from({ length: 5 }, () => rt()); this.ldr = rt({ type: THREE.UnsignedByteType });
    const base = () => ({ ...G, ...this.cam });
    this.pVol = fsPass(`#include <packing>\nvarying vec2 vUv; ${WPOS} ${NOISE} ${SHADOW} uniform vec3 uSunDir,uSunCol,uCoreCol,uCorePos,uPulseCol; uniform float uTime,uFrame,uCore; uniform int uSteps; uniform vec4 uPulse;
 void main(){ float d=texture2D(tDepth,vUv).r; vec3 w=wpos(vUv,d); vec3 rd=w-uCam; float L=length(rd); rd/=L; float tm=min(L,46.);
  float j=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715)))+uFrame*.61803); float n=float(uSteps),mu=dot(rd,uSunDir); float g=.62,ph=(1.-g*g)/pow(1.+g*g-2.*g*mu,1.5)*.0796; ph=ph*.85+.010;
  vec3 S=vec3(0); float T=1.; for(int i=0;i<40;i++){ if(i>=uSteps) break; float a=(float(i)+j)/n,b=(float(i)+1.+j)/n; float t=a*a*tm*.4+a*tm*.6; float dt=(b*b*tm*.4+b*tm*.6)-t; vec3 p=uCam+rd*t; if(p.y<-3.) break;
   float in_=smoothstep(17.,11.,length(p.xz)); float nz=vn3(p*.42+vec3(uTime*.10,-uTime*.03,uTime*.06));
#ifndef LITE
   nz=nz*.65+vn3(p*1.3-vec3(uTime*.16,0.,uTime*.1))*.35;
#endif
   float den=(.004+.021*in_*smoothstep(.28,.75,nz))*exp(-max(p.y,0.)*.10)*1.25;
   float sh=sunVis(p); vec3 q=p-uCorePos; float cd=dot(q,q); vec3 li=uSunCol*sh*ph+vec3(.050,.062,.085)+uCoreCol*uCore*(.16/(cd+.35)); float pr=distance(p.xz,uPulse.xy)-uPulse.w*17.; li+=uPulseCol*exp(-pr*pr*1.5)*exp(-uPulse.w*3.5)*exp(-p.y*.9)*5.*step(uPulse.w,3.);
   float e=exp(-den*dt*1.6); S+=T*li*(1.-e); T*=e; }
  gl_FragColor=vec4(S,T); }`, { ...base(), uSteps: { value: 20 } });
    this.pBlur = null;
    this.pAO = fsPass(`varying vec2 vUv; ${WPOS} uniform mat4 uProj,uView; uniform vec2 uPx; ${NOISE}
 void main(){ float d=texture2D(tDepth,vUv).r; if(d>=1.){gl_FragColor=vec4(1.);return;} vec3 p=wpos(vUv,d); vec3 a=wpos(vUv+vec2(uPx.x,0.),texture2D(tDepth,vUv+vec2(uPx.x,0.)).r)-p,a2=p-wpos(vUv-vec2(uPx.x,0.),texture2D(tDepth,vUv-vec2(uPx.x,0.)).r),b=wpos(vUv+vec2(0.,uPx.y),texture2D(tDepth,vUv+vec2(0.,uPx.y)).r)-p,b2=p-wpos(vUv-vec2(0.,uPx.y),texture2D(tDepth,vUv-vec2(0.,uPx.y)).r);
  a=dot(a,a)<dot(a2,a2)?a:a2; b=dot(b,b)<dot(b2,b2)?b:b2; vec3 n=normalize(cross(a,b)); float z=length(p-uCam); if(z>45.){gl_FragColor=vec4(1.);return;}
  float an=hash12(gl_FragCoord.xy)*6.283,o=0.; float R=.55; float rs=R*uProj[1][1]*.5/z; for(int i=0;i<9;i++){ float r=(float(i)+.5)/9.; float t=an+float(i)*2.39996; vec2 u=vUv+vec2(cos(t)*uPx.y/uPx.x*0.+cos(t)*uPx.x/uPx.y,sin(t))*min(rs,.18)*r; vec3 v=wpos(u,texture2D(tDepth,u).r)-p; float l2=dot(v,v); o+=max(0.,dot(v,n)-.012*z*.12-.01)/(l2+.02)*smoothstep(R*1.4,R*.3,sqrt(l2))*.42; }
  gl_FragColor=vec4(clamp(1.-o/9.*2.3,0.,1.)); }`, base());
    this.pComp = fsPass(`varying vec2 vUv; ${WPOS} ${NOISE} uniform sampler2D tCol,tVol,tAO,uSky; uniform vec2 uPx,uVPx; uniform vec3 uSunDir,uSunCol; uniform float uTime,uAO,uFrame,uSea,uSeaY,uDim;
 vec3 skyAt(vec3 d,float l){ return textureLod(uSky,vec2(atan(d.z,d.x)*.15915494+.5,asin(clamp(d.y,-1.,1.))*.31830989+.5),l).rgb; }
 float cn(vec2 p){
#ifdef LITE
  return vn2(p*.013+uTime*.004)*.6+vn2(p*.037+3.)*.3+.05;
#endif
  return fbm2(p*.011+uTime*.004+vec2(fbm2(p*.02-uTime*.006))*.9); }
 void main(){ float d=texture2D(tDepth,vUv).r; vec3 w=wpos(vUv,d),rd=w-uCam; float L=length(rd); rd/=L; vec3 c=max(texture2D(tCol,vUv).rgb,vec3(0.));
  if(uAO>0.){ float a=0.; for(int i=0;i<4;i++) a+=texture2D(tAO,vUv+(vec2(i&1,i>>1)*2.-1.)*uVPx*.75).r; c*=mix(1.,a*.25,uAO); }
  float mu=max(0.,dot(rd,uSunDir)); bool isSky=d>=1.;
  vec3 hz=skyAt(normalize(vec3(rd.x,.075,rd.z)),4.)*vec3(.80,.86,.98)+uSunCol*pow(mu,12.)*.035;
  if(!isSky){ float hf=exp(-max(0.,(w.y+uCam.y)*.5+20.)*.007); float t=1.-exp(-max(0.,L-22.)*vec3(.0021,.0026,.0034).g*hf*1.0); vec3 ex=exp(-max(0.,L-22.)*vec3(.0021,.0027,.0036)*hf*.95); c=c*ex+hz*(1.-ex); }
  if(uSea>.5&&uSea<1.5&&rd.y<-.0015){ // deniz: gök yansıması, güneş pırıltısı, kıyı köpüğü
   float t=(uSeaY-uCam.y)/rd.y; if(t<L||isSky){ vec2 q=uCam.xz+rd.xz*t; float fd=1./(1.+t*.012); vec2 e=vec2(.35,0.); 
#ifdef LITE
    #define WV(p) (vn2((p)*.16+uTime*vec2(.30,.12))*1.1+vn2((p)*.55-uTime*vec2(.28,.36))*.40)
#else
    #define WV(p) (vn2((p)*.16+uTime*vec2(.30,.12))*1.1+vn2((p)*.55-uTime*vec2(.28,.36))*.40+vn2((p)*1.9+uTime*vec2(.5,-.4))*.12)
#endif
    float h=WV(q); vec3 n=normalize(vec3((h-WV(q+e.xy))*1.5*fd,1.,(h-WV(q+e.yx))*1.5*fd)); vec3 r=reflect(rd,n); r.y=abs(r.y)+.02; float fr=.025+.975*pow(1.-max(0.,dot(n,-rd)),5.); vec3 sc=skyAt(normalize(r),2.5)*fr*1.05+vec3(.006,.022,.030)*(.7+h*.5)+uSunCol*pow(max(0.,dot(normalize(r),uSunDir)),240.)*2.2*fr;
    float th=isSky?99.:max(0.,L-t)*abs(rd.y); float fm=smoothstep(1.7,.0,th+vn2(q*.8+uTime*.3)*1.1)*(.35+.65*vn2(q*2.3-uTime*.5))+smoothstep(1.28,1.5,h)*.22*fd; sc=mix(sc,vec3(.42,.38,.36)*(.4+uSunCol.r*.08),clamp(fm,0.,.85)); float ff=1.-exp(-max(0.,t-20.)*.0032); c=mix(sc,hz,ff); } }
  // bulut denizi: derinliğe göre yumuşak kesişim
  if(uSea<.5&&rd.y<-.002){ float y0=uSeaY; float tp=(y0-uCam.y)/rd.y; if(tp>0.&&(tp<L||isSky)){ vec2 q=uCam.xz+rd.xz*tp; float n=cn(q); float y1=y0+(n-.5)*16.; float t1=(y1-uCam.y)/rd.y; if(t1>0.){ q=uCam.xz+rd.xz*t1; float n2=cn(q+uSunDir.xz*7.); float th=isSky?60.:max(0.,L-t1)*(.35+abs(rd.y)*2.2); float a=1.-exp(-th*.11); a*=smoothstep(0.,40.,t1);
     float li=clamp(.5+(n-n2)*3.6,0.,1.); vec3 cc=mix(vec3(.17,.19,.27),uSunCol*.155+vec3(.10,.09,.09),li)*(.75+.5*n); cc+=uSunCol*pow(mu,6.)*.09; float ff=1.-exp(-t1*.0030); cc=mix(cc,hz,ff); c=mix(c,cc,a); } } }
#ifdef NOVOL
  vec4 v=vec4(0.,0.,0.,1.);
#elif defined(LITE)
  vec4 v=(texture2D(tVol,vUv+uVPx*vec2(.6,.25))+texture2D(tVol,vUv+uVPx*vec2(-.25,.6))+texture2D(tVol,vUv-uVPx*vec2(.6,.25))+texture2D(tVol,vUv-uVPx*vec2(-.25,.6)))*.25;
#else
  vec4 v=vec4(0); float ws=0.; for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){ vec2 o=vec2(x,y); float k=(2.-abs(o.x))*(2.-abs(o.y)); v+=texture2D(tVol,vUv+o*uVPx*1.15)*k; ws+=k; } v/=ws;
#endif
  c=c*v.a+v.rgb;
  { float lu=dot(c,vec3(.3,.5,.2)); vec3 dk=mix(vec3(lu),c,.6)*vec3(.40,.45,.58); dk/=1.+dot(dk,vec3(.33))*.9; c=mix(c,dk,uDim); }
  gl_FragColor=vec4(min(c,vec3(60.)),1.); }`, { ...base(), uDim: this.uDim = { value: 0 }, tCol: { value: null }, tVol: { value: this.vol.texture }, tAO: { value: this.ao.texture }, uAO: { value: 1 }, uSea: { value: 0 }, uSeaY: { value: -21 }, uVPx: { value: new THREE.Vector2() } });
    this.pDown = fsPass(`varying vec2 vUv; uniform sampler2D t; uniform vec2 p; uniform float first; vec3 s(vec2 o){ vec3 c=texture2D(t,vUv+o*p).rgb; if(first>.5){ float l=max(c.r,max(c.g,c.b)); if(!(l>=0.&&l<1e4)) return vec3(0.); c*=max(0.,l-1.05)/(l+.6); c/=1.+l*.035; } return c; }
 void main(){ vec3 c=s(vec2(0))*.25+(s(vec2(-1,-1))+s(vec2(1,-1))+s(vec2(-1,1))+s(vec2(1,1)))*.125+(s(vec2(-2,0))+s(vec2(2,0))+s(vec2(0,-2))+s(vec2(0,2)))*.0625; gl_FragColor=vec4(c,1.); }`, { t: { value: null }, p: { value: new THREE.Vector2() }, first: { value: 0 } });
    this.pUp = fsPass(`varying vec2 vUv; uniform sampler2D t,b; uniform vec2 p; uniform float k; void main(){ vec3 c=vec3(0); for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++) c+=texture2D(t,vUv+vec2(x,y)*p).rgb*float((2-abs(x))*(2-abs(y))); gl_FragColor=vec4(texture2D(b,vUv).rgb+c/16.*k,1.); }`, { t: { value: null }, b: { value: null }, p: { value: new THREE.Vector2() }, k: { value: 1 } });
    this.pFinal = fsPass(`varying vec2 vUv; uniform sampler2D tCol,tBloom,tDist; uniform float uTime,uExp,uLf,uHurt,uFade,uDim; uniform vec3 uFlash; uniform vec2 uPx; ${NOISE}
 vec3 aces(vec3 c){ c=mat3(.59719,.07600,.02840,.35458,.90834,.13383,.04823,.01566,.83777)*c; vec3 a=c*(c+.0245786)-.000090537,b=c*(.983729*c+.4329510)+.238081; return clamp(mat3(1.60475,-.10208,-.00327,-.53108,1.10813,-.07276,-.07367,-.00605,1.07602)*(a/b),0.,1.); }
 void main(){ vec2 o=texture2D(tDist,vUv).xy; vec2 q=vUv-.5; float r2=dot(q,q); vec2 u=vUv+o; vec2 ca=o*.18+q*r2*.0035; vec3 c=vec3(texture2D(tCol,u+ca).r,texture2D(tCol,u).g,texture2D(tCol,u-ca).b); c+=texture2D(tBloom,u).rgb*.105;
  c=c*(1.+uFlash*.9)+uFlash*.025;  c*=uExp; c*=1.-r2*mix(.62-.30*min(1.,uLf),1.15,uDim); c=mix(c,vec3(c.r+.12*dot(c,vec3(.4)),c.gb*.55),uHurt*smoothstep(.10,.5,r2));
  c=aces(c); float l=dot(c,vec3(.2126,.7152,.0722)); c*=1.+uLf*exp(-l*7.)*(1.-.75*uDim); l=dot(c,vec3(.2126,.7152,.0722)); // koyu bölgeler açılır, ışıklı yerler yanmaz
  c=mix(vec3(l),c,1.10); c+=vec3(-.010,.004,.016)*(1.-smoothstep(0.,.35,l)); c*=mix(vec3(1.),vec3(1.025,1.,.965),smoothstep(.35,.9,l)); c=clamp(c,0.,1.); c=mix(c,c*c*(3.-2.*c),.16);
  c=mix(c*12.92,1.055*pow(max(c,1e-5),vec3(1./2.4))-.055,step(.0031308,c)); 
#ifndef LITE
 c+=(hash12(gl_FragCoord.xy+fract(uTime)*91.)-.5)*(.020-.008*l);
#endif
 gl_FragColor=vec4(c*uFade,l); }`, { tCol: { value: null }, tBloom: { value: null }, tDist: { value: this.dist.texture }, uTime: G.uTime, uExp: { value: 1.12 }, uLf: { value: .8 }, uHurt: { value: 0 }, uDim: this.uDim, uFlash: { value: new THREE.Vector3() }, uFade: { value: 1 }, uPx: this.cam.uPx });
    this.pFxaa = fsPass(`varying vec2 vUv; uniform sampler2D t; uniform vec2 uPx; float L(vec3 c){return dot(c,vec3(.299,.587,.114));}
 void main(){ vec3 m=texture2D(t,vUv).rgb; float a=L(texture2D(t,vUv+vec2(-1,-1)*uPx).rgb),b=L(texture2D(t,vUv+vec2(1,-1)*uPx).rgb),c=L(texture2D(t,vUv+vec2(-1,1)*uPx).rgb),d=L(texture2D(t,vUv+vec2(1,1)*uPx).rgb),e=L(m); float mn=min(e,min(min(a,b),min(c,d))),mx=max(e,max(max(a,b),max(c,d))); if(mx-mn<max(.03,mx*.10)){gl_FragColor=vec4(m,1.);return;}
  vec2 r=vec2(-((a+b)-(c+d)),(a+c)-(b+d)); float q=max((a+b+c+d)*.03125,.0078); r=clamp(r/(min(abs(r.x),abs(r.y))+q),-8.,8.)*uPx; vec3 A=.5*(texture2D(t,vUv-r/6.).rgb+texture2D(t,vUv+r/6.).rgb),B=A*.5+.25*(texture2D(t,vUv-r*.5).rgb+texture2D(t,vUv+r*.5).rgb); float l=L(B); gl_FragColor=vec4(l<mn||l>mx?A:B,1.); }`, { t: { value: this.ldr.texture }, uPx: this.cam.uPx });
    // zamansal yükseltme: her kare alt piksel kaydırılıp düşük çözünürlükte çizilir, geçmiş kareler dünya konumuna göre hizalanıp büyük çözünürlükte biriktirilir
    this.hist = [0, 1].map(() => new THREE.WebGLRenderTarget(4, 4, { type: THREE.UnsignedByteType, depthBuffer: false })); this.hi = 0; this.ph = 0; this.prev = new THREE.Matrix4(); this.vp = new THREE.Matrix4(); this.reset = 1; this.heroNow = new THREE.Vector4(0, -99, 0, 0);
    this.pTaa = fsPass(`varying vec2 vUv; uniform sampler2D tCur,tHist,tDepth; uniform mat4 uInvVP,uPrev; uniform vec2 uJ,uIn,uOut; uniform vec4 uH0,uH1; uniform float uReset,uFrame; ${NOISE}
 vec3 T(ivec2 p){ return texelFetch(tCur,clamp(p,ivec2(0),ivec2(uIn)-1),0).rgb; }
 vec3 cr(vec2 uv){ vec2 s=uv*uOut,c=floor(s-.5)+.5,f=s-c; vec2 w0=f*(-.5+f*(1.-.5*f)),w1=1.+f*f*(-2.5+1.5*f),w2=f*(.5+f*(2.-1.5*f)),w3=f*f*(-.5+.5*f); vec2 w12=w1+w2,a=(c-1.)/uOut,b=(c+w2/w12)/uOut,d=(c+2.)/uOut;   // Catmull-Rom: birikimde bulanıklaşmaz
  float k0=w12.x*w0.y,k1=w0.x*w12.y,k2=w12.x*w12.y,k3=w3.x*w12.y,k4=w12.x*w3.y; return max(vec3(0.),(texture2D(tHist,vec2(b.x,a.y)).rgb*k0+texture2D(tHist,vec2(a.x,b.y)).rgb*k1+texture2D(tHist,b).rgb*k2+texture2D(tHist,vec2(d.x,b.y)).rgb*k3+texture2D(tHist,vec2(b.x,d.y)).rgb*k4)/(k0+k1+k2+k3+k4)); }
 void main(){ vec2 u=vUv+uJ,g=u*uIn-.5,b=floor(g+.5),f=g-b; ivec2 i=ivec2(b); vec3 c0=T(i),c1=T(i+ivec2(1,0)),c2=T(i-ivec2(1,0)),c3=T(i+ivec2(0,1)),c4=T(i-ivec2(0,1));
  float s=uOut.x/uIn.x; vec3 K=vec3(1.9); 
  #define W(o) exp(-dot(o-f,o-f)*1.45)
  float w0=W(vec2(0.)),w1=W(vec2(1.,0.)),w2=W(vec2(-1.,0.)),w3=W(vec2(0.,1.)),w4=W(vec2(0.,-1.)); vec3 cur=(c0*w0+c1*w1+c2*w2+c3*w3+c4*w4)/(w0+w1+w2+w3+w4);
  vec3 mn=min(c0,min(min(c1,c2),min(c3,c4))),mx=max(c0,max(max(c1,c2),max(c3,c4))); { vec3 e=(mx-mn)*.18; mn-=e; mx+=e; } vec3 av=(c0*2.+c1+c2+c3+c4)/6.,soft=av;
  vec2 px=1./uIn; float d=min(texture2D(tDepth,u+px*.7).r,texture2D(tDepth,u-px*.7).r);
  vec4 q=uInvVP*vec4(u*2.-1.,d*2.-1.,1.); vec3 w=q.xyz/q.w; vec2 r=w.xz-uH1.xz; float dy=w.y-uH1.y;
  float hm=0.; if(d<1.&&dot(r,r)<.95&&dy>-1.05&&dy<1.45){ float a=uH1.w-uH0.w,ca=cos(a),sa=sin(a); float in1=smoothstep(-1.0,-.93,dy); vec3 h=vec3(uH0.x+r.x*ca-r.y*sa,uH0.y+dy,uH0.z+r.x*sa+r.y*ca); w=mix(w,h,in1); hm=in1; }   // savaşçı kendi hareketiyle hizalanır
  vec4 v=uPrev*vec4(w,1.); vec2 h=v.xy/v.w*.5+.5; vec2 mv=(vUv-h)*uOut; float sp=length(mv); float a=mix(.045,.24,exp(-dot(f,f)*s*s*1.6)); a=mix(a,max(a,.11),smoothstep(.5,14.,sp)); if(v.w<=0.||h.x<0.||h.y<0.||h.x>1.||h.y>1.||uReset>.5) a=1.;
  vec3 o=soft; if(a<1.){ vec3 H=cr(h); vec3 lo=min(mn,cur),hi=max(mx,cur);
   vec3 dl=H-cur,ad=max(abs(dl),vec3(1e-4)); vec3 tt=mix((lo-cur),(hi-cur),step(vec3(0.),dl))/(sign(dl)*ad+vec3(1e-6)*step(ad,vec3(1e-6))); float k=clamp(min(tt.x,min(tt.y,tt.z)),0.,1.); vec3 cl=cur+dl*k; float dv=dot(abs(H-cl),vec3(1.)); float dg=max(smoothstep(.06,.42,dv),hm*.75*smoothstep(.06,.30,dot(mx-mn,vec3(.6)))*smoothstep(.02,.10,dv)); if(dg>.02){ vec2 hp=.5/uIn; soft=(texture2D(tCur,u+hp).rgb+texture2D(tCur,u-hp).rgb+texture2D(tCur,u+vec2(hp.x,-hp.y)).rgb+texture2D(tCur,u+vec2(-hp.x,hp.y)).rgb)*.25; } a=mix(a,max(a,.40),dg); o=mix(cl,mix(cur,soft,max(dg,smoothstep(3.,16.,sp)*.6)),a); }
  o+=(hash12(gl_FragCoord.xy+uFrame*17.3)-.5)/255.; gl_FragColor=vec4(o,1.); }`, { tCur: { value: this.ldr.texture }, tHist: { value: null }, tDepth: this.cam.tDepth, uInvVP: this.cam.uInvVP, uPrev: { value: new THREE.Matrix4() }, uJ: { value: new THREE.Vector2() }, uIn: { value: new THREE.Vector2(1, 1) }, uOut: { value: new THREE.Vector2(1, 1) }, uH0: { value: new THREE.Vector4() }, uH1: { value: new THREE.Vector4() }, uReset: { value: 1 }, uFrame: this.cam.uFrame });
    this.pSharp = fsPass(`varying vec2 vUv; uniform sampler2D t; uniform vec2 uPo; uniform float uTime,uK; ${NOISE}
 void main(){ vec3 e=texture2D(t,vUv).rgb,b=texture2D(t,vUv-vec2(0.,uPo.y)).rgb,d=texture2D(t,vUv-vec2(uPo.x,0.)).rgb,f=texture2D(t,vUv+vec2(uPo.x,0.)).rgb,h=texture2D(t,vUv+vec2(0.,uPo.y)).rgb; vec3 mn=min(min(b,d),min(f,h)),mx=max(max(b,d),max(f,h)); vec3 l=-min(mn,1.-mx)/(4.*max(mx,vec3(.02))); vec3 l2=max(-mn/(4.*max(mx,vec3(.02))),(1.-mx)/(4.*mn-4.-1e-3)); float lo=clamp(max(max(l2.r,l2.g),l2.b),-.1875,0.)*uK; vec3 c=(e+(b+d+f+h)*lo)/(1.+4.*lo); float lu=dot(c,vec3(.3,.6,.1)); c+=(hash12(gl_FragCoord.xy+fract(uTime)*91.)-.5)*(.016-.008*lu); gl_FragColor=vec4(c,1.); }`, { t: { value: null }, uPo: { value: new THREE.Vector2() }, uTime: G.uTime, uK: { value: .6 } });
  }
  resize(w, h, q, ow = w, oh = h) {
    if (!this.main || this.taa !== !!q.taa || this.ow !== ow || this.oh !== oh || this.q?.lite !== q.lite) this.reset = 1; /* iç çözünürlük değişince birikmiş görüntü korunur */ this.taa = !!q.taa; this.ow = ow; this.oh = oh; this.w = w; this.h = h; this.hist.forEach(t => t.setSize(this.taa ? ow : 4, this.taa ? oh : 4)); this.pTaa.u.uIn.value.set(w, h); this.pTaa.u.uOut.value.set(ow, oh); this.pSharp.u.uPo.value.set(1 / ow, 1 / oh); this.phN = Math.min(32, Math.max(8, Math.ceil(8 * (ow / w) ** 2)));
    this.q = q; const s = (t, k) => t.setSize(Math.max(2, w / k | 0), Math.max(2, h / k | 0));
    if (this.main) { this.main.depthTexture.dispose(); this.main.dispose(); }
    this.main = new THREE.WebGLRenderTarget(w, h, { type: HF, samples: q.msaa, ...(this.small ? SMALL : {}), depthTexture: new THREE.DepthTexture(w, h, THREE.UnsignedIntType) });
    s(this.comp, 1); s(this.ldr, 1); s(this.vol, q.volDiv); s(this.ao, 2); s(this.dist, 2); let k = q.lite ? 4 : 2; this.nb = q.bloom; for (let i = 0; i < 6; i++) { s(this.bl[i], k); if (i < 5) s(this.up[i], k); k *= 2; }
    this.cam.uPx.value.set(1 / w, 1 / h); G.uRes.value.set(w, h); this.pVol.u.uSteps.value = q.steps; this.pComp.u.uVPx.value.set(q.volDiv / w, q.volDiv / h); this.pComp.u.uAO.value = q.ao ? .85 : 0;
  }
  setCamera(c) { const u = this.cam; u.uInvVP.value.multiplyMatrices(c.projectionMatrix, c.matrixWorldInverse).invert(); u.uCam.value.setFromMatrixPosition(c.matrixWorld); u.tDepth.value = this.main.depthTexture; u.uProj.value.copy(c.projectionMatrix); u.uFrame.value = (u.uFrame.value + 1) % 64; }
  render(scene, camera, vfx, distScene, doDist = true) {
    const r = this.r, PM = camera.projectionMatrix; let j8, j9; if (this.taa) { const hal = (i, b) => { let f = 1, x = 0; while (i > 0) { f /= b; x += f * (i % b); i = i / b | 0; } return x; }; this.ph = (this.ph + 1) % this.phN; const jx = hal(this.ph + 1, 2) - .5, jy = hal(this.ph + 1, 3) - .5; this.vp.multiplyMatrices(PM, camera.matrixWorldInverse); j8 = PM.elements[8]; j9 = PM.elements[9]; PM.elements[8] += 2 * jx / this.w; PM.elements[9] += 2 * jy / this.h; camera.projectionMatrixInverse.copy(PM).invert(); this.pTaa.u.uJ.value.set(-jx / this.w, -jy / this.h); }
    r.setRenderTarget(this.main); r.clear(); r.render(scene, camera); this.setCamera(camera);
    if (this.q.ao) this.pAO.render(r, this.ao);
    if (!this.noVol) this.pVol.render(r, this.vol); this.pComp.u.tCol.value = this.main.texture; this.pComp.render(r, this.comp);
    r.setRenderTarget(this.comp); r.render(vfx, camera);
    r.setClearColor(0, 0); if (doDist) { r.setRenderTarget(this.dist); r.clear(); r.render(distScene, camera); } this.pFinal.u.tDist.value = doDist ? this.dist.texture : this.black;
    let src = this.comp; const n = this.nb; for (let i = 0; i < n; i++) { this.pDown.u.t.value = src.texture; this.pDown.u.p.value.set(1 / src.width, 1 / src.height); this.pDown.u.first.value = i ? 0 : 1; this.pDown.render(r, this.bl[i]); src = this.bl[i]; }
    for (let i = n - 2; i >= 0; i--) { this.pUp.u.t.value = src.texture; this.pUp.u.b.value = this.bl[i].texture; this.pUp.u.p.value.set(1 / src.width, 1 / src.height); this.pUp.u.k.value = .92; this.pUp.render(r, this.up[i]); src = this.up[i]; }
    this.pFinal.u.tCol.value = this.comp.texture; this.pFinal.u.tBloom.value = n ? src.texture : this.black; this.pFinal.render(r, this.q.fxaa || this.taa ? this.ldr : null);
    if (this.taa) { PM.elements[8] = j8; PM.elements[9] = j9; camera.projectionMatrixInverse.copy(PM).invert(); const u = this.pTaa.u, A = this.hist[this.hi], B = this.hist[this.hi ^= 1]; u.tHist.value = A.texture; u.uPrev.value.copy(this.prev); u.uH0.value.copy(u.uH1.value); u.uH1.value.copy(this.heroNow); let dy = u.uH1.value.w - u.uH0.value.w; dy = Math.atan2(Math.sin(dy), Math.cos(dy)); u.uH0.value.w = u.uH1.value.w - dy; u.uReset.value = this.reset; this.reset = 0; this.pTaa.render(r, B); this.prev.copy(this.vp); this.pSharp.u.t.value = B.texture; this.pSharp.render(r, null); }
    else if (this.q.fxaa) this.pFxaa.render(r, null);
  }
}
