# Mekân zenginleştirme takımı: taçkapı, mukarnas, silme, niş, kümbet, kırık taş, yivli sütun, sokak eşyası. ENR[ad] her mekâna kendi dilinde eklenir.
from kit import *
from scipy.spatial import ConvexHull
from shapely.geometry import Point
IC,BA,KO,TU,KI,BZ,CE,AS,KF,BE,CU,MZ,VI,SV=range(18,32)
def vring(A,cx,cy,prof,mat,n=40,uvs=.4,tint=.7,bump=0.,sc=1.): # dışa bakan dönel yüzey (hafif bozuk)
    grid(A,[[(cx+sin(j/n*2*pi)*(r+bump*fbm(sin(j/n*2*pi)*2+cx,cos(j/n*2*pi)*2,z)),cy+cos(j/n*2*pi)*(r+bump*fbm(sin(j/n*2*pi)*2+cx,cos(j/n*2*pi)*2,z)),z) for j in range(n)] for r,z in prof],lambda i,j:(j/n*2*pi*max(p[0] for p in prof)*uvs,sum(math.dist(prof[k],prof[k+1]) for k in range(i))*uvs),mat,[[(tint,0,.15,1)]*n]*len(prof),closeu=True,flip=True)
def arc(z0,z1,r0,r1,n=6): return [(r0+(r1-r0)*q,z0+(z1-z0)*q) for q in np.linspace(0,1,n)]
def tower(A,x,y,r,h,z=0.,mat=S,dome=LE,bal=None,win=3,n=28):
    vring(A,x,y,arc(z,z+h,r*1.05,r,int(h/1.2)+2),mat,n); 
    if bal: lathe(A,[(r,bal-.5),(r+.6,bal-.05),(r+.6,bal+.1),(r,bal+.1)],(x,y,z),MA,n); [rod(A,(x+(r+.5)*sin(i/16*2*pi),y+(r+.5)*cos(i/16*2*pi),z+bal+.1),(x+(r+.5)*sin(i/16*2*pi),y+(r+.5)*cos(i/16*2*pi),z+bal+.8),.05,MA,6) for i in range(16)]; lathe(A,[(r+.44,bal+.78),(r+.6,bal+.78),(r+.6,bal+.9),(r+.44,bal+.9)],(x,y,z),MA,n)
    lathe(A,[(r+.02,h-.1),(r+.28,h),(r+.28,h+.2),(r,h+.25)]+[(r*1.02*cos(t),h+.25+r*1.25*sin(t)) for t in np.linspace(.05,1.52,9)],(x,y,z),dome,n,uvs=.6); alem(A,(x,y,z+h+.2+r*1.25),r*.9)
W1=(.8,0,.1,1)
def tas(A,x,y,z,s,mat=S,seed=0,yas=.75,rot=None):   # kırık taş: rastgele dışbükey çokyüz
    r=np.random.default_rng(int(seed*7919)%99991+1); q=r.normal(size=(15,3)); q/=np.linalg.norm(q,axis=1,keepdims=True); q*=r.uniform(.75,1.05,(15,1)); q=q*[1,r.uniform(.65,1),yas*r.uniform(.6,1)]; t=r.random()*6.28; c,n=cos(t),sin(t); q=q@np.array([[c,-n,0],[n,c,0],[0,0,1]])*s; H=ConvexHull(q); V=[];F=[];U=[]
    for f,e in zip(H.simplices,H.equations):
        p=q[f]; 
        if np.cross(p[1]-p[0],p[2]-p[0])@e[:3]<0: p=p[::-1]
        k=int(np.abs(e[:3]).argmax()); a,b=[i for i in range(3) if i!=k]; i0=len(V); V+=[(x+v[0],y+v[1],z+v[2]) for v in p]; F.append([i0,i0+1,i0+2]); U.append([(v[a]*.5+seed,v[b]*.5) for v in p])
    A.add(V,F,U,[(float(r.uniform(.3,.9)),.35,.25,1)]*len(V),mat)
def moloz(A,a,r,n,yay=1.,mat=S,b=(.10,.42),z=0.):
    for i in range(n): s=rnd.uniform(*b)*rnd.random()**.5; x,y=fl(a,r); tas(A,x+rnd.gauss(0,yay),y+rnd.gauss(0,yay*.7),z+s*.25,s,mat if not isinstance(mat,tuple) else mat[i%len(mat)],rnd.random()*100)
def silme(A,F,u0,u1,v,prof,mat,uvs=.5,n=6):   # düz pervaz: prof [(çıkıntı, yükseklik)]
    L=[0]; [L.append(L[-1]+math.dist(a,b)) for a,b in zip(prof,prof[1:])]; X=np.linspace(u0,u1,n); grid(A,[[F(x,v+h,d) for x in X] for d,h in prof],lambda i,j:(X[j]*uvs,L[i]*uvs),mat,[[W1]*n]*len(prof))
    for x,f in((u0,0),(u1,1)): P=[F(x,v+h,d) for d,h in prof]; i=list(range(len(P))); A.add(P,[i if f else i[::-1]],[[(d*uvs,h*uvs) for d,h in (prof if f else prof[::-1])]],[W1]*len(P),mat)
PRF=[(0,0),(.05,.0),(.05,.05),(.09,.10),(.15,.14),(.15,.22),(.19,.22),(.19,.28),(0,.30)]
def mukarnas(A,F,u0,u1,v,rows=3,w=.26,h=.20,dp=.10,mat=MA,ters=0.):   # kademeli sarkıt hücreler
    for k in range(rows):
        n=max(1,round((u1-u0)/w)); off=.5*(k%2); cw=(u1-u0)/n
        for i in range(-1 if off else 0,n):
            a=u0+(i+off)*cw; b=a+cw; a,b=max(a,u0),min(b,u1)
            if b-a<.02: continue
            S_=np.linspace(-1,1,7); Q=np.linspace(0,1,4); D=lambda s,q:dp*(k+q*q*(.18+.82*abs(s)**1.3)); P=[[F(a+(b-a)*(s+1)/2,v+(k+q)*h,D(s,q)) for s in S_] for q in Q]; grid(A,P,lambda i,j:(j*.05,i*.06),mat,[[(.85,.2*(q==1),.35*(1-q),1)]*7 for q in Q]); grid(A,[P[-1],[F(a+(b-a)*(s+1)/2,v+(k+1)*h,dp*(k+1)) for s in S_]],lambda i,j:(j*.05,i*.05),mat,[[(.5,0,.5,1)]*7]*2)
    prism(A,box(u0,v+rows*h,u1,v+rows*h+.10),F,dp*rows+.03,-.05,.02,mat)
def nis(A,F,uc,v0,w,h,arka=RE,cer=MA,muk=3,der=.0):   # sağır kemerli niş: oymalı ayna, kemer taşı, mukarnas
    prism(A,affinity.translate(arch_poly(w,h,base=0),uc,v0),F,.03-der,-.05,.01,arka,lambda u,v:(u*.66,v*.66))
    for k,p in enumerate(voussoirs(w,h,.20,7)): prism(A,affinity.translate(Polygon(p),uc,v0),F,.14,-.05,.02,cer if k%2 else S)
    for s in(-1,1): prism(A,box(uc+s*(w+.10)-.10,v0,uc+s*(w+.10)+.10,v0+h),F,.14,-.05,.02,cer); prism(A,box(uc+s*(w+.10)-.14,v0-.02,uc+s*(w+.10)+.14,v0+.16),F,.18,-.05,.03,cer)
    if muk: mukarnas(A,F,uc-w*.80,uc+w*.80,v0+h-.04,muk,.20,.13,.035,cer)
def tackapi(A,at,w=1.5,h=3.0,H=5.4,k=1.0,taş=S,oy=RE,mer=MA,so=None,FI=None,LMP=None):   # anıtsal kapı; at(u,r,z) r=0 ön yüz, içe bakar
    F=lambda u,v,d:at(u,-d,v); B=w+k; ac=arch_poly(w,h*.62,base=-.2)
    for p in polys(box(-B,0,B,H).difference(ac)):
        z=0
        while z<H-.05:
            hh=min(rnd.uniform(.42,.55),H-z); o=rnd.uniform(-.2,.2)
            for q in polys(p.intersection(box(-B,z,-.0+o,z+hh)))+polys(p.intersection(box(o,z,B,z+hh))): prism(A,q,F,rnd.gauss(0,.008),-.95,.03,taş,dirt=max(0,1-z/1.5)*.5)
            z+=hh
    for s in(-1,1): prism(A,box(s*(B-.20)-.17,.45,s*(B-.20)+.17,H-.72),F,.07,-.05,.02,oy,lambda u,v:(u*.66,v*.66)); prism(A,box(s*(B-.47)-.04,.45,s*(B-.47)+.04,H-.72),F,.11,-.05,.015,mer); prism(A,box(s*(B-.3)-.34,-.1,s*(B-.3)+.34,.42),F,.16,-.05,.04,mer)
    prism(A,box(-B+.42,H-1.10,B-.42,H-.74),F,.07,-.05,.02,oy,lambda u,v:(u*.66,v*.66)); silme(A,F,-B-.05,B+.05,H-.70,PRF,mer); 
    for j,p in enumerate(voussoirs(w,h*.62,.34,9)): prism(A,Polygon(p),F,.12,-1.0,.025,mer if j%2 else taş)
    prism(A,box(-w*.55,H-1.62,w*.55,H-1.20),F,.10,-.05,.02,TI,lambda u,v:(u*.5,v*.5)); cerceve(A,F,-w*.55,H-1.62,w*.55,H-1.20,.06,.14,-.05)
    n=int(2*B/.5)
    for i in range(n): u=-B+(i+.5)*2*B/n; prism(A,Polygon([(u-.19,H-.40),(u+.19,H-.40),(u+.19,H-.14),(u+.10,H+.02),(u,H+.16),(u-.10,H+.02),(u-.19,H-.14)]),F,.10,-.30,.02,mer)
    if LMP is not None:
        for s in(-1,1): x,y,z=at(s*(B-.2),-.35,2.0); torch(A,x,y,z,FI,LMP,.5,130)
def kumbet(A,x,y,r=2.4,h=4.2,n=10,taş=S,oy=RE,cati=S,kar=None,ph=0.,tepe=3.2):   # Selçuklu kümbeti
    ngon(A,r*1.28,-.4,.35,taş,n,bev=.04) if 0 else None
    for i in range(n):
        a=ph+i/n*2*pi; ap=r*cos(pi/n); w=r*sin(pi/n); at=at_(a+pi,x,y); F=lambda u,v,d:at(u,-ap-d,v) if 0 else tuple(np.array([x,y,0])+np.array([cos(a),-sin(a),0])*(-u)+np.array([sin(a),cos(a),0])*(ap+d)+np.array([0,0,v]))
        prism(A,box(-w*1.10,-.3,w*1.10,.42),F,.22,-.5,.04,taş,dirt=.5); z=.42
        while z<h-.05: hh=min(.5,h-z); prism(A,box(-w,z,w,z+hh),F,rnd.gauss(0,.006),-.35,.025,taş,dirt=max(0,1-z)*.4); z+=hh
        nis(A,F,0,.55,w*.56,(h-1.5)*.62,oy,MA,2); prism(A,box(-w,h-.62,w,h-.30),F,.05,-.05,.015,oy,lambda u,v:(u*.66,v*.66)); [prism(A,box(s*w-.07,.42,s*w+.07,h),F,.06,-.05,.02,MA) for s in(-1,1)]
        mukarnas(A,F,-w,w,h-.28,2,.2,.14,.08,MA); R0=r+.30
        for k in range(5):
            q0,q1=k/5,(k+1)/5; g=lambda q,s:tuple(np.array([x,y,0])+np.array([sin(a+s*pi/n),cos(a+s*pi/n),0])*R0*(1-q)*(1+.0)+np.array([0,0,h+.12+tepe*q])); P=[[g(q,s) for s in(-1,0,1)] for q in(q0,q1-.0)]; grid(A,[[tuple(np.array(v)+(np.array([sin(a),cos(a),0])*.05 if m==0 else 0)) for v in row] for m,row in enumerate(P)],lambda i,j:(j*.5,(k+i)*.45),(kar if kar is not None and (k>=1) else cati),[[(rnd.uniform(.5,.9),.3,.1,1)]*3]*2,flip=True)
        rod(A,g(0,1),g(1,1),.05,kar if kar is not None else taş,5)
    alem(A,(x,y,h+.1+tepe),1.6)
