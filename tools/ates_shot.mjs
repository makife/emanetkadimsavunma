// düşman ateşi, süper güçler ve uçan ödül kareleri
import {open} from './browser.mjs'; const {p,close}=await open('index.html?test&tel&q=1',412,860); const D='/home/claude/game/shots/'; try{ await p.waitForFunction('window.__ready');
await p.evaluate(async()=>{const D=dbg,S=D.S;D.ST.openAll();S.sel.c=3;S.sel.w=0;await D.play(6,0);while(document.body.dataset.s!=='play'||document.body.classList.contains('veil'))await new Promise(r=>setTimeout(r,100)); window.F_=(await import('./src/game.js')).FOES; const g=D.game; g.left=1;g.spawnT=1e9;g.pool.forEach(e=>e.on=false);g.alive=0;g.wave=9;g.bossDue=false; window.koy=(i,x,z,o={})=>{const e=g.spawn(F_[i]);e.p.set(x,F_[i].y,z);e.born=3;Object.assign(e,o);return e}; window.kare=n=>{for(let i=0;i<n;i++)D.step(1/60);D.draw();D.draw()}; });
let k=0; const sh=async()=>p.screenshot({path:D+`at${k++}.jpg`,type:'jpeg',quality:85});
await p.evaluate(()=>{const g=dbg.game;g.yaw=0;[[0,-3,-1],[1,0,-2],[2,3,-1],[3,-1.5,-4],[4,2,-4]].forEach(([i,x,z])=>{const e=koy(i,x,z);e.hp=99;e.chg={t:0,d:.8}});g.ates.t=99;kare(40)}); await sh(); await p.evaluate('kare(24)'); await sh();
await p.evaluate(()=>{const g=dbg.game;g.pool.forEach(e=>{e.on=false});g.alive=0;g.ates.temiz();const b=koy(5,5,2);b.hp=b.hm=400;g.boss=b;g.ui.boss(1);window.guc=(i,n)=>{g.ates.temiz();g.ates.can=100;b.p.set(4.6,2.6,1.6);b.hp=400;g.level=9;g.ates.sira=i;g.ates.spT=0;g.pos.set(0,g.pos.y,7.5);g.vel.set(0,0,0);g.yaw=-.5;kare(n)}});
for(const [i,n,m] of [[0,66,28],[1,75,40],[2,58,34],[3,66,24],[4,60,60]]){ await p.evaluate(([i,n])=>guc(i,n),[i,n]); await sh(); await p.evaluate(m=>kare(m),m); await sh(); }
await p.evaluate(()=>{const g=dbg.game;g.ates.temiz();g.ates.dok=0;g.ates.can=5;g.ates.vur(20,null,1);kare(50)}); await sh();
console.log(await p.evaluate('JSON.stringify([dbg.game.ates.yer,dbg.game.ates.can,dbg.game.hp])'));
}catch(e){console.log('ERR',e.message.slice(0,600))} await close();
