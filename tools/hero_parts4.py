# 2.3 parçaları: altı padişah. Sarıklar, sorguçlar, kürk yakalar, salkım yenler, murassa kemer
AK=np.array([1.52,1.50,1.42])
def tulbent(prof0,nw,wt,tilt,c=AK,ph=.9,fl=.13):   # profil boyunca kesişen sarımlar
    prof=lambda q:(prof0(q)[0],prof0(q)[1]+.012*(1-q))
    for k_ in range(nw):
        q=k_/max(1,nw-1); R_,zc=prof(q); tl_=(tilt if k_%2 else -tilt*.9)*(1-.25*q); n=80 if LO0 else 112; m=14 if LO0 else 20; P=[]
        for i in range(m):
            a=i/m*2*pi; row=[]
            for j in range(n): t=j/n*2*pi; f=1+fl*.6*math.sin(t*11+k_*2+a*2)+.06*math.sin(a*5+t*4)+.055*abs(math.sin(a*4.5+t*2.5+k_+.6*math.sin(t*5)))**.6; row.append(ell(t,R_,zc+tl_*math.cos(t+k_*ph)+wt*1.12*f*math.sin(a),wt*1.05*f*math.cos(a)))
            P.append(row)
        grid(HEAD,P,lambda i,j:(j/n*4,i*.05),WOOL,lambda i,j,k_=k_:tuple(np.array(c)*(.78+.22*math.cos(i/m*2*pi))*(1 if k_%2 else .96)),hw1,closeu=True,closev=True)
    B_=[]   # sarımların ardındaki dolgu
    for q in np.linspace(0,1,7): R_,zc=prof(q); B_.append([ell(t,R_-.02,zc,0) for t in np.linspace(0,2*pi,33)[:-1]])
    grid(HEAD,B_,lambda i,j:(j*.1,i*.08),WOOL,tuple(np.array(c)*.62),hw1,closeu=True)
def dilim(R0,z0,z1,R1,n,col,mat=WOOL,flat=.0):   # dilimli iç kavuk
    def f(u,v): t=u*2*pi; a=v*pi/2; r=R0+(R1-R0)*math.sin(a); r*=(1+.018*math.cos(t*n))*(1 if v<.8 else math.cos((v-.8)/.2*pi/2*.985)**.55); return ell(t,r,z0+(z1-z0)*(v if v<.8 else .8+.2*math.sin((v-.8)/.2*pi/2)))
    shell(HEAD,f,44 if LO else 72,12,mat,hw_,lambda i,j:(j*.05,i*.09),col,.005)
def sorguc(t,r,z,o,sc=1.,taş=(.42,.012,.02),tüy=(.86,.84,.78),n=60,L=.24,uc=None):   # mücevherli tuğ: altın yuva, taşlar, balıkçıl tüyü
    p=ell(t,r,z,o); e=np.array([math.sin(t),-math.cos(t),.15]); lathe(HEAD,[(.034*sc,-.010),(.036*sc,.002),(.030*sc,.007),(.025*sc,.005),(.018*sc,.013),(.0002,.017)],p,e,GOLD,hw1,24,flute=lambda q,a:.09*math.cos(a*8)*(q>.2)); lathe(HEAD,[(.0150*sc,.008),(.013*sc,.020),(.0002,.025)],p,e,SKIN,hw1,12,col=taş)
    for i in range(8): a=i/8*2*pi; x=np.array([math.cos(t),math.sin(t),0]); q=p+x*.0265*sc*math.cos(a)+np.array([0,0,1])*.0265*sc*math.sin(a)+e*.006; lathe(HEAD,[(.0046*sc,-.002),(.0040*sc,.004),(.0002,.006)],q,e,SKIN,hw1,7,col=(.75,.72,.66) if i%2 else (.02,.25,.12))
    lathe(HEAD,[(.010*sc,0),(.017*sc,.014),(.010*sc,.028),(.015*sc,.046),(.007*sc,.060)],p+[0,.004,.022*sc],(0,.14,1),GOLD,hw1,14); lathe(HEAD,[(.0002,-.009),(.0085*sc,0),(.0002,.009)],p+e*.012+[0,0,-.046*sc],(0,0,1),SKIN,hw1,9,col=(.75,.72,.66)); plume(p+np.array([0,.012,.070*sc]),(0,.10,1),n,L,tüy,hw1,.15,.0036)
    if uc: [feather(p+np.array([q*.014,.010,.070*sc]),(q*.30,.12,1),L*1.05,.018,tüy,uc,hw1,(1,0,0),(q*.03,.08,0),7) for q in(-1,0,1)]
