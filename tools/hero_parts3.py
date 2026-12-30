# 1.8 parçaları: deli, zeybek, derviş, müneccim, kaptan | cellat, demirci, pehlivan | efe kızı, sultan hatun
def feather(o,d,L,w,c0,c1,W_,side=(1,0,0),bend=(0,.06,-.02),n=8):
    d=np.array(d,float); d/=np.linalg.norm(d); sd=np.cross(d,np.array(side,float)); sd=np.cross(sd,d); sd/=np.linalg.norm(sd); b=np.array(bend,float)
    G=[[o+d*L*v+b*v*v+sd*w_*w*math.sin(pi*min(1,.10+.82*v))**.7 for w_ in(-1,0,1)] for v in np.linspace(0,1,n)]
    for fl_ in(False,True): grid(HEAD if W_ is hw1 else BODY,G,lambda i,j:(0,0),SKIN,lambda i,j:c0 if i<n*.66 else c1,W_,flip=fl_)
# ---- DELİ: pars derisi başlık, kartal tüyleri, sırtta kanat, pars postu
part('delibork')
def db_(u,v): t=u*2*pi; a=v*pi/2; return ell(t,(1.06+.10*v*(1-v)*4*.5)*math.cos(a)**.55,.010+.235*math.sin(a),.004)+np.array([0,.05*v*v,0])
shell(HEAD,db_,28 if LO else 50,12,PARS,hw_,lambda i,j:(j*.05,i*.07),(1.25,1.15,1.0),.006)
grid(HEAD,[[ell(j/48*2*pi,1.05,.022+.024*math.sin(i/8*2*pi),.012+(.020+.006*noise3(math.sin(j/48*6.28)*6,math.cos(j/48*6.28)*6,i))*math.cos(i/8*2*pi)) for j in range(48)] for i in range(9)],lambda i,j:(j/48*4,i*.06),FUR,(.50,.38,.30),hw1,closeu=True)
for k_ in range(7): q=(k_-3)/3; feather(hc+np.array([q*.055,-hy*.55,.17]),(q*.55,-.10+.35*abs(q),1.),.26-.05*abs(q),.020,(.50,.42,.32),(.05,.04,.035),hw1,(1,.2*q,0),(q*.05,.05,0))
part('parspost')
_sC=BVHTree.FromPolygons([tuple(p) for p in SH[0]],[f for f in SH[1]])
def drp2(x,y,z,v,o=.024):
    for a,b in((0,0),(.02,0),(-.02,0),(0,.02)):
        h=_sC.ray_cast(Vector((x*.96+a,y*.98+b,2.2)),Vector((0,0,-1)),1.)
        if h[0] is not None and h[0][2]>zC-.05: z=max(z,h[0][2]+o-.010*v)
    return z
def pp_(u,v): t=D2(20)+D2(320)*u; bk=max(0,-math.cos(t)); z=zC+.165-.05*max(0,math.cos(t))-(.10+.20*bk**.7+.05*max(0,math.sin(t)))*v; R=.098+.045*abs(math.sin(t))+(.100*abs(math.sin(t))**1.5+.05)*min(1,v*1.8); R=max(R,TR(t,min(z,zC+.12))+.022+.012*v) if v>.25 else R; x_,y_=math.sin(t)*R,cyT+.012-math.cos(t)*R*.95; return np.array([x_,y_,drp2(x_,y_,z,v)])
def ppw(i,j): t=D2(20)+D2(320)*j/_n3; s=abs(math.sin(t))**2*min(1,i/9*1.6)*.45; return one('chest')*(1-s)+one('uarm.L' if math.sin(t)>0 else 'uarm.R')*s*.4+one('clav.L' if math.sin(t)>0 else 'clav.R')*s*.6
_n3=34 if LO else 60; shell(BODY,pp_,_n3,9,PARS,ppw,lambda i,j:(j*.045,i*.055),(1.3,1.2,1.05),.008,closeu=False)
for i in range(NH(700)):
    u=rng.random(); p=pp_(u,1.); q=pp_(u,.9); d=p-q; d/=np.linalg.norm(d)+1e-9; d=d+rng.normal(0,.25,3); loft(BODY,[p,p+d*.016,p+d*.028],lambda t:.0017*(1-.85*t)*(2.4 if LO else 1),SKIN,ppw(9,u*_n3),3,col=tuple(np.array([.40,.25,.10])*rng.uniform(.5,1.4)),ref=(1,.3,.2))
