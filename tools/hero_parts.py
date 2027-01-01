# 1.5 parçaları: yeniçeri (börk, dolama), akıncı (kürk börk, kanat, pars postu), sipahi (sarık, kürk yaka)
WH=(1.45,1.42,1.32); RD=(.62,.075,.06)
def ell(t,r,z,o=0.): return hc+np.array([math.sin(t)*(r*hx+o),-math.cos(t)*(r*hy+o),z])
def shell(M_,F,nu,nv,mat,w,uv,col=(1,1,1),th=.004,closeu=True,ic=.35,edge=True):   # F(u,v) -> p ; iki yüzlü kalın yüzey
    n=nu if closeu else nu+1; P=np.array([[F(j/nu,i/nv) for j in range(n)] for i in range(nv+1)]); c0=P.reshape(-1,3).mean(0)
    du=np.gradient(P,axis=1); dv=np.gradient(P,axis=0); 
    if closeu: du=(np.roll(P,-1,1)-np.roll(P,1,1))/2
    N=np.cross(du,dv); N/=np.maximum(np.linalg.norm(N,axis=2,keepdims=True),1e-9); sg=1 if (N*(P-c0)).sum()>0 else -1; N*=sg
    cc=col if callable(col) else (lambda i,j:col); I=P-N*th
    grid(M_,P,uv,mat,cc,w,closeu=closeu,flip=sg<0); grid(M_,I,uv,mat,lambda i,j:tuple(np.array(cc(i,j))*ic),w,closeu=closeu,flip=sg>0)
    if edge:
        for i,f in((0,True),(nv,False)): grid(M_,[P[i],I[i]],lambda a,b,i=i:uv(i,b) if a==0 else tuple(np.array(uv(i,b))+[0,.01]),mat,lambda a,b:cc(i,b),(lambda a,b:w(i,b)) if callable(w) else w,closeu=closeu,flip=f==(sg<0))
hw_=lambda i,j:one('head')
def hang_w(q0=.25,q1=.95):   # baştan sırta geçen ağırlık
    def f(q): a=np.zeros(len(BN)); a[BI['head']]=float(1-ss(q0,q1,q)); a[BI['neck']]=(1-a[BI['head']])*.45; a[BI['chest']]=(1-a[BI['head']])*.55; return a
    return f
sg_=10 if LO else 1
def plume(o,d,n,l,col,w,spread=.25,wd=.0032):
    d=np.array(d,float); d/=np.linalg.norm(d); x=np.cross(d,[0,1,.1]);x/=np.linalg.norm(x); y=np.cross(d,x)
    for i in range(NH(n)+(6 if LO else 0)):
        a=rng.uniform(0,2*pi); s=rng.random()**.5*spread; L=l*rng.uniform(.75,1.15); b=d+x*math.cos(a)*s+y*math.sin(a)*s; pts=[o+b*L*t+np.array([0,.45*L,-.22*L])*t**2.6 for t in np.linspace(0,1,5)]
        loft(HEAD,pts,lambda t:(wd*(1-t*.7)*(.5+1.4*t if t<.4 else 1),.0009),SKIN,w,4,col=tuple(np.array(col)*rng.uniform(.65,1.25)),ref=(1,.2,0))
# ---------------- YENİÇERİ: ak keçe börk, yatırtma, altın tüylük; çuha dolama
part('bork')
def bk(u,v):
    t=u*2*pi; z=-.012+.215*v; r=1.045-.10*v+.03*math.sin(pi*v); return ell(t,r,z)
shell(HEAD,bk,28 if LO else 56,8,WOOL,hw_,lambda i,j:(j*.05,i*.1),WH,.006)
def yt(u,v):   # tepeden arkaya düşen keçe yatırtma
    a=(u-.5); ph=v; bend=min(1.,v/.22); w=(.078+.030*ph)*(1-.25*(1-bend)); z=.203+.030*math.sin(pi*min(1,v/.3))-(.0 if v<.18 else (v-.18)*.52); y=-hy*.80+ (hy*1.95)*min(1,v/.24)+(.050*(v-.24)+.05*max(0,v-.24)**2 if v>.24 else 0); cu=.030*(2*a)**2*(1 if v>.2 else .3); return hc+np.array([2*a*w,y+(-cu*1.6 if v>.24 else 0)+.004*math.sin(v*9),z-(cu if v<=.24 else 0)])
