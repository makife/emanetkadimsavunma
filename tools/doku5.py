# 2.20 dokuları: gemi çeliği, asfalt, kamuflaj bezi, kalıp betonu, çuval, Selçuklu mozaik çinisi, ışıklı vitrin
from doku_kit import *
SEC=sys.argv[1:]; IS={}
def is_(f): IS[f.__name__]=f; return f
def yildiz_(px,py,a=.33): x=np.abs((px%1)-.5); y=np.abs((py%1)-.5); return np.minimum(np.maximum(x,y),(x+y)/math.sqrt(2))-a
def sz(x,y,s,a): return spec(1.5,1,60,aniso=(6,.6),s=s)*a   # aşağı süzülen leke
@is_
def celik():   # boyalı gemi sacı: kaynak dikişi, perçin, göbek verme, boya atması ve pas akıntısı
    b=spec(2.0,1,7,s=701); m=spec(1.3,8,300,s=702); k=spec(.5,80,1000,s=703); ny=2; fy=(Y*ny)%1; iy=np.floor(Y*ny).astype(int)%ny; fx=(X+.5*iy)%1; ey=np.minimum(fy,1-fy)/ny; ex=np.minimum(fx,1-fx); kay=np.minimum(ey,ex); dik=ss(.0075,.0,kay); pul=.5+.5*np.sin(np.where(ey<ex,X,Y)*2*pi*190+np.sin(kay*900)*1.2)
    R=np.full((N,N),9.,np.float32)
    for o in(.020,.046): q=((X*32)%1-.5)/32; R=np.minimum(R,np.hypot(q,np.abs(ey-o)))
    q=((Y*32)%1-.5)/32; R=np.minimum(R,np.where(ey>.055,np.hypot(q,ex-.020),9)); per=np.sqrt(np.clip(1-(R/.0052)**2,0,1))
    sac=.5+.5*np.sin(X*2*pi*2)*np.sin(Y*2*pi*4); c=mix(C(.315,.345,.365),C(.415,.445,.462),ss(-1.5,1.5,b+.25*m)); ak=spec(1.3,2,90,aniso=(.5,7),s=704); c=mix(c,C(.24,.255,.262),.45*ss(.3,2.0,ak)); c=mix(c,C(.60,.625,.63),.30*ss(.9,2.2,spec(1.2,3,120,aniso=(.5,8),s=705)))
    at=ss(1.75,2.05,spec(1.35,4,260,s=706)+.9*np.maximum(dik,per*.7)+.15*b); pas=ss(.55,1.5,spec(1.25,5,200,aniso=(.7,5),s=707)+1.1*gf(at,(30*N/2048,4*N/2048),mode='wrap')*2.2-.5)*.6; c=mix(c,C(.40,.20,.085)*(1+.16*m)[...,None],pas*.72); c=mix(c,mix(C(.30,.135,.060),C(.52,.27,.10),ss(-1,1,m)),at); ciz=cizik(260,708,(.01,.10),.9); c=mix(c,C(.60,.61,.62),ciz*.5*(1-pas))
    kaydet('celik',c*(1+.035*k)[...,None],.0040*dik*(.75+.25*pul)+.0050*per+.0052*sac+.0016*b-.0011*at+.0005*m*(1+2*at)-.0004*ciz,.44+.34*at+.22*pas+.05*m*.5-.10*ciz,np.clip(ciz*.7*(1-pas),0,1),2.,.8)
@is_
def asfalt():   # aşınmış asfalt: mıcır, çatlak, zift yaması, çizgi artığı
    m=spec(1.3,6,240,s=721); k=spec(.5,90,1000,s=722); d,i=worley(15000,723,2,wx=.0005*m); t=np.random.default_rng(724).random((15000,2))[i[0]]; tas=ss(.55,.28,d[0]*(1.25-.5*t[...,0]))*(t[...,1]>.25); wx=spec(1.7,2,30,s=725)*.016; d2,_=worley(9,726,2,wx=wx,wy=spec(1.7,2,30,s=727)*.016); e=(d2[1]-d2[0])/3; cat=ss(.012,.003,(e+.004*spec(1.2,4,80,s=728)*.6)*6)*ss(-.6,.5,spec(1.6,1,8,s=729)); zi=ss(.022,.016,np.abs(e-.0)+.006*spec(1.4,3,40,s=730))*ss(.2,.5,spec(1.8,1,5,s=731))
    c=mix(C(.088,.088,.090),C(.130,.128,.126),ss(-1.5,1.5,spec(1.6,1,20,s=732))); c=mix(c,mix(C(.20,.195,.19),C(.36,.345,.33),t[...,0]),tas*.72); c=mix(c,C(.030,.030,.032),zi*.92); c=mix(c,C(.022,.02,.018),cat); c=mix(c,C(.25,.22,.18),.30*ss(.7,2.,spec(1.5,2,60,s=733))); kaydet('asfalt',c*(1+.06*k)[...,None],.0030*tas*(.5+t[...,0])+.0012*m*.5-.006*cat+.0016*zi,.80-.38*zi-.06*tas,0,2.,1.)