for s in(-1,1): p0=pp_(0 if s>0 else 1,.6); p1=tor(s*D2(8),zC-.01,.030)[0]; loft(BODY,[p0,(p0+p1)/2+[0,-.015,0],p1],lambda t:(.026-.004*t,.014),PARS,one('chest'),10,3,(1.2,1.1,1.)); [loft(BODY,[p1+[s*.004+(k_-1)*.012,-.004,-.010],p1+[s*.004+(k_-1)*.012,-.012,-.034]],lambda t:.0045*(1-t)**.7+.0004,SKIN,one('chest'),5,col=(.42,.36,.26)) for k_ in range(3)]
part('kanat')   # sırtta iki kartal kanadı
_kw=one('chest')*.7+one('spineB')*.3
for s in(-1,1):
    P_=[tor(s*D2(158),zC-.22,.03)[0],tor(s*D2(152),zC+.02,.06)[0]+[0,.02,0],np.array([s*.23,cyT+.24,zC+.30]),np.array([s*.33,cyT+.30,zC+.46]),np.array([s*.42,cyT+.32,zC+.50])]
    loft(BODY,P_,lambda t:(.017-.009*t,.013-.006*t),LEATHER,_kw,8,3,(.7,.5,.4)); P_=np.array(P_); L_=np.linspace(0,1,len(P_))
    for i in range(16): q=.18+.82*i/15; o=np.array([np.interp(q,L_,P_[:,k]) for k in range(3)]); feather(o,(s*(.10+.55*q**2),.10,-1.+.55*q**3),.26+.20*math.sin(pi*q*.8),.030,(.42,.33,.23) if i%2 else (.52,.43,.31),(.06,.05,.045),_kw,(1,0,0),(s*.03,.03,-.02),7)
    for i in range(12): q=.22+.76*i/11; o=np.array([np.interp(q,L_,P_[:,k]) for k in range(3)])+[0,.012,0]; feather(o,(s*(.10+.45*q**2),.14,-1.+.5*q**3),.14,.026,(.62,.54,.42),(.42,.33,.22),_kw,(1,0,0),(0,.02,0),5)
# ---- ZEYBEK: yüksek fes, çiçek oyalı yazma, çapraz fişeklik, geniş silahlık
part('efefes')
def ef_(u,v): t=u*2*pi; r=(1.03-.10*v)*(1 if v<.86 else math.cos((v-.86)/.14*pi/2*.96)**.5); return ell(t,r,.0+.19*min(v,.9)+.03*max(0,v-.9))
shell(HEAD,ef_,30 if LO else 52,12,WOOL,hw_,lambda i,j:(j*.05,i*.08),(.62,.05,.04),.005)
burma(1.10,.026,.006,.016,8,[(.34,.07,.30),(.62,.40,.08)],2); burma(1.12,.054,-.006,.013,9,[(.08,.26,.22),(.55,.08,.07)],2,1.)
for i in range(26):
    t=i/26*2*pi; o=ell(t,1.16,.008,.020); loft(HEAD,[o,o+[0,0,-.02],o+[.004*math.sin(i),0,-.042]],lambda t:.0016,GOLD if i%2 else SKIN,hw1,4,col=(.65,.45,.10)); lathe(HEAD,[(.0002,-.006),(.0075,0),(.0002,.006)],o+[0,0,-.046],(0,0,1),SKIN,hw1,7,col=[(.70,.06,.10),(.10,.30,.55),(.75,.55,.10),(.60,.60,.55)][i%4])