_hw=hang_w(.35,1.1)
shell(HEAD,yt,12 if LO else 20,12 if LO else 22,WOOL,lambda i,j:_hw(i/(12 if LO else 22)),lambda i,j:(j*.03,i*.05),WH,.007,closeu=False)
grid(HEAD,[[ell(t,1.045,-.022+.030*k,.004+.004*math.sin(pi*k)) for t in np.linspace(0,2*pi,49)[:-1]] for k in np.linspace(0,1.3,6)],lambda i,j:(j*.08,i*.05),GOLD,(1,1,1),one('head'),closeu=True,flip=False)
def tk(s,t): x=(s-.5)*(.050-.016*t+.012*math.sin(pi*t)); z=.012+.165*t; r=1.045-.10*(z+.012)/.215; return hc+np.array([x,-(r*hy+.010)+x*x*4,z]),np.array([x*4,-1,.08])/np.linalg.norm([x*4,-1,.08])
plate(HEAD,tk,5,12,.004,GOLD,one('head'),(7,7),rim=(.12,.05))
for z_ in(.045,.095,.145): p,n=tk(.5,(z_-.012)/.165); lathe(HEAD,[(.012,.003),(.013,.007),(.008,.010),(.0002,.013)],p,n,GOLD,one('head'),14)
plume(hc+np.array([0,-hy*.98,.180]),(0,.10,1),46,.20,(.80,.78,.70),one('head'),.20)
part('dolama')
dA={s:luv('uarm'+s,'uarm'+s,.055,5) for s in('.L','.R')}
_o=SH[0]+SH[3]*.0035; DM=(_o,SH[1],SH[2],SH[3],SH[4],SH[5]); addg(BODY,DM,lambda P,w:(dA['.L' if P[0]>0 else '.R'](P,w) if w[BI['uarm.L']]+w[BI['farm.L']]+w[BI['uarm.R']]+w[BI['farm.R']]>.55 else tuv(.16,5)(P,w)),WOOL,lambda P,w:tuple(np.array(RD)*(.9+.2*noise3(*(P*7)))))
for k_ in range(9 if not LO else 7):   # sırma çapraz ve düğmeler
    z=zW+.045+k_*(.265/(8 if not LO else 6)); w_=tw(0,z); L_=.085-.028*abs(k_/8-.45)
    for s in(-1,1): loft(BODY,[tor(s*x/.13,z+.006*math.sin(x*40),.0165)[0] for x in np.linspace(.004,L_,7)],lambda t:(.0042,.0028),GOLD,w_,6); p,n=tor(s*(L_+.004)/.13,z,.015); lathe(BODY,[(.009,-.002),(.0095,.003),(.005,.006),(.0002,.007)],p,n,GOLD,w_,10)
    p,n=tor(0,z,.018); lathe(BODY,[(.0085,-.004),(.0105,.002),(.007,.008),(.0002,.010)],p,n,GOLD,w_,10)
def clr(u,v): t=D2(16)+(2*pi-D2(32))*u; z=hd['neck'][2]+.030+.040*v+.012*math.cos(t)*-1; c=hd['neck']*(1-v*.4)+hd['head']*(v*.4); return np.array([math.sin(t)*(.076+.006*v),c[1]+.006-math.cos(t)*(.080+.006*v),z])
shell(BODY,clr,36,3,WOOL,one('neck')*.6+one('chest')*.4,lambda i,j:(j*.08,i*.08),RD,.006,closeu=False); loft(BODY,[clr(u,1.0) for u in np.linspace(0,1,30)],lambda t:(.0045,.0045),GOLD,one('neck')*.6+one('chest')*.4,6)
for s in('.L','.R'):   # geniş kol kapağı
    f_=limbmap('farm'+s,.012); 
    shell(BODY,lambda u,v:f_(u*2*pi,.24+.70*v,.010*(1-v)+.004+.014*v)[0],24,7,WOOL,one('farm'+s),lambda i,j:(j*.08,i*.1),(.06,.10,.24),.005); loft(BODY,[f_(u,.94,.019)[0] for u in np.linspace(0,2*pi,25)],lambda t:(.0045,.0045),GOLD,one('farm'+s),6)
