import {open} from './browser.mjs'; const {p,close}=await open('index.html?test&q=0',412,915); await p.waitForFunction('window.__ready',null,{timeout:60000});
console.log(await p.evaluate(`(()=>{const D=dbg,g=D.game,R=D.renderer,gl=R.getContext(),P=D.post;document.getElementById('start').onclick();for(let i=0;i<150;i++)D.step(1/60);D.draw();const px=new Float32Array(4);
const t=()=>{const a=[];for(let i=0;i<7;i++){const s=performance.now();R.setRenderTarget(P.main);R.clear();R.render(D.scene,D.cam);gl.finish();gl.readPixels(0,0,1,1,gl.RGBA,gl.FLOAT,px);a.push(performance.now()-s)}a.sort((x,y)=>x-y);return a[3].toFixed(0)};
const o=[];o.push('tam '+t());P.main.setSize(20,45);o.push('20x45 '+t());P.main.setSize(403,894);const L=[];D.scene.traverse(m=>{if(m.isMesh&&/^(stone|tile|relief|terrain)/.test(m.name||m.parent.name))L.push(m)});
for(const m of L){const n=(m.geometry.index.count/3);m.visible=false;o.push((m.name||m.parent.name)+' '+n+' üçgen, kapalı: '+t());m.visible=true}
const mt=new D.THREE.MeshBasicMaterial();const sv=L.map(m=>m.material);L.forEach(m=>m.material=mt);o.push('düz renk '+t());return o.join('\\n')})()`)); await close();