def yivli(A,x,y,z,h,r,mat=MA,kirik=True,seed=0,bas=True):   # yivli sütun gövdesi, kırık tepe
    n=40; Z=np.linspace(0,h,max(3,int(h/.6))); f=lambda j:r*(1-.055*(.5+.5*cos(j/n*2*pi*10))**3*2); 
    grid(A,[[(x+f(j)*sin(j/n*2*pi)*(1-.10*q/h),y+f(j)*cos(j/n*2*pi)*(1-.10*q/h),z+q-(.35*r*(1+fbm(cos(j/n*6.28)*1.5+seed,sin(j/n*6.28)*1.5,seed))*(q==Z[-1]) if kirik else 0)) for j in range(n)] for q in Z],lambda i,j:(j/n*2*pi*r*.6,Z[i]*.6),mat,[[(.7,.2*(j%4==0),.2*(j%4==2),1) for j in range(n)]]*len(Z),closeu=True,flip=True)
    top=[(x+f(j)*.9*sin(j/n*2*pi),y+f(j)*.9*cos(j/n*2*pi),z+h-(.35*r*(1+fbm(cos(j/n*6.28)*1.5+seed,sin(j/n*6.28)*1.5,seed)) if kirik else 0)) for j in range(n)]; A.add(top+[(x,y,z+h-.1*r)],[[j,(j+1)%n,n] for j in range(n)][::1],[[(.1,.1),(.2,.1),(.15,.2)]]*n,[(.9,.4,0,1)]*(n+1),mat); A.f[-n:]=[q[::-1] for q in A.f[-n:]] if A.v and False else A.f[-n:]
    if bas: lathe(A,[(0,0),(r*1.5,0),(r*1.5,.14),(r*1.28,.20),(r*1.36,.28),(r*1.12,.36),(r*1.0,.40)],(x,y,z-.02),mat,24,uvs=.7)
def kasnak(A,x,y,r,L,rot,mat=MA):   # yerde yatan yivli sütun tamburu
    c,s=cos(rot),sin(rot); n=40; f=lambda j:r*(1-.055*(.5+.5*cos(j/n*2*pi*10))**3*2); P=lambda q,j,k=1.:(x+c*q+s*f(j)*k*sin(j/n*2*pi),y+s*q-c*f(j)*k*sin(j/n*2*pi),r*.9+f(j)*k*cos(j/n*2*pi)); grid(A,[[P(q,j) for j in range(n)] for q in(-L/2,0,L/2)],lambda i,j:(j/n*2*pi*r*.6,i*L*.3),mat,[[(.7,0,.2,1)]*n]*3,closeu=True)
    for q,fl_ in((-L/2,0),(L/2,1)): A.add([P(q,j) for j in range(n)],[list(range(n)) if fl_ else list(range(n))[::-1]],[[(.5*sin(j/n*6.28)*r,.5*cos(j/n*6.28)*r) for j in range(n)]],[(.9,.2,.1,1)]*n,mat)
def bordur(A,r0,r1,n,mats,z=.032,jit=.002): [slab(A,i/n*2*pi,(i+1)/n*2*pi,r0,r1,z+rnd.gauss(0,jit),mats[i%len(mats)],lambda u,v:(u*.5,v*.5),bev=.008,sub=1,thk=.12) for i in range(n)]
def testi(A,x,y,n=4,s=1.,mat=KI):
    for i in range(n): pot(A,x+rnd.gauss(0,.35),y+rnd.gauss(0,.35),0,s*rnd.uniform(.8,1.5),mat if i%3 else SA)
def halat(So,x,y,k=3): [lathe(So,[(.30,.06+.09*j),(.40,.02+.09*j),(.40,.10+.09*j),(.30,.12+.09*j)],(x,y,0),CV,16,uvs=2) for j in range(k)]
def capa(A,x,y,a,s=1.):   # duvara yaslı gemi çapası
    at=at_(a,x,y); rod(A,at(0,.0,.05),at(0,.55*s,1.9*s),.07*s,LE,8); rod(A,at(-.5*s,.50*s,1.65*s),at(.5*s,.50*s,1.65*s),.06*s,WO,7); P=[at(1.0*s*sin(t),.02+.10*(1-cos(t)),.95*s-.85*s*cos(t)) for t in np.linspace(-1.25,1.25,13)]; [rod(A,p,q,.065*s,LE,7) for p,q in zip(P,P[1:])]
    for p,t in((P[0],-1),(P[-1],1)): rod(A,p,tuple(np.array(p)+np.array(at(t*.16*s,.0,.30*s))-np.array(at(0,0,0))),.12*s,LE,4,r2=.01)
    c=np.array(at(0,.56*s,2.0*s)); [rod(A,tuple(c+.11*s*(np.array(at(sin(t),0,cos(t)))-np.array(at(0,0,0)))),tuple(c+.11*s*(np.array(at(sin(t+.7),0,cos(t+.7)))-np.array(at(0,0,0)))),.025*s,LE,5) for t in np.arange(0,6.28,.7)]
def tente(A,So,at,w,d,h,mat=CV,egim=.5,direk=True):   # çizgili gölgelik; at(u,r,z): r=0 duvar, içe uzanır
    X=np.linspace(-w/2,w/2,13); f=lambda x,k:at(x,-d*k,h-egim*k-.10*sin(k*pi)*(1+.3*cos(x*5))); strip(So,[[f(x,k) for x in X] for k in np.linspace(0,1,6)],mat,lambda i,j:(X[j]*.5,i*.2),(.9,0,0,1)); strip(So,[[f(x,1),] and (lambda p:(p[0],p[1],p[2]-v*(.22+.07*abs(sin(x*6)))))(f(x,1)) for x in X] if 0 else [[(lambda p:(p[0],p[1],p[2]-v*(.20+.08*abs(sin(x*5.2)))))(f(x,1)) for x in X] for v in(0,.5,1)],mat,lambda i,j:(X[j]*.5,1.+i*.1),(.8,0,0,1))
    if direk: [rod(A,at(s*(w/2-.05),-d+.05,-.1),at(s*(w/2-.05),-d+.05,h-egim),.05,WO,8) for s in(-1,1)]
def tezgah(A,So,at,w,d=.9,mal=0,seed=0):   # dükkân tezgâhı ve malları
    bx_=lambda u,r,z,s,m,**k:prism(A,box(u-s[0]/2,z-s[2]/2,u+s[0]/2,z+s[2]/2),lambda q,v,e:at(q,r-e,v),s[1]/2,-s[1]/2,k.get('bev',.02),m,lambda a,b:(b*.9+seed,a*.9)); bx_(0,0,.72,(w,d,.07),WO); [bx_(u,r,.34,(.09,.09,.68),WO) for u in(-w/2+.1,w/2-.1) for r in(-d/2+.1,d/2-.1)]; bx_(0,d/2-.06,.36,(w-.2,.04,.5),WO)
    for i in range(int(w/.34)):
        u=-w/2+.22+i*.34
        for r in(-.22,.16):
            x,y,z=at(u+rnd.gauss(0,.02),r,.755); k=(mal+i)%5
            if k==0: lathe(A,[(0,0),(.13,0),(.15,.05),(.13,.05),(.10,.10),(.02,.16),(0,.16)],(x,y,z),[SA,PE,DI][i%3],12,uvs=2)
            elif k==1: pot(A,x,y,z,.42,GO)
            elif k==2: [bx(A,(x,y,z+.03+.06*j),(.28,.20,.055),[TE,CP,CV,TE][j%4],rnd.gauss(0,.08),bev=.015,uvs=2.) for j in range(rnd.randint(2,5))]
            elif k==3: [blob(So,(x+.07*sin(q*2.1),y+.07*cos(q*2.1),z+.05+.05*(q>3)),.055,PE,seed=q,rough=.05,seg=(7,5),uv=(lambda i,j,c=(0,5,1)[i%3]:(c/8+.06,.6))) for q in range(6)]
            else: pot(A,x,y,z,.5,TI)
def agac_duvar(A,x0,y0,x1,y1,h=.9,mat=S):   # kuru taş duvar
    L=math.hypot(x1-x0,y1-y0); dx,dy=(x1-x0)/L,(y1-y0)/L
    for z in np.arange(0,h,.24):
        t=rnd.random()*.3
        while t<L: s=rnd.uniform(.16,.27); [tas(A,x0+dx*t+dy*k+rnd.gauss(0,.03),y0+dy*t-dx*k+rnd.gauss(0,.03),z+.08,s,mat,rnd.random()*99,.62) for k in(-.13,.13)]; t+=s*1.5
def cerceve(A,F,x0,z0,x1,z1,k,d0,d1,mat=GO):
    for b in(box(x0-k,z0-k,x1+k,z0),box(x0-k,z1,x1+k,z1+k),box(x0-k,z0,x0,z1),box(x1,z0,x1+k,z1)): prism(A,b,F,d0,d1,.012,mat)
_blob=blob
def blob(A,c,r,mat,**k):   # çiçek topağı: yüzlerce tek çiçek, içinde yaprak
    if mat!=PE or r<.15: return _blob(A,c,r,mat,**k)
    uv=k.get('uv'); u0=uv(0,0)[0] if uv else .3; kk=int(u0*8)/8; sz=k.get('sz',.85); _blob(A,c,r*.80,LF,uvs=1.5,rough=.45,seg=(9,6),sz=sz,seed=k.get('seed',0)); V=[];F=[];U=[]
    for i in range(int(78*min(1.6,(r/.4)**1.5))):
        n=np.array([rnd.gauss(0,1) for _ in range(3)]); n/=np.linalg.norm(n); p=np.array(c)+n*r*np.array([1,1,sz])*rnd.uniform(.72,1.12); n=n+np.array([rnd.gauss(0,.35) for _ in range(3)]); n/=np.linalg.norm(n); x=np.cross(n,[.3,.2,1.]); x/=np.linalg.norm(x); y=np.cross(n,x); q=rnd.uniform(.050,.085); i0=len(V); o=rnd.random()*6; V.append(tuple(p+n*q*.15)); w=rnd.uniform(.02,.09)
        for j in range(5): t=o+j*1.2566; V.append(tuple(p+(x*cos(t)+y*sin(t))*q+n*q*.45))
        for j in range(5): F.append([i0,i0+1+j,i0+1+(j+1)%5]); U.append([(kk+.06,.35),(kk+w,.95),(kk+w+.02,.95)])
    A.add(V,F,U,[(rnd.uniform(.5,1),0,0,1) for _ in V],PE)
def dev(A,x,y,a,s,seed,hat=0,z=0.,tilt=0.):   # dev taş baş
    at=at_(a+pi,x,y); n=60; m=44; P=[]
    for i in range(m+1):
        v=i/m; ph=(v-.5)*pi*.985; row=[]
        for j in range(n):
            t=j/n*2*pi; r=cos(ph)**.62; X=.62*r*sin(t); Y=.72*r*cos(t); Z=1.05+1.02*sin(ph); fr=max(0,cos(t)); zf=Z
            on=float(cos(t)>.02)*min(1,max(0,cos(t)*4)); g=lambda cx,cz,wx,wz:math.exp(-((X-cx)/wx)**2-((zf-cz)/wz)**2)*on
            sx=abs(X); Y+=.30*math.exp(-(X/.075)**2)*on*(1 if zf<1.38 else math.exp(-((zf-1.38)/.08)**2))*(max(0,min(1,(1.42-zf)/.42))**.7 if zf>.98 else math.exp(-((zf-.98)/.045)**2))+.10*math.exp(-((sx-.085)/.05)**2-((zf-1.0)/.055)**2)*on   # burun, kanatlar
            Y+=-.20*math.exp(-((sx-.22)/.125)**2-((zf-1.28)/.075)**2)*on+.115*math.exp(-((sx-.215)/.085)**2-((zf-1.265)/.045)**2)*on+.15*math.exp(-((sx-.22)/.20)**2-((zf-1.405-.03*(1-sx*2))/.045)**2)*on   # göz çukuru, göz, kaş
            Y+=.10*math.exp(-((sx-.34)/.12)**2-((zf-1.08)/.10)**2)*on-.06*math.exp(-((sx-.20)/.05)**2-((zf-.90)/.11)**2)*on   # elmacık, yanak çizgisi
            Y+=.085*g(0,.865,.15,.028)+.10*g(0,.765,.13,.032)-.10*g(0,.815,.15,.018)+.12*g(0,.60,.15,.085)   # dudaklar, çene
            if seed%2<1.2: b=max(0,min(1,(.74-zf)/.12))*on; Y+=b*(.16+.035*sin(X*38+3*sin(zf*9)))*(1-.3*(sx/.6)**2); Y+=.06*math.exp(-((sx-.12)/.10)**2-((zf-.885)/.03)**2)*on*(1+.3*sin(X*50))   # kıvırcık sakal, bıyık
            q=1+.03*fbm(X*4+seed,Y*4,Z*4); row.append(at(X*q*s,(Y*q+tilt*(Z-1))*s,z+Z*s))
        P.append(row)
    grid(A,P,lambda i,j:(j/n*2.2*s,i/m*1.4*s),S,[[(.75,0,.25*(1-i/m),1)]*n for i in range(m+1)],closeu=True,flip=True)
    c=at(0,tilt*s,0); 
    if hat==0: lathe(A,[(.62*s,1.50*s),(.66*s,1.55*s),(.62*s,1.68*s),(.48*s,2.2*s),(.26*s,2.75*s),(0,2.95*s)],(c[0],c[1],z),S,18,uvs=.5)
    elif hat==1: lathe(A,[(.64*s,1.48*s),(.68*s,1.52*s),(.70*s,1.98*s),(.62*s,2.05*s),(0,2.05*s)],(c[0],c[1],z),S,18,uvs=.5); [prism(A,affinity.translate(Point(0,0).buffer(.09*s),q*.24*s,1.75*s),lambda u,v,d:at(u,.62*s*math.sqrt(max(0,1-(u/(.72*s))**2))+d+tilt*s*.7,z+v),.10*s,-.05,.02,S,tint=.95) for q in(-1,0,1)]
    else: vring(A,c[0],c[1],[(.60*s,z+1.4*s),(.70*s,z+1.6*s),(.62*s,z+1.95*s),(.3*s,z+2.15*s),(.02,z+2.18*s)],S,22,.6,bump=.10*s)