# ---------------- AKINCI (deli): kurt kürkü börk, kartal kanadı, pars postu
part('kurk')
def furcap(u,v): t=u*2*pi; a=v*pi/2; k=.012*noise3(math.sin(t)*3,math.cos(t)*3,v*5); return ell(t,1.10*math.cos(a)**.75+.0,-.004+.128*math.sin(a),k+.006)
shell(HEAD,furcap,28 if LO else 48,9,FUR,hw_,lambda i,j:(j/48*3,i*.12),(1.2,1.15,1.1),.006)
def brimf(u,v): t=u*2*pi; a=v*2*pi; k=.010*noise3(math.sin(t)*6,math.cos(t)*6,a); return ell(t,1.05,.034+.034*math.sin(a),.020+(.026+k)*math.cos(a))
grid(HEAD,[[brimf(j/48,i/8) for j in range(48)] for i in range(9)],lambda i,j:(j/48*4,i*.06),FUR,(.75,.68,.62),one('head'),closeu=True,flip=False)
for i in range(NH(900)):
    u=rng.random(); a=rng.uniform(-1.4,1.9); p=brimf(u,a/(2*pi)); t=u*2*pi; n=np.array([math.sin(t)*math.cos(a),-math.cos(t)*math.cos(a),math.sin(a)+.1])+rng.normal(0,.22,3); n/=np.linalg.norm(n); loft(HEAD,[p,p+n*.014,p+n*.026+np.array([0,0,-.004])],lambda t:.0016*(1-.85*t)*(2.6 if LO else 1),SKIN,one('head'),3,col=tuple(np.array([.115,.075,.05])*rng.uniform(.5,1.7)),ref=(1,.3,.2))
for s in(-1,1):   # çift kartal kanadı
    b=ell(s*D2(80),1.10,.045,.010)
    lathe(HEAD,[(.016,-.008),(.018,.0),(.012,.010),(.013,.020),(.006,.026)],b,(s*.8,.15,.7),GOLD,one('head'),14)
    for k_ in range(9):
        q=k_/8; ln_=.30-.15*q; d=np.array([s*(.16+.50*q),.12+.62*q,1-.50*q]); d/=np.linalg.norm(d); o=b+np.array([s*.006,.006+.010*k_*.7,.014+.004*(8-k_)*.3]); sd=np.cross(d,[s*1.,-.35,0]); sd/=np.linalg.norm(sd); nl=7
        G2=[[tuple(o+d*ln_*v+np.array([0,.10*ln_,0])*v**2+sd*wv_*(.021*math.sin(pi*min(1,.12+.80*v))**.7)+np.array([s,0,0])*.004*(1-abs(wv_))) for wv_ in(-1,0,1)] for v in np.linspace(0,1,nl)]; cf=lambda i,j,q=q:(tuple(np.array([.30,.19,.11])*(1.15 if j==1 else .85)*(1 if i<4 else .45)) if q<.55 else tuple(np.array([.72,.66,.55])*(1 if i<5 else .35)))
        grid(HEAD,G2,lambda i,j:(0,0),SKIN,cf,one('head')); grid(HEAD,G2,lambda i,j:(0,0),SKIN,cf,one('head'),flip=True)
part('pars')
def pst(u,v):   # omuzdan çapraz inen post
    t=D2(-150)+D2(330)*u; z=zC+.115-.235*v-(.060+.10*v)*math.sin(t+.6)*.9+.012*math.sin(u*40)*v; zz=min(z,zC+.128); p,n=tor(t,zz,.030+.012*v+.004*math.sin(u*31+v*7)); return p
nu_=36 if LO else 72
shell(BODY,pst,nu_,9,PARS,lambda i,j:tw(0,pst(j/nu_,i/9)[2]),lambda i,j:(j/nu_*3.2,i*.09),(1.25,1.2,1.15),.007,closeu=False)
for i in range(NH(620)):
    u=rng.random(); v=rng.choice([0.,1.],p=[.35,.65]); p=pst(u,v); q=pst(u,v-.1 if v else .1); d=(p-q)/np.linalg.norm(p-q)+rng.normal(0,.25,3); loft(BODY,[p-d*.004,p+d*.012,p+d*.024],lambda t:.0016*(1-.85*t)*(2.6 if LO else 1),SKIN,tw(0,p[2]),3,col=tuple(np.array([.34,.19,.08])*rng.uniform(.5,1.6)),ref=(1,.3,.2))
p,n=tor(D2(20),zC+.03,.046); lathe(BODY,[(.026,-.004),(.028,.003),(.020,.008),(.012,.007),(.007,.014),(.0002,.016)],p,n,GOLD,tw(0,zC),22,flute=lambda q,a:.07*math.cos(a*8)*(q>.3))
for s in('.L','.R'):   # kürk kolluk
    f_=limbmap('farm'+s,.014); shell(BODY,lambda u,v:f_(u*2*pi,.70+.20*v,.006+.012*math.sin(pi*v)+.004*noise3(u*9,v*5,1))[0],22,5,FUR,one('farm'+s),lambda i,j:(j*.09,i*.06),(1.1,1.05,1),.004)
