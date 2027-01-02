// stüdyo girişi: node tools/studyo.mjs → shots/k/st_*.jpg
import {open} from './browser.mjs'; const {p,close}=await open('tools/at_gor.html',844,390,1.5); p.setDefaultTimeout(60000); await p.route('**/src/main.js*',r=>r.fulfill({body:'',contentType:'text/javascript'})); const u=p.url().replace('tools/at_gor.html','index.html?test&tel&q=0'); await p.goto(u); await p.waitForSelector('#stu .ya',{state:'attached'});
for(const t of [600,1500,2300,3050,4800]){ await p.evaluate(t=>{for(const a of document.getAnimations()){a.pause();a.currentTime=t}},t); await p.waitForTimeout(150); await p.screenshot({path:`/home/claude/game/shots/k/st_${t}.jpg`,type:'jpeg',quality:88}); }
await close(); process.exit(0);
