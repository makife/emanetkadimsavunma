# 1.7 parçaları: levent, mehter, bostancı, kemankeş, casus, şehzade | ayıboğan, cebeci | bacıyân, avcı hatun
hw1=one('head'); W2=(1.42,1.38,1.28)
def tint_(c,a=.12): return lambda i,j:tuple(np.array(c)*(1-a+2*a*abs(noise3(i*.6,j*.6,3))))
def sub(g,sel,off):   # giysi ağından bir bölge kes, dışarı al
    P,fs,Wg,N,bd,inn=g; F_=[f for f in fs if sel(P[f].mean(0),Wg[f].mean(0))]; ec={}
    for f in F_:
        for a,b in zip(f,f[1:]+f[:1]): k_=(min(a,b),max(a,b)); ec[k_]=ec.get(k_,0)+1
    P=P.copy(); nb={}
    for (a,b),c in ec.items():
        if c==1: nb.setdefault(a,[]).append(b); nb.setdefault(b,[]).append(a)
    for _ in range(8 if LO else 14): Q={i:P[i]*.4+.6*np.mean([P[j] for j in n],0) for i,n in nb.items()}; [P.__setitem__(i,q) for i,q in Q.items()]
    o=off(P,Wg,N) if callable(off) else np.full(len(P),off); return P+N*o[:,None],F_,Wg,N,[e for e,c in ec.items() if c==1],inn
armw=lambda w:w[BI['uarm.L']]+w[BI['farm.L']]+w[BI['uarm.R']]+w[BI['farm.R']]
uvc=lambda s:(lambda P,w:(dA['.L' if P[0]>0 else '.R'](P,w) if armw(w)>.55 else tuv(.16,s)(P,w)))
vary=lambda c,a=.1:(lambda P,w:tuple(np.array(c)*(1-a+2*a*abs(noise3(*(P*7))))))
fw=lambda P:math.atan2(P[0],-(P[1]-cyT))
def edge(g,rad,mat,col=(1,1,1),keep=lambda p:True):   # açık kenarlara şerit geçir
    P,fs,Wg,N,bd,_=g; nx={}
    for a,b in bd: nx.setdefault(a,[]).append(b); nx.setdefault(b,[]).append(a)
    seen=set()
    for s in list(nx):
        if s in seen: continue
        L=[s]; seen.add(s); c=s
        while True:
            q=[x for x in nx[c] if x not in seen]
            if not q: break
            c=q[0]; seen.add(c); L.append(c)
        if len(L)<6: continue
        if s in nx[L[-1]]: L.append(s)
        pts=np.array([P[i] for i in L]); 
        for _ in range(3): pts[1:-1]=pts[1:-1]*.5+.25*(pts[:-2]+pts[2:])
        if not keep(pts.mean(0)): continue
        loft(BODY,pts,lambda t:(rad,rad*.8),mat,lambda t,L=L:Wg[L[min(len(L)-1,int(t*(len(L)-1)))]],5,col=col,ref=(.1,.2,1))
# ---- keten gömlek (kollu, zırhsız)
part('gomlek')
for s in('.L','.R'): a,d,x,y,L_=limb('farm'+s,'farm'+s); bodypart(BODY,lambda i:W[i,BI['farm'+s]]+W[i,BI['hand'+s]]>.9 and armt(i,'farm'+s,'farm'+s)>.18 and W[i,BI['hand'+s]]<.5,SKIN,lambda p,n:tuple(np.array([.50,.295,.190])*(.92+.16*abs(noise3(*(p*24))))),lambda p:((p-a)@x*4,(p-a)@d*4),.0)
addg(BODY,SH,uvc(5),WOOL,vary((1.30,1.26,1.14)))
_zt=hd['neck'][2]-.012   # yaka yırtmacı: işlemeli pat, düğüm düğmeler, göğüste nakış, bilekte sırma bant
loft(BODY,[tor(0,z,.0085)[0] for z in np.linspace(zC-.035,_zt-.03,14)],lambda t:(.0165,.0022),SILK,lambda t:tw(0,zC),8,7,(.80,.16,.13),ref=(1,0,0))
for s_ in(-1,1): loft(BODY,[tor(s_*.0170/.13,z,.0095)[0] for z in np.linspace(zC-.038,_zt-.03,14)],lambda t:.0019,GOLD,tw(0,zC),5,ref=(1,0,0))
for i in range(7): p,n=tor(0,zC-.022+i*(_zt-.03-zC+.022)/6.6,.0105); lathe(BODY,[(.0062,-.002),(.0066,.0015),(.0045,.0055),(.0002,.0070)],p,n,GOLD,tw(0,zC),10)
for s_ in(-1,1):
    for k_ in range(3):   # rumî kıvrım nakış
        c_=(s_*(.040+.004*k_),zC+.085-.045*k_); loft(BODY,[tor((c_[0]+s_*.016*(1-.7*q)*math.cos(q*7+k_))/.13,c_[1]+.016*(1-.7*q)*math.sin(q*7+k_),.0088)[0] for q in np.linspace(0,1,18)],lambda t:.0013*(1.25-t*.6),GOLD,tw(0,zC),5,ref=(.3,0,1))

