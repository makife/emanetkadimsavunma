import numpy as np,cv2,json,os,re
d=np.load('work/lm.npz'); A=(d['a']+d['b'])*np.pi; B=d['c'].mean(-1,keepdims=True)*np.pi
print('A pct',[np.percentile(A.max(-1),p) for p in(50,90,99,99.9)],'B',[np.percentile(B,p) for p in(50,90,99,99.9)],'dolu',(A.max(-1)>0).mean())
def den(x):
    y=np.log1p(np.minimum(x,60).astype(np.float32)*4); y=y if y.shape[-1]==3 else np.repeat(y,3,-1)
    for _ in range(2): y=cv2.bilateralFilter(y,7,.16,2.2)
    return np.expm1(y)/4
A=den(A);B=den(B)[...,:1]; B/=np.percentile(B,99.5); ma=float(np.percentile(A,99.9)); m={'a':ma,'b':1.0*2.6}
enc=lambda x:(np.sqrt(np.clip(x,0,1))*255+np.random.random(x.shape)-.5).clip(0,255).astype(np.uint8)
cv2.imwrite('assets/lm_a.webp',enc(A/ma)[::-1,:,::-1],[cv2.IMWRITE_WEBP_QUALITY,93]); b=cv2.resize(enc(B)[::-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA); cv2.imwrite('assets/lm_b.webp',np.repeat(b[...,None] if b.ndim==2 else b,3,-1),[cv2.IMWRITE_WEBP_QUALITY,90])
p=np.load('work/plants.npz'); open('assets/plants.bin','wb').write(p['ivy'].astype('<f4').tobytes()+p['grass'].astype('<f4').tobytes()); m|={'ivy':len(p['ivy']),'grass':len(p['grass'])}; json.dump(m,open('assets/meta.json','w')); print(m)
sz={f:os.path.getsize('assets/'+f) for f in sorted(os.listdir('assets'))}; h=open('index.html').read(); h=re.sub(r'ASSET_BYTES=\{.*?\}<','ASSET_BYTES='+json.dumps(sz,separators=(',',':'))+'<',h); open('index.html','w').write(h); print(sum(sz.values())/1e6,'MB')
cv2.imwrite('shots/lm.jpg',cv2.resize(enc(A/ma)[::-1,:,::-1],(1000,1000)))
