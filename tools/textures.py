# Dikişsiz PBR doku setleri. Çıktı: *_a (albedo sRGB), *_n (RG normal, B yükseklik), *_m (R AO, G pürüzlülük, B metaliklik)
import numpy as np, cv2
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter
N=1024; rng=np.random.default_rng(7)
Y,X=np.mgrid[0:N,0:N]/N
def spec(beta,lo=1,hi=512,aniso=(1,1),s=0):
    r=np.random.default_rng(s); f=np.fft.fft2(r.normal(size=(N,N)))
    ky=np.fft.fftfreq(N)*N*aniso[1]; kx=np.fft.fftfreq(N)*N*aniso[0]
    k=np.hypot(*np.meshgrid(kx,ky)); k[0,0]=1e9
    a=k**-beta*(k>=lo)*np.exp(-(k/hi)**2); g=np.fft.ifft2(f*a).real
    return (g-g.mean())/g.std()
def worley(n,s=0,k=2):
    r=np.random.default_rng(s); p=r.random((n,2))
    P=np.concatenate([p+[i,j] for i in(-1,0,1) for j in(-1,0,1)])
    d,i=cKDTree(P).query(np.stack([X.ravel(),Y.ravel()],1),k=k,workers=-1)
    return d.T.reshape(k,N,N)*np.sqrt(n), (i.T[0]%n).reshape(N,N)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