# ---- yelek/cepken: önü açık, kolsuz
def cep(front,low,col,mat,off,name,trim=GOLD,uvs=5):
    part(name); g=sub(SH,lambda p,w:armw(w)<.42 and p[2]>low and p[2]<hd['neck'][2]+.018 and not(abs(fw(p))<front+.10*max(0,(p[2]-zC)/.12) and p[1]<cyT),off); addg(BODY,g,uvc(uvs),mat,vary(col)); 
    if trim is not None: edge(g,.0052,trim,(1,1,1) if trim==GOLD else (.8,.7,.6))
    return g
cep(D2(24),zW+.055,(.055,.11,.26),WOOL,.010,'cepken')
for s in(-1,1):   # sırma göğüs işlemesi
    for k_ in range(6): z=zW+.10+k_*.036; loft(BODY,[tor(s*(D2(27)+x),z+.012*math.sin(x*16),.0125)[0] for x in np.linspace(0,.30,7)],lambda t:(.0036,.0024),GOLD,tw(0,z),5); p,n=tor(s*(D2(27)+.31),z+.012*math.sin(.31*16),.012); lathe(BODY,[(.007,-.002),(.0072,.003),(.0002,.005)],p,n,GOLD,tw(0,z),9)
# ---- LEVENT: tepesi yatık kısa al başlık, burma tülbent, tek küpe
part('fes')
def fs_(u,v): t=u*2*pi; q=math.sin(min(1,v)*pi/2); r=(1.03-.10*v)*math.cos(max(0,v-.72)/.28*pi/2)**.6 if v<1 else .02; return ell(t,r,.01+.135*v)+np.array([.030*v**2,.035*v**2,0])
shell(HEAD,fs_,30 if LO else 52,10,WOOL,hw_,lambda i,j:(j*.05,i*.08),(.72,.055,.04),.005)
def burma(R0,zc,tilt,wt,turns,col,nk=2,ph=0.):
    for k_ in range(nk):
        n=max(84,int(turns*13)) if LO0 else max(120,int(turns*20)); m=12 if LO0 else 18; P=[]
        for i in range(m):
            a=i/m*2*pi; P.append([ell(j/n*2*pi,R0,zc+tilt*math.cos(j/n*2*pi+.6)+.012*math.sin(j/n*2*pi*turns+k_*pi+ph)+wt*(1+.07*abs(math.sin(a*4.5+j/n*2*pi*3))**.6)*math.sin(a),.012*math.cos(j/n*2*pi*turns+k_*pi+ph)+wt*(1+.07*abs(math.sin(a*4.5+j/n*2*pi*3))**.6)*math.cos(a)) for j in range(n)])
        grid(HEAD,P,lambda i,j:(j/n*4,i*.05),WOOL,lambda i,j,c=np.array(col[k_%len(col)]):tuple(c*(.78+.22*math.cos(i/m*2*pi))),hw1,closeu=True,closev=True)
burma(1.09,.022,.010,.017,7,[W2,(.10,.18,.42)])
pt=fs_(0,.995); loft(HEAD,[pt,pt+[.01,.06,.012],pt+[.03,.10,-.02],pt+[.035,.115,-.09]],lambda t:.0022,GOLD,hw1,5)
for i in range(NH(60)): a=rng.uniform(0,2*pi); q=pt+[.035,.115,-.09]; loft(HEAD,[q,q+[.006*math.cos(a),.006*math.sin(a),-.03],q+[.010*math.cos(a),.010*math.sin(a),-.06]],lambda t:.0012,SKIN,hw1,3,col=(.05,.09,.22))
# ---- MEHTER: yüksek al kavuk, ak tülbent dolama, uzun cübbe
part('kavuk')
def kv(u,v): t=u*2*pi; r=(1.02+.16*v)*(1+.022*math.cos(t*14)*min(1,v*4))*(1 if v<.86 else math.cos((v-.86)/.14*pi/2*.96)**.5); return ell(t,r,.0+.245*min(v,.9)+.06*max(0,v-.9))
shell(HEAD,kv,56 if LO else 84,14,WOOL,hw_,lambda i,j:(j*.05,i*.1),(.60,.05,.045),.006)
burma(1.13,.030,-.012,.022,5,[W2,(1.25,1.2,1.05)],2); burma(1.18,.066,.014,.018,6,[(1.35,1.3,1.18),W2],2,1.)
plume(hc+np.array([0,-hy*1.16,.17]),(0,.05,1),40,.17,(.80,.05,.04),hw1,.16)
part('cubbe'); _g=sub(SH,lambda p,w:w[BI['farm.L']]+w[BI['farm.R']]<.42 and p[2]>zW+.02 and p[2]<hd['neck'][2]+.02 and not(abs(fw(p))<D2(13) and p[1]<cyT),lambda P,Wg,N:.012+.022*np.array([armw(w) for w in Wg])); addg(BODY,_g,uvc(5),WOOL,vary((.50,.045,.05))); edge(_g,.007,GOLD)
for s in(-1,1):
    for k_ in range(7): z=zW+.06+k_*.036; loft(BODY,[tor(s*x/.13,z,.020)[0] for x in np.linspace(.030,.085,5)],lambda t:(.0045,.003),GOLD,tw(0,z),5)
