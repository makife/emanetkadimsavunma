# Doku atölyesi: gürültü, süsleme (rumî, hatayî, lale, karanfil, penç, saz yaprağı, şemse) ve kayıt. Çıktı work/doku/<ad>_A.png (renk + pürüz), _N.png (normal xy, yükseklik, metal)
import numpy as np, cv2, skia, math, os, sys
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter as gf, distance_transform_edt as edt
N=int(os.environ.get('DN','2048')); rng=np.random.default_rng(7); pi=math.pi; os.makedirs('work/doku',exist_ok=True)
Y,X=np.mgrid[0:N,0:N].astype(np.float32)/N; Y+=.5/N; X+=.5/N
def spec(beta,lo=1,hi=512,aniso=(1,1),s=0):   # 1/f gürültüsü, dikişsiz
    r=np.random.default_rng(s); M=512; f=np.fft.rfft2(r.normal(size=(M,M)) if hi<=180 else r.normal(size=(N,N))); n=M if hi<=180 else N
    ky=np.fft.fftfreq(n)*n*aniso[1]; kx=np.fft.rfftfreq(n)*n*aniso[0]; k=np.hypot(*np.meshgrid(kx,ky)); k[0,0]=1e9
    a=k**-beta*(k>=lo)*np.exp(-(k/hi)**2); g=np.fft.irfft2(f*a,s=(n,n)); g=(g-g.mean())/g.std()
    if n!=N: g=cv2.resize(np.pad(g,4,mode='wrap').astype(np.float32),None,fx=N/n,fy=N/n,interpolation=cv2.INTER_CUBIC)[4*N//n:-4*N//n,4*N//n:-4*N//n]
    return g.astype(np.float32)
def worley(n,s=0,k=2,sx=1,sy=1,wx=0,wy=0):
    r=np.random.default_rng(s); p=r.random((n,2)); P=np.concatenate([p+[i,j] for i in(-1,0,1) for j in(-1,0,1)])*[sx,sy]
    d,i=cKDTree(P).query(np.stack([((X+wx)*sx).ravel(),((Y+wy)*sy).ravel()],1),k=k,workers=-1); return d.T.reshape(k,N,N).astype(np.float32)*math.sqrt(n/(sx*sy)),(i.T%n).reshape(k,N,N)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
mix=lambda a,b,t:a*(1-np.asarray(t)[...,None])+b*np.asarray(t)[...,None]
C=lambda *c:np.array(c,np.float32)
W=lambda a,s:gf(a,s*N/2048,mode='wrap')
def warp(a,dx,dy): return cv2.remap(a.astype(np.float32),((X+dx)*N-.5)%N,((Y+dy)*N-.5)%N,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
def kabar(m,w):   # maske kenarından içeri w pikselde yuvarlanarak yükselir (0..1)
    w=w*N/2048; p=int(w)+2; d=edt(np.pad(m>.5,p,mode='wrap'))[p:-p,p:-p]; t=np.clip(d/w,0,1); return np.sqrt(np.clip(1-(1-t)**2,0,1)).astype(np.float32)
def kenar(m,w): w=w*N/2048; p=int(w)+2; return np.clip(edt(np.pad(m<=.5,p,mode='wrap'))[p:-p,p:-p]/w,0,1).astype(np.float32)   # maskenin dışına uzaklık
def cizik(n,s,l=(.02,.25),al=.5,ang=None,w=(.6,1.6)):   # ince çizikler
    r=np.random.default_rng(s); im=np.zeros((N,N),np.float32)
    for _ in range(n):
        x,y=r.random(2)*N; a=r.random()*pi if ang is None else ang+r.normal()*.12; L=r.uniform(*l)*N; c=r.normal()*.25; pts=[]
        for t in np.linspace(0,1,9): pts.append((x+math.cos(a+c*t)*L*t,y+math.sin(a+c*t)*L*t))
        v=float(r.uniform(.25,1)*al); t=max(1,int(round(r.uniform(*w)*N/2048)))
        for ox in(-N,0,N):
            for oy in(-N,0,N):
                q=np.array(pts)+[ox,oy]
                if q[:,0].max()<0 or q[:,0].min()>N or q[:,1].max()<0 or q[:,1].min()>N: continue
                cv2.polylines(im,[np.round(q*16).astype(np.int32)],False,v,t,cv2.LINE_AA,4)
    return im
class Kat:   # süsleme tuvali: her renk sınıfı ayrı maske, son çizilen üste gelir; 'k' tahrir (kontur)
    def __init__(s,siniflar,sar=True,n=None): s.n=n or N; s.L={c:skia.Surface.MakeRaster(skia.ImageInfo.MakeN32Premul(s.n,s.n)) for c in list(siniflar)+['k']}; [x.getCanvas().clear(0) for x in s.L.values()]; s.m=[skia.Matrix()]; s.sar=sar; s.kw=0.
    def ic(s,x,y,o=1,r=0,f=1): m=skia.Matrix(); m.setConcat(s.m[-1],skia.Matrix()); m.preTranslate(x,y); m.preRotate(math.degrees(r)); m.preScale(o*f,o); s.m.append(m); return s
    def __enter__(s): return s
    def __exit__(s,*a): s.m.pop()
    def ciz(s,p,c,kon=1.,ka=0.,cap=True):   # ka>0: çizgi kalınlığı (birim), kon: kontur çarpanı
        q=skia.Path(p); q.transform(s.m[-1]); k=s.m[-1].mapRadius(1); b=q.computeTightBounds(); R=(-1,0,1) if s.sar else (0,)
        for ox in R:
            for oy in R:
                if b.right()+ox<-.05 or b.left()+ox>1.05 or b.bottom()+oy<-.05 or b.top()+oy>1.05: continue
                for n,S in s.L.items():
                    if n=='k' and not(kon and s.kw): 
                        if n=='k': P=skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kDstOut)
                    else: P=skia.Paint(AntiAlias=True,Color=0xFFFFFFFF) if n==c else skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kDstOut)
                    if ka: P.setStyle(skia.Paint.kStroke_Style); P.setStrokeWidth(ka*k); P.setStrokeCap(skia.Paint.kRound_Cap if cap else skia.Paint.kButt_Cap); P.setStrokeJoin(skia.Paint.kRound_Join)
                    g=S.getCanvas(); g.save(); g.scale(s.n,s.n); g.translate(ox,oy)
                    if n=='k' and kon and s.kw: P=skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kDstOut); (P.setStyle(skia.Paint.kStroke_Style),P.setStrokeWidth(ka*k)) if ka else None; g.drawPath(q,P); P=skia.Paint(AntiAlias=True,Color=0xFFFFFFFF,Style=skia.Paint.kStroke_Style,StrokeWidth=s.kw*kon,StrokeJoin=skia.Paint.kRound_Join); g.drawPath(q,P) if not ka else None
                    else: g.drawPath(q,P)
                    g.restore()
    def m_(s,c): a=s.L[c].toarray()[...,3].astype(np.float32)/255; return a if s.n==N else cv2.resize(a,(N,N),interpolation=cv2.INTER_AREA)