for k_ in range(5):
    t=D2(-50+20*k_); o=ell(t,1.14,.075,.022); 
    for q in range(5): a=q*1.257; lathe(HEAD,[(.0002,.0),(.010,.002),(.009,.006),(.0002,.008)],o+np.array([math.cos(t)*math.cos(a)*.012,math.sin(t)*math.cos(a)*.012,math.sin(a)*.012]),(math.sin(t),-math.cos(t),.1),SKIN,hw1,6,col=[(.72,.06,.12),(.72,.50,.08),(.62,.20,.45)][k_%3])
part('silahlik')   # kat kat deri kuşak, tabancalar
for k_ in range(5): ring_t(zW-.045+.032*k_,.030+.003*(k_%2),.018,LEATHER,(.62-.05*(k_%2),.36,.24))
for i in range(20): p,n=tor(i/20*2*pi,zW+.02,.034); lathe(BODY,[(.0075,-.002),(.0065,.004),(.0002,.006)],p,n,GOLD,tw(0,zW),8)
for s in(-1,1): p,n=tor(s*D2(24),zW+.045,.050); d=np.array([s*.35,0,1.]); d/=np.linalg.norm(d); loft(BODY,[p-d*.02,p+d*.055,p+d*.085+[s*.022,0,.004],p+d*.080+[s*.050,0,-.006]],lambda t:(.012+.004*t,.011),LEATHER,tw(0,zW),8,3,(1.0,.6,.36)); lathe(BODY,[(.013,-.004),(.014,.006),(.0002,.010)],p+d*.080+[s*.055,0,-.010],(s,0,-.3),GOLD,tw(0,zW),10)
# ---- DERVİŞ: uzun keçe sikke
part('sikke')
def sk_(u,v): t=u*2*pi; r=(1.045-.26*v)*(1 if v<.72 else math.cos((v-.72)/.28*pi/2*.985)**.62); return ell(t,r,.0+.235*min(v,.72)/.72+.062*math.sin(max(0,v-.72)/.28*pi/2))+np.array([0,.03*v,0])
shell(HEAD,sk_,30 if LO else 52,13,WOOL,hw_,lambda i,j:(j*.05,i*.08),(.60,.40,.22),.006)
# ---- MÜNECCİM: yıldızlı sivri külah, ak sakal, sırma yıldızlar
def star(acc,o,n,r,W_,mat=GOLD,pt=6):
    n=np.array(n,float); n/=np.linalg.norm(n); x=np.cross(n,[0,.1,1.]); x/=np.linalg.norm(x); y=np.cross(n,x); V_=[o+n*r*.22]+[o+(x*math.cos(a)+y*math.sin(a))*r*(1 if i%2==0 else .42) for i,a in enumerate(np.linspace(0,2*pi,pt*2+1)[:-1])]; m=pt*2; w=W_ if isinstance(W_,np.ndarray) else W_
    acc.add(np.array(V_),[[0,1+i,1+(i+1)%m] for i in range(m)],[[(0,0),(.02,0),(0,.02)]]*m,[(1,1,1)]*(m+1),[w]*(m+1),mat)