@is_
def kamuflaj():   # sayısal kamuflaj baskılı ripstop bez
    G=128; r=lambda a,s,an=(1,1):(lambda g:cv2.resize(g[::N//G,::N//G],(N,N),interpolation=cv2.INTER_NEAREST))(spec(a,1,30,aniso=an,s=s)+.45*spec(.6,10,60,s=s+50)); a=r(1.35,741,(.7,1.2)); b=r(1.3,742,(.7,1.2)); e=r(1.2,743,(.8,1.2)); c=np.broadcast_to(C(.345,.345,.225),(N,N,3)).copy(); c[a>.35]=C(.205,.250,.130); c[b>.95]=C(.265,.195,.125); c[e>1.15]=C(.085,.095,.065); c[(b<-1.35)]=C(.50,.465,.335)
    n=360; w1=np.sin(X*2*pi*n); w2=np.sin(Y*2*pi*n); ch=((np.floor(X*n)+np.floor(Y*n))%2); w=np.where(ch>0,np.abs(w1),np.abs(w2)); rx=np.minimum((X*48)%1,1-(X*48)%1); ry=np.minimum((Y*48)%1,1-(Y*48)%1); rip=ss(.09,.03,np.minimum(rx,ry)); b_=spec(2.1,1,14,s=744); kiv=-np.abs(spec(1.9,1.5,22,aniso=(1,.6),s=745))
    c=c*(.90+.14*w+.10*rip+.045*b_)[...,None]; c=mix(c,C(.42,.38,.29),.22*ss(.4,2.,spec(1.5,2,40,s=746))); kaydet('kamuflaj',c,.0008*w+.0010*rip+.0095*kiv+.005*b_,.84-.03*rip,0,2.,.7)
@is_
def beton():   # ahşap kalıp izli beton: tahta damarı, bağ deliği, hava kabarcığı, yağmur izi
    ny=10; fy=(Y*ny)%1; iy=np.floor(Y*ny).astype(int)%ny; r=np.random.default_rng(761); t=r.random(ny)[iy]; ofs=r.random(ny)[iy]; dam=spec(1.1,4,260,aniso=(4.,.22),s=762); m=spec(1.3,5,240,s=763); k=spec(.5,80,1000,s=764); der=ss(.030,.0,np.minimum(fy,1-fy)); ek=ss(.0032,.0,np.abs(((X+ofs)%1)-.5)); cap=r.normal(size=ny)[iy]*ss(.5,.97,fy)*.2
    hav=np.zeros((N,N),np.float32)
    for n,s,w in((2600,765,.20),(500,766,.22)): d,i=worley(n,s,1); v=np.random.default_rng(s).random(n)[i[0]]; hav=np.maximum(hav,ss(w*v*.6,w*v*.25,d[0])*(v>.8))
    bd=np.hypot(((X*2)%1-.5)/2,((Y*2)%1-.5)/2); del_=ss(.0125,.0105,bd); hal=ss(.021,.018,bd)*(1-del_); ak=spec(1.35,2,100,aniso=(.5,8),s=767); c=mix(C(.43,.425,.405),C(.60,.59,.565),ss(-1.6,1.6,spec(1.7,1,20,s=768)+.5*(t-.5)*3)); c=mix(c,C(.30,.295,.275),.55*ss(.3,1.9,ak)); c=mix(c,C(.72,.71,.68),.35*ss(1.,2.2,spec(1.3,3,90,aniso=(.6,5),s=769))); c*=(1+.05*dam+.04*m+.035*k)[...,None]; c=mix(c,C(.16,.155,.14),np.maximum(hav,np.maximum(del_,der*.35+ek*.5))); c=mix(c,C(.45,.27,.15),.5*ss(1.55,2.2,spec(1.3,3,120,aniso=(.7,4),s=770)))
    kaydet('beton',c,.0011*dam+.0006*m+.0026*der+.0016*ek+.0035*cap+.004*(t-.5)-.0045*hav-.016*del_+.002*hal,.83+.05*k*.4,0,2.,1.)
@is_
def cuval():   # jüt çuval: kalın dokuma, dikiş, toprak kiri
    n=84; wx=spec(1.6,2,50,s=781)*.0016; wy=spec(1.6,2,50,s=782)*.0016; u=(X+wx)*n; v=(Y+wy)*n; ch=(np.floor(u)+np.floor(v))%2; r=np.random.default_rng(783); tu=r.random(n*2)[np.floor(u).astype(int)%n]; tv=r.random(n*2)[np.floor(v).astype(int)%n+n-1]; su=np.sqrt(np.abs(np.sin(u*pi))); sv=np.sqrt(np.abs(np.sin(v*pi))); a=su*(.55+.45*np.where(ch>0,np.abs(np.sin(v*pi)),0)); b=sv*(.55+.45*np.where(ch>0,0,np.abs(np.sin(u*pi)))); h=np.maximum(a*(.75+.35*tu),b*(.75+.35*tv)); lif=spec(.8,60,1000,s=784); b_=spec(2.0,1,12,s=785); kiv=-np.abs(spec(1.8,1.5,20,s=786))
    c=mix(C(.40,.315,.195),C(.585,.48,.325),np.where(a*(.75+.35*tu)>b*(.75+.35*tv),tu,tv)); c=mix(C(.11,.08,.05),c,ss(.25,.75,h)); c=mix(c,C(.27,.20,.135),.55*ss(.1,1.8,spec(1.6,1,40,s=787))); kaydet('cuval',c*(1+.09*lif+.05*b_)[...,None],.0030*h+.0006*lif+.009*kiv+.007*b_,.93,0,2.,.9)
@is_
def mozaik():   # kesme çini mozaik: sekizgen yıldız ve haç geçmesi, firuze, lacivert, patlıcan moru
    n=4; u,v=X*n,Y*n; y1=yildiz_(u,v,.36); y2=yildiz_(u+.5,v+.5,.36); ic=yildiz_(u,v,.17); ic2=yildiz_(u+.5,v+.5,.17); px=(u%1)-.5; py=(v%1)-.5; th=np.arctan2(py,px); rr=np.hypot(px,py); qx=((u+.5)%1)-.5; qy=((v+.5)%1)-.5; r2=np.hypot(qx,qy); t2=np.arctan2(qy,qx)
    FI=C(.045,.42,.43); FK=C(.075,.56,.54); LA=C(.025,.055,.25); PA=C(.060,.035,.075); AK=C(.80,.76,.66)
    yap=lambda r,t,k,a,b:np.abs(r-(a+b*np.abs(np.cos(t*k/2))**.7))   # taç yaprak sınırı
    L=[(y1,.0),(y2,.0),(ic,.0),(ic2,.0)]; e=np.minimum.reduce([np.abs(y1),np.abs(y2),np.abs(ic),np.abs(ic2)]); pet=(rr-(.055+.055*np.abs(np.cos(th*4)))); pet2=(r2-(.055+.055*np.abs(np.cos(t2*4)))); e=np.minimum(e,np.minimum(np.abs(pet),np.abs(pet2))); isn=np.abs(np.sin(th*4))*rr; isn2=np.abs(np.sin(t2*4))*r2; e=np.minimum(e,np.where((y1<0)&(ic>0),isn*.32,9)); e=np.minimum(e,np.where((y2<0)&(ic2>0),isn2*.32,9))
    sec=np.floor((th/(2*pi)+1.0625)*8).astype(int)%8; c=np.broadcast_to(FI,(N,N,3)).copy(); dis=(y1>=0)&(y2>=0); c[dis]=LA; c[y1<0]=FK; c[(y1<0)&(sec%2==0)]=FI; c[(y2<0)]=PA; c[ic<0]=LA; c[ic2<0]=FI; c[pet<0]=AK; c[pet2<0]=AK
    hc=(np.floor(u*1).astype(int)*7+np.floor(v).astype(int)*13+sec*5+(y1<0)*3+(ic<0)*11+(y2<0)*17+(pet<0)*19)%97; r=np.random.default_rng(801); tn=r.random((97,3))[hc]; m=spec(1.3,5,200,s=802); k=spec(.5,80,1000,s=803); der=ss(.0120,.0165,e+.0016*m); kop=ss(1.7,2.0,spec(1.3,4,90,s=804)+.5*(tn[...,2]-.5)); ci=der*(1-kop); d,_=worley(5200,805,2,wx=.002*m); krk=ss(.05,.0,d[1]-d[0])*ci
    c=c*(.80+.42*tn[...,0]+.07*m)[...,None]; c=mix(c,c*.45,krk*.5); hr=C(.70,.64,.53)*(1+.07*m+.05*k)[...,None]; c=mix(hr,c,ci); c=mix(c,C(.50,.40,.29)*(1+.1*m)[...,None],kop*der); eg=(tn[...,1]-.5)*px*1.6+(tn[...,2]-.5)*py*1.6
    kaydet('mozaik',c,.0068*ci*ss(.012,.030,e)**.5+.0075*eg*ci+.0009*m*(1-ci)+.0002*m-.0018*kop,np.where(ci>.5,.13+.05*tn[...,0]+.10*krk,.86),0,2.,1.)
@is_
def vitrin():   # 2×2 ışıklı dükkân camı: raflar, mallar, askılar, lambalar; ışıma renkten gelir
    r=np.random.default_rng(821); im=np.zeros((N,N,3),np.float32); M=N//2; gl=np.full((N,N),.06,np.float32); h=np.zeros((N,N),np.float32)
    for q,(taban,isik) in enumerate((((.30,.20,.10),(1.,.72,.38)),((.30,.25,.19),(1.,.86,.62)),((.26,.13,.09),(1.,.55,.28)),((.16,.24,.27),(.70,.92,1.)))):
        ox,oy=(q%2)*M,(q//2)*M; P=np.zeros((M,M,3),np.float32); yy,xx=np.mgrid[0:M,0:M].astype(np.float32)/M; P[:]=np.array(taban)*(.55+.75*np.exp(-((yy-.12)/.45)**2))[...,None]
        for i in range(5): x0=.1+.2*i; P+=np.array(isik)*(.34*np.exp(-((xx-x0)/(.03+.10*yy))**2)*np.exp(-yy*2.2))[...,None]
        for s in range(4):
            y0=.30+.18*s; x=.05
            while x<.93:
                w=r.uniform(.03,.085); hh=r.uniform(.05,.135); k=r.integers(0,4); col=np.array([(.52,.20,.10),(.56,.42,.13),(.16,.34,.36),(.50,.46,.38),(.34,.13,.22),(.20,.32,.14)][r.integers(0,6)])*r.uniform(.6,1.15); a=(int(x*M),int((y0-hh)*M)); b=(int((x+w)*M),int(y0*M)); c=tuple(float(v) for v in col)
                if k<2: cv2.rectangle(P,a,b,c,-1,cv2.LINE_AA); cv2.rectangle(P,a,(a[0]+int(w*M*.25),b[1]),tuple(float(v)*1.35 for v in col),-1)
                elif k==2: cv2.ellipse(P,((a[0]+b[0])//2,b[1]-int(w*M*.5)),(int(w*M*.5),int(w*M*.5)),0,0,360,c,-1,cv2.LINE_AA); cv2.circle(P,(a[0]+int(w*M*.35),b[1]-int(w*M*.65)),int(w*M*.13),tuple(float(v)*1.7 for v in col),-1,cv2.LINE_AA)
                else: cv2.fillPoly(P,[np.array([[a[0],b[1]],[b[0],b[1]],[(a[0]+b[0])//2+6,a[1]],[(a[0]+b[0])//2-6,a[1]]],np.int32)],c,cv2.LINE_AA)
                x+=w+r.uniform(.006,.03)
            cv2.rectangle(P,(int(.03*M),int(y0*M)),(int(.97*M),int((y0+.016)*M)),(.17,.11,.06),-1)
        if q==3:   # kumanda odası: ekranlar, harita masası, düğmeler
            P[:]=np.array((.045,.065,.085))*(1.2-.6*yy)[...,None]
            for (x0,y0,w,hh) in((.05,.26,.28,.24),(.36,.24,.30,.28),(.69,.26,.27,.24),(.05,.56,.20,.18),(.28,.57,.18,.17),(.49,.57,.20,.17),(.72,.56,.23,.18)):
                a=(int(x0*M),int(y0*M)); b=(int((x0+w)*M),int((y0+hh)*M)); col=np.array([(.06,.34,.30),(.05,.22,.42),(.10,.38,.14)][r.integers(0,3)]); cv2.rectangle(P,a,b,tuple(float(v)*.55 for v in col),-1); cx,cy=(a[0]+b[0])//2,(a[1]+b[1])//2; k=r.integers(0,3); par=tuple(float(min(1,v*2.1+.08)) for v in col)
                if k==0: [cv2.circle(P,(cx,cy),int(hh*M*f),par,2,cv2.LINE_AA) for f in(.14,.28,.42)]; cv2.line(P,(cx,cy),(cx+int(hh*M*.3),cy-int(hh*M*.28)),par,4,cv2.LINE_AA); [cv2.circle(P,(cx+int(r.normal()*hh*M*.18),cy+int(r.normal()*hh*M*.18)),6,(.85,.65,.2),-1,cv2.LINE_AA) for _ in range(5)]
                elif k==1: yv=np.cumsum(r.normal(size=40)); yv=(yv-yv.mean())/(np.abs(yv).max()+1e-6); cv2.polylines(P,[np.array([[a[0]+(b[0]-a[0])*i//39,cy+int(v*hh*M*.33)] for i,v in enumerate(yv)],np.int32)],False,par,4,cv2.LINE_AA); [cv2.line(P,(a[0],a[1]+(b[1]-a[1])*i//5),(b[0],a[1]+(b[1]-a[1])*i//5),tuple(v*.5 for v in par),1) for i in range(1,5)]
                else: [cv2.rectangle(P,(a[0]+12,a[1]+14+i*22),(a[0]+12+int(r.uniform(.3,.9)*(b[0]-a[0]-24)),a[1]+24+i*22),par,-1) for i in range(int((b[1]-a[1]-20)/22))]
                cv2.rectangle(P,a,b,(.02,.02,.025),8,cv2.LINE_AA)
            for i in range(60): cv2.circle(P,(int(r.uniform(.05,.95)*M),int(r.uniform(.80,.94)*M)),7,[(.8,.15,.08),(.15,.7,.2),(.85,.6,.12),(.5,.5,.5)][r.integers(0,4)],-1,cv2.LINE_AA)
        P=cv2.GaussianBlur(P,(0,0),2.2*N/2048)
        for i in range(5): cv2.circle(P,(int((.1+.2*i)*M),int(.075*M)),int(.020*M),tuple(float(v) for v in np.array(isik)*.98),-1,cv2.LINE_AA)
        g=np.zeros((M,M),np.float32); t=int(.022*M); cv2.rectangle(g,(0,0),(M,M),1.,t*2); [cv2.line(g,(int(x_*M),0),(int(x_*M),M),1.,t//2) for x_ in(.335,.665)]; cv2.line(g,(0,int(.20*M)),(M,int(.20*M)),1.,t//2); g=np.clip(g,0,1); P=P*(1-g[...,None])+np.array([.055,.040,.030])*g[...,None]; im[oy:oy+M,ox:ox+M]=P; gl[oy:oy+M,ox:ox+M]=.07+.38*g; h[oy:oy+M,ox:ox+M]=g*.012
    kaydet('vitrin',np.clip(im,0,1),gf(h,2)+.0006*spec(2.,1,6,s=822),gl,0,2.,.4)
@is_
def siva():   # kireç badana: mala izi, kılcal çatlak, dökük yer, yağmur lekesi
    mal=spec(1.5,3,60,aniso=(1,.5),s=841); m=spec(1.3,6,260,s=842); k=spec(.5,80,1000,s=843); wx=spec(1.6,3,50,s=844)*.012; d,_=worley(26,845,2,wx=wx,wy=spec(1.6,3,50,s=846)*.012); ca=ss(.016,.003,(d[1]-d[0]))*ss(.1,1.,spec(1.6,1,9,s=847)); dok=ss(1.75,1.85,spec(1.45,2,150,s=848)); ken=ss(1.55,1.80,spec(1.45,2,150,s=848))*(1-dok); ak=spec(1.3,2,90,aniso=(.5,7),s=849)
    c=mix(C(.74,.71,.645),C(.865,.845,.79),ss(-1.5,1.5,spec(1.7,1,20,s=850)+.3*mal)); c=mix(c,C(.60,.545,.46),.38*ss(.4,2.1,ak)); c=mix(c,C(.50,.40,.29)*(1+.14*m+.08*k)[...,None],dok); c=mix(c,C(.93,.915,.875),ken*.5); c=mix(c,C(.36,.31,.25),ca*.75); kaydet('siva',c*(1+.025*k+.02*m)[...,None],.0022*mal+.0010*m+.0003*k-.0065*dok+.0012*ken-.0024*ca,.88+.05*dok,0,2.,1.)
for n in(SEC or IS): IS[n]()