exec(''.join(open('tools/hero_parts3.py').read().split('# ---- DELİ')[0]))
# ---- OSMAN GAZİ: Horasan tacı, ak burma
part('horasan'); dilim(1.03,.010,.262,.80,12,(.56,.052,.042)); tulbent(lambda q:(1.10+.06*math.sin(pi*q),.012+.060*q),4,.021,.022); lathe(HEAD,[(.0002,.012),(.012,.008),(.014,0),(.010,-.008)],ell(0,0,.262),(0,0,1),GOLD,hw1,12)
# ---- YILDIRIM: sivri tepeli, çapraz sarılmış tülbent, tek sorguç
part('dilimli'); dilim(.98,.030,.285,.62,16,(.045,.095,.30)); tulbent(lambda q:(1.12+.20*math.sin(pi*(.10+.75*q)),.014+.135*q),8,.0235,.034); sorguc(0,1.28,.090,.022,1.,(.03,.10,.45),(.86,.84,.78),54,.22)
# ---- FATİH: yuvarlak iri kallavi sarık, tepede al kavuk
part('kallavi'); dilim(1.02,.010,.232,.84,18,(.62,.060,.048)); tulbent(lambda q:(1.10+.44*math.sin(pi*(.10+.80*q)),.006+.165*q),10,.0245,.020); sorguc(D2(-24),1.50,.092,.034,.85,(.42,.012,.02),(.10,.09,.085),44,.18)
# ---- YAVUZ: yukarı doğru genişleyen yüksek selimî sarık, inci küpe
part('selimi'); dilim(1.02,.010,.335,1.08,20,(.55,.050,.045)); tulbent(lambda q:(1.09+.25*q**.8,.014+.232*q),12,.0225,.016,ph=.5); sorguc(0,1.33,.150,.024,1.05,(.42,.012,.02),(.05,.045,.045),56,.22)
part('kupe'); q_=ell(D2(-88),1.02,-.072,.004); loft(HEAD,[q_+np.array([0,.011*math.cos(a),.011*math.sin(a)]) for a in np.linspace(0,2*pi,13)],lambda t:.0022,GOLD,hw1,5); lathe(HEAD,[(.0002,-.010),(.0085,0),(.0040,.010),(.0002,.012)],q_+[0,0,-.022],(0,0,1),SKIN,hw1,10,col=(.80,.78,.72))
# ---- KANUNİ: ince uzun mücevveze, iki sorguç
part('mucevveze'); dilim(1.03,.010,.395,1.14,24,(.60,.055,.045)); tulbent(lambda q:(1.10+.035*q+.05*math.sin(pi*q),.012+.300*q),14,.0215,.010,ph=.4,fl=.09); sorguc(D2(-17),1.24,.215,.020,1.05,(.02,.30,.14),(.88,.86,.80),60,.25); sorguc(D2(17),1.24,.170,.020,.85,(.42,.012,.02),(.88,.86,.80),44,.21)
# ---- IV. MURAD: çelik tepelikli burma, üç kartal tüyü
part('cenksarik'); 
def cs_(u,v): t=u*2*pi; a=v*pi/2; return ell(t,1.05*math.cos(a)**.62,.012+.235*math.sin(a)+.05*v**8)
shell(HEAD,cs_,36 if LO else 60,12,STEEL,hw_,lambda i,j:(j*.05,i*.08),(1,.8,.5),.005); [loft(HEAD,[cs_(k_/8,v) for v in np.linspace(.0,.98,9)],lambda t:(.006,.004),GOLD,hw1,6) for k_ in range(8)]; lathe(HEAD,[(.016,-.006),(.020,.006),(.009,.022),(.012,.034),(.0002,.075)],cs_(0,1.),(0,0,1),GOLD,hw1,12)
tulbent(lambda q:(1.12+.15*math.sin(pi*(.2+.6*q)),.010+.075*q),5,.0225,.026,(1.30,.16,.12)); sorguc(0,1.27,.070,.024,1.15,(.42,.012,.02),(.10,.075,.055),10,.20,(.80,.78,.70))
# ---- kürk yaka: enseyi saran devrik yaka, önde kuşağa inen iki şerit
def kurkyaka(ad,c,kıl,uçlar=None,MT=FUR):   # yaka ve klapa tek parça: enseden kuşağa inen, daralan kürk şerit
    part(ad); nu=60 if LO else 110; nv=8 if LO else 11
    def orta(q):   # q -1..1: sağ kuşak -> ense -> sol kuşak ; konum, dış yön, yarı en
        s=1 if q>0 else -1; k=abs(q)
        if k<.42: t=pi-s*(pi-D2(30))*(k/.42)*1.; r=abs(math.sin(t)); f=max(0,math.cos(t)); p=np.array([math.sin(t)*(.128+.052*r),cyT+.020-math.cos(t)*(.128+.050*r)*(1+.10*f),zC+.178-.050*f**1.4-.012*r+.012*max(0,-math.cos(t))]); n=np.array([math.sin(t)*.72,-math.cos(t)*.72,.70]); return p,n,.050
        v=(k-.42)/.58; e=float(ss(0,.18,v)); z=zC+.135-(zC+.135-zW-.015)*v; x=s*(.074-.030*v**.8); p,n=tor(x/.13,z,.034); p0,n0,_=orta(s*.4199); p=p0*(1-e)*(1-v)**2+p*(1-(1-e)*(1-v)**2); n=n0*(1-e)+n*e; return p,n,.050-.018*v
    from mathutils.bvhtree import BVHTree
    cb=PARTS['body_cubbe']; bv=BVHTree.FromPolygons([tuple(map(float,v)) for v in cb.v],[tuple(int(x) for x in f) for f in cb.f])
    def otur(o):   # cübbenin üstüne oturt
        p,n,w=o; n=n/np.linalg.norm(n); h=bv.ray_cast(Vector(p+n*.16),Vector(-n),.30)[0]; return (np.array(h)+n*.006 if h is not None else p),n,w
    O=[otur(orta(q)) for q in np.linspace(-1,1,nu+1)]; Z_=np.array([o[0] for o in O])
    for _ in range(3): Z_[1:-1]=(Z_[:-2]+2*Z_[1:-1]+Z_[2:])/4
    O=[(Z_[i],o[1],o[2]) for i,o in enumerate(O)]; Q_=np.array([o[0] for o in O]); T_=np.gradient(Q_,axis=0); T_/=np.linalg.norm(T_,axis=1,keepdims=True)
    def yk(i,a):
        p,n,w=O[i]; n=n-T_[i]*n.dot(T_[i]); n/=np.linalg.norm(n); b=np.cross(T_[i],n); k=1+.16*noise3(i*.35,a*1.4,3); return p+b*w*math.cos(a)*k+n*(.026*math.sin(a)*k),b*math.cos(a)*.6+n*(math.sin(a)+.25)
    wq=lambda i:(lambda q,z:one('chest') if abs(q)<.5 else tw(0,z))(-1+2*i/nu,O[i][0][2])
    grid(BODY,[[yk(j,a)[0] for j in range(nu+1)] for a in np.linspace(-.35,pi+.35,nv+1)],lambda i,j:(j*.05,i*.05),MT,c,lambda i,j:wq(j),flip=False); grid(BODY,[[yk(j,a)[0] for j in range(nu+1)] for a in np.linspace(-.35,pi+.35,nv+1)],lambda i,j:(j*.05,i*.05),MT,tuple(np.array(c)*.8),lambda i,j:wq(j),flip=True)
    for i in range(NH(4600)):
        j=int(rng.integers(0,nu+1)); p,n=yk(j,rng.uniform(-.1,pi+.1)); n=n/np.linalg.norm(n)+rng.normal(0,.30,3)+np.array([0,0,-.35]); n/=np.linalg.norm(n); L=.022*rng.uniform(.7,1.2); loft(BODY,[p-n*.003,p+n*L*.5,p+n*L+np.array([0,0,-.005])],lambda t:.0016*(1-.85*t)*(1.9 if LO else 1),SKIN,wq(j),3,col=tuple(np.array(kıl if uçlar is None or i%11 else uçlar)*rng.uniform(.75,1.3)),ref=(1,.3,.2))