for s in('.L','.R'):
    f_=limbmap('farm'+s,.016); shell(BODY,lambda u,v:f_(u*2*pi,-.03+.86*v,.027+.019*v**1.5)[0],20,8,WOOL,one('farm'+s),lambda i,j:(j*.08,i*.1),(.50,.045,.05),.005); loft(BODY,[f_(u,.83,.047)[0] for u in np.linspace(0,2*pi,25)],lambda t:(.006,.006),GOLD,one('farm'+s),6)
    # dirsek körüğü: üst kol ile önkol yeni arasındaki açıklığı, ikisiyle birlikte bükülerek kapatır
    fu_=limbmap('uarm'+s,.0); aU,dU,_,_,LU=limb('uarm'+s,'uarm'+s); aF,dF,xF,yF,LF=limb('farm'+s,'farm'+s); rU=np.mean([np.linalg.norm(fu_(q,.82)[0]-(aU+dU*LU*.82)) for q in np.linspace(0,6.2,12)])+.029; rF=np.mean([np.linalg.norm(f_(q,.16)[0]-(aF+dF*LF*.16)) for q in np.linspace(0,6.2,12)])+.018
    def dk_(u,v,aU=aU,dU=dU,LU=LU,aF=aF,dF=dF,xF=xF,yF=yF,LF=LF,rU=rU,rF=rF):
        q=v*2-1; c=aF+(dU*LU*.30*q if q<0 else dF*LF*.30*q); d=dU+(dF-dU)*v; d/=np.linalg.norm(d); e=xF*math.cos(u*2*pi)+yF*math.sin(u*2*pi); e=e-d*(e@d); e/=np.linalg.norm(e); return c+e*(rU+(rF-rU)*v+.004*math.sin(v*pi)-.020*max(0.,1-v*2.6))
    def dw_(i,j,s=s): k=float(ss(.18,.82,i/10)); a=np.zeros(len(BN)); a[BI['uarm'+s]]=1-k; a[BI['farm'+s]]=k; return a
    shell(BODY,dk_,20,10,WOOL,dw_,lambda i,j:(j*.08,i*.1),(.50,.045,.05),.004,edge=False)
# ---- BOSTANCI: uzun al barata, ucu arkaya sarkar
part('barata')
def br_(u,v):   # tepede kırılıp geriye yatan, yassı keçe torba
    t=u*2*pi; k=.40; f=max(0,v-k)/(1-k); ang=min(1,f/.45)*2.35; rr=.062
    c=np.array([0,0,.115*min(1,v/k)]) if f==0 else np.array([0,rr*(1-math.cos(ang))+max(0,f-.45)*.20*math.sin(ang),.115+rr*math.sin(ang)+max(0,f-.45)*.24*math.cos(ang)])
    w=(1.05-.02*v/k) if f==0 else 1.03-.12*f; dp=1. if f==0 else 1-.62*min(1,f/.5); e=1 if v<.95 else math.sqrt(max(0,1-((v-.95)/.05)**2))+.02; X=math.sin(t)*hx*w*e; Y=-math.cos(t)*hy*w*dp*e
    return hc+c+np.array([X,Y*math.cos(ang),-Y*math.sin(ang)])+np.array([.012*math.sin(f*6),0,.004*math.sin(t*5)*f])
shell(HEAD,br_,28 if LO else 48,20,WOOL,hw_,lambda i,j:(j*.05,i*.07),(.66,.05,.04),.005)
grid(HEAD,[[ell(t,1.05,-.014+.040*k,.006+.005*math.sin(pi*k)) for t in np.linspace(0,2*pi,49)[:-1]] for k in np.linspace(0,1,5)],lambda i,j:(j*.08,i*.05),WOOL,(.42,.035,.03),hw1,closeu=True)
# ---- KEMANKEŞ: yeşil takke, kürk kenar, sırtta sadak ve oklar
part('takke')
def tk_(u,v): t=u*2*pi; a=v*pi/2; return ell(t,1.04*math.cos(a)**.7,.012+.150*math.sin(a)*(1+.10*v**4))
shell(HEAD,tk_,28 if LO else 48,9,WOOL,hw_,lambda i,j:(j*.05,i*.08),(.07,.20,.09),.005)
grid(HEAD,[[(lambda a,t,k_:ell(t,1.05,.022+.020*math.sin(a),.012+(.017+k_)*math.cos(a)))(i/8*2*pi,j/48*2*pi,.006*noise3(math.sin(j/48*6.28)*6,math.cos(j/48*6.28)*6,i)) for j in range(48)] for i in range(9)],lambda i,j:(j/48*4,i*.06),FUR,(.62,.50,.42),hw1,closeu=True)
for q in(-.12,.12): 
    G2=[[ell(D2(42),1.08,.03,.012)+np.array([.01+q*.05,.02,0])+np.array([.10*q+.03*v,.16*v,.20*v])+np.array([.0,.0,0])+np.array([1,.2,0])*w_*.014*math.sin(pi*min(1,.1+.85*v)) for w_ in(-1,0,1)] for v in np.linspace(0,1,7)]
    for fl in(False,True): grid(HEAD,G2,lambda i,j:(0,0),SKIN,lambda i,j:(.40,.30,.18) if i<4 else (.06,.05,.05),hw1,flip=fl)
