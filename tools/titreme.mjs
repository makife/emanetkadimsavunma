// kırpışma ölçümü: kamera sabitken art arda karelerde piksel oynaması. node tools/titreme.mjs etiket mekânlar [q]
import {open} from './browser.mjs'; import fs from 'fs'; import {execSync} from 'child_process'; const [et,L='0,3,4,9,14,27',q='1',yur='0']=process.argv.slice(2); const {p,close}=await open('index.html?test&tel&q='+q,412,732,2); await p.waitForFunction('window.__ready'); await p.addStyleTag({content:'.ui,#veil,#toast{display:none!important}'}); fs.mkdirSync('/tmp/tt',{recursive:true});
for(const pl of L.split(',').map(Number)){ await p.evaluate(async pl=>{const D=dbg,S=D.S;D.ST.openAll();await D.play(pl,0);while(document.body.dataset.s!=='play'||document.body.classList.contains('veil'))await new Promise(r=>setTimeout(r,100));const g=D.game;g.pool.forEach(e=>e.on=false);g.left=1;g.spawnT=1e9;for(let i=0;i<30;i++)D.step(1/60);D.fx.scene.visible=false;D.scene.traverse(o=>{if(o.isSkinnedMesh)o.geometry.setDrawRange(0,0)});g.free=1;const P=g.pos;D.cam.fov=70;D.cam.updateProjectionMatrix();window.kam=k=>{D.cam.position.set(P.x+.9,P.y+1.9,P.z+2.6-k);D.cam.lookAt(P.x-.3,P.y-.1,P.z-3.2-k)};kam(0);for(let i=0;i<16;i++)D.draw()},pl);
 const n=10; for(let i=0;i<n;i++){ const b=await p.evaluate(([i,yur])=>{if(yur)kam(i*.0);dbg.draw();return document.getElementById('gl').toDataURL('image/png').split(',')[1]},[i,+yur]); fs.writeFileSync(`/tmp/tt/${et}_${pl}_${i}.png`,Buffer.from(b,'base64')); } }
await close(); console.log(execSync(`python3 - <<'P'
import cv2,numpy as np
T=[]
for pl in [${L}]:
    I=np.stack([cv2.imread(f'/tmp/tt/${et}_{pl}_{i}.png').astype(np.float32) for i in range(10)]); s=I.max(0).max(2)-I.min(0).min(2) if 0 else (I.max(0)-I.min(0)).max(2); h=s.shape[0]; g=s[int(h*.45):]
    print(pl,'ortalama oynama %.2f'%g.mean(),' belirgin kırpışan piksel %%%.2f'%((g>28).mean()*100)); a=I[0].astype(np.uint8); m=cv2.applyColorMap(np.clip(s*4,0,255).astype(np.uint8),cv2.COLORMAP_INFERNO); T.append(np.vstack([cv2.resize(a,(300,533)),cv2.resize(m,(300,533))]))
cv2.imwrite('shots/titreme_${et}.jpg',np.hstack(T))
P`).toString());