kurkyaka('samur',(.40,.30,.25),(.062,.038,.026)); kurkyaka('kakum',(1.5,1.47,1.38),(.74,.72,.66),(.02,.018,.018),WOOL)
# ---- salkım yen: omuzdan arkaya sarkan uzun boş kollar
part('salkim')
for s in(-1,1):
    def sy_(u,v,s=s): x=s*(.150+.040*min(1,v*3)+(u-.5)*(.070+.055*v)); y=cyT+.060+.075*min(1,v*2.6)+.018*math.sin(u*9)*v+.02*math.sin(pi*u); z=zC+.085-.030*(u-.5)*0-(zC+.085-zS-.02)*v; return np.array([x,y,z])
    def syw(i,j,nv=18): v=i/nv; a=np.zeros(len(BN)); q=float(ss(.15,.65,v)); a[BI['chest']]=(1-q)*.7; a[BI['clav.R' if s<0 else 'clav.L']]=(1-q)*.3; a[BI['spineA']]=q*(1-v)*1.2; a[BI['hips']]=q*v; return a/a.sum()
    shell(BODY,sy_,10,18,SILK,syw,lambda i,j:(j*.03,i*.055),(1,1,1),.006,closeu=False); 
    for e in(0,1): loft(BODY,[sy_(e,v) for v in np.linspace(0,1,14)],lambda t:.0062,GOLD,lambda t:syw(t*18,0),6)
    loft(BODY,[sy_(u,1) for u in np.linspace(0,1,7)],lambda t:.0065,GOLD,syw(18,0),6)