# ---------------- SİPAHİ: al kavuk üzerine ak sarık, murassa sorguç, samur yaka
part('sarik')
def kav(u,v): t=u*2*pi; a=v*pi/2; return ell(t,(1.0*math.cos(a)**.55)*(1+.015*math.cos(t*16)),.02+.215*math.sin(a))
grid(HEAD,[[kav(j/64,min(.985,i/12)) for j in range(64)] for i in range(13)],lambda i,j:(j*.05,i*.1),WOOL,(.62,.07,.055),one('head'),closeu=True)
nw_=9; wt_=.0215   # sarımlar: birbirini kesen eğimli burma halkalar
for k_ in range(nw_):
    q=k_/(nw_-1); R_=1.10+.27*math.sin(pi*(.16+.72*q)); zc=.016+.122*q; tl_=(.030 if k_%2 else -.026)*(1-.3*q); n=80 if LO0 else 112
    pts=lambda t:ell(t,R_,zc+tl_*math.cos(t+k_*.9)+.006*math.sin(t*3+k_))
    P=[]; m=14 if LO0 else 20
    for i in range(m):
        a=i/m*2*pi; row=[]
        for j in range(n): t=j/n*2*pi; f=1+.13*math.sin(t*11+k_*2+a*2)*.6+.06*math.sin(a*5+t*4)+.055*abs(math.sin(a*4.5+t*2.5+k_+.6*math.sin(t*5)))**.6; row.append(ell(t,R_,zc+tl_*math.cos(t+k_*.9)+wt_*1.12*f*math.sin(a),wt_*1.05*f*math.cos(a)))
        P.append(row)
    grid(HEAD,P,lambda i,j:(j/n*4,i*.05),WOOL,lambda i,j:tuple(np.array([1.52,1.50,1.42])*(.80+.2*math.cos(i/m*2*pi))),one('head'),closeu=True,closev=True)
so2=ell(0,1.30,.082,.020); lathe(HEAD,[(.030,-.010),(.032,.002),(.027,.006),(.022,.004),(.016,.012),(.0002,.016)],so2,(0,-1,.15),GOLD,one('head'),24,flute=lambda q,a:.08*math.cos(a*8)*(q>.2)); lathe(HEAD,[(.0125,.008),(.011,.018),(.0002,.022)],so2,(0,-1,.15),SKIN,one('head'),12,col=(.42,.012,.02))
lathe(HEAD,[(.010,0),(.015,.012),(.009,.024),(.012,.040),(.006,.050)],so2+[0,.004,.022],(0,.12,1),GOLD,one('head'),14); plume(so2+np.array([0,.008,.062]),(0,.05,1),70,.24,(.86,.84,.78),one('head'),.16,.0036)
def tl2(u,v): x=(u-.5)*(.055+.03*v); return ell(pi,1.33,.02,.004)+np.array([x+.03,.018*math.sin(v*3)+.035*v,-.02-.34*v+.0])+np.array([0,.006*math.sin(u*14),0])   # sarık taylasanı
_h2=hang_w(.05,.55); shell(HEAD,tl2,8,12,WOOL,lambda i,j:_h2(i/12),lambda i,j:(j*.05,i*.08),(1.45,1.43,1.35),.003,closeu=False)
part('yaka')
def ykf(u,v): t=D2(14)+(2*pi-D2(28))*u; a=v*2*pi; r0=.112+.048*abs(math.sin(t)); k=.009*noise3(u*30,a*2,3); z=zC+.176-.075*max(0,math.cos(t))**1.5-.020*abs(math.sin(t)); return np.array([math.sin(t)*(r0+(.044+k)*math.cos(a)),cyT+.012-math.cos(t)*(r0*(1.0+.12*max(0,math.cos(t)))+(.042+k)*math.cos(a)),z+(.040+k)*math.sin(a)])
grid(BODY,[[ykf(j/60,i/9) for j in range(61)] for i in range(10)],lambda i,j:(j*.05,i*.05),FUR,(.55,.46,.40),one('chest'),flip=False)
for i in range(NH(900)):
    u=rng.random(); v=rng.uniform(-.12,.42); p=ykf(u,v); t=D2(14)+(2*pi-D2(28))*u; a=v*2*pi; n=np.array([math.sin(t)*math.cos(a),-math.cos(t)*math.cos(a),math.sin(a)])+rng.normal(0,.25,3); n/=np.linalg.norm(n); loft(BODY,[p-n*.002,p+n*.012,p+n*.024+np.array([0,0,-.004])],lambda t:.0016*(1-.85*t)*(2.6 if LO else 1),SKIN,one('chest'),3,col=tuple(np.array([.060,.038,.027])*rng.uniform(.5,1.9)),ref=(1,.3,.2))
part('base')