part('kulah')
def kl_(u,v): t=u*2*pi; q=v; r=(1.05*(1-q)**.9+.03)*(1 if v<.97 else .3); return ell(t,r,.012+.36*q)+np.array([.03*q**2,.085*q**2,-.02*q**3])
shell(HEAD,kl_,30 if LO else 52,14,WOOL,hw_,lambda i,j:(j*.05,i*.08),(.045,.070,.26),.005); burma(1.09,.026,.008,.019,5,[W2,(1.25,1.2,1.05)],2)
for i in range(22): u,v=(i*.618)%1,.20+.66*((i*.37)%1); p=kl_(u,v); q=kl_(u+.01,v)-p; w_=kl_(u,v+.01)-p; n=np.cross(q,w_); n/=np.linalg.norm(n); star(HEAD,p+n*.004,n,.012-.005*v,hw1)
part('aksakal')
for i in range(NH(1500)):
    a=rng.uniform(-1.05,1.05); u=abs(a); k_=rng.random(); o=np.array([math.sin(a)*hx*.80,hc[1]-math.cos(a)*hy*.92,lipz-.012-.030*k_*(1-u*.5)+.055*max(0,u-.55)]); L=(.20-.11*u)*rng.uniform(.6,1.1); d=np.array([-math.sin(a)*.25+rng.normal(0,.06),-.30+rng.normal(0,.05),-1.]); d/=np.linalg.norm(d); loft(HEAD,[o,o+d*L*.35+[0,-.014,0],o+d*L*.7+[rng.normal(0,.006),-.006,0],o+d*L+[rng.normal(0,.010),.012,0]],lambda t:.0017*(1-.75*t)*(2.2 if LO else 1),SKIN,hw1,3,col=tuple(np.array([.62,.60,.56])*rng.uniform(.7,1.25)),ref=(1,.2,.1))
for s in(-1,1):
    for i in range(NH(130)): o=np.array([s*rng.uniform(.002,.030),yF+.004-.0*s,lipz+.016+rng.uniform(-.003,.004)]); loft(HEAD,[o,o+[s*.018,-.004,-.010],o+[s*.032,.006,-.034]],lambda t:.0014*(1-.7*t)*(2 if LO else 1),SKIN,hw1,3,col=tuple(np.array([.62,.60,.56])*rng.uniform(.7,1.2)),ref=(1,.2,.1))
part('yildiz')
for i in range(46): t=(i*2.4)%(2*pi); z=zW+.04+.27*((i*.37)%1); p,n=tor(t,z,.0185); star(BODY,p,n,.009+.008*((i*.71)%1),tw(t,z))
# ---- KAPTAN: sırma apolet ve göğüs şeritleri
part('apolet')
for s,S_ in((-1,'.R'),(1,'.L')):
    w_=one('clav'+S_)*.6+one('uarm'+S_)*.4; x_=s*.150; o=np.array([x_,cyT+.005,drp2(x_,cyT+.005,zC,0,.012)]); lathe(BODY,[(.0002,.016),(.040,.012),(.052,.0),(.050,-.006)],o,(s*.35,0,1),GOLD,w_,20,8)
    for i in range(18): a=i/18*2*pi; q=o+np.array([math.cos(a)*.050,math.sin(a)*.050,-.004-s*math.cos(a)*.016]); loft(BODY,[q,q+[math.cos(a)*.010,math.sin(a)*.010,-.018],q+[math.cos(a)*.012,math.sin(a)*.012,-.042]],lambda t:.0042,GOLD,w_,5)
for k_ in range(6): z=zW+.05+k_*.040; [loft(BODY,[tor(s*x/.13,z+.010*(x>.05),.0165)[0] for x in np.linspace(.012,.10,6)],lambda t:(.0050,.003),GOLD,tw(0,z),5) for s in(-1,1)]
# ---- CELLAT: yüzü örten kara kukuleta, zincir kolye
part('kukulete')
def cu_(u,v): t=u*2*pi; a=v*pi/2; return ell(t,1.10*math.cos(a)**.6,-.03+(top+.055)*math.sin(a),.004)+np.array([0,.02*v*v,.035*v**6])
shell(HEAD,cu_,30 if LO else 52,11,WOOL,hw_,lambda i,j:(j*.05,i*.08),(.045,.040,.042),.005)
_hk=hang_w(.10,.85)
def cu2(u,v): t=u*2*pi; p0=ell(t,1.10,-.03,.004); f=max(0,math.cos(t)); q=v; p1=np.array([math.sin(t)*(.135+.075*q),hc[1]+.02-math.cos(t)*(.125+.055*q),p0[2]-.21*q]); return p0*(1-q)**2+p1*(1-(1-q)**2)-np.array([0,.018*f*math.sin(pi*min(1,q*1.4)),0])+np.array([math.sin(t),-math.cos(t),0])*.006*math.sin(t*9)*q
nu,nv=(44,12) if LO else (72,16); Pc=np.array([[cu2(j/nu,i/nv) for j in range(nu)] for i in range(nv+1)]); Fz=[];Uz=[]
for i in range(nv):
    for j in range(nu):
        c=(Pc[i,j]+Pc[i+1,(j+1)%nu])/2
        if c[1]<hc[1] and ((abs(c[0])-abs(eyeL[0]))/.019)**2+((c[2]-zE)/.010)**2<1: continue
        a=lambda i,j:i*nu+j%nu; Fz.append([a(i,j),a(i+1,j),a(i+1,j+1),a(i,j+1)]); Uz.append([(j*.04,i*.04),(j*.04,i*.04+.04),(j*.04+.04,i*.04+.04),(j*.04+.04,i*.04)])
