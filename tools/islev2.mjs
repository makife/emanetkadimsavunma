import {open} from './browser.mjs'; const {p,close}=await open('index.html?test&q=0',412,915); p.on('pageerror',e=>console.log('PE',e.message)); await p.waitForFunction('window.__ready');
console.log(await p.evaluate(async()=>{const D=dbg,g=D.game,S=D.S,W=ms=>new Promise(r=>setTimeout(r,ms)),O=[],V=D.THREE.Vector3; D.ST.openAll(); await D.play(0,0); while(document.body.classList.contains('veil')||g.mode!=='play')await W(100);
 const run=(n,f)=>{for(let i=0;i<n;i++){g.alive=1;g.left=1;g.spawnT=99;D.step(1/60);f?.(i)}};const cl=()=>{g.pool.forEach(e=>e.on=false);g.pend=[];g.wl=1;g.bn=1;g.arr.forEach(a=>a.on=false);g.pos.set(-7,0,8);g.vel.set(0,0,0);g.att=null;g.combo=0;g.comboT=0;g.hp=100;g.stop=0};
 const line=()=>{cl();const E=[];for(let i=0;i<8;i++){const e=g.spawn(undefined,new V(-4.6+i*1.2,1.35,8));e.hp=1e4;e.sp=0;E.push(e)}g.attack();run(110,()=>E.forEach((e,i)=>{e.p.set(-4.6+i*1.2,1.35,8);e.v.set(0,0,0)}));return E.filter(e=>e.hp<1e4).length};
 const lock=()=>{let m=0;for(let z=10;z<30;z++){cl();const e=g.spawn(undefined,new V(-7+z,1.35,8));e.sp=0;g.attack();if(g.att.tg)m=z}return m};
 for(const w of [12,18,20,23,14]){S.sel.w=w;await D.wear();g.up.reach=0;const a=[line(),lock()];g.up.reach=.45;const b=[line(),lock()];g.up.reach=0;O.push(D.ARMS[w].n+' delinen/kilit '+a+' → '+b)}
 for(const l of[1,5]){S.w[0]=l;S.sel.w=0;await D.wear();cl();g.attack();O.push('kılıç kademe '+l+' savuruş sn '+g.att.d.toFixed(3))}S.w[0]=1;
 S.sel.w=6;for(const c of[0,20]){S.sel.c=c;await D.wear();cl();const e=g.pool[0];e.on=true;const T={hp:1e4};const F=[...Array(1)];let ds=0;e.f={...(g.pick()),hp:4};e.hp=1e4;Math.r=Math.random;Math.random=()=>.99;g.hitA(e,new V(0,0,1));Math.random=Math.r;O.push(D.CHARS[c].n+' zırhlıya '+(1e4-e.hp).toFixed(2))}
 return O.join('\n')})); await close();