def sahi(A,at):   # tekerlekli şahi topu, gülle yığını, barut fıçısı
    d=np.array(at(0,1,0))-np.array(at(0,0,0)); u=np.array(at(1,0,0))-np.array(at(0,0,0)); ax=(d*.97+np.array([0,0,.24])); ax/=np.linalg.norm(ax); M_=np.stack([u,np.cross(ax,u),ax],1); lathe(A,[(0,-1.1),(.05,-1.08),(.09,-1.0),(.05,-.94),(.20,-.90),(.27,-.84),(.27,-.72),(.235,-.68),(.235,-.1),(.26,-.08),(.26,.02),(.215,.05),(.19,.85),(.225,.90),(.25,.98),(.25,1.08),(.20,1.14),(.13,1.14),(.12,.7),(0,.7)],at(0,0,.78),GO,26,M_,1.4)
    for s in(-1,1):
        c=np.array(at(s*.48,0,.55)); lathe(A,[(0,-.07),(.13,-.07),(.13,.07),(0,.07)],tuple(c),WO,12,np.stack([d,np.array([0,0,1.]),u],1)); N=18; [rod(A,tuple(c+(d*sin(t)+np.array([0,0,1])*cos(t))*.52),tuple(c+(d*sin(t+6.283/N)+np.array([0,0,1])*cos(t+6.283/N))*.52),.055,WO,6) for t in np.arange(N)/N*6.283]; [rod(A,tuple(c),tuple(c+(d*sin(t)+np.array([0,0,1])*cos(t))*.5),.035,WO,6) for t in np.arange(8)/8*6.283]; rod(A,at(s*.30,-.2,.62),at(s*.22,-1.9,.08),.085,WO,7)
    for k,(w,z) in enumerate(((3,.11),(2,.28),(1,.45))): [lathe(A,[(.11*sin(q),-.11*cos(q)) for q in np.linspace(.01,pi-.01,8)],at(1.35+(i-(w-1)/2)*.22,-.3+(j-(w-1)/2)*.22,z),LE,12,tint=.3) for i in range(w) for j in range(w)]
    barrel(A,*at(-1.5,.2,0)[:2]); barrel(A,*at(-1.5,-.5,0)[:2],0,.8)

ENR={}
def enr(f): ENR[f.__name__]=f; return f
_run=run
def run(name,A,th,sky,LMP,FI=(),So=None,LV=(),**k):
    if name in ENR and not os.environ.get('SADE'): r=ENR[name](A,So,FI,LMP,LV); k.update(r or {})
    print(name,'üçgen ön',sum(len(f)-2 for f in A.f)+sum(len(f)-2 for f in So.f),flush=True); _run(name,A,th,sky,LMP,FI,So,LV,**k)
@enr
def env26(A,So,FI,LMP,LV):   # ERCİYES: bazalt kümbet, buz şelaleleri, donmuş kapılar, balballar
    x,y=fl(0,17.2); kumbet(A,x,y,2.9,4.6,10,BZ,RE,BZ,MA,pi/10,4.0); LMP.append((*fl(0,13.6),2.0,160))
    for a in(.62,-.62): x,y=fl(a,15.0); at=at_(a,x,y); tackapi(A,at,1.45,3.1,5.0,.95,BZ,RE,S,None,FI,LMP); [lathe(A,[(r_,0),(r_*.6,-.3*h_),(.01,-h_)],at(u,-.22,4.62),IC,6,uvs=1.,phase=u) for u,r_,h_ in [(q,rnd.uniform(.03,.07),rnd.uniform(.25,1.0)) for q in np.linspace(-2.2,2.2,19)]]; [vring(A,*at(u,.3,0)[:2],[(.75,5.02),(.6,5.22),(.3,5.36),(.02,5.42)],MA,10,.4,1.,.1) for u in(-1.7,-.6,.6,1.7)]
    for a in(2.3,-2.3,1.4,-1.4):   # kapı yanlarında kırık bazalt sütunlar
        for s in(-1,1): x,y=fl(a+s*.155,14.1); h=rnd.uniform(1.3,3.2); yivli(A,x,y,0,h,.34,BZ,True,a*7+s); vring(A,x,y,[(.36,h-.05),(.30,h+.10),(.02,h+.17)],MA,12,.5,1.,.05)
    for i in range(9): a=rnd.random()*6.28; x,y=fl(a,rnd.uniform(6.2,10.8)); n=rnd.randint(7,10); R_=rnd.uniform(.7,1.5); P=[(x+R_*rnd.uniform(.65,1.1)*sin(j/n*6.28),y+R_*rnd.uniform(.65,1.1)*cos(j/n*6.28)) for j in range(n)]; prism(A,Polygon(P).buffer(0),lambda u,v,d:(u,v,d),.060,-.2,.03,IC,lambda u,v:(u*.5,v*.5))   # buz aynaları
    for a in(.28,-.28,1.0,-1.0,1.85,-1.85,2.72,-2.72):   # balbal: taş atalar
        x,y=fl(a,12.9+.3*(abs(a)>1)); at=at_(a,x,y); h=rnd.uniform(1.5,1.9); P=[]; m=18
        for i in range(13):
            q=i/12; w=.30*(1 if q<.55 else .80+.25*sin((q-.55)/.45*pi))*(1 if q<.95 else .6)-.05*(abs(q-.60)<.05); P.append([at(w*sin(j/m*6.28),.19*cos(j/m*6.28)*(1+.25*(q>.62))-.055*math.exp(-((j/m-.5)/.05)**2-((q-.80)/.06)**2)-.03*math.exp(-((abs(j/m-.5)-.10)/.05)**2-((q-.88)/.025)**2)-.04*math.exp(-((q-.42)/.05)**2)*(abs(j/m-.5)<.28),h*q-.1) for j in range(m)])
        grid(A,P,lambda i,j:(j/m*1.2,i*.12),BZ,[[(.6,.25,.2,1)]*m]*13,closeu=True); vring(A,x,y,[(.24,h-.12),(.20,h+.02),(.02,h+.07)],MA,10,.5,1.,.04)
    for a in(.45,-.45,1.62,-1.62,2.05,-2.05): moloz(A,a,13.6,9,.9,(BZ,S,MA),(.14,.5))
    bordur(A,3.85,4.15,56,(BZ,S)); bordur(A,4.15,4.32,80,(MA,))
    at=at_(0,*fl(0,13.7)); [prism(A,box(-1.5+.0*k,0,1.5,.16*(3-k)),lambda u,v,d,k=k:at(u,.6-.38*k-d+.4,v),.2,-.2,.02,BZ) for k in range(3)]
@enr
def env21(A,So,FI,LMP,LV):   # NEMRUT: tahtlarda oturan dev gövdeler, aslan-kartal kaideleri, steller, sunak yolu
    for i,a in enumerate((0,.235,-.235,.47,-.47)):
        x,y=fl(a,17.6); at=at_(a,x,y); F=lambda u,v,d:at(u,-d,v); s=1.25 if i==0 else 1.1
        for z,w,d in((.0,1.55,1.4),(.85,1.5,1.0),(1.7,1.45,.55),(2.55,1.5,.35),(3.4,1.15,.35)):   # bloklardan örülmüş oturan beden
            for p0,p1 in((-w,-.45),(-.45,.5),(.5,w)): prism(A,box(p0*s,z*s,p1*s,(z+.84)*s),F,d*s*.9+rnd.gauss(0,.02),-1.1,.07,S,dirt=.4)
        for sg in(-1,1): [rod(A,at(sg*.55*s,-1.25*s,.1),at(sg*.55*s,-1.0*s,1.75*s),.34*s,S,10,uvs=.5), rod(A,at(sg*1.15*s,-.3*s,3.3*s),at(sg*1.2*s,-.55*s,2.1*s),.28*s,S,9,uvs=.5), rod(A,at(sg*1.2*s,-.55*s,2.1*s),at(sg*.75*s,-1.15*s,1.95*s),.24*s,S,9,uvs=.5)]
        [rod(A,at(u*s,-.50*s,3.25*s),at(u*.5*s,-1.15*s,1.8*s),.07*s,S,5,uvs=.5) for u in np.linspace(-1.0,1.0,9)]; lathe(A,[(0,0),(.42*s,0),(.40*s,.28*s),(.30*s,.34*s),(0,.36*s)],at(0,.1,4.2*s),S,14,uvs=.5); moloz(A,a+.12,15.9,5,.5,S,(.2,.55))
    for a in(1.25,-1.25,1.95,-1.95,2.65,-2.65):   # geçitlerde kabartmalı stel çiftleri
        for sg in(-1,1):
            x,y=fl(a+sg*.165,14.3); at=at_(a,x,y); F=lambda u,v,d:at(u,-d,v); h=rnd.uniform(2.6,3.4); pl=Polygon([(-.62,-.1),(.62,-.1),(.60,h-.3),(.35,h),(-.1,h-.12),(-.45,h+.06),(-.62,h-.4)]); prism(A,pl,F,.18,-.22,.05,S,dirt=.5); prism(A,box(-.46,.45,.46,h-.62),F,.235,.1,.02,RE,lambda u,v:(u*.66+.17,v*.66)); prism(A,box(-.72,-.1,.72,.34),F,.34,-.36,.05,S); silme(A,F,-.6,.6,h-.60,[(.18,0),(.26,.03),(.30,.08),(.18,.12)],S)
    for i in range(12):   # sunağa çıkan taş yol ve kenar taşları
        y=-3.2-.0*i
    for a in np.linspace(-.30,.30,5): x,y=fl(a,11.9); bx(A,(x,y,.18),(1.55,1.3,.5),S,-a,bev=.05); bx(A,(x*.955,y*.955,.05),(1.7,.5,.28),S,-a,bev=.04)
    for a,r,L,t in((.85,12.9,1.3,.4),(-.85,13.0,1.5,2.0),(1.62,13.2,1.1,1.2),(-1.60,13.0,1.4,.1),(2.95,13.0,1.3,.9),(-2.98,13.2,1.2,2.3)): x,y=fl(a,r); kasnak(A,x,y,.42,L,t,S)
    bordur(A,5.7,6.0,72,(S,BZ)); bordur(A,8.4,8.6,120,(S,),.02)
    for i in range(42): x,y=fl(rnd.random()*6.28,rnd.uniform(11.6,16.6)); s=rnd.uniform(.12,.55); tas(A,x,y,s*.2,s,S,i+.3)