wz=[_hk(i/nv) for i in range(nv+1) for j in range(nu)]
for off_,fl_,c_ in((0,False,(.045,.040,.042)),(-.004,True,(.02,.018,.018))): Q=Pc.reshape(-1,3).copy(); Q[:,1]-=0; HEAD.add(Q*(1,1,1)+np.array([[ -math.sin(j/nu*2*pi)*-off_,math.cos(j/nu*2*pi)*-off_,0] for i in range(nv+1) for j in range(nu)]),[f[::-1] if fl_ else f for f in Fz],[u[::-1] if fl_ else u for u in Uz],[c_]*len(Q),wz,WOOL)
part('zincir')
def zn(u): t=D2(-80)+D2(160)*u; return tor(t,zC+.10-.10*math.cos(t*1.12),.026)[0]
for i in range(26): p=zn(i/25); d=zn(min(1,i/25+.02))-zn(max(0,i/25-.02)); d/=np.linalg.norm(d); lathe(BODY,[(.0085,-.0045),(.0125,0),(.0085,.0045),(.0065,0),(.0085,-.0045)],p,np.cross(d,[0,1,0]) if i%2 else [0,1,.2],STEEL,one('chest'),9,5)
# ---- DEMİRCİ: alın bağı, deri önlük göğsü, maşa
part('alinbag'); burma(1.05,.030,.004,.013,4,[(.50,.07,.05),(.42,.05,.04)],2)
for s in(0,1): loft(HEAD,[ell(pi,1.05,.030,.014),ell(pi,1.05,.0,.04),ell(pi+.25*(1 if s else -1),1.0,-.07-.03*s,.05)],lambda t:(.014,.004),WOOL,hw1,6,col=(.48,.065,.05),ref=(1,0,0))
part('onluk'); _g=sub(SH,lambda p,w:armw(w)<.30 and p[2]<zC+.085 and p[2]>zW-.02 and abs(fw(p))<D2(62) and p[1]<cyT,.012); _g=kenaryum(_g); addg(BODY,_g,uvc(4),LEATHER,vary((.72,.44,.28),.25)); edge(_g,.006,LEATHER,(.36,.22,.15))
for s in(-1,1): loft(BODY,[tor(s*D2(30),zC+.075,.016)[0]]+[(lambda x,y:np.array([x,y,drp2(x,y,zC,0,.010)]))(s*(.075+.015*q),cyT-.06+.13*q) for q in(0,.5,1)]+[tor(s*D2(150),zC+.03,.014)[0],tor(-s*D2(172),zW+.10,.014)[0]],lambda t:(.016,.0032),LEATHER,lambda t:tw(0,zC),7,3,(.42,.27,.19),ref=(0,-1,.2))
p,n=tor(D2(40),zW+.05,.030); [loft(BODY,[p+[s*.008,0,.10],p+[s*.004,-.006,.03],p+[-s*.014,-.004,-.06],p+[-s*.006,0,-.12]],lambda t:.0052,STEEL,tw(0,zW),6,col=(.5,.5,.5)) for s in(-1,1)]
# ---- PEHLİVAN: yağlı çıplak gövde, altın başpehlivan kemeri
part('govde')
_t2=[f for f in bf if all(V[i][2]>zW-.05 and W[i,BI['hand.L']]+W[i,BI['hand.R']]<.4 and W[i,BI['head']]<.5 for i in f) and not all(V[i][2]>hd['neck'][2]-.035 and W[i,BI['head']]+W[i,BI['neck']]>.25 and math.hypot(V[i][0],V[i][1]-hd['neck'][1])<.085 for i in f) or all(W[i,[BI['uarm.L'],BI['uarm.R'],BI['farm.L'],BI['farm.R']]].sum()>.8 for i in f)]; _i2={i for f in _t2 for i in f}
bodypart(BODY,lambda i:i in _i2,SKIN,lambda p,n:tuple(np.array([.53,.315,.20])*(.88+.2*abs(noise3(*(p*18))))*(1-.22*float(ss(.2,-.7,n[2])))),lambda p:(p[0]*4,p[2]*4),.001)
part('kemer')
for z,h_ in((zW-.035,.012),(zW+.012,.012),(zW+.058,.012)): ring_t(z,.030,.010,GOLD,(1,1,1))
ring_t(zW+.012,.026,.040,LEATHER,(.42,.12,.09))
p,n=tor(0,zW+.014,.040); lathe(BODY,[(.074,-.008),(.076,.002),(.066,.008),(.058,.004),(.046,.012),(.034,.008),(.020,.018),(.0002,.022)],p,n,GOLD,tw(0,zW),34,flute=lambda q,a:.04*math.cos(a*8)*(q>.3))
for s in(-1,1):
    for k_ in(1,2): p,n=tor(s*D2(34*k_),zW+.014,.036); lathe(BODY,[(.036,-.006),(.037,.002),(.026,.006),(.0002,.010)],p,n,GOLD,tw(0,zW),20)
