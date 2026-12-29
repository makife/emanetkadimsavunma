# Karaktere özel etekler: hepsi aynı 12 zincirli kumaş iskeletine bağlanır, kesimleri farklıdır
ND=[(24,(0,)),(59,(1,)),(91,(2,3)),(132.5,(4,)),(180,(5,6)),(227.5,(7,)),(269,(8,9)),(301,(10,)),(336,(11,))]
def skw(t,z):
    a=np.zeros(len(BN)); g=math.degrees(t); v=max(0.,(Zt-z)/(Zt-Lz(t))); i=0
    while i<len(ND)-2 and g>ND[i+1][0]: i+=1
    f=min(1,max(0,(g-ND[i][0])/(ND[i+1][0]-ND[i][0]))); w=min(3.999,max(0,v*4-.5)); j=min(3,int(w)); q=w-j; j2=min(3,j+1); top=float(1-ss(.0,.07,v))
    for (_,cs),x in((ND[i],1-f),(ND[i+1],f)):
        for c in cs: a[BI[f'sk{c}_{j}']]+=x*(1-q)*(1-top)/len(cs); a[BI[f'sk{c}_{j2}']]+=x*q*(1-top)/len(cs)
    a[BI['hips']]+=top; return a
def skirt(t0,t1,hem,flare,fold,mat,inner,nu,nv,uvs,col=(1,1,1),icol=(.3,.3,.3),off=.004,th=.005,trim=None,trimw=.05,uvv=None,side=True,sd=0.):
    # hem(t): etek ucu yüksekliği, flare(t,v): açılma, fold(t,v): kıvrım
    if LO: nu,nv=int(nu*.5),max(6,int(nv*.6))
    def P(u,v,o=0.): t=t0+(t1-t0)*u; z=Zt+(hem(t)-Zt)*v; R_=RB(t,z)+.020+flare(t,v)+fold(t,v)+off+o; return np.array([math.sin(t)*R_,cyT-math.cos(t)*R_,z])
    W=lambda u,v:skw(t0+(t1-t0)*u,P(u,v)[2]); C_=(lambda i,j:col(j/nu,i/nv)) if callable(col) else col
    WT=[[W(j/nu,i/nv) for j in range(nu+1)] for i in range(nv+1)]; wf=lambda i,j:WT[i][j]
    grid(BODY,[[P(j/nu,i/nv) for j in range(nu+1)] for i in range(nv+1)],lambda i,j:((t1-t0)*j/nu*uvs,i/nv*(uvv or uvs*.62)),mat,C_,wf,flip=True); grid(BODY,[[P(j/nu,i/nv,-th) for j in range(nu+1)] for i in range(nv+1)],lambda i,j:((t1-t0)*j/nu*uvs,i/nv*(uvv or uvs*.62)),inner,icol,wf)
    E=[[(j/nu,1.) for j in range(nu+1)]]+([[(0.,i/nv) for i in range(nv+1)][::-1],[(1.,i/nv) for i in range(nv+1)]] if side else [])
    for A in E: grid(BODY,[[P(*q) for q in A],[P(*q,-th) for q in A]],lambda i,j:(j*.1,i*.03),trim or mat,(1,.95,.85) if trim else icol,lambda i,j:W(*A[j]),flip=True)
    if trim is not None:
        k=trimw; bands=[(0,1,1-k,1,'v')]+([(0,k*.7,0,1,'u'),(1-k*.7,1,0,1,'u')] if side else [])
        for u0,u1,v0,v1,m in bands:
            if m=='v': grid(BODY,[[P(j/nu,v0+(v1-v0)*i/2,.003) for j in range(nu+1)] for i in range(3)],lambda i,j:(j/nu*4,i*.12),trim,(1,.95,.85),lambda i,j:W(j/nu,v0+(v1-v0)*i/2),flip=True)
            else: grid(BODY,[[P(u0+(u1-u0)*j/2,i/nv,.003) for j in range(3)] for i in range(nv+1)],lambda i,j:(j*.12,i/nv*2.4),trim,(1,.95,.85),lambda i,j:W(u0+(u1-u0)*j/2,i/nv),flip=True)
    return P,W
bkk=lambda t:max(0.,-math.cos(t)); sid=lambda t:abs(math.sin(t)); zS=hd['shin.L'][2]; zF=hd['foot.L'][2]
def fringe(P,W,n,ln,col,dr=lambda u:(u,1.),wd=.0017):   # kürk/püskül uçları
    for i in range(NH(n)):
        u,v=dr(rng.random()); p=P(u,v); q=P(u,max(0,v-.06)); d=(p-q); d/=np.linalg.norm(d); o=np.array([p[0],p[1]-cyT,0]); o/=np.linalg.norm(o); d=d*.8+o*rng.uniform(.0,.7)+rng.normal(0,.22,3); d/=np.linalg.norm(d); L=ln*rng.uniform(.6,1.3); loft(BODY,[p-d*.004,p+d*L*.5,p+d*L+np.array([0,0,-L*.15])],lambda t:wd*(1-.85*t)*(2.4 if LO else 1),SKIN,W(u,v),3,col=tuple(np.array(col)*rng.uniform(.5,1.7)),ref=(1,.3,.2))