part('sadak')   # sırtta çapraz ok kuburu
qb,qn=tor(pi*.97,zC-.10,.075); qd=np.array([-.42,.02,.90]);qd/=np.linalg.norm(qd); wq=one('chest')*.8+one('spineB')*.2
lathe(BODY,[(.0002,-.26),(.045,-.26),(.052,-.24),(.056,.0),(.062,.17),(.066,.18),(.058,.18),(.05,.05)],qb,qd,LEATHER,wq,22,5,col=(.72,.42,.30),sx=1.25,sy=.8)
for h_ in(-.22,-.02,.16): lathe(BODY,[(.054+.02*(h_+.22)/.4,h_-.012),(.061+.02*(h_+.22)/.4,h_),(.054+.02*(h_+.22)/.4,h_+.012)],qb,qd,GOLD,wq,22,6,sx=1.25,sy=.8)
ox=np.cross(qd,[0,1,0]);ox/=np.linalg.norm(ox); oy=np.cross(qd,ox)
for i in range(11):
    a=i*2.4; r_=.034*math.sqrt((i+.5)/11); o=qb+ox*math.cos(a)*r_*1.3+oy*math.sin(a)*r_*.8; L=.235+.03*rng.random(); loft(BODY,[o+qd*.05,o+qd*L],lambda t:.0032,LEATHER,wq,5,col=(1.2,.85,.5))
    for k_ in range(3): b=k_*2.09+a; e=ox*math.cos(b)+oy*math.sin(b); G2=[[o+qd*(L-.065+.06*v)+e*w_*.013*math.sin(pi*(.15+.75*v)) for w_ in(0,1)] for v in np.linspace(0,1,4)]; [grid(BODY,G2,lambda i,j:(0,0),SKIN,(.70,.66,.58) if i%3 else (.55,.05,.04),wq,flip=fl) for fl in(False,True)]
loft(BODY,[tor(D2(-150)+D2(330)*u,zC+.015-.105*math.sin(D2(-150)+D2(330)*u+.7),.024)[0] for u in np.linspace(0,1,34)],lambda t:(.019,.0035),LEATHER,lambda t:tw(0,zC-.05),8,col=(.6,.4,.3),ref=(0,0,1))
# ---- CASUS: kukuleta, peçe, omuz pelerini
part('kapson')
def kp_(u,v): g_=D2(38)*max(0,1-v*1.7)**.6; t=g_+(2*pi-2*g_)*u; a=v*pi/2*.985; bk=max(0,-math.cos(t)); return ell(t,(1.17+.03*math.sin(u*40)*0)*math.cos(a)**.62+.0,-.035+.205*math.sin(a),.006)+np.array([0,-.052*math.sin(a)**2+.02*bk,-.02*(1-abs(2*u-1))*0])
shell(HEAD,kp_,30 if LO else 52,12,WOOL,hw_,lambda i,j:(j*.05,i*.08),(.055,.060,.070),.006,closeu=False)
_hc=hang_w(.05,.75)
def kp2(u,v): t=D2(38)+D2(284)*u; q=v; p0=ell(t,1.17,-.035,.006); R=.150+.085*q+.055*abs(math.sin(t))*q; z=p0[2]+(zC+.095-.035*abs(math.sin(t))**2-.02*math.cos(t)-p0[2])*q; c=hc[1]*(1-q)+(cyT+.01)*q; p1=np.array([math.sin(t)*R,c-math.cos(t)*R*.92,z]); return p0*(1-q)**2+p1*(1-(1-q)**2)+np.array([math.sin(t),-math.cos(t),0])*.006*math.sin(t*13)*q
shell(HEAD,kp2,30 if LO else 52,8,WOOL,lambda i,j:_hc(i/8),lambda i,j:(j*.05,i*.08),(.055,.060,.070),.006,closeu=False)
def pc(u,v): t=D2(-82)+D2(164)*u; z=zE-.022-.115*v; r=1.0+.03*v; p=np.array([math.sin(t)*hx*1.02*r,hc[1]-math.cos(t)*(hy*1.09+.022*math.exp(-(t/.35)**2)*(1-.5*v)),z]); return p
shell(HEAD,pc,22,6,WOOL,hw_,lambda i,j:(j*.05,i*.08),(.09,.045,.05),.004,closeu=False)
part('capraz')   # göğüste çapraz kayış ve fırlatma bıçakları
for sg_s in(-1,1): loft(BODY,[tor(sg_s*(D2(-70)+D2(140)*u),zC+.10-.27*u,.017)[0] for u in np.linspace(0,1,16)],lambda t:(.017,.0032),LEATHER,lambda t:tw(0,zC+.10-.27*t),6,col=(.5,.34,.26),ref=(0,0,1))
for i in range(5):
    u=.18+.13*i; p,n=tor(D2(-70)+D2(140)*u,zC+.10-.27*u,.021); d=np.array([.55,0,-.83]); d-=n*(d@n); d/=np.linalg.norm(d); sd=np.cross(n,d); loft(BODY,[p-d*.035,p-d*.005],lambda t:(.006,.005),GOLD,tw(0,p[2]),6); loft(BODY,[p,p+d*.04,p+d*.062],lambda t:(.010*(1-t**3),.0022),STEEL,tw(0,p[2]),4,ref=tuple(n))
# ---- ŞEHZADE: ak sarık üzerinde altın çelenk; altın işlemeli kürk yakalı omuz örtüsü
part('celenk')
for i in range(9):
    t=D2(-64+16*i); p=ell(t,1.41,.074,.016); e=np.array([math.sin(t),-math.cos(t),.25]); h_=.075-.045*abs(i-4)/4; lathe(HEAD,[(.013,-.006),(.014,.002),(.008,.006),(.0002,.008)],p,e,GOLD,hw1,12); loft(HEAD,[p,p+np.array([0,.0,h_*.6])+e*.010,p+np.array([0,.008,h_*1.2])],lambda t:(.010*(1-t)**.7+.0008,.003),GOLD,hw1,6,ref=(math.cos(t),math.sin(t),0)); lathe(HEAD,[(.0062,.004),(.005,.009),(.0002,.011)],p,e,SKIN,hw1,10,col=(.40,.01,.02) if i%2 else (.02,.25,.12))
