from doku_kit import *
K=Kat(['a','b','c','d','y'],sar=False); K.kw=.0025; M=[lambda:penc(K,'a',6,'b','c'),lambda:lale(K,'a','c'),lambda:karanfil(K,'a','c','y'),lambda:hatayi(K,'a','b','c','y'),lambda:saz(K,'y','c'),lambda:rumi(K,'b','c'),lambda:helezon(K,0,0,.5,'d','c',1,0,1.5,.03,6),lambda:helezon(K,0,0,.5,'y','c',-1,0,1.4,.025,6,lambda:hatayi(K,'a','b','c','y'),saz,.36)]
for i,f in enumerate(M):
    with K.ic(.14+.24*(i%4),.28+.5*(i//4)+(.1 if i in(4,5) else 0),.23): f()
c=np.ones((N,N,3),np.float32)*C(.92,.90,.84)
for k,v in dict(a=(.65,.05,.04),b=(.08,.16,.50),c=(.93,.85,.62),d=(.75,.52,.15),y=(.05,.42,.35),k=(.03,.03,.10)).items(): c=mix(c,C(*v),K.m_(k))
cv2.imwrite('shots/motif.png',(c[...,::-1]*255).astype(np.uint8)[::2,::2])
