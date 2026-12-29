// 30 mekânın oyun içi aydınlığı: node tools/isik.mjs <etiket> [q]
import {open} from './browser.mjs'; import fs from 'fs'; const [et,q='1',L]=process.argv.slice(2); const {p,close}=await open('index.html?test&tel&q='+q,412,732); const out=[]; fs.mkdirSync('/tmp/isik_'+et,{recursive:true});
await p.waitForFunction('window.__ready'); await p.addStyleTag({content:'.ui,#veil,#toast{display:none!important}'});
for(const i of (L?L.split(',').map(Number):[...Array(30).keys()])){ await p.evaluate(async i=>{const D=dbg,S=D.S;D.ST.openAll();S.sel.c=(i*7)%24;S.sel.w=0;await D.play(i,0);while(document.body.dataset.s!=='play'||document.body.classList.contains('veil'))await new Promise(r=>setTimeout(r,100));D.game.pool.forEach(e=>e.on=false);for(let k=0;k<8;k++){D.step(1/60);D.draw()}},i);
 const b=await p.screenshot({path:`/tmp/isik_${et}/${i}.jpg`,type:'jpeg',quality:88}); out.push(i);} await close();