loft(HEAD,[ell(t,1.41,.070,.014) for t in np.linspace(-1.25,1.25,24)],lambda t:(.006,.005),GOLD,hw1,6)
# ---- AYIBOĞAN: çıplak kollar, deri zırh, ayı postu, pençe kolye
part('ten')
_hs=lambda i:V[i][2]>hd['neck'][2]-.035 and W[i,BI['head']]+W[i,BI['neck']]>.25 and math.hypot(V[i][0],V[i][1]-hd['neck'][1])<.085; _tb=[f for f in bf if all(V[i][2]>zC-.16 and W[i,BI['hand.L']]+W[i,BI['hand.R']]<.4 and W[i,BI['head']]<.5 for i in f) and not all(_hs(i) for i in f) or all(W[i,[BI['uarm.L'],BI['uarm.R'],BI['farm.L'],BI['farm.R']]].sum()>.8 for i in f)]; _ids={i for f in _tb for i in f}
bodypart(BODY,lambda i:i in _ids and not(W[i,BI['hand.L']]+W[i,BI['hand.R']]>.5),SKIN,lambda p,n:tuple(np.array([.50,.295,.190])*(.90+.2*abs(noise3(*(p*24))))*(1-.18*float(ss(.2,-.6,n[2])))),lambda p:(p[0]*4,p[2]*4),.001)
part('deri'); _g=sub(SH,lambda p,w:armw(w)<.38 and p[2]<zC+.150-.10*math.exp(-(p[0]/.075)**2)*(p[1]<cyT),lambda P,Wg,N:.004+.003*np.sin(P[:,2]*70)); addg(BODY,_g,uvc(4),LEATHER,vary((.62,.36,.24),.2)); edge(_g,.0065,LEATHER,(.35,.24,.18))
for z in(zW+.075,zW+.155,zW+.235):   # perçinli kuşaklar
    ring_t(z,.034,.018,LEATHER,(.40,.27,.20)); 
    for i in range(18): p,n=tor(i/18*2*pi,z,.021); lathe(BODY,[(.0085,-.002),(.0075,.004),(.0002,.007)],p,n,STEEL,tw(0,z),8)
p,n=tor(0,zW+.155,.024); lathe(BODY,[(.045,-.003),(.046,.004),(.038,.008),(.030,.006),(.022,.012),(.0002,.016)],p,n,GOLD,tw(0,zW+.155),26,flute=lambda q,a:.05*math.cos(a*6)*(q>.3))
_sB=BVHTree.FromPolygons([tuple(p) for p in SH[0]],[f for f in SH[1]])
def drp(x,y,z,v):
    for a,b in((0,0),(.02,0),(-.02,0),(0,.02)):
        h=_sB.ray_cast(Vector((x*.96+a,y*.98+b,2.2)),Vector((0,0,-1)),1.)
        if h[0] is not None and h[0][2]>zC-.05: z=max(z,h[0][2]+.030-.012*v)
    return z
part('post')   # omuzları saran ayı postu; pençeleri göğüste bağlı
def ps_(u,v): t=D2(24)+D2(312)*u; bk=max(0,-math.cos(t)); z=zC+.165-.05*max(0,math.cos(t))-(.13+.20*bk**.7)*v+.010*math.sin(t*9)*v; R=.100+.05*abs(math.sin(t))+(.115*abs(math.sin(t))**1.5+.055)*min(1,v*1.8); R=max(R,TR(t,min(z,zC+.12))+.030+.02*v) if v>.25 else R; x_,y_=math.sin(t)*R,cyT+.012-math.cos(t)*R*(.95); return np.array([x_,y_,drp(x_,y_,z,v)])
def pw2(i,j): t=D2(24)+D2(312)*j/(34 if LO else 60); s=abs(math.sin(t))**2*min(1,i/9*1.6)*.45; a=one('chest')*(1-s); return a+one('uarm.L' if math.sin(t)>0 else 'uarm.R')*s*.4+one('clav.L' if math.sin(t)>0 else 'clav.R')*s*.6
_n=34 if LO else 60; shell(BODY,ps_,_n,9,FUR,pw2,lambda i,j:(j*.05,i*.06),(.62,.46,.36),.014,closeu=False)
for i in range(NH(2600)):
    u=rng.random(); v=1. if rng.random()<.35 else rng.random(); p=ps_(u,v); q=ps_(u,max(0,v-.08)); d=p-q; d/=np.linalg.norm(d)+1e-9; o=np.array([p[0],p[1]-cyT,0]); o/=np.linalg.norm(o); d=d*.8+o*rng.uniform(.25,.9)+rng.normal(0,.2,3); d/=np.linalg.norm(d); L=.036*rng.uniform(.6,1.4); loft(BODY,[p-d*.004,p+d*L*.55,p+d*L+np.array([0,0,-L*.3])],lambda t:.0021*(1-.85*t)*(2.4 if LO else 1),SKIN,pw2(v*9,u*_n),3,col=tuple(np.array([.075,.045,.028])*rng.uniform(.5,1.9)),ref=(1,.3,.2))