@enr
def env23(A,So,FI,LMP,LV):   # YEL DEĞİRMENLERİ: podima zemin, badanalı evler, kemerli geçitler, begonvilli çardak
    for a,w in((0.,0),):
        pass
    for a in(.72,-.72,1.5,-1.5):   # beyaz badanalı kemerler
        x,y=fl(a,14.5); at=at_(a,x,y); F=lambda u,v,d:at(u,-d,v)
        for p in polys(box(-2.3,-.1,2.3,3.9).difference(arch_poly(1.45,1.9,base=-.3))): prism(A,p,F,0,-.7,.07,MA,lambda u,v:(u*.5,v*.5),dirt=.25)
        for k,p in enumerate(voussoirs(1.45,1.9,.28,8)): prism(A,Polygon(p),F,.07,-.76,.03,S)
        prism(A,box(-2.42,3.9,2.42,4.04),F,.10,-.80,.03,KI,lambda u,v:(u*.66,v*.66)); [grid(A,[[at(u,r,z) for u in np.linspace(-2.45,2.45,8)] for r,z in((-.16,4.02),(.35,4.34),(.86,4.02))],lambda i,j:(j*.46,i*.4),KI,[[(.7,0,.1,1)]*8]*3,flip=f) for f in(False,)]; 
        for s in(-1,1): [blob(So,at(s*(1.9+.25*sin(q*2.3))-.0,-.15-.10*(q%2),2.1+.48*q),.40,PE if q%3 else LF,seed=q+a*3+s,rough=.42,seg=(11,8),uv=pal(4) if q%3 else None,uvs=1.5) for q in range(5)]
    for a,w,h in((1.12,3.4,2.7),(-1.15,3.2,2.9),(1.95,3.6,2.6),(-1.92,3.3,2.8)):   # alçak beyaz ev cepheleri
        x,y=fl(a,16.6); at=at_(a,x,y); F=lambda u,v,d:at(u,-d,v); op=unary_union([affinity.translate(box(-.42,0,.42,1.0),0,-.05).union(Point(0,.95).buffer(.42)),box(-w/2+.45,1.0,-w/2+1.05,1.75),box(w/2-1.05,1.0,w/2-.45,1.75)])
        for p in polys(box(-w/2,-.3,w/2,h).difference(op)): prism(A,p,F,.0,-.35,.08,MA,lambda u,v:(u*.5,v*.5),dirt=.3)
        prism(A,box(-.42,0,.42,1.4),F,-.16,-.25,.01,WO,lambda u,v:(v*.9,u*.9),tint=.2); [prism(A,box(-.42+.28*k-.01,0,-.42+.28*k+.01,1.35),F,-.13,-.2,.005,LE) for k in(1,2)]
        for s in(-1,1):   # mavi kepenkler, saksılar
            uc=s*(w/2-.75); prism(A,box(uc-.30,1.0,uc+.30,1.75),F,-.2,-.25,.01,LM); [prism(A,box(uc+t*.46-.15,1.0,uc+t*.46+.15,1.75),F,.05,.0,.01,TI,lambda u,v:(u*.5,v*.5)) for t in(-1,1)]; prism(A,box(uc-.42,.90,uc+.42,.98),F,.20,-.02,.02,S); p=at(uc,-.13,.98); pot(A,*p,.35,KI); blob(So,(p[0],p[1],p[2]+.30),.20,PE,seed=s+a,rough=.4,seg=(9,6),uv=pal(0 if s>0 else 5))
        for k in range(2): grid(A,[[at(u,r,z) for u in np.linspace(-w/2-.25,w/2+.25,9)] for r,z in(((-.30,h-.05),(.9,h+.75)) if k==0 else ((.9,h+.75),(2.2,h-.05)))],lambda i,j:(j*.3,i*1.0),KI,[[(.6,0,.1,1)]*9]*2)
        bx(A,at(w*.28,.8,h+.9),(.5,.5,.9),MA,-a,bev=.05); tezgah(A,So,at_(a,*fl(a,15.3)),1.5,.6,int(a*7)%5,a) if abs(a)<1.5 else testi(A,*fl(a+.06,15.2),5,1.5)
    for s in(-1,1):   # asma çardak
        a=s*2.62; x,y=fl(a,13.1); at=at_(a,x,y); [rod(A,at(u,r,-.1),at(u,r,2.5),.07,WO,7) for u in(-1.5,1.5) for r in(-.9,.9)]; [rod(A,at(-1.75,r,2.52),at(1.75,r,2.52),.055,WO,6) for r in(-.9,.9)]; [rod(A,at(u,-1.2,2.6),at(u,1.2,2.6),.04,WO,6) for u in np.linspace(-1.5,1.5,7)]; [blob(So,at(rnd.uniform(-1.5,1.5),rnd.uniform(-1,1),2.72),.42,LF,seed=q+a,rough=.45,seg=(10,6),uvs=1.5,sz=.5) for q in range(11)]; [blob(So,at(rnd.uniform(-1.4,1.4),rnd.uniform(-.9,.9),2.32),.11,PE,seed=q,rough=.3,seg=(7,7),uv=pal(3),sz=1.7) for q in range(14)]; bx(A,at(0,.0,.40),(1.7,.7,.07),WO,-a); [bx(A,at(0,r,.24),(1.7,.3,.06),WO,-a) for r in(-.65,.65)]; [rod(A,at(u,0,-.05),at(u,0,.38),.05,WO,6) for u in(-.7,.7)]; pot(A,*at(.3,0,.44),.5,TI)
    x,y=fl(.25,12.2); lathe(A,[(0,0),(.95,0),(1.0,.08),(1.0,.30),(.92,.36),(.16,.36),(.14,.40),(0,.40)],(x,y,0),BZ,30,uvs=.8); lathe(A,[(0,0),(.10,0),(.10,.9),(0,.95)],(x,y,.3),WO,8)   # değirmen taşı
    bordur(A,2.45,2.62,64,(BZ,MA)); moloz(A,2.05,12.6,5,.6,(S,MA)); moloz(A,-2.2,12.6,5,.6,(S,MA))
@enr
def env24(A,So,FI,LMP,LV):   # TAŞ KÖPRÜ: Irgandı gibi çarşılı köprü: dükkânlar, kitabe köşkü, taçkapılar
    for a in(pi/2,-pi/2): x,y=fl(a,14.55); tackapi(A,at_(a,x,y),1.75,3.5,5.6,.95,S,RE,MA,None,FI,LMP)
    for i,a in enumerate((-.62,-.31,0,.31,.62)):   # kuzey yanda ahşap cumbalı dükkânlar
        x,y=fl(a,14.7); at=at_(a,x,y); F=lambda u,v,d:at(u,-d,v); w=3.9; 
        if i==2:   # ortada mermer kitabe köşkü
            prism(A,box(-1.9,-.3,1.9,4.9),F,.0,-.8,.04,MA,lambda u,v:(u*.5,v*.5)); nis(A,F,0,.55,.95,1.9,RE,MA,3); prism(A,box(-.95,.0,.95,.5),F,.55,-.05,.04,MA); prism(A,box(-.75,3.62,.75,4.15),F,.10,-.05,.02,TI,lambda u,v:(u*.5,v*.5)); cerceve(A,F,-.75,3.62,.75,4.15,.07,.15,-.05); [prism(A,box(s*1.58-.2,.3,s*1.58+.2,4.4),F,.07,-.05,.02,RE,lambda u,v:(u*.66,v*.66)) for s in(-1,1)]; mukarnas(A,F,-1.95,1.95,4.55,3,.28,.16,.09,MA); alem(A,at(0,.3,5.15),1.5); LMP.append((*at(0,-1.2,0)[:2],2.0,160)); rod(A,at(0,-.05,.95),at(0,-.35,.90),.04,GO,7); continue
        for s in(-1,1): prism(A,box(s*w/2-.14,-.2,s*w/2+.14,2.45),F,.0,-1.9,.03,WO,lambda u,v:(v*.9,u*.9)); 
        prism(A,box(-w/2,-.2,w/2,2.6),F,-1.75,-1.9,.02,WO,lambda u,v:(v*.9,u*.9)); prism(A,box(-w/2-.1,2.42,w/2+.1,2.60),F,.06,-1.95,.03,WO)
        prism(A,box(-w/2,-.2,w/2,.55),F,-.05,-.25,.03,S); tezgah(A,So,at_(a,*fl(a,14.55)),w-.5,.8,i,a*3)
        for j in range(3): prism(A,box(-w/2+.1,1.0+.48*j,w/2-.1,1.04+.48*j),F,-1.35,-1.75,.01,WO); [pot(A,*at(-w/2+.35+q*.40,1.55,1.04+.48*j),.34+.1*((q+j)%3),[KI,TI,GO][(q*2+j)%3]) for q in range(8)]
        op=unary_union([affinity.translate(box(-.34,.45,.34,1.45),u,2.6) for u in(-1.3,-.43,.43,1.3)])   # üst kat cumba
        for p in polys(box(-w/2,2.6,w/2,4.5).difference(op)): prism(A,p,F,.35,.22,.02,PL if i%2 else WO,lambda u,v:(u*.33,v*.33))
        [prism(A,box(u-.34,3.05,u+.34,4.05),F,.27,.20,.005,LM) for u in(-1.3,-.43,.43,1.3)]; [prism(A,box(u-.02,3.05,u+.02,4.05),F,.36,.26,.005,WO) for u in(-1.3,-.43,.43,1.3)]; [prism(A,box(u-.34,3.05+.33*k-.012,u+.34,3.05+.33*k+.012),F,.36,.26,.004,WO) for u in(-1.3,-.43,.43,1.3) for k in(1,2)]
        for s in(-1,1): prism(A,box(s*w/2-.05,2.6,s*w/2+.05,4.5),F,.35,-1.9,.02,WO,lambda u,v:(v*.9,u*.9)); [rod(A,at(s*(w/2-.3)*q,-.04,2.05),at(s*(w/2-.3)*q,-.33,2.58),.05,WO,6) for q in(.35,1)]
        for k in range(2): grid(A,[[at(u,r,z) for u in np.linspace(-w/2-.3,w/2+.3,11)] for r,z in(((-.85,4.38),(.0,4.95),(.8,5.5)) if k==0 else ((.8,5.5),(2.4,4.4)))],lambda i,j:(j*.28,i*.66),KI,[[(.6,0,.1,1)]*11]*(3 if k==0 else 2)); grid(A,[[at(u,r,z) for u in np.linspace(-w/2-.3,w/2+.3,5)] for r,z in((-.85,4.32),(.0,4.88))],lambda i,j:(j*.9,i*.9),WO,[[(.3,0,.3,1)]*5]*2,flip=True)
        tente(A,So,at_(a,*fl(a,14.65)),w-.1,1.5,2.45,CV if i%2 else TE,.55,True); hang(So,at(0,-.9,1.85),2.3,.8); LMP.append((*at(0,-.9,0)[:2],1.7,70))
    for a in(1.05,-1.05,2.1,-2.1):   # geçit babaları: mukarnas başlıklı taş fener direkleri
        for s in(-1,1): x,y=fl(a+s*.155,13.6); ngon_=prism(A,box(-.34,-.34,.34,.34),lambda u,v,d:(x+u*cos(a)+v*sin(a),y-u*sin(a)+v*cos(a),d),1.9,-.1,.04,S); [lathe(A,[(.34,z),(.46,z+.06),(.46,z+.14),(.34,z+.2)],(x,y,0),MA,4,phase=pi/4-a) for z in(.1,1.7)]; lathe(A,[(0,1.9),(.34,1.9),(.38,2.05),(.30,2.3),(.10,2.55),(.05,2.7),(0,2.72)],(x,y,0),MA,16)
    bordur(A,2.15,2.35,48,(BZ,MA)); bordur(A,8.35,8.62,90,(BZ,S,MA,S)); 
    for a in(pi,2.75,-2.75): moloz(A,a,12.9,4,.7,S,(.1,.3))
    for a in(2.45,-2.45): x,y=fl(a,12.6); testi(A,x,y,6,1.3)
@enr
def env17(A,So,FI,LMP,LV):   # KIZ KULESİ: kale kanatları, çini kuşaklı kule, taçkapı, iskele ve çapalar
    F0=lambda u,v,d:(u,13.6-d,v)
    for z,m in((3.15,TI),):
        prism(A,box(-3.2,z,3.2,z+.55),F0,.06,-.05,.02,TI,lambda u,v:(u*.5,v*.5)); [silme(A,F0,-3.25,3.25,q,PRF[:6]+[(0,.24)],MA) for q in(2.88,3.72)]
    mukarnas(A,F0,-3.2,3.2,4.35,3,.32,.19,.10,MA); [prism(A,box(s*2.95-.24,0,s*2.95+.24,4.3),F0,.10,-.05,.03,MA) for s in(-1,1)]; [nis(A,F0,u,.35,.42,1.15,RE,MA,2) for u in(-.95,.95)]
    for i in range(14): u=-3.2+(i+.5)*6.4/14; prism(A,Polygon([(u-.19,5.25),(u+.19,5.25),(u+.19,5.6),(u,5.85),(u-.19,5.6)]),F0,.10,-.15,.02,MA)
    tower(A,-3.1,18.6,.75,5.2,2.4,S,LE,None,n=18); tower(A,3.1,18.6,.75,5.2,2.4,S,LE,None,n=18); tower(A,-3.1,13.9,.62,4.2,2.4,S,LE,None,n=16); tower(A,3.1,13.9,.62,4.2,2.4,S,LE,None,n=16)
    for j in range(20):   # gövdede çini ve kabartma kuşak
        a=j/20*2*pi; w=1.74*pi/20; C=np.array([0,16.2,0]); f=lambda u,v,d:tuple(C+np.array([cos(a),-sin(a),0])*u+np.array([sin(a),cos(a),0])*(1.74+d)+np.array([0,0,v])); prism(A,box(-w,6.9,w,7.35),f,.05,-.1,.01,TI,lambda u,v:(u*.5+j*.27,v*.5)); prism(A,box(-w,9.3,w,9.8),f,.05,-.1,.01,RE,lambda u,v:(u*.66+j*.36,v*.66)); prism(A,box(-w,6.80,w,6.9),f,.09,-.1,.02,MA); prism(A,box(-w,7.35,w,7.45),f,.09,-.1,.02,MA)
    for s in(-1,1):   # iki yanda revaklı kanatlar
        for k,a in enumerate((.36,.56,.76)):
            x,y=fl(s*a,14.6); at=at_(s*a,x,y); F=lambda u,v,d:at(u,-d,v); op=arch_poly(.95,1.75,base=-.2)
            for p in polys(box(-1.48,-.1,1.48,3.5).difference(op)): z=0; [prism(A,q,F,rnd.gauss(0,.01),-.8,.03,S,dirt=.4) for z in np.arange(-.1,3.5,.5) for q in polys(p.intersection(box(-1.48,z,1.48,min(3.5,z+.5))))]
            for j,p in enumerate(voussoirs(.95,1.75,.26,8)): prism(A,Polygon(p),F,.06,-.84,.025,MA if j%2 else TU)
            silme(A,F,-1.52,1.52,3.45,PRF,MA); prism(A,box(-.95,-.1,.95,2.9),lambda u,v,d:at(u,1.7-d,v),0,-.1,.01,S); tente(A,So,at_(s*a,*fl(s*a,14.55)),2.2,1.0,2.75,TE if k%2 else CV,.35,False); 
            for j in range(6): prism(A,Polygon([(-1.4+.5*j,3.75),(-1.05+.5*j,3.75),(-1.05+.5*j,4.05),(-1.225+.5*j,4.25),(-1.4+.5*j,4.05)]),F,.08,-.3,.02,MA)
            hang(So,at(0,.35,1.9),2.6,.8); LMP.append((*at(0,.2,0)[:2],1.8,90)); tezgah(A,So,at_(s*a,*fl(s*a,15.4)),1.5,.6,k,k) if k==1 else testi(A,*fl(s*a,15.5),4,1.2)
    for a in(1.05,-1.05,2.6,-2.6):   # deniz kapılarında fener babaları
        for s in(-1,1): x,y=fl(a+s*.16,13.7); lathe(A,[(0,0),(.40,0),(.40,.22),(.30,.30),(.27,1.5),(.40,1.66),(.44,1.80),(.30,1.84),(0,1.84)],(x,y,0),MA,8,uvs=.8); FI.append((x,y,1.90,.5)); lathe(A,[(.16,1.84),(.30,1.98),(.26,1.98),(.1,1.86)],(x,y,0),GO,14); LMP.append((x,y,2.3,110))
    for a in(1.8,-1.8):   # ahşap iskele
        at=at_(a,*fl(a,14.4)); [prism(A,box(-1.5,j*.42,1.5,j*.42+.38),lambda u,v,d:at(u,v,d),-.02+rnd.gauss(0,.01),-.10,.015,WO,lambda u,v:(u*.9,v*.9)) for j in range(13)]; [rod(A,at(s*1.45,r,-3),at(s*1.45,r,.75),.11,WO,8) for s in(-1,1) for r in(.6,2.6,4.8)]; [halat(So,*at(s*1.0,4.3,0)[:2]) for s in(-1,1)]
    for a in(2.05,-2.05): capa(A,*fl(a,12.9),a,1.1)
    x,y=fl(pi,12.2); [rod(A,(x+1.3*s,y,-.1),(x+1.3*s,y-.0,2.0),.05,WO,6) for s in(-1,1)]; strip(So,[[(x-1.3+2.6*i/16,y+.1*sin(i*.9)*q,1.95-.35*sin(i/16*pi)-1.1*q) for i in range(17)] for q in np.linspace(0,1,8)],CV,lambda i,j:(j*.12+.35,i*.12),(.5,0,.3,1))   # kuruyan ağ
    bordur(A,2.25,2.42,56,(BZ,MA)); bordur(A,10.05,10.35,110,(TI,MA)); 