# yeniçeri: tek parça, derin pilili, baldıra inen çuha dolama; ön uçları kuşağa kıvrılmış, lacivert astarı görünür
part('etek1')
h1=lambda t:zS-.20+.16*float(ss(D2(80),D2(24),min(t,2*pi-t)))
f1=lambda t,v:(.150+.050*sid(t))*(1-.40*bkk(t))*v**.62
g1=lambda t,v:.020*v**.6*math.sin(t*15)*(.7+.3*math.sin(t*4))
P,W=skirt(D2(26),D2(334),h1,f1,g1,WOOL,WOOL,120,22,5.,col=(.62,.075,.06),icol=(.05,.085,.21),trim=GOLD,trimw=.022)
for s in(0,1):   # kıvrılıp kemere takılan ön uç: astarın üçgeni
    t_=lambda q:D2(26+36*q) if s==0 else D2(334-36*q); F_=lambda q,v:(lambda p,t:p+np.array([math.sin(t),-math.cos(t),0])*(.012+.020*math.sin(pi*q)*v))(P((t_(q)-D2(26))/D2(308),v*(.10+.84*(1-q)**.8)),t_(q)); n,m=(8,7) if LO else (14,12)
    G_=[[F_(j/n,i/m) for j in range(n+1)] for i in range(m+1)]; w_=lambda i,j:skw(t_(j/n),G_[i][j][2]); grid(BODY,G_,lambda i,j:(j*.12,i*.12),WOOL,(.055,.095,.24),w_,flip=s==0); grid(BODY,[[p-np.array([math.sin(t_(j/n)),-math.cos(t_(j/n)),0])*.004 for j,p in enumerate(r)] for r in G_],lambda i,j:(j*.12,i*.12),WOOL,(.05,.08,.2),w_,flip=s==1)
    for e in([G_[i][0] for i in range(m+1)],G_[m]): loft(BODY,e,lambda t:(.0042,.0042),GOLD,lambda q,e=e:skw(D2(30) if s==0 else D2(330),e[min(len(e)-1,int(q*(len(e)-1)))][2]),5)
# akıncı: uyluk ortasında biten, lime lime kesik kurt postu etek; üstünde deri şeritler
part('etek2')
h2=lambda t:zW-.33-.05*math.sin(t*3+1)-.055*abs(math.sin(t*9.5+.7))-.025*math.sin(t*23)
f2=lambda t,v:(.105+.045*sid(t))*(1-.45*bkk(t))*v**.55
P,W=skirt(D2(17),D2(343),h2,f2,lambda t,v:.010*v*math.sin(t*19+2),FUR,FUR,132,10,3.5,col=(1.05,.98,.92),icol=(.30,.25,.22))
fringe(P,W,1500,.036,(.13,.085,.055),lambda u:(u,rng.choice([1.,rng.uniform(.25,1)],p=[.55,.45])))
for i in range(15):   # tokalı deri şeritler
    t=D2(28)+D2(304)*i/14; u=(t-D2(17))/D2(326); l=.72 if i%2 else .55; hw=.030; n=6
    G_=[[P(u+x*hw/D2(326)/.2,q*l,.012+.002*(1-abs(x))) for x in(-1,-.5,.5,1)] for q in np.linspace(0,1,n)]; G_.append([G_[-1][1]*.5+G_[-1][2]*.5+np.array([0,0,-.028])+(x*1e-4) for x in(-1,-.5,.5,1)]); grid(BODY,G_,lambda i_,j:(j*.12,i_*.2),LEATHER,(.85,.62,.45),lambda i_,j:skw(t,G_[i_][j][2]),flip=True)
    for q in(.45,.85): p=P(u,q*l,.0155); e=np.array([math.sin(t),-math.cos(t),.1]); lathe(BODY,[(.012,-.002),(.012,.002),(.006,.006),(.0002,.007)],p,e,GOLD,skw(t,p[2]),8)
def tail(q): t=D2(196)+.02*math.sin(q*7); p=P((t-D2(17))/D2(326),min(1,.2+q*.5),.03); return p+np.array([0,.01*q,-.42*q])
loft(BODY,[tail(q) for q in np.linspace(0,1,10)],lambda t:.017+.010*math.sin(pi*t)-.012*max(0,t-.85)/.15,PARS,lambda q:skw(D2(196),tail(q)[2]),10,3)
# sipahi: ayağa inen, yalnız ön ve arkadan yırtmaçlı ağır kemha kaftan; samur kenarlı
part('etek3')
h3=lambda t:zF+.115+.07*float(ss(D2(60),D2(20),min(t,2*pi-t))); f3=lambda t,v:(.175+.085*sid(t))*(1-.42*bkk(t))*v**.62; g3=lambda t,v:.011*v**.7*math.sin(t*9+.8)
for k_,(a,b) in enumerate(((D2(21),D2(178)),(D2(182),D2(339)))):
    P,W=skirt(a,b,h3,f3,g3,SILK,WOOL,72,24,1.15,col=(1,1,1),icol=(.55,.10,.07),off=.006+.003*k_,trim=GOLD,trimw=.05,uvv=3.3)
    u_=0. if k_==0 else 1.; n=12 if LO else 26; Fp=[P(u_,q,.002) for q in np.linspace(.03,1,n)]; loft(BODY,Fp,lambda t:.017+.004*math.sin(t*40),FUR,lambda q,Fp=Fp,u_=u_,a=a,b=b:skw(a+(b-a)*u_,Fp[min(n-1,int(q*(n-1)))][2]),9,3,col=(.50,.42,.37)); m=14 if LO else 40; Hp=[P(q,1.,.0) for q in np.linspace(0,1,m)]; loft(BODY,Hp,lambda t:.016+.004*math.sin(t*50),FUR,lambda q,Hp=Hp,a=a,b=b:skw(a+(b-a)*q,Hp[0][2]),9,3,col=(.50,.42,.37))
    fringe(P,W,700,.026,(.055,.036,.026),lambda u,u_=u_:((u_,.03+.97*rng.random()) if rng.random()<.4 else (u,1.)))
part('base')