for s in(-1,1):   # iki pençe
    p0=ps_(0 if s>0 else 1,.55); p1=tor(s*D2(13),zC+.005,.045)[0]; loft(BODY,[p0,(p0+p1)/2+[0,-.02,0],p1],lambda t:(.034-.004*t,.022),FUR,one('chest'),10,3,(.55,.40,.32))
    for k_ in range(4): o=p1+np.array([s*.004+(k_-1.5)*.013,-.006,-.012]); loft(BODY,[o,o+[0,-.014,-.018],o+[0,-.010,-.040]],lambda t:.0052*(1-t)**.7+.0004,SKIN,one('chest'),5,col=(.42,.36,.26))
def nk(u): t=D2(-75)+D2(150)*u; z=zC+.105-.075*math.cos(t*1.2); return tor(t,z,.024)[0]
loft(BODY,[nk(u) for u in np.linspace(0,1,20)],lambda t:.003,LEATHER,one('chest'),5,col=(.3,.2,.15))
for i in range(9): u=.10+.10*i; o=nk(u); loft(BODY,[o,o+[0,-.012,-.022],o+[0,-.006,-.046]],lambda t:.0065*(1-t)**.7+.0004,SKIN,one('chest'),6,col=(.62,.55,.42))
part('bilek')   # kalın deri bileklik, çivili
for s in('.L','.R'):
    f_=limbmap('farm'+s,.006); shell(BODY,lambda u,v:f_(u*2*pi,.38+.52*v,.007+.004*math.sin(pi*v))[0],24,6,LEATHER,one('farm'+s),lambda i,j:(j*.08,i*.1),(.42,.27,.19),.005)
    for t in(.44,.64,.84):
        loft(BODY,[f_(u,t,.012)[0] for u in np.linspace(0,2*pi,25)],lambda t:(.009,.003),LEATHER,one('farm'+s),6,col=(.28,.18,.13)); [lathe(BODY,[(.007,-.002),(.006,.004),(.0002,.012)],*f_(k_*pi/4,t,.013),STEEL,one('farm'+s),7) for k_ in range(8)]
# ---- CEBECİ: yüzü zincirle örtülü tolga, çifte göğüs levhası
part('tolga')
_pr=[(1.03,-.02),(1.075,-.015),(1.075,.008),(1.03,.012)]+[(1.03*math.cos(a)**.55,.012+(top+.075)*math.sin(a)) for a in np.linspace(.05,pi/2*.97,16)]
grid(HEAD,[[ell(j/72*2*pi,a*(1+(.012*math.cos(j/72*2*pi*18) if 5<i<18 else 0)),b) for j in range(72)] for i,(a,b) in enumerate(_pr)],lambda i,j:(j*.05,i*.05),STEEL,(1,1,1),hw1,closeu=True)
grid(HEAD,[[ell(j/72*2*pi,1.075,-.018+.034*k,.004+.004*math.sin(pi*k)) for j in range(72)] for k in np.linspace(0,1,5)],lambda i,j:(j*.05,i*.04),GOLD,(1,1,1),hw1,closeu=True)
_tp=hc+np.array([0,0,.012+top+.070]); lathe(HEAD,[(.022,-.012),(.024,0),(.012,.012),(.009,.04),(.014,.05),(.006,.062),(.004,.12),(.0002,.16)],_tp,(0,0,1),GOLD,hw1,16)
def fm(u,v): t=u*2*pi; z=-.015-.215*v; p=ell(t,1.035+.05*math.sin(pi*min(1,v*1.2)),z,.004+.030*v); fr=max(0,math.cos(t)); p[1]-=.012*fr; return p
def fmw(i,j): return aw(min(10,i*1.0),j)
for f_l,o_,c_ in((False,0,(.9,)*3),(True,.004,(.3,)*3)): grid(HEAD,[[fm(j/64,i/10)*np.array([1-o_*4,1,1]) for j in range(64) ] for i in range(0,11)],lambda i,j:(j/64*8,i/10*2.6),MAIL,c_,lambda i,j:fmw(i,j),closeu=True,flip=not f_l)
def yz(u,v): t=D2(-62)+D2(124)*u; z=zE+.030-.135*v; q=1+.26*v; return np.array([math.sin(t)*hx*1.13*q,hc[1]-math.cos(t)*(hy*1.11)*q-.014*math.exp(-(t/.22)**2),z])
def yzm(u,v):   # yüz levhası: iki göz oyuğu
    return yz(u,v)
nu,nv=36,20; Pz=np.array([[yz(j/nu,i/nv) for j in range(nu+1)] for i in range(nv+1)]); Vz=[];Fz=[];Uz=[]
for i in range(nv):
    for j in range(nu):
        c=(Pz[i,j]+Pz[i+1,j+1])/2
        if ((abs(c[0])-abs(eyeL[0]))/.021)**2+((c[2]-zE)/.0085)**2<1: continue
        a=lambda i,j:i*(nu+1)+j; Fz.append([a(i,j),a(i+1,j),a(i+1,j+1),a(i,j+1)]); Uz.append([(j*.05,i*.05),(j*.05,i*.05+.05),(j*.05+.05,i*.05+.05),(j*.05+.05,i*.05)])
