import {open} from './browser.mjs';
const {p,close}=await open('index.html?test&q=0',412,915);
p.on('console',m=>m.type()=='error'&&!/ERR_|Failed to load/.test(m.text())&&console.log('CE',m.text().slice(0,300))); p.on('pageerror',e=>console.log('PE',e.message));
try{ await p.waitForFunction('window.__ready');
for(let pl=0;pl<6;pl++) console.log(await p.evaluate(async pl=>{const D=dbg,g=D.game; g.reset(); document.body.dataset.s='play'; await D.go(pl,()=>{g.enter(D.PLACES[pl]);}); const o={pl,nan:0,maxr:0,stuck:0,arr:0}; let lastW=0,log=[]; const ks=['sok','alev','yildirim','ayaz']; const aim=(x,z,on)=>{const l=Math.hypot(x,z)||1,c=Math.cos(g.yaw),s=Math.sin(g.yaw);g.in.x=on?(x*c-z*s)/l:0;g.in.y=on?(-x*s-z*c)/l:0};let far=0,stk={};
 for(let f=0;f<60*180;f++){ // hile: emanet canı düşmesin ama kayıp say
  if(g.mode!=='play')break; if(g.hp<30){o.lost=(o.lost||0)+1;g.hp=100}
  const e=g.nearest(40)||g.pool.find(e=>e.on); const I=g.in; if(e){const dx=e.p.x-g.pos.x,dz=e.p.z-g.pos.z,d=Math.hypot(dx,dz); aim(dx,dz,d>1.9); if(d<3.4&&f%6===0) I.atk=1; if(f%200===0) I.jump=1;} else aim(0,0,false);
  if(f%240===0&&g.en>30) g.in.pow=ks[(f/240|0)%4];
  D.step(1/60); if(!isFinite(g.pos.x+g.pos.y+g.cam.position.x)){o.nan=f;break}
  for(const e of g.pool) if(e.on){ const k=g.pool.indexOf(e); const r=Math.hypot(e.p.x,e.p.z); const s=stk[k]; if(!s||s.b>e.born||s.r-r>.5) stk[k]={r,t:f,b:e.born}; else {s.b=e.born; if(f-s.t>60*14){o.stuck++; (o.sp||=[]).push([e.f.n,e.p.x.toFixed(1),e.p.y.toFixed(1),e.p.z.toFixed(1)]); s.t=f;}} }
  if(g.wave!==lastW){lastW=g.wave;log.push([g.wl,+(f/60).toFixed(0)])}
 } o.log=log.join(' | '); o.mode=g.mode; o.score=g.score; o.pos=g.pos.toArray().map(x=>+x.toFixed(2)); o.sp=(o.sp||[]).slice(0,5); return JSON.stringify(o)},pl)); }catch(e){console.log('ERR',e.message.slice(0,500))} await close();