# ---- EFE KIZI: penez alınlıklı al fes, omza inen yazma, örgü
part('penez'); HC3=(.070,.034,.020); hairline(HC3,0)
def pz_(u,v): t=u*2*pi; q=math.sin(min(1,v)*pi/2); r=1.05*math.cos(max(0,v-.66)/.34*pi/2)**.6 if v<1 else .02; return ell(t,r,.045+.105*v,.004)
shell(HEAD,pz_,30 if LO else 50,9,WOOL,hw_,lambda i,j:(j*.05,i*.08),(.62,.05,.05),.005)
_hp=hang_w(.10,.80)
def yz2(u,v): t=D2(72)+D2(216)*u; q=v; bk=max(0,-math.cos(t)); p0=ell(t,1.09,.115,.008); p1=np.array([math.sin(t)*(.110+.055*q),hc[1]+.035-math.cos(t)*(.110+.03*q),p0[2]-(.26+.30*bk)*q]); return p0*(1-q)**2+p1*(1-(1-q)**2)+np.array([math.sin(t),-math.cos(t),0])*.007*math.sin(t*14)*q
shell(HEAD,yz2,28 if LO else 48,13,SILK,lambda i,j:_hp(i/13),lambda i,j:(j*.018,i*.022),(.9,1.,.6),.004,closeu=False)
burma(1.08,.052,0,.010,9,[(.72,.50,.08),(.55,.06,.20)],2)
for k_ in range(2):
    for i in range(17): t=D2(-72+9*i); p=ell(t,1.07,.032-.017*k_-.006*math.cos(t*2),.012); lathe(HEAD,[(.0002,-.001),(.0085,-.001),(.0085,.001),(.0002,.0015)],p,(math.sin(t),-math.cos(t),.1),GOLD,hw1,10)
