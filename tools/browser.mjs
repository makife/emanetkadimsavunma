import {chromium} from 'playwright-core'; import http from 'http'; import fs from 'fs'; import path from 'path';
const root=process.env.ROOT||'/home/claude/game'; const T={html:'text/html',js:'text/javascript',mjs:'text/javascript',jpg:'image/jpeg',webp:'image/webp',png:'image/png'};
export async function open(url,w=1280,h=720,dpr=1){
  const srv=http.createServer((q,s)=>{const p=path.join(root,decodeURIComponent(q.url.split('?')[0]));fs.readFile(p,(e,d)=>{if(e){s.writeHead(404);return s.end()}s.writeHead(200,{'content-type':T[p.split('.').pop()]||'application/octet-stream'});s.end(d)})}).listen(0);
  const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--use-gl=angle','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-sandbox']});
  const c=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:dpr,hasTouch:w<600,isMobile:w<600}); const p=await c.newPage(); p.setDefaultTimeout(400000);
  await p.route('https://cdn.jsdelivr.net/npm/three@0.170.0/**',r=>{const f=root+'/node_modules/three/'+r.request().url().split('three@0.170.0/')[1];r.fulfill({body:fs.readFileSync(f),contentType:'text/javascript',headers:{'access-control-allow-origin':'*'}})});
  p.on('console',m=>{if(['error','warning'].includes(m.type())&&!/GPU stall|favicon|fonts.g/.test(m.text()))console.log('['+m.type()+']',m.text().slice(0,1500))}); p.on('pageerror',e=>console.log('PAGEERR',e.stack.slice(0,800)));
  if(/\?test/.test(url)&&!/ktx=/.test(url)) url+='&ktx=ham'; /* yazılım çizici ASTC'yi her okumada çözer: sınamada ham */ await p.goto(`http://127.0.0.1:${srv.address().port}/${url}`); return {p,close:async()=>{await b.close();srv.close()}};
}