@enr
def env16(A,So,FI,LMP,LV):   # YAYLA: kuru taş duvar, su değirmeni, dere, kazan ocağı, kilim ipi, mantarlar
    gz=lambda x,y:-.03+.14*fbm(x*.35,y*.35,2)
    for a0,a1 in((.78,1.15),(-1.28,-.95),(1.48,1.9),(-2.1,-1.55),(2.35,2.75),(-2.75,-2.4)):   # çitin önünde taş duvar
        A_=np.linspace(a0,a1,5); [agac_duvar(A,*fl(p,12.75),*fl(q,12.75),.72,BZ if k%3==0 else S) for k,(p,q) in enumerate(zip(A_,A_[1:]))]
    # su değirmeni: çark, oluk
    a=1.62; x,y=fl(a,16.4); at=at_(a,x,y); C=np.array(at(0,-.9,1.5)); X=np.array(at(1,0,0))-np.array(at(0,0,0)); Z=np.array([0,0,1.]); Y=np.array(at(0,1,0))-np.array(at(0,0,0)); rod(A,tuple(C-Y*.5),tuple(C+Y*1.3),.13,WO,9)
    for e in(-.32,.32):
        for i in range(16): t,u=i/16*2*pi,(i+1)/16*2*pi; p,q=(C+Y*e+(X*sin(g)+Z*cos(g))*1.75 for g in(t,u)); rod(A,tuple(p),tuple(q),.065,WO,6); (rod(A,tuple(C+Y*e),tuple(p),.05,WO,6) if i%2==0 else 0)
    for i in range(16): t=i/16*2*pi; d=X*sin(t)+Z*cos(t); e=X*cos(t)-Z*sin(t); P=[C+d*1.55-Y*.36,C+d*1.55+Y*.36,C+d*1.98+e*.18+Y*.36,C+d*1.98+e*.18-Y*.36]; A.add([tuple(p) for p in P]+[tuple(p+e*.03) for p in P],[[0,1,2,3],[7,6,5,4]],[[(0,0),(.7,0),(.7,.4),(0,.4)]]*2,[(.5,0,.2,1)]*8,WO)
    bx(A,at(0,1.6,1.4),(3.4,2.6,3.2),S,-a,bev=.06,uvs=.5); [grid(A,[[at(u,r,z) for u in np.linspace(-2.1,2.1,8)] for r,z in q],lambda i,j:(j*.4,i*1.1),KI,[[(.6,0,.1,1)]*8]*2) for q in(((-.1,2.95),(1.6,4.2)),((1.6,4.2),(3.3,2.95)))]; [prism(A,Polygon([(-.1,2.9),(3.3,2.9),(1.6,4.1)]),lambda u,v,d,s=s:at(s*(1.65+d),u,v),.0,-.1,.01,WO) for s in(-1,1)]
    bx(A,at(1.9,-.9,3.42),(4.2,.5,.08),WO,-a); [bx(A,at(1.9,-.9+s*.25,3.52),(4.2,.05,.22),WO,-a) for s in(-1,1)]; bx(A,at(1.9,-.9,3.49),(4.1,.42,.05),IC,-a,uvs=.5); [rod(A,at(u,-.9,-.1),at(u,-.9,3.4),.08,WO,7) for u in(2.6,3.8)]
    strip(So,[[at(-.12+.08*w*0+u*.18,-.9+w*.16,3.45-.9*v-.3*v*v) for w in(-1,0,1)] for v,u in((0,0),(.4,-.3),(.8,-.5),(1.2,-.6))],IC,lambda i,j:(j*.3,i*.4),(1,0,0,1)); LMP.append((*at(0,-1.8,0)[:2],1.6,80))
    for i in range(60): t=i/59; aa=1.45+.35*sin(t*3); r=16.9-5.2*t*0; 
    # üç ayaklı ocakta bakır kazan
    for a,r in((-.95,8.6),): x,y=fl(a,r); [tas(A,x+.62*sin(q),y+.62*cos(q),.08,.20,BZ,q+1) for q in np.arange(0,6.28,.62)]; [rod(A,(x+.7*sin(q),y+.7*cos(q),-.05),(x,y,1.75),.035,WO,6) for q in(0,2.09,4.19)]; rod(A,(x,y,1.7),(x,y,1.05),.012,LE,4); lathe(A,[(0,0),(.20,.03),(.34,.16),(.36,.32),(.31,.44),(.35,.47),(.29,.47),(0,.36)],(x,y,.60),GO,20,uvs=1.5); [rod(A,(x+.4*sin(q),y+.4*cos(q),.06),(x-.1*sin(q),y-.1*cos(q),.20),.05,WO,6,tint=.1) for q in(.4,1.5,2.6,3.9,5.1)]; FI.append((x,y,.12,.8)); LMP.append((x,y,.6,170))
    # kilim ve çamaşır ipi
    for a in(-1.72,2.1): at=at_(a,*fl(a,11.9)); [rod(A,at(s*1.8,0,-.1),at(s*1.8,0,2.1),.05,WO,6) for s in(-1,1)]; rod(So,at(-1.8,0,2.02),at(1.8,0,2.02),.012,CV,4); [strip(So,[[at(u0+(u-.5)*1.05,-.03*sin(u*7)*v,2.02-1.35*v) for u in np.linspace(0,1,7)] for v in np.linspace(0,1,7)],m,lambda i,j:(j/6,i/6) if m==CP else (j*.2,i*.2),(.9,0,0,1)) for u0,m in((-1.1,CP),(.1,TE),(1.15,CP))]
    for i in range(70):   # orman mantarları, taşlar
        x,y=fl(rnd.random()*6.28,rnd.uniform(1.7,2.4) if i%3==0 else rnd.uniform(11.4,13.2)); s=rnd.uniform(.5,1.2); lathe(So,[(0,0),(.022*s,0),(.018*s,.07*s),(.016*s,.08*s)],(x,y,gz(x,y)),MA,6); lathe(So,[(.016*s,.07*s),(.06*s,.075*s),(.052*s,.105*s),(.028*s,.13*s),(0,.135*s)],(x,y,gz(x,y)),PE,9,uvs=.3) if i%2 else tas(A,x,y,gz(x,y),.16*s,BZ if i%4 else S,i)
    for a in(.5,-.55,2.95): x,y=fl(a,11.6); [rod(A,(x-.9*cos(a)+.02*j,y+.9*sin(a),.14+.25*(j//5)),(x+.0*cos(a)+.02*j,y-.0*sin(a)+.0,.14+.25*(j//5)),.01,BA,4) for j in range(0)]; [lathe(A,[(0,-.40),(.12,-.40),(.12,.40),(0,.40)],(x+cos(a)*.25*(j%6-2.5),y-sin(a)*.25*(j%6-2.5),.12+.215*(j//6)),BA,8,fr_(a),.6,rnd.random()) for j in range(22)]   # odun istifi
    return dict(ivy=())

@enr
def env3(A,So,FI,LMP,LV,G=(.66,-.66,2.52,-2.52,1.32,-1.32),top=(1.68,-1.68),aski=(1.02,-1.05,2.15),on=.50):   # OTAĞ: zokak duvarları, tuğlar, ahşap nöbet kapıları, mehter, zırh askıları, şahi top
    yak=lambda a,w:any(abs(((a-g)+pi)%(2*pi)-pi)<w for g in G)
    n=44
    for i in range(n):   # zokak: işlemeli kumaş pano çit
        a=((i+.5)/n*2*pi+pi)%(2*pi)-pi
        if yak(a,.19) or abs(a)<on: continue
        R_=15.9; a0,a1=a-pi/n,a+pi/n; X=np.linspace(a0,a1,9); m=TE if i%3 else CV; P=[[(R_*sin(t)*(1+.006*sin(k*3.1)*q),R_*cos(t)*(1+.006*sin(k*3.1)*q),.12+2.05*(1-q)-.05*sin(k/8*pi)*(1-q)) for k,t in enumerate(X)] for q in np.linspace(0,1,5)]; grid(A,P,lambda i_,j:(j/8*1.15+i*.37,i_*.27),m,[[(.9,0,.25*q,1)]*9 for q in np.linspace(0,1,5)]); grid(A,P,lambda i_,j:(j/8*1.15+i*.37,i_*.27),m,[[(.5,0,.3,1)]*9]*5,flip=True)
        x,y=fl(a0,R_); rod(A,(x,y,-.2),(x,y,2.45),.055,WO,7); lathe(A,[(0,0),(.05,.02),(.075,.09),(.04,.17),(0,.24)],(x,y,2.44),GO,10)
        silme(So,lambda u,v,d:((R_-.03-d)*sin(a0+u),(R_-.03-d)*cos(a0+u),v),0,a1-a0,2.05,[(0,0),(.03,.02),(.03,.09),(0,.11)],GO,8.,5)
    for a in G:   # nöbet kapısı: direkler, kumaş saçak, çift tuğ
        x,y=fl(a,15.4); at=at_(a,x,y)
        for sg in(-1,1):
            rod(A,at(sg*1.75,0,-.2),at(sg*1.75,0,3.5),.11,WO,10); [lathe(A,[(.11,-.05),(.155,-.03),(.155,.03),(.11,.05)],at(sg*1.75,0,z),GO,12) for z in(.5,1.8,3.1)]; p=at(sg*1.75,0,3.5); rod(A,p,(p[0],p[1],5.0),.045,WO,7); lathe(A,[(0,0),(.11,.03),(.15,.14),(.10,.26),(.04,.34),(0,.40)],(p[0],p[1],4.95),GO,14)
            for k,z in enumerate((4.9,4.35)):
                for q in range(16): t=q/16*6.28; strip(So,[[(p[0]+sin(t+w*.16)*(.05+.10*v**.7),p[1]+cos(t+w*.16)*(.05+.10*v**.7),z-.55*v) for w in(-1,1)] for v in(0,.35,.7,1)],LE if k else CV,lambda i,j:(j*.05,i*.2),(.25 if k else .9,0,0,1))
        rod(A,at(-1.95,0,3.25),at(1.95,0,3.25),.09,WO,8); X=np.linspace(-1.8,1.8,19); strip(So,[[at(u,-.06,3.22-v*(.50+.16*abs(cos(u*2.6)))) for u in X] for v in(0,.33,.66,1)],TE,lambda i,j:(X[j]*.5,i*.12),(.9,0,0,1)); torch(A,*at(1.75,-.30,2.1),FI,LMP,.5,120)
    for a,r in[(q,13.2) for q in aski]:   # zırh ve miğfer askıları
        x,y=fl(a,r); at=at_(a,x,y); rod(A,at(0,0,-.1),at(0,0,1.75),.05,WO,7); rod(A,at(-.42,0,1.38),at(.42,0,1.38),.045,WO,7); lathe(A,[(.17,.62),(.24,.75),(.25,1.0),(.29,1.25),(.25,1.42),(.09,1.5),(0,1.5)],(x,y,.0),LE,16,uvs=2,tint=.9); lathe(A,[(.255,.98),(.275,1.0),(.275,1.06),(.255,1.08)],(x,y,0),GO,16); lathe(A,[(.15,1.62),(.155,1.72),(.13,1.86),(.06,1.99),(.02,2.05),(.012,2.18),(0,2.2)],(x,y,0),LE,16,uvs=2,tint=1.); lathe(A,[(.15,1.60),(.165,1.62),(.165,1.67),(.15,1.69)],(x,y,0),GO,16); [lathe(A,[(0,-.03),(.13,-.02),(.15,.03),(.09,.10),(0,.12)],at(s*.36,0,1.38),LE,12,uvs=2,tint=1.) for s in(-1,1)]
    for a in top: sahi(A,at_(a,*fl(a,13.3)))
    for i in range(36): x,y=fl(rnd.random()*6.28,rnd.uniform(10.5,16.5)); s=rnd.uniform(.05,.22); tas(A,x,y,s*.2,s,(S,BZ)[i%2],i+.7)

def ara(G,k=1,ic=.20):   # geçitlerin arasındaki boş açılar
    g=sorted(((q+pi)%(2*pi)-pi) for q in set(G)); R=[]
    for a,b in zip(g,g[1:]+[g[0]+2*pi]):
        for i in range(k): q=a+ic+(b-a-2*ic)*((i+.5)/k); R.append((q+pi)%(2*pi)-pi)
    return R
def lale_saksi(A,So,x,y,k=0,s=1.): lathe(A,[(0,0),(.20*s,0),(.22*s,.04*s),(.14*s,.10*s),(.13*s,.16*s),(.30*s,.34*s),(.34*s,.52*s),(.38*s,.56*s),(.38*s,.60*s),(.31*s,.60*s),(0,.54*s)],(x,y,0),MA if k%2 else TI,18,uvs=1.); blob(So,(x,y,.82*s),.34*s,PE,seed=x+y,rough=.35,seg=(9,7),uv=pal((0,4,2,3,1)[k%5]))
def sedir(A,at,w=1.8): prism(A,box(-w/2,.38,w/2,.47),lambda u,v,d:at(u,-d,v),.26,-.26,.03,MA); [prism(A,box(s*w*.36-.09,0,s*w*.36+.09,.38),lambda u,v,d:at(u,-d,v),.20,-.20,.03,MA) for s in(-1,1)]
def avize(A,So,FI,LMP,z=5.5,zt=9.,R=(2.6,1.5),n=(20,12)):   # top kandil: iç içe altın halkalarda cam kandiller
    for r,m,dz in zip(R,n,(0,.55)):
        for q in(-.05,.05): lathe(So,[(r-.03,q-.02),(r+.03,q-.02),(r+.03,q+.02),(r-.03,q+.02)],(0,0,z+dz),GO,48)
        for i in range(m):
            a=i/m*2*pi; x,y=fl(a,r); rod(So,(x,y,z+dz-.05),(x,y,z+dz-.30),.008,GO,4); lathe(So,[(0,-.17),(.035,-.15),(.05,-.06),(.035,0),(.075,.09),(.068,.09),(0,-.02)],(x,y,z+dz-.33),LM,10); 
            if i%2==0: rod(So,(x,y,z+dz+.05),(x*.10,y*.10,z+dz+1.5),.009,GO,4)
            if i%5==0 and len(FI)<30: FI.append((x,y,z+dz-.28,.10))
    rod(So,(0,0,z+.55),(0,0,zt),.018,GO,6); lathe(So,[(0,-.25),(.05,-.2),(.16,0),(.05,.2),(0,.25)],(0,0,z+1.9),GO,16); LMP.append((0,0,z-.5,420))
def salon(A,So,FI,LMP,cap=MA,kus=TI,yer=(MA,BZ),av=True,PR=7.6,PH=4.0,lam=RE,sutun=False):   # hall() kullanan kubbeli mekânların ortak zenginliği
    for i in range(8):
        a=(i+.5)*pi/4; cx,cy=fl(a,PR)
        if sutun:   # yuvarlak sütun: mukarnas başlık, burmalı bilezikler, yivli alt gövde, çini kuşak
            for q in range(8):
                b=a+q*pi/4; n=np.array([sin(b),cos(b),0]); t=np.array([cos(b),-sin(b),0]); F=lambda u,v,d,n=n,t=t:tuple(np.array([cx,cy,0])+t*u*(1+d*.9)+n*(.31+d)+np.array([0,0,v])); mukarnas(A,F,-.135,.135,PH-.62,3,.135,.15,.055,cap)
            f=lambda j:.315*(1-.06*(.5+.5*cos(j/48*2*pi*12))**3*2); grid(A,[[(cx+f(j)*sin(j/48*6.2832),cy+f(j)*cos(j/48*6.2832),z) for j in range(48)] for z in(.40,.8,1.25)],lambda i_,j:(j*.03,i_*.3),MA,[[(.8,.15*(j%4==0),.15*(j%4==2),1) for j in range(48)]]*3,closeu=True,flip=True); lathe(A,[(.30,1.52),(.322,1.53),(.322,1.97),(.30,1.98)],(cx,cy,0),kus,32,uvs=.5)
            for z in(.36,1.27,1.50,2.0,PH-.68): lathe(A,[(.30,z-.045),(.345,z-.03),(.36,z),(.345,z+.03),(.30,z+.045)],(cx,cy,0),GO,28)
            continue
        for q in range(4):
            b=a+q*pi/2; n=np.array([sin(b),cos(b),0]); t=np.array([cos(b),-sin(b),0]); F=lambda u,v,d,n=n,t=t:tuple(np.array([cx,cy,0])+t*u+n*(.62+d)+np.array([0,0,v])); mukarnas(A,F,-.62,.62,PH-.52,3,.21,.15,.05,cap); prism(A,box(-.50,1.05,.50,PH-.80),F,.035,-.05,.015,lam,lambda u,v:(u*.66+i*.3,v*.66)); cerceve(A,F,-.50,1.05,.50,PH-.80,.05,.055,-.05,cap)
        for q in range(4): b=a+q*pi/2; t=np.array([cos(b),-sin(b)]); n=np.array([sin(b),cos(b)]); p=np.array([cx,cy])+(n+t)*.60; lathe(A,[(0,0),(.075,0),(.085,.08),(.055,.14),(.055,PH-.75),(.085,PH-.68),(.085,PH-.58),(0,PH-.58)],(p[0],p[1],.02),cap,10,uvs=1.)
    F=lambda u,v,d:((13.6-d)*sin(u),(13.6-d)*cos(u),v)
    for i in range(16):   # gözler arasında çini kuşak ve kandillik
        b=(i+.5)*pi/8; u0,u1=b-.045,b+.045; prism(A,box(u0,1.0,u1,3.2),F,.04,-.05,.008,kus,lambda u,v:(u*6.8,v*.5)); silme(A,F,b-.06,b+.06,3.22,PRF,cap,6.8,3); silme(A,F,b-.06,b+.06,.78,PRF[:6]+[(0,.22)],cap,6.8,3)
    F2=lambda u,v,d:((13.55-d)*sin(u),(13.55-d)*cos(u),v); [silme(A,F2,i*pi/8-pi/16,i*pi/8+pi/16,4.35,PRF,cap,6.8,7) for i in range(16)]
    bordur(A,5.62,5.95,64,yer,.034); bordur(A,5.98,6.10,90,(yer[0],),.032)
    for i in range(8):   # köşe üçgenlerinde altın güneş madalyonu
        a=(i+.5)*pi/4; at=at_(a,*fl(a,6.72)); c=np.array(at(0,0,6.15)); n=np.array(at(0,-1,-.35))-np.array(at(0,0,0)); n/=np.linalg.norm(n); u=np.array(at(1,0,0))-np.array(at(0,0,0)); M_=np.stack([u,np.cross(n,u),n],1); lathe(A,[(0,.06),(.10,.055),(.14,.03),(.30,.03),(.34,.06),(.40,.06),(.44,.02),(.44,-.05)],tuple(c),GO,24,M_,1.5); lathe(A,[(.15,.035),(.30,.035)],tuple(c),kus,24,M_,1.5)
    if av: avize(A,So,FI,LMP)
@enr
def env8(A,So,FI,LMP,LV):   # HAMAM
    salon(A,So,FI,LMP,MA,TI,(TI,MA),True,sutun=True)
    for a in(i*pi/8 for i in range(16) if (i-2)%4): x,y=fl(a,12.5); at=at_(a,x,y); [lathe(A,[(0,0),(.34,0),(.34,.06),(.26,.14),(.24,.40),(.40,.58),(.46,.72),(.44,.76),(.36,.72),(.30,.60),(0,.55)],at(0,.15,0),MA,16,uvs=1.), lathe(A,[(0,.0),(.36,.0)],at(0,.15,.67),IC,16), rod(A,at(0,.95,1.1),at(0,.45,1.0),.035,GO,8), lathe(A,[(0,0),(.10,.0),(.13,.05),(.10,.08),(0,.05)],at(.55,.1,.0),GO,12)]
    for i in range(6): a=rnd.random()*6.28; x,y=fl(a,rnd.uniform(4.2,5.2)); 
@enr
def env10(A,So,FI,LMP,LV):   # KÜTÜPHANE
    salon(A,So,FI,LMP,MA,TI,(MA,BZ))
    for a in(.38,-.38,1.18,-1.18,1.96,-1.96,2.75,-2.75):   # rahle, kitap yığını, küre, mum
        x,y=fl(a,11.3); at=at_(a,x,y); [prism(A,Polygon([(-.34,0),(-.24,0),(.34,.62),(.24,.62)]),lambda u,v,d,s=s:at(d,u*s,v),.24,-.24,.01,WO) for s in(-1,1)]; [strip(So,[[at(u,(.02+.30*q)*s,.56+.14*q+.03*sin(q*3.1)) for u in(-.26,.26)] for q in(0,.5,1)],CV,lambda i,j:(j*.1,i*.1)) for s in(-1,1)]; [bx(A,at(.75,rnd.gauss(0,.03),.05+.09*k),(.36,.27,.08),[TE,LE,WO,GO][k%4],-a+rnd.gauss(0,.2),bev=.015,uvs=2.) for k in range(rnd.randint(3,7))]; c=at(-.75,0,0); lathe(A,[(0,0),(.16,0),(.14,.03),(.04,.07),(.03,.6),(.09,.66),(.10,.70),(.02,.70),(.02,.86),(0,.86)],c,GO,14); FI.append((c[0],c[1],.88,.12)) if len(FI)<31 else 0
@enr
def env15(A,So,FI,LMP,LV):   # TAHT ODASI
    salon(A,So,FI,LMP,GO,TI,(GO,BZ),sutun=True); [lale_saksi(A,So,*fl(a,11.9),k,1.15) for k,a in enumerate((.40,-.40,1.18,-1.18,1.96,-1.96,2.72,-2.72))]
@enr
def env18(A,So,FI,LMP,LV):   # TOPHANE: tuğla kuşaklar, top namluları, körük, kalıplar
    salon(A,So,FI,LMP,S,TU,(BZ,TU),False,lam=TU)
    for a in(.40,-.40,1.96,-1.96): sahi(A,at_(a,*fl(a,11.6)))
    for a in(1.18,-1.18): at=at_(a,*fl(a,11.6)); [lathe(A,[(0,-1.2),(.16,-1.15),(.22,-1.),(.22,.4),(.17,.5),(.15,1.15),(.19,1.2),(.19,1.3),(0,1.3)],at(.5*(k%3)-.5+.25*(k>2),0,.22+.40*(k>2)),GO if k%2 else LE,16,np.stack([np.array(at(1,0,0))-np.array(at(0,0,0)),np.array([0,0,1.]),np.array(at(0,1,0))-np.array(at(0,0,0))],1)) for k in range(5)]
    for a in(2.75,-2.75): at=at_(a,*fl(a,11.5)); bx(A,at(0,0,.45),(1.2,.8,.9),WO,-a,bev=.05); [lathe(A,[(.45,k*.07),(.52,k*.07+.035),(.45,k*.07+.07)],at(0,0,.9),LE,16) for k in range(6)]; bx(A,at(0,0,1.36),(1.2,.9,.08),WO,-a); rod(A,at(0,-.5,1.0),at(0,-1.0,.5),.06,GO,8); bx(A,at(1.15,-.1,.35),(.34,.5,.7),WO,-a); bx(A,at(1.15,-.1,.80),(.70,.24,.22),LE,-a,bev=.04)
@enr
def env25(A,So,FI,LMP,LV):   # DARPHANE: akçe yığınları, tartılar
    salon(A,So,FI,LMP,GO,RE,(GO,BZ))
    for k,a in enumerate((.40,-.40,1.18,-1.18,1.96,-1.96,2.75,-2.75)):
        at=at_(a,*fl(a,11.6)); tezgah(A,So,at,1.7,.8,1,a)
        for i in range(26): u,r=rnd.uniform(-.7,.7),rnd.uniform(-.3,.3); h=rnd.randint(2,9)*.012; x,y,z=at(u,r,.757); lathe(A,[(0,0),(.035,0),(.035,h),(0,h)],(x,y,z),GO,9,uvs=3)
        x,y,z=at(1.25,0,0); lathe(A,[(0,0),(.42,0),(.44,.05),(.40,.34),(0,.34)],(x,y,z),WO,14); [lathe(A,[(0,-.006),(.05,-.006),(.05,.006),(0,.006)],(x+rnd.gauss(0,.15),y+rnd.gauss(0,.15),.37+rnd.random()*.06),GO,8,np.array(Euler((rnd.gauss(0,.5),rnd.gauss(0,.5),0)).to_matrix())) for _ in range(34)]
@enr
def env29(A,So,FI,LMP,LV):   # HARİTAHANE
    salon(A,So,FI,LMP,MA,TI,(MA,TI))
    for k,a in enumerate((1.18,-1.18,2.75,-2.75)): at=at_(a,*fl(a,11.5)); [rod(A,at(-.5+.13*q,.1,.10+.14*(q%3)),at(-.5+.13*q+.1,-.9,.12+.14*(q%3)),.055,CV,9) for q in range(9)]; c=at(.9,0,0); lathe(A,[(0,0),(.22,0),(.18,.04),(.05,.10),(.04,.75),(.10,.80),(0,.82)],c,GO,14); lathe(A,[(.26*sin(q),-.26*cos(q)) for q in np.linspace(.01,pi-.01,11)],(c[0],c[1],1.12),TI,20,uvs=1.); lathe(A,[(.28,-.02),(.32,-.02),(.32,.02),(.28,.02)],(c[0],c[1],1.12),GO,24)
@enr
def env5(A,So,FI,LMP,LV):   # KAPALIÇARŞI
    for k,i in enumerate(i for i in range(16) if (i-2)%4):
        a=i*pi/8; at=at_(a,*fl(a,12.1)); 
        if k%3==0: tezgah(A,So,at,1.5,.7,k,a)
        elif k%3==1: [rod(A,at(-.55+.28*q,.25,.0),at(-.5+.28*q,.05,1.5+.1*(q%2)),.13,CP,12,uvs=.8) for q in range(5)]
        else: testi(A,*at(0,0,0)[:2],6,1.3,GO)
        for q in range(3): p=at(-.6+.6*q,.45,3.05+.18*(q%2)); hang(So,p,4.4,.75)
    bordur(A,5.62,5.95,64,(TI,MA),.034)
@enr
def env2(A,So,FI,LMP,LV):   # SAHİL KALESİ
    for a in(.95,-.95,2.45,-2.45,2.95): x,y=fl(a,11.9); sahi(A,at_(a,x,y))
    for a in(1.40,-1.40,1.80,-1.80): capa(A,*fl(a,12.0),a,.95); moloz(A,a+.07,12.1,3,.5,(S,BZ))
    bordur(A,5.0,5.22,70,(BZ,S,RE),.014); bordur(A,9.35,9.62,120,(BZ,S,S),.014)
    for a in(.62,-.62,2.2,-2.2): halat(So,*fl(a,11.6),4); testi(A,*fl(a+.07,12.0),3,1.2)
@enr
def env4(A,So,FI,LMP,LV):   # HAS BAHÇE: güllü kemerler, mermer sedirler, çiçekli vazolar
    for a in(1.2,-1.2,2.2,-2.2):
        at=at_(a,*fl(a,13.0)); T=np.linspace(0,pi,13); [rod(A,at(1.5*cos(p),r,1.9+1.5*sin(p)*.9),at(1.5*cos(q),r,1.9+1.5*sin(q)*.9),.045,WO,6) for r in(-.4,.4) for p,q in zip(T,T[1:])]; [rod(A,at(s*1.5,r,-.1),at(s*1.5,r,1.9),.055,WO,7) for s in(-1,1) for r in(-.4,.4)]; [rod(A,at(1.5*cos(p),-.45,1.9+1.35*sin(p)),at(1.5*cos(p),.45,1.9+1.35*sin(p)),.03,WO,5) for p in T]
        [blob(So,at(1.55*cos(p),rnd.gauss(0,.12),1.9+1.42*sin(p)),.38,PE if i%3 else LF,seed=i+a,rough=.42,seg=(9,7),uv=pal((0,2,4)[i%3]) if i%3 else None,uvs=1.5) for i,p in enumerate(np.linspace(.0,pi,11))]; [blob(So,at(s*1.55,0,.5+.5*k),.30,LF if k%2 else PE,seed=k+s,rough=.42,seg=(8,6),uv=None if k%2 else pal(0),uvs=1.5) for s in(-1,1) for k in range(3)]
    for k,a in enumerate((.75,-.75,1.7,-1.7,2.7,-2.7)): at=at_(a,*fl(a,12.0)); sedir(A,at); [lale_saksi(A,So,*at(s*1.35,0,0)[:2],k+(s>0)) for s in(-1,1)]
@enr
def env6(A,So,FI,LMP,LV):   # KERVANSARAY: yük balyaları, semerler, bazalt kuşak, araba
    for k,a in enumerate(ara((.942,1.885,2.827,-.942,-1.885,-2.827,0),1,.25)):
        at=at_(a,*fl(a,11.0)); [sack(A,*at(-.5+.6*q,rnd.gauss(0,.1),0),1.3) for q in range(3)]; bx(A,at(.9,.1,.35),(.9,.7,.7),CP,-a+.1,bev=.14,uvs=.9); bx(A,at(.95,.1,.95),(.7,.6,.45),TE,-a-.1,bev=.14,uvs=.9); [rod(So,at(.9+u,-.27,.0),at(.9+u,-.27,.72),.014,CV,5) for u in(-.25,.25)]; testi(A,*at(-1.1,0,0)[:2],3,1.1)
        c=np.array(at(-1.7,.2,.55)); grid(A,[[tuple(c+np.array(at(.45*cos(t)*(1+.15*s*s),.55*s,.35*sin(t)+.18*abs(s)**2))-np.array(at(0,0,0))) for t in np.linspace(.0,pi,9)] for s in np.linspace(-1,1,7)],lambda i,j:(j*.15,i*.2),CP,None)
    bordur(A,5.3,5.6,64,(BZ,S),.02)
@enr
def env7(A,So,FI,LMP,LV):   # TERSANE
    for a in(2.1,-2.1,.95,-.95): capa(A,*fl(a,12.2),a,1.15)
    for a in(1.5,-1.5,2.9): at=at_(a,*fl(a,12.3)); tezgah(A,So,at,1.8,.8,1,a); [rod(A,at(-.6+.3*q,.1,.78),at(-.5+.3*q,-.25,.80),.02,LE,5) for q in range(5)]
    for s in(-1,1):   # yarım kayık iskeleti
        a=s*2.35; at=at_(a,*fl(a,11.9)); L=1.9; rod(A,at(-L,0,.35),at(L,0,.35),.07,WO,7); [[rod(A,at(-L+.38*i,.62*sg*sin(p)*(1-abs(i/5-1)**2.4*.9),.35+.62*(1-cos(p))),at(-L+.38*i,.62*sg*sin(q)*(1-abs(i/5-1)**2.4*.9),.35+.62*(1-cos(q))),.03,WO,5) for p,q in zip(np.linspace(0,1.5,5),np.linspace(0,1.5,5)[1:])] for i in range(11) for sg in(-1,1)]; [bx(A,at(u,0,.15),(.16,1.1,.3),WO,-a) for u in(-1.1,1.1)]
    [halat(So,*fl(a,12.5),5) for a in(.5,-.5,2.7,-2.7)]; x,y=fl(pi,12.4); strip(So,[[(x-1.6+3.2*i/16,y+.1*sin(i*.9)*q,2.1-.35*sin(i/16*pi)-1.2*q) for i in range(17)] for q in np.linspace(0,1,8)],CV,lambda i,j:(j*.12+.35,i*.12),(.5,0,.3,1)); [rod(A,(x+1.65*s,y,-.1),(x+1.65*s,y,2.2),.06,WO,7) for s in(-1,1)]
    bordur(A,8.55,8.8,110,(BZ,S,S),.05)
@enr
def env9(A,So,FI,LMP,LV):   # ÇÖL VAHASI: kumtaşı taçkapılar, bedevi çardakları, hurma sepetleri, seramik kuşaklı havuz
    for a in(.85,-.85,2.75,-2.75): tackapi(A,at_(a,*fl(a,14.6)),1.5,3.1,4.9,.8,SA,RE,SA)
    for k,a in enumerate((1.38,-1.38,.38,-.38)):
        at=at_(a,*fl(a,12.9)); tente(A,So,at,3.0,2.0,2.5,TE if k%2 else CV,.45); [rod(A,at(s*1.45,0,-.1),at(s*1.45,0,2.5),.05,WO,7) for s in(-1,1)]; carpet(So,*at(0,-1.0,0)[:2],2.4,1.6,-a,.06); [cushion(A,*at(-.8+.8*q,-.45,.02),1.,-a+rnd.gauss(0,.1),TE if q%2 else CP) for q in range(3)]; lathe(A,[(0,0),(.34,0),(.36,.03),(.36,.05),(0,.05)],at(.1,-1.25,.22),GO,20); [rod(A,at(.1+.2*sin(q),-1.25+.2*cos(q),0),at(.1+.2*sin(q),-1.25+.2*cos(q),.22),.02,WO,5) for q in(0,2.1,4.2)]; pot(A,*at(.1,-1.2,.27),.45,GO)
    for a in(2.3,-2.3,1.65,-1.65): testi(A,*fl(a,12.6),7,1.6); moloz(A,a+.12,13.3,4,.6,SA)
    bordur(A,2.75,3.0,44,(TI,S),.05)
@enr
def env11(A,So,FI,LMP,LV):   # ZİNDAN: tuğla sağır kemerler, prangalar, işkence değil esaret eşyası: zincir, kütük, kova
    W=lambda u,v,d:((13.55-d)*sin(u/13.6),(13.55-d)*cos(u/13.6),v)
    for a in ara((.62,-.62,1.57,-1.57,2.5,-2.5,0,pi),1,.2): nis(A,W,a*13.6,2.9,.55,1.1,TU,S,2)
    F=lambda u,v,d:W(u*13.6,v,d)
    for i in range(48): b=(i+.5)/48*2*pi-pi; silme(A,F,b-pi/48,b+pi/48,2.50,PRF,S,6.8,3) if not any(abs(((b-g)+pi)%(2*pi)-pi)<.17 for g in(.62,-.62,1.57,-1.57,2.5,-2.5)) else 0
    for a in(1.05,-1.05,2.05,-2.05,.3,-.3):
        at=at_(a,*fl(a,13.0)); [[lathe(A,[(.055,-.014),(.083,-.014),(.083,.014),(.055,.014)],at(s*.5+.02*sin(k),.35-.05*k*(k>6),1.9-.12*k if k<15 else .05),LE,8,(np.array([[1,0,0],[0,0,-1],[0,1,0]]) if k%2 else np.array([[0,0,1],[0,1,0],[-1,0,0]])),2) for k in range(15)] for s in(-1,1)]; lathe(A,[(0,0),(.22,0),(.22,.02),(.20,.20),(0,.20)],at(0,-.3,0),LE,16)
    bordur(A,5.0,5.3,64,(BZ,S),.022); bordur(A,9.6,9.9,110,(BZ,),.02); [moloz(A,a,12.4,5,.7,(S,BZ,TU),(.08,.3)) for a in(.95,-1.1,2.1,-2.0,2.9)]
@enr
def env12(A,So,FI,LMP,LV):   # KAPADOKYA: kayaya oyulmuş kilise-han cephesi, Avanos çömlekleri, bağ duvarı
    tackapi(A,at_(0,*fl(0,14.4)),1.2,2.9,4.9,1.6,SA,RE,SA,None,FI,LMP); F=lambda u,v,d:(u,14.4-d,v); [nis(A,F,s*2.05,.6,.42,1.3,RE,SA,2) for s in(-1,1)]
    for a in(.95,-.95,1.8,-1.8,2.7,-2.7):
        at=at_(a,*fl(a,12.5)); tezgah(A,So,at,1.7,.8,4,a) if abs(a)<1 or abs(a)>2.5 else testi(A,*at(0,0,0)[:2],11,1.8); A0=a+.14; agac_duvar(A,*fl(A0,13.3),*fl(A0+.16,13.3),.7,SA)
    for a in(.28,-.28): lale_saksi(A,So,*fl(a,12.4),0,1.2)
    bordur(A,5.3,5.6,64,(BZ,S),.02)
@enr
def env13(A,So,FI,LMP,LV):   # GALATA: çini alınlık, Hezarfen'in işliği, yedek kanat iskeleti
    F=lambda u,v,d:((13.95-d)*sin(u),(13.95-d)*cos(u),v)
    for a in ara((1.05,-1.05,1.83,-1.83,2.62,-2.62),1,.15): at=at_(a,*fl(a,12.3)); tezgah(A,So,at,1.9,.9,4,a); [rod(So,at(-.5+.2*q,0,.80),at(-.3+.2*q,-.3,.80),.03,CV,7) for q in range(4)]; 
    for s in(-1,1):
        at=at_(s*.48,*fl(s*.48,12.4)); [rod(A,at(0,0,2.6),at(s*(-2.0+.45*q),.05,1.0+.10*q*q*.4),.018,WO,5) for q in range(8)]; rod(A,at(0,0,0),at(0,0,2.7),.05,WO,7); lathe(A,[(0,0),(.3,0),(.26,.05),(0,.08)],at(0,0,0),WO,10)
        c=at_(s*2.25,*fl(s*2.25,12.2))(0,0,0); lathe(A,[(0,0),(.30,0),(.26,.06),(.07,.12),(.06,.95),(0,.95)],c,GO,16); rod(A,(c[0]-.1,c[1]-.5*s,1.0),(c[0]+.1,c[1]+.6*s,1.45),.075,GO,12,r2=.05)
    bordur(A,2.3,2.5,52,(TI,MA),.05); bordur(A,9.0,9.35,110,(TI,MA,BZ,MA),.05)
@enr
def env14(A,So,FI,LMP,LV):   # SARNIÇ: Medusa başları, tuğla kuşaklar, su altı parıltısı, kırık sütunlar
    for a,t in((1.18,pi),(-1.18,pi/2)):   # biri ters, biri yan
        x,y=fl(a,11.4); B=Acc(); dev(B,0,0,0,.62,1.3,3,0.); [[rod(B,(.40*sin(q)*1.05,.05-.0*k,.66+.40*cos(q)+.0),(.66*sin(q+.2*(k-1)),-.10+.1*k,.66+.66*cos(q+.2*(k-1))),.055,S,6,r2=.03) for k in range(3)] for q in np.linspace(-2.2,2.2,13)]; M_=np.array(Euler((0,t,0)).to_matrix()); V=[]
        for v in B.v: p=np.array(v)-[0,0,.66]; p=M_@p; r=-a+pi*0; c,s=cos(-a),sin(-a); V.append((x+c*p[0]-s*p[1],y+s*p[0]+c*p[1],.55+p[2]))
        A.add(V,B.f,B.uv,B.c,S); bx(A,(x,y,-.12),(1.7,1.6,.5),MA,-a,bev=.05); lathe(A,[(0,1.1),(.55,1.1),(.55,1.25),(.34,1.35),(.32,6.),(0,6.)],(x,y,0),MA,20,uvs=.7); LMP.append((*fl(a,9.9),1.0,70))
    for a in(.38,-.38,1.96,-1.96,2.75,-2.75): h=rnd.uniform(.8,2.2); yivli(A,*fl(a,12.2),0,h,.32,MA,True,a*5); kasnak(A,*fl(a+.12,12.0),.30,.9,a*3,MA); moloz(A,a-.1,12.2,4,.5,(S,MA,TU))
    bordur(A,5.0,5.3,64,(BZ,MA),.03)
@enr
def env19(A,So,FI,LMP,LV):   # GÖBEKLİTEPE: hayvan kabartmalı dikilitaşlar, kuru duvar halkası, öğütme taşları
    for k,a in enumerate((.98,-.98,1.85,-1.85,2.75,-2.75,.3,-.3)):
        x,y=fl(a,12.9); at=at_(a,x,y); F=lambda u,v,d:at(u,-d,v); h=rnd.uniform(2.2,2.9); prism(A,box(-.42,-.2,.42,h),F,.17,-.17,.06,S,dirt=.4); prism(A,Polygon([(-.95,h),(.95,h),(1.0,h+.28),(.92,h+.62),(-.90,h+.66),(-1.0,h+.3)]),F,.20,-.20,.07,S); prism(A,box(-.30,h*.35,.30,h*.9),F,.20,.1,.02,RE,lambda u,v:(u*.66+k*.33,v*.66+k*.2)); rod(A,at(-.25,-.20,h*.18),at(.25,-.20,h*.28),.035,S,6)
        [rod(A,at(.10*sin(q*1.1)+(k%3-1)*.14,-.215,h*.30*q/5+.15),at(.10*sin((q+1)*1.1)+(k%3-1)*.14,-.215,h*.30*(q+1)/5+.15),.03,S,6) for q in range(5)]   # yılan kabartması
        d=.16; agac_duvar(A,*fl(a-d-.10,13.0),*fl(a-.06,13.0),.95,S); agac_duvar(A,*fl(a+.06,13.0),*fl(a+d+.10,13.0),.95,S)
    for a in(1.15,-1.2,2.0,-2.05,2.95): x,y=fl(a,11.4); lathe(A,[(0,0),(.46,0),(.50,.12),(.44,.24),(.30,.18),(0,.12)],(x,y,-.02),BZ,18,uvs=.8); tas(A,x+.1,y,.26,.13,BZ,a*9,.8); testi(A,x+.9*cos(a),y-.9*sin(a),3,1.)
    bordur(A,2.35,2.6,44,(BZ,S),.05)
@enr
def env20(A,So,FI,LMP,LV):   # PAMUKKALE: taşan traverten havuzları, sarkıtlar, antik kemer kalıntısı, zakkum
    for k,a in enumerate((0,.30,-.30,1.0,-1.0,1.85,-1.85,2.72,-2.72,3.05)):
        for q,(r,z,s) in enumerate(((13.6,.0,1.35),(15.2,.75,1.5),(17.0,1.6,1.7))):
            x,y=fl(a+.05*(q%2),r); n=40; W=lambda j,k_:s*(1+.10*sin(j/n*6.28*5+a*3+q)+.05*sin(j/n*6.28*9))*k_
            P=[[(x+W(j,w)*sin(j/n*6.28),y+W(j,w)*cos(j/n*6.28)*.8,zz+z) for j in range(n)] for w,zz in((.75,-.9),(.88,-.3),(.97,.15),(1.02,.34),(1.0,.42),(.94,.42),(.90,.33),(.5,.25))]; grid(A,P,lambda i,j:(j/n*4*s,i*.3),MA,[[(.95,.1,.1*(i==0),1)]*n for i in range(8)],closeu=True,flip=True); i0=[(x+W(j,.92)*sin(j/n*6.28),y+W(j,.92)*cos(j/n*6.28)*.8,z+.385) for j in range(n)]; A.add(i0+[(x,y,z+.385)],[[j,n,(j+1)%n] for j in range(n)],[[(0,0),(.5,.5),(.1,0)]]*n,[(1,0,0,1)]*(n+1),IC)
            [lathe(A,[(.055,0),(.04,-.15),(.004,-rnd.uniform(.25,.6))],(x+W(j,.99)*sin(j/n*6.28),y+W(j,.99)*cos(j/n*6.28)*.8,z+.30),MA,6,phase=j) for j in range(0,n,2)]
    for a in(.62,-.62): at=at_(a,*fl(a,14.5)); [yivli(A,*at(s*1.7,0,0)[:2],0,3.6,.34,MA,False,s) for s in(-1,1)]; [lathe(A,[(.36,3.55),(.42,3.6),(.38,3.75),(.55,4.0),(.60,4.05),(.60,4.15),(0,4.15)],(*at(s*1.7,0,0)[:2],0),MA,20) for s in(-1,1)]; F=lambda u,v,d:at(u,-d,v); prism(A,box(-2.5,4.15,2.5,4.6),F,.42,-.42,.04,MA); prism(A,box(-2.5,4.6,2.5,5.05),F,.38,-.38,.03,RE,lambda u,v:(u*.66,v*.66)); silme(A,F,-2.6,2.6,5.05,[(.38,0),(.5,.05),(.55,.18),(.38,.24)],MA)
    for a in(1.15,-1.2,2.05,-2.05,2.5,-2.5): kasnak(A,*fl(a,12.6),.38,1.1,a*4,MA); moloz(A,a+.1,12.9,4,.6,MA); blob(So,(*fl(a-.10,12.9),.6),.55,PE,seed=a,rough=.4,seg=(9,7),uv=pal(4))
@enr
def env22(A,So,FI,LMP,LV):   # HARRAN: ulu cami kemeri kalıntısı, gölgelikler, çömlekler
    at=at_(0,*fl(0,16.0)); F=lambda u,v,d:at(u,-d,v); ac=arch_poly(1.9,3.0,base=-.3)
    for p in polys(Polygon([(-3.4,-.2),(3.4,-.2),(3.4,4.2),(2.9,5.6),(1.2,6.3),(-.8,6.1),(-2.6,6.6),(-3.4,5.2)]).difference(ac)): prism(A,p,F,0,-1.1,.05,TU,lambda u,v:(u*.71,v*.71))
    [prism(A,Polygon(p),F,.10,-1.15,.03,S if k%2 else BZ) for k,p in enumerate(voussoirs(1.9,3.0,.42,11))]; [prism(A,box(s*2.95-.5,-.2,s*2.95+.5,1.2),F,.12,-1.2,.05,S) for s in(-1,1)]; [nis(A,F,s*2.75,1.6,.36,1.2,RE,S,2) for s in(-1,1)]; moloz(A,.17,13.8,9,.7,(TU,S,BZ),(.12,.5)); moloz(A,-.17,13.8,9,.7,(TU,S,BZ),(.12,.5))
    for k,a in enumerate((.95,-.95,1.78,-1.78,2.65,-2.65)): at=at_(a,*fl(a,12.9)); tente(A,So,at,2.8,1.8,2.4,(CV,TE)[k%2],.45); [rod(A,at(s*1.35,0,-.1),at(s*1.35,0,2.4),.05,WO,7) for s in(-1,1)]; tezgah(A,So,at_(a,*fl(a,12.5)),1.9,.8,k,a); testi(A,*at(1.9,-.3,0)[:2],4,1.5); carpet(So,*at(0,-1.5,0)[:2],2.,1.3,-a,.05)
    bordur(A,2.5,2.75,44,(BZ,S),.05)
@enr
def env27(A,So,FI,LMP,LV):   # TOPKAPI: gül tarhları, mermer sedirler, çini alınlıklar
    for k,a in enumerate(ara((.785,-.785,1.571,-1.571,2.356,-2.356),2,.17)):
        at=at_(a,*fl(a,11.9)); sedir(A,at) if k%2 else 0
        [lale_saksi(A,So,*at(s*1.3,0,0)[:2],k,1.1) for s in(-1,1)]; [blob(So,at(-1.0+.5*q,1.0,.34),.36,PE if q%2 else LF,seed=q+a,rough=.4,seg=(9,6),uv=pal((0,2,4)[k%3]) if q%2 else None,uvs=1.5) for q in range(5)]
    bordur(A,5.35,5.65,72,(TI,MA),.04)
@enr
def env28(A,So,FI,LMP,LV): ENR['env3'](A,So,FI,LMP,LV,(.62,-.62,1.4,-1.4,2.2,-2.2),(1.0,-1.0),(1.8,-1.8,2.65,-2.65),.35)
@enr
def env30(A,So,FI,LMP,LV):   # HALİÇ: bazalt deniz kapıları, çapalar, ağlar, fener babaları
    for a in(1.12,-1.12,2.65,-2.65): tackapi(A,at_(a,*fl(a,14.5)),1.5,3.0,4.8,.8,BZ,RE,MA,None,FI if len(FI)<26 else None,LMP if len(FI)<26 else None)
    for a in(1.5,-1.5,2.28,-2.28): capa(A,*fl(a,12.8),a,1.2); halat(So,*fl(a+.10,12.5),5); testi(A,*fl(a-.10,12.8),3,1.2)
    x,y=fl(pi,12.5); strip(So,[[(x-1.6+3.2*i/16,y+.1*sin(i*.9)*q,2.1-.35*sin(i/16*pi)-1.2*q) for i in range(17)] for q in np.linspace(0,1,8)],CV,lambda i,j:(j*.12+.35,i*.12),(.5,0,.3,1)); [rod(A,(x+1.65*s,y,-.1),(x+1.65*s,y,2.2),.06,WO,7) for s in(-1,1)]; bordur(A,4.2,4.5,56,(BZ,MA),.045); bordur(A,10.0,10.3,120,(BZ,S,S),.045)
@enr
def env31(A,So,FI,LMP,LV):   # MEZARLIK: oymalı lahitler, demir parmaklık, yosunlu taşlar
    for a in(1.07,-1.07,1.85,-1.85):
        at=at_(a,*fl(a,11.9)); F=lambda u,v,d:at(u,-d,v); prism(A,box(-1.15,-.1,1.15,.18),F,.62,-.62,.05,MA); prism(A,box(-1.0,.18,1.0,.85),F,.46,-.46,.03,MA); [prism(A,box(-.9+.62*q,.27,-.9+.62*q+.54,.77),F,.50,.3,.015,RE,lambda u,v:(u*.66,v*.66)) for q in range(3)]; prism(A,box(-1.08,.85,1.08,.97),F,.53,-.53,.03,MA); [lathe(A,[(0,.9),(.15,.9),(.16,1.0),(.13,1.1),(.13,1.75),(.17,1.8),(.10,1.86),(0,1.88)],at(s*.85,0,0),MA,12,uvs=.8) for s in(-1,1)]; vring(A,*at(-.85,0,0)[:2],[(.12,1.84),(.24,1.92),(.27,2.02),(.20,2.12),(.06,2.2)],MA,14,.6)
        P=[(-1.5,-.95),(1.5,-.95),(1.5,.95),(-1.5,.95)]
        for (u0,r0),(u1,r1) in zip(P,P[1:]+P[:1]): m=int(math.hypot(u1-u0,r1-r0)/.17); [rod(A,at(u0+(u1-u0)*q/m,r0+(r1-r0)*q/m,0),at(u0+(u1-u0)*q/m,r0+(r1-r0)*q/m,.72),.012,LE,4) for q in range(m)]; rod(A,at(u0,r0,.60),at(u1,r1,.60),.016,LE,5); rod(A,at(u0,r0,.10),at(u1,r1,.10),.016,LE,5)
    [moloz(A,a,12.6,4,.8,(S,BZ,MA),(.1,.35)) for a in(.35,-.35,1.2,-1.25,2.0,-2.6,2.9)]
