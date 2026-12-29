# 1.7 dokuları: kum/tüf, kitap sırtları, ve kahraman için çuha çizgili kumaş, siyah deri
src=open('tools/textures.py').read(); src=src[:src.index('# --- ortak')].replace('N=1024','N=512'); exec(src)
b=spec(1.7,1,20,s=301); rp=np.sin((Y*14+.9*spec(1.8,1,8,s=302)*.35+b*.25)*2*np.pi); f=spec(.4,60,250,s=303)
c=mix(C(.62,.44,.25),C(.50,.335,.18),ss(-1.3,1.4,b+.35*rp)); c*=(1+.05*f)[...,None]; save('sand',c,.0035*rp*.6+.002*b+.0004*f,.93+0*b,0.,1.,3.)
# kitaplar: 1 m'de 3 raf, sırtlar
r_=np.random.default_rng(12); c=np.zeros((N,N,3))+C(.05,.03,.02); h=np.zeros((N,N)); P=[(.30,.045,.035),(.10,.16,.10),(.07,.10,.22),(.38,.24,.10),(.22,.10,.05),(.45,.36,.22),(.16,.05,.12)]
for row in range(3):
    x=0
    while x<N:
        w=int(r_.integers(11,27)); hh=int(N/3*r_.uniform(.70,.93)); y1=int((row+1)*N/3)-5; y0=y1-hh; p=np.array(P[r_.integers(len(P))])*r_.uniform(.7,1.25); xs=np.arange(x,min(N,x+w-1)); 
        if r_.random()<.06: x+=w; continue
        prof=np.sqrt(np.clip(1-((xs-x-w/2)/(w/2))**2,0,1)); c[y0:y1,xs]=p*(.45+.65*prof)[None,:,None]; h[y0:y1,xs]=prof
        for q in(.10,.16,.80,.88): yy=int(y0+hh*q); c[yy:yy+2,xs]=C(.70,.48,.16)*(.5+.6*prof)[:,None]
        if r_.random()<.6: a,bb=int(y0+hh*.3),int(y0+hh*.42); c[a:bb,xs[2:-2]]=C(.62,.42,.15)*(.5+.5*prof[2:-2])[:,None]
        x+=w
    c[int((row+1)*N/3)-5:int((row+1)*N/3)]=C(.16,.085,.04); h[int((row+1)*N/3)-5:int((row+1)*N/3)]=1.3
save('books',c,.010*h,.62+0*h,0.,1.,1.)