def yol(*a):   # ('M',x,y,'C',x1,y1,x2,y2,x,y,'Q',..,'L',..,'Z')
    p=skia.Path(); i=0
    while i<len(a):
        k=a[i]; n={'M':2,'L':2,'Q':4,'C':6,'Z':0}[k]; v=a[i+1:i+1+n]; {'M':p.moveTo,'L':p.lineTo,'Q':p.quadTo,'C':p.cubicTo,'Z':p.close}[k](*v); i+=1+n
    return p
def daire(r,x=0,y=0): p=skia.Path(); p.addCircle(x,y,r); return p
def poli(P,kapa=True): p=skia.Path(); p.addPoly([skia.Point(float(x),float(y)) for x,y in P],kapa); return p
def kutup(f,n=240): t=np.linspace(0,2*pi,n,endpoint=False); r=f(t); return poli(np.stack([r*np.cos(t),r*np.sin(t)],1))
# --- motifler: merkezde, yukarı (-y) bakar, yaklaşık 1 birim
def penc(K,c,n=6,ic=None,goz=None):   # kuşbakışı çiçek
    for i in range(n):
        with K.ic(0,0,1,2*pi*i/n): K.ciz(yol('M',0,-.06,'C',-.20,-.12,-.27,-.36,-.12,-.47,'Q',-.05,-.50,0,-.43,'Q',.05,-.50,.12,-.47,'C',.27,-.36,.20,-.12,0,-.06,'Z'),c); K.ciz(yol('M',0,-.14,'C',-.06,-.2,-.07,-.28,0,-.35,'C',.07,-.28,.06,-.2,0,-.14,'Z'),ic or c,.6)
    K.ciz(daire(.115),goz or ic or c); K.ciz(daire(.05),c,.6)