mix=lambda a,b,t:a*(1-t[...,None])+b*t[...,None]
C=lambda *c:np.array(c,float)
def save(name,alb,h,rough,metal,strength,size_m,aoS=1.):
    # yükseklik metre cinsinden
    gx=(np.roll(h,-1,1)-np.roll(h,1,1))/2*N/size_m*strength
    gy=(np.roll(h,-1,0)-np.roll(h,1,0))/2*N/size_m*strength
    n=np.stack([-gx,gy,np.ones_like(h)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True)
    ao=np.ones_like(h); hs=h/size_m*N
    for s in(3,9,24): ao-=np.clip((gaussian_filter(hs,s,mode='wrap')-hs)/s*.9*aoS,0,.5)
    ao=np.clip(ao,.15,1); H=(h-h.min())/(np.ptp(h)+1e-9)
    w=lambda f,rgb,q:cv2.imwrite(f'assets/{name}_{f}.jpg',(np.clip(rgb,0,1)*255+rng.random((N,N,1))-.5).round().clip(0,255).astype(np.uint8)[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,q,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444 if f=='n' else cv2.IMWRITE_JPEG_SAMPLING_FACTOR_420])
    w('a',alb,86); w('n',np.stack([n[...,0]*.5+.5,n[...,1]*.5+.5,H],-1),88); w('m',np.stack([ao,np.clip(rough,.03,1),np.broadcast_to(metal,h.shape)],-1),84)
# --- ortak kireçtaşı katmanları
def lime(seed):
    big=spec(1.7,1,30,s=seed); mid=spec(1.3,6,150,s=seed+1); fine=spec(.6,60,480,s=seed+2)
    d,_=worley(1500,seed+3); pits=ss(.34,.05,d[0]+.10*mid)*ss(.1,1.1,spec(1.6,2,30,s=seed+4))
    d2,_=worley(14,seed+5); dw=d2[1]-d2[0]+.05*mid; crack=ss(.028,.0,np.abs(dw))*ss(.5,1.4,spec(1.8,1,12,s=seed+6))
    tool=spec(.8,20,300,aniso=(1,.12),s=seed+7)*ss(-.3,1,-big)
    h=.0016*mid+.0005*fine+.0012*big-.0065*pits-.007*crack+.0005*tool
    c=mix(C(.60,.505,.395),C(.74,.655,.535),ss(-1.6,1.6,big+.35*mid))
    c=mix(c,C(.50,.415,.335),.55*ss(.3,1.8,spec(1.6,2,40,s=seed+8)))          # demirli leke
    c=mix(c,C(.55,.545,.50),.5*ss(.5,1.9,spec(1.5,3,60,s=seed+9)))             # gri liken
    c*=(1+.035*fine+.03*mid)[...,None]; c=mix(c,c*.42,np.clip(pits*.5+crack*.85,0,1))
    r=.80+.05*mid*.5+.04*fine+.08*pits
    return c,h,r
c,h,r=lime(10); save('stone',c,h,r,0.,1.25,2.0)
# --- yıldız-haç geometrisi (Selçuklu)
def star(px,py,a=.35355):
    x=np.abs((px%1)-.5);y=np.abs((py%1)-.5)
    return np.minimum(np.maximum(x,y),(x+y)/np.sqrt(2))-a
# --- çini: 4x4 yıldız, 2 m
K=4; wx=spec(1.8,2,20,s=90)*.0012; wy=spec(1.8,2,20,s=91)*.0012
u=(X+wx)*K; v=(Y+wy)*K; d=star(u,v); isS=d<0
lx=(u%1)-.5; ly=(v%1)-.5; rad=np.hypot(lx,ly); th=np.arctan2(ly,lx)
cx=((u+.5)%1)-.5; cy=((v+.5)%1)-.5; cr=np.hypot(cx,cy); cth=np.arctan2(cy,cx)
idS=(np.floor(u).astype(int)%K)*K+np.floor(v).astype(int)%K; idC=(np.floor(u+.5).astype(int)%K)*K+np.floor(v+.5).astype(int)%K
rs=rng.random(16); rc=rng.random(16)
glaz=spec(1.6,3,60,s=92); turq=mix(C(.035,.40,.42),C(.10,.58,.56),ss(-1.5,1.5,glaz+3*(rs[idS]-.5)))
cob=mix(C(.035,.085,.27),C(.07,.17,.42),ss(-1.5,1.5,glaz+3*(rc[idC]-.5))); white=C(.80,.80,.73)
pet=.20+.055*np.cos(8*th); m1=ss(.012,-.012,rad-pet); m2=ss(.010,-.010,np.abs(rad-pet)-.010)
sc=mix(turq,white,m1); inn=ss(.01,-.01,rad-(.115+.035*np.cos(8*th+np.pi))); sc=mix(sc,cob,inn); sc=mix(sc,turq,ss(.008,-.008,rad-.045)); sc=mix(sc,cob*.8,m2)
sc=mix(sc,white,ss(.006,-.006,np.abs(d+.035)-.007))
cp=.13+.07*np.cos(4*cth); cc=mix(cob,turq,ss(.01,-.01,cr-cp)); cc=mix(cc,white,ss(.008,-.008,np.abs(cr-cp)-.008)); cc=mix(cc,white,ss(.008,-.008,cr-.035))
cc=mix(cc,white*.9,ss(.006,-.006,np.abs(d-.03)-.006))
al=np.where(isS[...,None],sc,cc); grout=ss(.013,.007,np.abs(d))
cd,_=worley(2600,95); crk=ss(.05,.0,cd[1]-cd[0])*ss(-.4,.8,spec(1.4,3,40,s=96))
chip=ss(1.45,1.62,spec(1.35,4,200,s=97)+.9*ss(.05,0,np.abs(d)))
al*=(1+.05*glaz)[...,None]; al=mix(al,al*.45,.6*crk); al=mix(al,C(.52,.41,.31),chip); al=mix(al,C(.36,.32,.27),grout)
dirt=ss(.6,2.2,spec(1.6,2,60,s=98)); al=mix(al,C(.40,.35,.28),.45*dirt)
h=.0045*ss(.0,.045,np.abs(d))+.0007*spec(1.8,3,24,s=99)-.0045*grout-.0035*chip+.0010*m1-.0003*crk
save('tile',al,h,.13+.5*chip+.6*grout+.30*dirt+.12*crk+.02*glaz,0.,1.0,2.0)
# --- oyma taş (paralaks): yıldız örgüsü, 1.5 m, 3 tekrar
c,hl,r=lime(40); K=3; w=spec(1.6,2,40,s=41)*.0015; u=(X+w)*K; v=(Y+w)*K
d=star(u,v); e=np.abs(d); strap=ss(.052,.036,e); groove=ss(.013,.004,e)
o=np.hypot((u%1)-.5,(v%1)-.5); th=np.arctan2((v%1)-.5,(u%1)-.5); ros=ss(.02,-.02,o-(.17+.045*np.cos(8*th))); hole=ss(.012,-.012,o-.05)
o2=np.hypot(((u+.5)%1)-.5,((v+.5)%1)-.5); th2=np.arctan2(((v+.5)%1)-.5,((u+.5)%1)-.5); ros2=ss(.02,-.02,o2-(.12+.05*np.cos(4*th2)))
wear=ss(.3,1.9,spec(1.6,2,40,s=44))
carve=np.maximum.reduce([strap*(1-.45*groove),ros*(.75-.5*hole+.15*np.cos(8*th)),ros2*.6]); carve=gaussian_filter(carve,1.4+0,mode='wrap')
carve=carve*(1-.45*wear)+gaussian_filter(carve,7,mode='wrap')*.45*wear
c=mix(c*1.03,c*.50,.8*(1-ss(.05,.6,carve)))
save('relief',c,.030*carve+hl*.8,r,0.,.85,1.5,aoS=.8)
# --- pirinç, 1 m
b=spec(1.6,2,40,s=60); f=spec(.5,60,500,s=61); br=spec(.9,10,500,aniso=(.06,1),s=62); m=spec(1.3,5,200,s=63)
d,_=worley(420,64); pit=ss(.25,.05,d[0])*ss(.4,1.3,b); pat=ss(.9,2.3,b+.8*m)
c=mix(C(.78,.60,.34),C(.62,.43,.22),ss(-1.3,1.5,m+.6*b)); c=mix(c,C(.27,.18,.10),.55*ss(.2,1.7,spec(1.5,4,120,s=65))); c=mix(c,C(.20,.40,.35),.62*pat)
h=.00022*br+.0002*m-.0010*pit+.0003*pat*f
save('brass',c,h,.27+.05*br*.5+.09*ss(-.5,1.5,m)+.42*pat+.2*pit,np.clip(1-.75*pat,0,1),1.0,1.0)