HEAD.add(Pz.reshape(-1,3),Fz,Uz,[(.95,.95,.95)]*((nu+1)*(nv+1)),[hw1]*((nu+1)*(nv+1)),STEEL); HEAD.add(Pz.reshape(-1,3)+[0,.004,0],[f[::-1] for f in Fz],[u[::-1] for u in Uz],[(.2,.2,.2)]*((nu+1)*(nv+1)),[hw1]*((nu+1)*(nv+1)),STEEL)
for s in(-1,1): loft(HEAD,[np.array([s*abs(eyeL[0])+.024*math.cos(a),hc[1]-math.sqrt(max(.0,1-((s*abs(eyeL[0])+.024*math.cos(a))/(hx*1.15))**2))*hy*1.13-.016,zE+.0115*math.sin(a)]) for a in np.linspace(0,2*pi,17)],lambda t:.003,GOLD,hw1,5,ref=(0,1,.1))
part('bigbel')   # göbek levhaları
for i in range(5):
    zb=zW+.028+i*.040
    for t0,t1 in((-58,-2),(2,58),(122,178),(182,238)): tplate(D2(t0),D2(t1),zb,zb+.046,.022+.004*(i%2),.0028,9,2,rim=(.03,.10))
# ---- BACIYÂN: oyalı ak başörtüsü, altın alınlık, örgü saç
hcol=lambda c:tuple(np.array(c)*rng.uniform(.55,1.5))
def braid(pts,r,col,w,tip=GOLD):   # üç tutamlı örgü
    pts=np.array(pts,float); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))]); T_=L[-1]; n=int(T_/.012); at_=lambda s:np.array([np.interp(s,L,pts[:,k]) for k in range(3)])
    for k_ in range(3):
        P=[]
        for i in range(n+1):
            s=T_*i/n; p=at_(s); d=at_(min(T_,s+.01))-at_(max(0,s-.01)); d/=np.linalg.norm(d); x=np.cross(d,[0,1,.05]); x/=np.linalg.norm(x); y=np.cross(d,x); a=s/.052*2*pi+k_*2.094; f=1-.35*(s/T_); P.append(p+x*math.sin(a)*r*.75*f+y*math.sin(2*a)*r*.38*f)
        loft(HEAD,P,lambda t:(r*.62*(1-.35*t),r*.55*(1-.35*t)),SKIN,lambda t:w(t),7,col=tuple(np.array(col)*(.8+.2*k_)),ref=(.2,1,.1))
    e=pts[-1]; lathe(HEAD,[(r*.8,-.010),(r*.95,0),(r*.8,.010)],e,(0,0,1),tip,w(1.),10); 
    for i in range(NH(50)): a=rng.uniform(0,2*pi); loft(HEAD,[e,e+[r*.6*math.cos(a),r*.6*math.sin(a),-.03],e+[r*.4*math.cos(a),r*.4*math.sin(a),-.065]],lambda t:.0016*(1-.7*t),SKIN,w(1.),3,col=hcol(col))
def brw(t): a=np.zeros(len(BN)); q=float(ss(.0,.42,t)); a[BI['head']]=1-q; a[BI['chest']]=q*.8; a[BI['neck']]=q*.2; return a
def hairline(col,n,lz=.004):   # alın ve şakaktan geriye taranmış saç
    def hs_(u,v): t=u*2*pi; a=v*pi/2; return ell(t,1.0*math.cos(a)**.62*(1-.03*0),lz+(top+.006)*math.sin(a),-.004)
    grid(HEAD,[[hs_(j/60,i/10) for j in range(60)] for i in range(11)],lambda i,j:(0,0),SKIN,lambda i,j:tuple(np.array(col)*(.75+.35*abs(math.sin(j*2.1+math.sin(i))))),hw1,closeu=True)
    def nape(u,v): t=D2(76)+D2(208)*u; return ell(t,1.0-.10*v,lz-.125*v,-.002+.006*math.sin(pi*v))
    shell(HEAD,nape,30,7,SKIN,hw_,lambda i,j:(0,0),lambda i,j:tuple(np.array(col)*(.7+.4*abs(math.sin(j*2.1)))),.004,closeu=False)
