// hangi mekânda atlı oyun için halka yol var: node tools/halka.mjs
import {open} from './browser.mjs'; const {p,close}=await open('index.html?test&tel&q=0',640,360,1); p.setDefaultTimeout(200000); p.on('pageerror',e=>console.log('PE',e.message)); await p.waitForFunction('window.__ready'); await p.evaluate(()=>dbg.ST.openAll()); const N=process.argv[2]?process.argv[2].split(',').map(Number):[...Array(41).keys()];
for(const i of N) console.log(i,JSON.stringify(await p.evaluate(async i=>{dbg.S.sel.p=i;await dbg.go(i);dbg.game.L=dbg.PLACES[i];const {TUR}=await import('./src/turler.js');const g=dbg.game,h=TUR.at.uygun(g,1);const q=[];if(h)for(let a=0;a<6.28;a+=.785)q.push(+h(a).toFixed(1));return [g.L.name,g.L.bound,g.L.near,h?q:window.__hk]},i)));
await close();process.exit(0);