def lale(K,c,ic,yap=None):
    K.ciz(yol('M',0,.42,'C',-.30,.40,-.36,.10,-.27,-.14,'C',-.24,-.26,-.30,-.38,-.37,-.50,'C',-.20,-.42,-.10,-.26,-.08,-.06,'L',.08,-.06,'C',.10,-.26,.20,-.42,.37,-.50,'C',.30,-.38,.24,-.26,.27,-.14,'C',.36,.10,.30,.40,0,.42,'Z'),c)
    K.ciz(yol('M',0,.40,'C',-.17,.30,-.16,-.10,0,-.52,'C',.16,-.10,.17,.30,0,.40,'Z'),c); K.ciz(yol('M',0,.30,'C',-.07,.18,-.07,-.05,0,-.28,'C',.07,-.05,.07,.18,0,.30,'Z'),ic,.6)
    for f in(-1,1): K.ciz(yol('M',.20*f,.18,'C',.27*f,.05,.22*f,-.08,.20*f,-.16,'C',.16*f,-.05,.15*f,.08,.20*f,.18,'Z'),ic,.5)
def karanfil(K,c,ic,yap):
    n=7
    for j,i in enumerate(sorted(range(n),key=lambda i:-abs(i-3))):
        a=(i-3)*.33
        with K.ic(0,.20,1,a): K.ciz(yol('M',0,0,'C',-.10,-.25,-.17,-.42,-.14,-.60,'L',-.10,-.55,'L',-.07,-.66,'L',-.03,-.58,'L',0,-.69,'L',.03,-.58,'L',.07,-.66,'L',.10,-.55,'L',.14,-.60,'C',.17,-.42,.10,-.25,0,0,'Z'),c); K.ciz(yol('M',0,-.18,'C',-.045,-.3,-.04,-.42,0,-.50,'C',.04,-.42,.045,-.3,0,-.18,'Z'),ic,.5)
    K.ciz(yol('M',-.10,.10,'C',-.16,.24,-.09,.42,0,.46,'C',.09,.42,.16,.24,.10,.10,'L',.05,.16,'L',0,.08,'L',-.05,.16,'Z'),yap)
def hatayi(K,c,c2,c3,yap):   # kesit çiçek: kat kat yaprak
    for f in(-1,1):
        K.ciz(yol('M',0,.38,'C',.30*f,.46,.56*f,.22,.50*f,-.06,'Q',.44*f,.02,.38*f,-.02,'C',.40*f,.16,.20*f,.28,0,.38,'Z'),yap)
        K.ciz(yol('M',0,.34,'C',.34*f,.30,.50*f,.02,.37*f,-.30,'Q',.33*f,-.20,.25*f,-.20,'C',.28*f,.02,.16*f,.18,0,.34,'Z'),c)
        K.ciz(yol('M',0,.30,'C',.24*f,.20,.34*f,-.12,.20*f,-.42,'Q',.17*f,-.30,.10*f,-.28,'C',.16*f,-.06,.10*f,.12,0,.30,'Z'),c2)
    K.ciz(yol('M',0,.30,'C',-.17,.14,-.15,-.20,0,-.56,'C',.15,-.20,.17,.14,0,.30,'Z'),c); K.ciz(yol('M',0,.20,'C',-.08,.08,-.08,-.12,0,-.34,'C',.08,-.12,.08,.08,0,.20,'Z'),c3,.7)
    for i in range(3): K.ciz(daire(.022,0,.06-.10*i),c2,.4)
    K.ciz(yol('M',-.09,.34,'Q',0,.26,.09,.34,'Q',.05,.48,0,.50,'Q',-.05,.48,-.09,.34,'Z'),yap)
def saz(K,c,ic,n=7):   # dişli hançer yaprağı, dipten uca -y
    L=[];R=[]
    for i in range(n+1):
        t=i/n; w=.155*math.sin(pi*(t*.97+.03))**.75; x=.16*math.sin(t*2.4)
        L.append((x-w,-t)); R.append((x+w*.82,-t))
        if i<n: u=(i+.80)/n; w2=(.155*math.sin(pi*(u*.97+.03))**.75)*1.38; x2=.16*math.sin(u*2.4); L.append((x2-w2,-u-.05)); R.append((x2+w2*.82,-u-.05))
    K.ciz(poli(L+[(.16*math.sin(2.4),-1.06)]+R[::-1]),c); P=[(.16*math.sin(t*2.4),-t) for t in np.linspace(.04,.94,24)]; K.ciz(poli(P,False),ic,0,.030)
    for i in range(1,n):
        t=i/n; x=.16*math.sin(t*2.4); w=.11*math.sin(pi*t)
        for f in(-1,1): K.ciz(yol('M',x,-t+.03,'Q',x+f*w*.5,-t-.01,x+f*w,-t-.07),ic,0,.014)