for s in(-1,1): braid([ell(s*D2(112),1.0,-.06,.0),ell(s*D2(100),1.0,-.13,.020),np.array([s*.098,cyT-.050,zC+.115]),tor(s*D2(34),zC+.03,.038)[0],tor(s*D2(28),zC-.10,.036)[0]],.0135,HC3,brw)
# ---- SULTAN HATUN: mücevherli yüksek hotoz, tül, gerdanlık
part('hotoz'); HC4=(.050,.022,.014); hairline(HC4,0)
def hz_(u,v): t=u*2*pi; r=(1.02+.20*v)*(1 if v<.84 else math.cos((v-.84)/.16*pi/2*.97)**.5); return ell(t,r,.045+.150*min(v,.9)+.04*max(0,v-.9),.004)+np.array([0,.03*v,0])
shell(HEAD,hz_,32 if LO else 56,12,SILK,hw_,lambda i,j:(j*.02,i*.03),(1.,1.,.7),.005)
for z_,r_ in((.050,1.06),(.165,1.24)): loft(HEAD,[ell(t,r_,z_,.010) for t in np.linspace(0,2*pi,41)],lambda t:(.008,.006),GOLD,hw1,6)
for i in range(13):
    t=D2(-72+12*i); p=ell(t,1.12,.105,.012); n=np.array([math.sin(t),-math.cos(t),.05]); lathe(HEAD,[(.015,-.004),(.016,.002),(.010,.006),(.0002,.007)],p,n,GOLD,hw1,12); lathe(HEAD,[(.0085,.005),(.006,.011),(.0002,.013)],p,n,SKIN,hw1,9,col=[(.45,.01,.03),(.02,.28,.14),(.04,.10,.45)][i%3]); lathe(HEAD,[(.0002,-.0055),(.0055,0),(.0002,.0055)],ell(t+D2(6),1.05,.030,.010),(0,0,1),SKIN,hw1,8,col=(.75,.72,.66))
o=ell(0,1.16,.13,.02); lathe(HEAD,[(.022,-.004),(.024,.002),(.014,.008),(.0002,.010)],o,(0,-1,.1),GOLD,hw1,16); lathe(HEAD,[(.013,.006),(.009,.015),(.0002,.018)],o,(0,-1,.1),SKIN,hw1,12,col=(.45,.01,.03)); [feather(o+[0,0,.02],(q*.35,.05,1),.13-.03*abs(q),.013,(.75,.72,.66),(.75,.72,.66),hw1,(1,0,0),(q*.03,.03,0),6) for q in(-1,0,1)]
_hv=hang_w(.10,.85)
def tv(u,v): t=D2(96)+D2(168)*u; q=v; bk=max(0,-math.cos(t)); p0=ell(t,1.24,.17,.006)+np.array([0,.03,0]); p1=np.array([math.sin(t)*(.125+.10*q),hc[1]+.055-math.cos(t)*(.12+.055*q),p0[2]-(.42+.42*bk)*q]); return p0*(1-q)**2+p1*(1-(1-q)**2)+np.array([math.sin(t),-math.cos(t),0])*.009*math.sin(t*15)*q
shell(HEAD,tv,28 if LO else 48,16,WOOL,lambda i,j:_hv(i/16),lambda i,j:(j*.05,i*.08),(1.30,1.10,.95),.004,closeu=False)
part('gerdan')
for k_ in range(3):
    for i in range(15): t=D2(-62+124*i/14); p,n=tor(t,zC+.115-.030*k_-(.030+.012*k_)*math.cos(t*1.4),.016); lathe(BODY,[(.008,-.003),(.0085,.002),(.0002,.006)],p,n,GOLD if i%2 else SKIN,one('chest'),8,col=(.75,.72,.66)) if False else lathe(BODY,[(.008,-.003),(.0085,.002),(.0002,.006)],p,n,GOLD,one('chest'),8)
p,n=tor(0,zC+.018,.018); lathe(BODY,[(.022,-.004),(.024,.002),(.014,.008),(.0002,.010)],p,n,GOLD,one('chest'),16); lathe(BODY,[(.013,.006),(.009,.015),(.0002,.018)],p,n,SKIN,one('chest'),12,col=(.02,.28,.14))
part('base')