# ---- murassa kemer ve göğüs çaprazları
part('murkemer')
for z,h_ in((zW-.022,.008),(zW+.046,.008)): ring_t(z,.034,h_,GOLD,(1,1,1))
ring_t(zW+.012,.030,.030,LEATHER,(.42,.10,.09))
for i in range(15):
    t=D2(24*i); p,n=tor(t,zW+.012,.038); lathe(BODY,[(.021,-.006),(.022,.002),(.016,.006),(.0002,.008)],p,n,GOLD,tw(0,zW),14,flute=lambda q,a:.10*math.cos(a*6)*(q>.2)); lathe(BODY,[(.010,.005),(.008,.012),(.0002,.015)],p,n,SKIN,tw(0,zW),9,col=[(.42,.012,.02),(.02,.25,.12),(.03,.08,.40)][i%3])
p,n=tor(0,zW+.012,.044); lathe(BODY,[(.044,-.008),(.046,.002),(.038,.008),(.030,.006),(.020,.014),(.0002,.018)],p,n,GOLD,tw(0,zW),26,flute=lambda q,a:.07*math.cos(a*10)*(q>.2)); lathe(BODY,[(.017,.010),(.014,.022),(.0002,.027)],p,n,SKIN,tw(0,zW),14,col=(.42,.012,.02))
part('serit')
for k_ in range(8):
    z=zW+.070+k_*.034; [loft(BODY,[tor(s*x/.13,z+.004*math.cos(x*60),.0330)[0] for x in np.linspace(.006,.100,7)],lambda t:(.0048,.0032),GOLD,tw(0,z),5) for s in(-1,1)]
    for s in(-1,1): p,n=tor(s*.018/.13,z,.036); lathe(BODY,[(.0065,-.002),(.0070,.003),(.0002,.008)],p,n,GOLD,tw(0,z),8)
part('base')