def rumi(K,c,ic,f=1):   # çatal rumî: şişkin dip, biri kıvrık iki uç
    K.ciz(yol('M',0,0,'C',-.16*f,-.05,-.24*f,-.22,-.13*f,-.34,'C',-.06*f,-.42,.05*f,-.40,.06*f,-.30,'C',.16*f,-.44,.16*f,-.66,-.04*f,-.98,'C',.30*f,-.80,.42*f,-.46,.28*f,-.20,'C',.20*f,-.06,.10*f,.02,0,0,'Z'),c)
    K.ciz(yol('M',.05*f,-.08,'C',.16*f,-.12,.25*f,-.26,.24*f,-.42,'C',.22*f,-.58,.16*f,-.68,.13*f,-.74,'C',.20*f,-.52,.18*f,-.34,.05*f,-.08,'Z'),ic,.6); K.ciz(daire(.050,-.065*f,-.245),ic,.6)
def helezon(K,x,y,r,c,ic,yon=1,a0=0,tur=1.6,kal=.035,yap=5,son=None,motif=rumi,bo=.42):   # dolanan dal, üstünde yapraklar, ucunda çiçek
    T=np.linspace(0,1,90); A=a0+yon*T*tur*2*pi; Rr=r*(1-T*.80)**.9; P=np.stack([x+Rr*np.cos(A),y+Rr*np.sin(A)],1); K.ciz(poli(P,False),c,.8,r*kal*2)
    for i in range(yap):
        t=(i+.35)/yap*.84; a=a0+yon*t*tur*2*pi; q=r*(1-t*.80)**.9; f=1 if i%2 else -1
        with K.ic(x+q*math.cos(a),y+q*math.sin(a),r*bo*(1-.35*t),a+(pi if yon>0 else 0)+f*yon*.75): motif(K,c,ic,f*yon) if motif is rumi else motif(K,c,ic)
    if son:
        with K.ic(P[-1][0],P[-1][1],r*.52,a0): son()
def dilim(r,n,d,us=1.):   # dilimli madalyon (şemse) kenarı
    return lambda t:r*(1-d+d*np.abs(np.cos(n*t/2))**us)
def kaydet(ad,alb,h,rough,metal=0.,boy=1.,guc=1.,ao_=1.,ek=None):   # h metre; boy: döşemenin kenarı (m)
    h=h.astype(np.float32); gx=(np.roll(h,-1,1)-np.roll(h,1,1))/2*N/boy*guc; gy=(np.roll(h,-1,0)-np.roll(h,1,0))/2*N/boy*guc; n=np.stack([-gx,gy,np.ones_like(h)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True)
    hs=h/boy*N; ao=np.ones_like(h)
    for s in(4,14,44): ao-=np.clip((W(hs,s)-hs)/(s*N/2048)*.8*ao_,0,.45)
    ao=np.clip(ao,.2,1); alb=alb*(.45+.55*ao[...,None]); a,b=np.percentile(h[::4,::4],[.05,99.95]); H=np.clip((h-a)/(b-a+1e-9),0,1); d=lambda v:np.clip(v*255+rng.random((N,N)).astype(np.float32)-.5,0,255).round().astype(np.uint8)
    A=np.stack([d(np.clip(alb[...,2],0,1)),d(np.clip(alb[...,1],0,1)),d(np.clip(alb[...,0],0,1)),d(np.clip(rough*np.ones_like(h),.03,1))],-1); M=np.broadcast_to(np.asarray(metal,np.float32),h.shape); B=np.stack([d(H),d(n[...,1]*.5+.5),d(n[...,0]*.5+.5),d(M)],-1)
    cv2.imwrite(f'work/doku/{ad}_A.png',A,[cv2.IMWRITE_PNG_COMPRESSION,1]); cv2.imwrite(f'work/doku/{ad}_N.png',B,[cv2.IMWRITE_PNG_COMPRESSION,1]); print(ad,'tamam',flush=True)