part('basort'); HC1=(.085,.040,.022)
hairline(HC1,0)
def bo(u,v): t=D2(52)+D2(256)*u; a=v*pi/2*.985; return ell(t,1.09*math.cos(a)**.60,-.03+(top+.045)*math.sin(a),.006)+np.array([0,.018*math.sin(a),0])
def boF(u,v): t=u*2*pi; a=(.30+.70*v)*pi/2*.985; return ell(t,1.09*math.cos(a)**.60,-.03+(top+.045)*math.sin(a),.006)+np.array([0,.018*math.sin(a)-.0,0])
shell(HEAD,boF,30 if LO else 56,9,WOOL,hw_,lambda i,j:(j*.05,i*.08),(1.32,1.24,1.12),.004)
_hb=hang_w(.10,.85)
def bo2(u,v): t=D2(66)+D2(228)*u; p0=ell(t,1.09*math.cos(.30*pi/2)**.60,-.03+(top+.045)*math.sin(.30*pi/2),.006); q=v; bk=max(0,-math.cos(t)); p1=np.array([math.sin(t)*(.125+.045*q),hc[1]+.035-math.cos(t)*(.115+.02*q),p0[2]-(.20+.26*bk)*q]); return p0*(1-q)**2+p1*(1-(1-q)**2)+np.array([math.sin(t),-math.cos(t),0])*.007*math.sin(t*12)*q
shell(HEAD,bo2,28 if LO else 48,12,WOOL,lambda i,j:_hb(i/12),lambda i,j:(j*.05,i*.08),(1.32,1.24,1.12),.004,closeu=False)
loft(HEAD,[ell(t,1.10*math.cos(.30*pi/2)**.60,-.03+(top+.045)*math.sin(.30*pi/2)-.004,.010) for t in np.linspace(-1.75,1.75,34)],lambda t:(.008,.005),SILK,hw1,6,col=(.8,.9,.6))
for i in range(15): t=D2(-70+10*i); p=ell(t,1.08*math.cos(.30*pi/2)**.60,-.03+(top+.045)*math.sin(.30*pi/2)-.020-.006*math.cos(t*2),.008); lathe(HEAD,[(.0002,-.001),(.0085,-.001),(.0085,.001),(.0002,.0015)],p,(math.sin(t),-math.cos(t),.1),GOLD,hw1,10)
braid([ell(D2(150),1.0,-.10,.0),ell(D2(140),1.0,-.17,.045),np.array([.105,.02,zC+.10]),tor(D2(38),zC+.03,.040)[0],tor(D2(30),zC-.09,.036)[0],tor(D2(28),zC-.20,.034)[0]],.015,HC1,brw)
part('gogus')   # üç etek üstüne işlemeli korse-yelek ve küçük göğüs levhası
_g=sub(SH,lambda p,w:armw(w)<.36 and p[2]<zC+.10+.03*abs(p[0])/.1 and p[2]>zW-.01,.007); addg(BODY,_g,lambda P,w:(lambda q:(q[0]*.24,q[1]*.24,q[2]*.24))(tuv(.16,5)(P,w)),SILK,(1,1,1)); edge(_g,.0055,GOLD)
for k_ in range(8): z=zW+.045+k_*.031; [loft(BODY,[tor(D2(-9)*s_,z,.0125)[0],tor(0,z+.012,.016)[0],tor(D2(9)*s_,z+.024,.0125)[0]],lambda t:.0025,GOLD,tw(0,z),4) for s_ in(-1,1)]
# ---- AVCI HATUN: vaşak kürklü börk, iki uzun örgü, tüyler
part('avbork'); HC2=(.030,.018,.014); hairline(HC2,0)
def ab(u,v): t=u*2*pi; a=v*pi/2; return ell(t,1.07*math.cos(a)**.72,.045+.150*math.sin(a)*(1+.25*v**3),.006)
shell(HEAD,ab,28 if LO else 48,9,LEATHER,hw_,lambda i,j:(j*.05,i*.08),(.62,.40,.28),.005)
def abr(u,v): t=u*2*pi; a=v*2*pi; k=.008*noise3(math.sin(t)*6,math.cos(t)*6,a); return ell(t,1.05,.052+.030*math.sin(a),.018+(.026+k)*math.cos(a))
grid(HEAD,[[abr(j/48,i/8) for j in range(48)] for i in range(9)],lambda i,j:(j/48*4,i*.06),FUR,(1.25,1.12,1.0),hw1,closeu=True)
for i in range(NH(800)): u=rng.random(); a=rng.uniform(-1.4,1.9); p=abr(u,a/(2*pi)); t=u*2*pi; n=np.array([math.sin(t)*math.cos(a),-math.cos(t)*math.cos(a),math.sin(a)+.1])+rng.normal(0,.22,3); n/=np.linalg.norm(n); loft(HEAD,[p,p+n*.013,p+n*.024+np.array([0,0,-.004])],lambda t:.0016*(1-.85*t)*(2.6 if LO else 1),SKIN,hw1,3,col=tuple(np.array([.40,.30,.20])*rng.uniform(.4,1.5)),ref=(1,.3,.2))
for k_ in range(3):
    o=ell(D2(68),1.12,.07,.03); d=np.array([.25+.22*k_,.35+.1*k_,1.-.22*k_]); d/=np.linalg.norm(d); sd=np.cross(d,[1,-.4,0]); sd/=np.linalg.norm(sd); G2=[[o+d*.24*(1-.12*k_)*v+np.array([0,.06,-.01])*v*v+sd*w_*.017*math.sin(pi*min(1,.1+.82*v))**.7 for w_ in(-1,0,1)] for v in np.linspace(0,1,8)]
    for fl in(False,True): grid(HEAD,G2,lambda i,j:(0,0),SKIN,lambda i,j:(.65,.58,.48) if i<5 else (.05,.04,.04),hw1,flip=fl)
for s in(-1,1): braid([ell(s*D2(112),1.0,-.06,.0),ell(s*D2(100),1.0,-.13,.020),np.array([s*.098,cyT-.050,zC+.115]),tor(s*D2(36),zC+.03,.036)[0],tor(s*D2(30),zC-.08,.034)[0],tor(s*D2(27),zC-.17,.032)[0]],.0135,HC2,brw,LEATHER)
part('avyelek'); _g=sub(SH,lambda p,w:armw(w)<.36 and p[2]<zC+.150 and not(abs(fw(p))<D2(5)+D2(16)*max(0,(p[2]-zC+.03)/.15) and p[1]<cyT),.008); addg(BODY,_g,uvc(4),LEATHER,vary((.60,.34,.20),.2)); edge(_g,.010,FUR,(1.2,1.1,1.))
for k_ in range(7): z=zW+.05+k_*.032; [loft(BODY,[tor(D2(-11)*s_,z,.014)[0],tor(0,z+.014,.012)[0],tor(D2(11)*s_,z+.028,.014)[0]],lambda t:.0028,LEATHER,tw(0,z),4,col=(1.1,.8,.55)) for s_ in(-1,1)]
part('base')
