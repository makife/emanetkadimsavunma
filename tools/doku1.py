# mimari dokular (2K). kullanım: PYTHONPATH=tools python3 tools/doku1.py [ad...]
from doku_kit import *
SEC=sys.argv[1:]; IS={}
def is_(f): IS[f.__name__]=f; return f
def kirec(sd,kaba=1.):   # kireçtaşı: kum taneleri, tortul katman, fosil, gözenek, kılcal çatlak, murç izi
    big=spec(1.7,1,26,s=sd); mid=spec(1.35,5,150,s=sd+1); ince=spec(.55,60,900,s=sd+2); tane=spec(.15,300,1000,s=sd+3); tor=spec(1.5,2,120,aniso=(6,1),s=sd+4); wx=spec(1.6,1,20,s=sd+5)*.010; wy=spec(1.6,1,20,s=sd+6)*.010
    d,_=worley(5200,sd+7,1,wx=wx,wy=wy); g1=ss(.42,.10,d[0]+.10*mid)*ss(.7,2.0,spec(1.5,2,34,s=sd+8)); d3,_=worley(24000,sd+9,1); g2=ss(.34,.08,d3[0])*ss(-.2,1.3,spec(1.4,3,60,s=sd+10)); oy=ss(.34,.06,worley(240,sd+11,1,wx=wx*2,wy=wy*2)[0][0]+.06*mid)*ss(.5,1.3,spec(1.5,2,20,s=sd+12))
    d2,_=worley(11,sd+13,2,wx=wx*4+mid*.004,wy=wy*4); cat=ss(.020,0,np.abs(d2[1]-d2[0]))*ss(.3,1.1,spec(1.7,1,10,s=sd+14)); d4,_=worley(60,sd+15,2,wx=wx*3+mid*.003,wy=wy*3); kil=ss(.030,0,np.abs(d4[1]-d4[0]))*ss(.9,1.6,spec(1.6,2,14,s=sd+16))
    t=(X*.94+Y*.34); murc=spec(.9,24,420,aniso=(.10,1),s=sd+17); iz=ss(.55,1.,np.sin((t*52+.5*big+.25*mid)*2*pi))*ss(.1,1.1,spec(1.5,1,14,s=sd+18)) if kaba else 0*big
    h=.0021*mid*.8+.00075*ince+.00030*tane+.0015*big+.0006*tor-.0044*g1-.0016*g2-.0055*oy-.0062*cat-.0020*kil+.0005*murc-.0011*iz*kaba; r=.80+.045*ince*.6+.03*mid+.06*g1-.05*ss(.8,2,big)
    c=mix(C(.585,.49,.375),C(.755,.675,.555),ss(-1.7,1.7,big*.8+.45*mid+.4*tor)); c=mix(c,C(.60,.47,.34),.38*ss(.5,2.,spec(1.6,2,50,s=sd+19)+.3*tor)); c=mix(c,C(.60,.60,.565),.50*ss(.5,1.9,spec(1.5,3,90,s=sd+20))); c=mix(c,C(.42,.385,.33),.32*ss(1.0,2.2,spec(1.4,3,150,s=sd+21)))
    c*=(1+.040*ince+.030*tane+.025*mid)[...,None]; c=mix(c,c*.40,np.clip(g1*.34+oy*.34+cat*.6+kil*.55+g2*.30+iz*.14*kaba,0,1)); dv=ss(.10,.02,worley(900,sd+22,1)[0][0])*ss(.6,1.4,spec(1.5,2,30,s=sd+23)); c=mix(c,C(.80,.76,.67),dv*.6); return c,h+.0007*dv,r
@is_
def stone(): c,h,r=kirec(10); kaydet('stone',c,h,r,0,2.,1.15)
@is_
def marble():   # cilalı Marmara mermeri: kıvrılan gri damarlar, kristal taneler
    wx=spec(1.75,1,26,s=201)*.050+spec(1.4,6,120,s=202)*.0035; wy=spec(1.75,1,26,s=203)*.050+spec(1.4,6,120,s=204)*.0035; v=np.zeros((N,N),np.float32)
    for i,(a,b,f,g,w) in enumerate(((1,2,1,1.,.10),(2,1,1,.6,.05),(1,-2,1,.45,.035),(3,4,1,.55,.045),(5,2,1,.30,.022))): q=np.abs(np.sin(((X+wx*(1+.2*i))*a+(Y+wy*(1+.3*i))*b)*pi*f+i)); v=np.maximum(v,g*ss(w*(1.2+.9*spec(1.5,1,18,s=210+i)).clip(.25,3),0,q)*ss(-.9,.9,spec(1.5,1,16,s=220+i)))
    b=spec(1.7,1,30,s=230); k=spec(.35,120,900,s=231); ba=ss(-.2,1.8,spec(1.6,1,16,aniso=(1,.6),s=232)+.5*v)
    c=mix(C(.80,.785,.755),C(.685,.685,.685),ba); c=mix(c,C(.315,.335,.375),.82*v); c=mix(c,C(.70,.60,.44),.30*ss(.9,2.3,spec(1.4,2,110,s=233)+.6*v)); c*=(1+.020*k+.022*b)[...,None]; cz=cizik(420,234,al=.5); leke=ss(.7,2.2,spec(1.6,2,40,s=235)); h=.00028*b-.00016*v+.000030*k-.00007*cz; kaydet('marble',c,h,.155+.05*ss(-1,1.5,b)+.10*leke+.14*cz+.05*v,0,2.,1.3)
def yildiz(px,py,a=.35355): x=np.abs((px%1)-.5); y=np.abs((py%1)-.5); return np.minimum(np.maximum(x,y),(x+y)/math.sqrt(2))-a
@is_
def tile():   # İznik: sekiz köşeli yıldız ve haç, sıraltı boya, mercan kırmızısı kabarık
    k4=4; wx=spec(1.8,2,24,s=90)*.0008; wy=spec(1.8,2,24,s=91)*.0008; u=(X+wx)*k4; v=(Y+wy)*k4; d=yildiz(u,v); S=d<0; idS=(np.floor(u).astype(int)%4)*4+np.floor(v).astype(int)%4; idC=(np.floor(u+.5).astype(int)%4)*4+np.floor(v+.5).astype(int)%4; rs,rc=rng.random(16),rng.random(16)
    K=Kat(['ak','kob','tur','mer','yes']); K.kw=.0011; q=.25
    for i in range(4):
        for j in range(4):
            cx,cy=(i+.5)*q,(j+.5)*q
            with K.ic(cx,cy,q):
                if (i+j)%2==0:   # ortada penç, dört yöne hatayî
                    for a in range(4):
                        with K.ic(0,0,1,a*pi/2+pi/4): K.ciz(yol('M',0,-.10,'Q',.05,-.2,0,-.30),'yes',0,.016)
                        with K.ic(0,0,1,a*pi/2):
                            with K.ic(0,-.235,.21): hatayi(K,'kob','tur','ak','yes')
                        with K.ic(0,0,1,a*pi/2+pi/4):
                            with K.ic(0,-.235,.13): lale(K,'mer','ak')
                    with K.ic(0,0,.24): penc(K,'mer',8,'ak','kob')
                else:
                    for a in range(4):
                        with K.ic(0,0,1,a*pi/2):
                            with K.ic(0,-.215,.20): karanfil(K,'mer','ak','yes')
                        with K.ic(0,0,1,a*pi/2+pi/4):
                            for f in(-1,1):
                                with K.ic(.02*f,-.13,.15,f*.35,f): saz(K,'yes','tur',6)
                    with K.ic(0,0,.26): penc(K,'kob',6,'ak','tur')
            with K.ic(i*q,j*q,q):   # haç
                for a in range(4):
                    with K.ic(0,0,1,a*pi/2):
                        with K.ic(0,-.07,.27,0): rumi(K,'ak','mer',1)
                        with K.ic(0,-.07,.27,0,-1): rumi(K,'ak','mer',1)
                        with K.ic(0,-.40,.085): penc(K,'ak',5,'tur','mer')
                with K.ic(0,0,.17): penc(K,'ak',8,'tur','mer')
    gl=spec(1.6,3,70,s=92); beyaz=C(.865,.875,.85); kob=mix(C(.022,.060,.235),C(.045,.125,.42),ss(-1.5,1.5,gl+2.2*(rc[idC]-.5))); zem=np.where(S[...,None],beyaz*(1+.05*(rs[idS]-.5))[...,None],kob); mask={k:K.m_(k) for k in K.L}; akma=.72+.28*ss(-1.4,1.2,spec(1.3,4,160,s=93))
    kenarS=ss(.006,.0035,np.abs(d+.034))*S; kenarS2=ss(.0045,.0025,np.abs(d+.022))*S; kenarC=ss(.006,.0035,np.abs(d-.034))*(~S)
    c=zem
    for k,v_ in(('ak',beyaz),('kob',C(.030,.085,.34)),('tur',C(.05,.50,.53)),('mer',C(.62,.085,.035)),('yes',C(.035,.34,.215))): c=mix(c,v_*(1+.10*gl)[...,None],mask[k]*(akma if k!='ak' else 1))
    c=mix(c,C(.018,.030,.085),np.maximum(mask['k']*.92,0)); c=mix(c,C(.05,.48,.52),kenarS); c=mix(c,C(.02,.05,.2),kenarS2*.9); c=mix(c,C(.86,.87,.84),kenarC)
    derz=ss(.0125,.0085,np.abs(d)+.0015*spec(1.,20,300,s=94)); cd,_=worley(5200,95,2); cat=ss(.045,0,cd[1]-cd[0])*ss(-.3,.9,spec(1.4,3,40,s=96)); kop=ss(1.72,1.80,spec(1.35,4,220,s=97)+1.05*ss(.05,0,np.abs(d))); kir=ss(.8,2.3,spec(1.6,2,80,s=98)); kum=spec(.5,60,900,s=99); igne=ss(.05,.02,worley(1600,88,1)[0][0])
    c=mix(c,c*.62,.55*cat); c=mix(c,C(.56,.44,.33)*(1+.08*kum)[...,None],kop); c=mix(c,C(.50,.46,.39)*(1+.07*kum)[...,None],derz); c=mix(c,C(.40,.35,.27),.25*kir*ss(.06,.0,np.abs(d)+0*kir)); c=mix(c,c*.35,igne*.7)
    h=.0042*ss(.0,.042,np.abs(d))+.00055*spec(1.8,3,30,s=89)+.00040*W(mask['mer'],3)+.00010*gl-.0038*derz+.0004*kum*derz-.0026*kop+.0005*kum*kop-.00012*cat-.0005*igne; kaydet('tile',c,h,.065+.55*kop+.68*derz+.16*kir+.10*cat+.012*gl+.2*igne,0,2.,1.)
@is_
def relief():   # derin oyma: yıldız örgü şerit, içi rumî ve penç dolu
    c,hl,r=kirec(40,0); k3=3; w=spec(1.6,2,40,s=41)*.0010; u=(X+w)*k3; v=(Y+w)*k3; d=yildiz(u,v); e=np.abs(d); serit=ss(.056,.040,e); yiv=ss(.014,.006,e); yiv2=ss(.005,.002,np.abs(e-.031)); q=1/3; K=Kat(['a','b','c']); K.kw=0
    for i in range(3):
        for j in range(3):
            with K.ic((i+.5)*q,(j+.5)*q,q):
                for a in range(8):
                    with K.ic(0,0,1,a*pi/4): K.ciz(yol('M',0,-.10,'L',0,-.2),'b',0,.02); f=1 if a%2 else -1; exec("with K.ic(0,-.135,.17,0): rumi(K,'a','c',1)\nwith K.ic(0,-.135,.17,0,-1): rumi(K,'a','c',1)") if a%2==0 else exec("with K.ic(0,-.235,.10): lale(K,'a','c')")
                with K.ic(0,0,.25): penc(K,'a',8,'c','b')
            with K.ic(i*q,j*q,q):
                for a in range(4):
                    with K.ic(0,0,1,a*pi/2):
                        with K.ic(0,-.30,.19): hatayi(K,'a','b','a','c')
                        with K.ic(0,-.09,.15,.55): rumi(K,'a','c',1)
                        with K.ic(0,-.09,.15,-.55,-1): rumi(K,'a','c',1)
                with K.ic(0,0,.16): penc(K,'a',6,'c','b')
    a,b,cc=K.m_('a'),K.m_('b'),K.m_('c'); mot=np.clip(a+b+cc,0,1); dolgu=.62*kabar(mot,16)*mot+.16*kabar(a,9)*a-.16*W(cc,1.5)*mot; asin=ss(.4,2.,spec(1.6,2,40,s=44)); kir=ss(1.9,2.1,spec(1.5,3,90,s=45)+.35*serit)
    oy=np.maximum(serit*(.80+.20*np.sqrt(np.clip(1-(e/.056)**2,0,1))-.34*yiv-.20*yiv2),dolgu*(1-serit)); oy=W(oy,1.3); oy=oy*(1-.40*asin)+W(oy,9)*.40*asin; oy=oy*(1-.55*kir)+.1*kir; nokta=ss(.5,1.3,spec(.7,90,400,s=46))*(1-mot)*(1-serit)
    c=mix(c*1.05,c*C(.46,.42,.37),.85*(1-ss(.04,.55,oy))); c=mix(c,C(.10,.20,.27),.16*(1-mot)*(1-serit)*ss(-.4,1,spec(1.4,3,60,s=47))); c=mix(c,C(.62,.44,.16),.22*a*(1-asin)*ss(0,1.2,spec(1.3,4,90,s=48))); kaydet('relief',c,.030*oy+hl*.55-.0010*nokta,r-.05*oy,0,1.5,.85,.8)
@is_
def gold():   # kabartma altın: nokta zemin üstünde sık rumî ve hatayî ağ, çekiç izi, oyukta koyu pas
    d,_=worley(1400,301,1); cek=np.clip(1-d[0]*1.05,0,1)**1.3; b=spec(1.6,2,40,s=302); fr=spec(.8,20,900,aniso=(1,18),s=303); K=Kat(['a','c','d'],n=N); K.kw=0; G=6
    for i in range(G):
        for j in range(G): helezon(K,(i+.5)/G,(j+.5)/G,.072,'a','c',1 if (i+j)%2 else -1,(i*2+j)*pi/2,1.5,.060,6,(lambda:hatayi(K,'a','d','a','c')) if (i*2+j)%3 else (lambda:penc(K,'a',6,'c','d')),rumi,.66)
    for i in range(G):
        for j in range(G):
            with K.ic(i/G,j/G,.056): penc(K,'a',8,'c','d')
            with K.ic((i+.5)/G,j/G,.040): lale(K,'a','c')
            with K.ic(i/G,(j+.5)/G,.040,pi/2): lale(K,'a','c')
    a,cc,dd=K.m_('a'),K.m_('c'),K.m_('d'); mot=np.clip(a+cc+dd,0,1); kb=kabar(mot,9)*mot; cz=cizik(700,304,(.01,.10),.5); kirl=ss(.9,2.4,spec(1.5,3,90,s=305)); gg=150; oxx=(np.floor(Y*gg).astype(int)%2)*.5; nok=np.hypot(((X*gg+oxx)%1)-.5,((Y*gg)%1)-.5); nok=ss(.34,.12,nok)*(1-ss(.0,.3,W(mot,2)))
    c=mix(C(.95,.715,.335),C(.86,.60,.245),ss(-1.3,1.5,b)); c=mix(c,C(1.,.82,.47),.45*kb); c=mix(c,C(.27,.145,.05),np.clip(.62*(1-W(mot,2))*ss(.05,.6,W(mot,16))+.50*W(cc,1)+.30*kirl*(1-.7*kb)+.35*nok,0,.85))
    h=.00045*cek*(1-.6*mot)+.00115*kb-.00060*W(cc,1.2)-.00022*nok+.00003*fr+.00012*b-.00006*cz; kaydet('gold',c,h,.16+.04*ss(-1,1,b)+.18*kirl+.14*nok+.08*cz-.03*kb,1-.12*kirl,1.,1.1,.7)
@is_
def wood():   # ceviz kalas: damar katedrali, budak, gözenek, kalas arası, aşınma; damar v boyunca
    P=4; px=X*P; ip=np.floor(px).astype(int)%P; fx=px%1; r=np.random.default_rng(101); wob=spec(1.7,1,10,aniso=(1,4),s=102); wb2=spec(1.4,4,70,aniso=(1,9),s=103); R=np.zeros((N,N),np.float32); bd=np.zeros((N,N),np.float32)
    for k in range(P):
        m=ip==k; cx=r.uniform(.2,.8); y0=r.random(); sg=r.choice([-1,1]); q=np.hypot((fx-cx)*1.0+.05*wob,.34+.20*np.sin((Y+y0)*2*pi)+.05*wob); R=np.where(m,q*19+k*7.3+.45*wb2,R)
        for _ in range(2):
            bx,by=r.uniform(.15,.85),r.random(); dy=((Y-by+.5)%1)-.5; z=np.hypot((fx-bx)*.25,dy*.55)/.030; bud=np.exp(-z**2*.35); R=np.where(m,R+bud*5.5,R); bd=np.where(m,np.maximum(bd,ss(1.15,.55,z)),bd)
    halk=.5+.5*np.cos(R*2*pi); gec=ss(.35,.98,halk)**1.5; lif=spec(.7,20,900,aniso=(1,26),s=104); goz=ss(1.5,2.6,spec(.55,60,900,aniso=(1,18),s=105)+.5*gec); ton=np.array([.92,1.10,.84,1.02])[ip]; ara=ss(.022,.010,np.minimum(fx,1-fx)); cat=ss(2.0,2.6,spec(1.2,3,220,aniso=(1,24),s=106)+.4*bd); asin=ss(.3,1.8,spec(1.6,2,40,aniso=(1,3),s=107))
    c=mix(C(.435,.268,.145),C(.205,.108,.052),np.clip(gec*.75+.20*ss(-1,1.5,wob),0,1)); c*=(ton*(1+.085*lif+.05*wb2))[...,None]; c=mix(c,C(.115,.055,.028),bd*.72); c=mix(c,c*.38,goz*.65); c=mix(c,C(.50,.41,.31),.22*asin); c=mix(c,c*.14,np.maximum(ara,cat*.85)); civ=np.zeros((N,N),np.float32)
    for yy in(.06,.56):
        for o in(.18,.82): civ=np.maximum(civ,ss(.0062,.0048,np.hypot((fx-o)/P,((Y-yy-.05*(ip%2)+.5)%1)-.5)))
    c=mix(c,C(.085,.075,.07),civ); h=.00034*-gec+.00010*lif-.0011*goz*.6-.0052*ara-.0030*cat+.0006*ss(0,.14,np.minimum(fx,1-fx))+.0010*civ-.0005*asin*ss(-.5,1,lif)+.0009*bd*.4; kaydet('wood',c,h,.50+.10*gec+.16*asin+.05*lif*.6+.25*ara-.10*civ,civ*.8,1.,1.15)
@is_
def plaster():   # kalem işi sıva: şemseli madalyonlar, hatayî ve rumî dolgu, yaldız
    K=Kat(['kir','lac','alt','yes','ak']); K.kw=.0009
    for ox,oy,s in((.25,.25,0),(.75,.75,1)):
        with K.ic(ox,oy,.5):
            K.ciz(kutup(dilim(.47,16,.09,.7)),'alt'); K.ciz(kutup(dilim(.455,16,.09,.7)),'lac' if s else 'kir'); K.ciz(kutup(dilim(.36,16,.05,.8)),'alt'); K.ciz(kutup(dilim(.35,16,.05,.8)),'kir' if s else 'lac')
            for a in range(16):
                with K.ic(0,0,1,a*pi/8):
                    with K.ic(0,-.405,.050): (penc(K,'ak',5,'alt','kir') if a%2 else lale(K,'ak','alt'))
            for a in range(8):
                with K.ic(0,0,1,a*pi/4):
                    with K.ic(0,-.245,.155): (hatayi(K,'ak','alt','kir' if not s else 'lac','yes') if a%2==0 else karanfil(K,'ak','alt','yes'))
                    for f in(-1,1):
                        with K.ic(.02*f,-.11,.11,f*.42,f): rumi(K,'alt','ak',1)
            with K.ic(0,0,.19): penc(K,'alt',8,'ak','kir')
    for ox,oy in((.75,.25),(.25,.75)):
        for a in range(4):
            with K.ic(ox,oy,1,a*pi/2+pi/4):
                helezon(K,0,-.105,.058,'yes','alt',1,pi/2,1.35,.045,5,lambda:penc(K,'kir',6,'alt','lac'),saz,.62)
        with K.ic(ox,oy,.085): hatayi(K,'kir','lac','alt','yes')
    b=spec(1.6,1,40,s=221); ku=spec(.5,60,900,s=223); mala=spec(1.3,6,160,aniso=(.35,1),s=224); d2,_=worley(26,225,2,wx=b*.006,wy=b*.005); cat=ss(.020,0,np.abs(d2[1]-d2[0]))*ss(.4,1.1,spec(1.6,1,12,s=226)); dok=ss(1.55,1.68,spec(1.4,3,150,s=227)); fd=.72+.28*ss(-1.2,.5,spec(1.3,4,160,s=222))
    c=mix(C(.80,.715,.555),C(.67,.575,.415),ss(-1.3,1.6,b+.4*mala)); c*=(1+.022*ku+.02*mala)[...,None]; top=np.zeros((N,N),np.float32); altin=K.m_('alt')
    for k,v_ in(('kir',C(.50,.060,.040)),('lac',C(.035,.085,.235)),('alt',C(.83,.60,.22)),('yes',C(.07,.27,.17)),('ak',C(.90,.84,.70))): m=K.m_(k); c=mix(c,v_*(1+.05*b)[...,None],m*fd); top=np.maximum(top,m)
    c=mix(c,C(.10,.055,.035),K.m_('k')*.75*fd); c=mix(c,C(.72,.66,.55)*(1+.06*ku)[...,None],dok); c=mix(c,c*.42,cat); h=.0007*b+.00045*mala+.00016*ku+.00050*W(top,2)+.0006*W(altin,2)-.0022*dok-.0028*cat; kaydet('plaster',c,h,.82-.50*altin*fd*(1-dok)-.10*top+.02*ku,altin*.85*fd*(1-dok),3.,1.2)
@is_
def carpet():   # Uşak halısı (tek parça): madalyon, köşebent, hatayî bordür, düğüm düğüm hav
    K=Kat(['kir','lac','alt','tur','ak','koy'],sar=False); K.kw=.0011
    R=lambda a,c: K.ciz((lambda p:(p.addRect(skia.Rect.MakeLTRB(a,a*.75,1-a,1-a*.75)),p)[1])(skia.Path()),c,0)
    R(-.1,'koy'); R(.018,'alt'); R(.026,'kir'); R(.040,'alt'); R(.045,'lac'); R(.158,'alt'); R(.163,'kir'); R(.178,'alt'); R(.183,'kir')
    def bord(n,kose,uz,y):
        for i in range(n):
            t=(i+.5)/n*uz-uz/2
            with K.ic(t,0,1):
                with K.ic(0,0,.074,0 if i%2 else pi): (hatayi(K,'kir','alt','ak','tur') if i%2 else karanfil(K,'ak','kir','tur'))
            with K.ic(t+uz/n/2,0,1): K.ciz(yol('M',-.02,.02,'C',-.01,-.03,.01,.03,.02,-.02),'alt',0,.005); K.ciz(daire(.007),'kir'); 
            for f in(-1,1):
                with K.ic(t+uz/n/2,.0,.045,f*1.1+(0 if i%2 else pi),f): saz(K,'tur','alt',5)
    for a,o,uz,n in((0,(.5,.076),.86,13),(pi,(.5,.924),.86,13),(-pi/2,(.101,.5),.84,13),(pi/2,(.899,.5),.84,13)):
        with K.ic(o[0],o[1],1,a): bord(n,0,uz,0)
    for cx,cy in((.10,.076),(.90,.076),(.10,.924),(.90,.924)): 
        with K.ic(cx,cy,.085): penc(K,'ak',8,'kir','alt')
    K.L['k'].getCanvas(); r=skia.Path(); r.addRect(skia.Rect.MakeLTRB(.186,.1395,.814,.8605))
    for S in K.L.values(): g=S.getCanvas(); g.save(); g.scale(N,N); g.clipPath(r); g.scale(1/N,1/N)
    for i in range(7):
        for j in range(9): helezon(K,.5+(i-3)*.105,.5+(j-4)*.096,.043,'tur','alt',1 if (i+j)%2 else -1,(i+j)*pi/2,1.3,.05,4,(lambda:penc(K,'alt',5,'ak','lac')) if (i+j)%2 else (lambda:lale(K,'ak','kir')),saz,.55)
    for sx,sy in((0,0),(1,0),(0,1),(1,1)):
        with K.ic(.186+.628*sx,.1395+.721*sy,1,0): K.ciz(kutup(dilim(.185,16,.13,.6)),'alt'); K.ciz(kutup(dilim(.176,16,.13,.6)),'lac'); K.ciz(kutup(dilim(.095,16,.10,.7)),'alt'); K.ciz(kutup(dilim(.088,16,.10,.7)),'kir'); [exec("with K.ic(0,0,1,a*pi/8+pi/16):\n with K.ic(0,-.130,.05): hatayi(K,'ak','alt','kir','tur')",dict(K=K,a=a,pi=pi,hatayi=hatayi)) for a in range(16)]
    with K.ic(.5,.5,1):
        for sg in(-1,1):
            with K.ic(0,.295*sg,.075,0 if sg<0 else pi): K.ciz(kutup(dilim(.52,8,.14,.6)),'alt'); K.ciz(kutup(dilim(.45,8,.14,.6)),'lac'); hatayi(K,'ak','alt','kir','tur')
        m=skia.Matrix(); el=lambda f,s:(lambda p:(p.transform(skia.Matrix.Scale(1,1.22)),p)[1])(kutup(f))
        K.ciz(el(dilim(.212,16,.13,.6),0),'alt'); K.ciz(el(dilim(.203,16,.13,.6),0),'lac'); K.ciz(el(dilim(.140,16,.09,.7),0),'alt'); K.ciz(el(dilim(.133,16,.09,.7),0),'kir'); K.ciz(el(dilim(.062,8,.14,.7),0),'alt'); K.ciz(el(dilim(.056,8,.14,.7),0),'tur')
        for a in range(16):
            t=a*pi/8+pi/16
            with K.ic(.166*math.sin(t),-.166*1.22*math.cos(t),.050,t): (hatayi(K,'ak','alt','kir','tur') if a%2 else karanfil(K,'alt','kir','tur'))
        for a in range(8):
            t=a*pi/4
            with K.ic(.097*math.sin(t),-.097*1.22*math.cos(t),.060,t): (lale(K,'ak','lac') if a%2 else hatayi(K,'alt','lac','ak','tur'))
        with K.ic(0,0,.085): penc(K,'ak',8,'kir','alt')
    for S in K.L.values(): S.getCanvas().restore()
    # düğümler: renkler düğüm ızgarasına oturur
    G=420; P={'kir':(.40,.030,.026),'lac':(.032,.062,.165),'alt':(.72,.50,.19),'tur':(.10,.27,.27),'ak':(.80,.72,.57),'koy':(.055,.030,.028),'k':(.045,.022,.022)}; c=np.zeros((N,N,3),np.float32)
    for k,v_ in P.items(): c=mix(c,C(*v_),K.m_(k))
    kn=cv2.resize(cv2.resize(c,(G,G),interpolation=cv2.INTER_AREA),(N,N),interpolation=cv2.INTER_NEAREST); c=cv2.GaussianBlur(kn*.72+c*.28,(3,3),.8); abr=cv2.resize(np.random.default_rng(5).normal(size=(G,1)).astype(np.float32),(N,N),interpolation=cv2.INTER_NEAREST); tek=cv2.resize(np.random.default_rng(6).normal(size=(G,G)).astype(np.float32),(N,N),interpolation=cv2.INTER_LINEAR); b=spec(1.5,1,40,s=131)
    dx=np.abs(((X*G)%1)-.5)*2; dy=np.abs(((Y*G)%1)-.5)*2; dug=np.clip(1-np.maximum(dx,dy)**3,0,1); hav=spec(.3,200,1000,s=132); asin=ss(.7,2.,spec(1.5,2,30,s=133)); c*=(1+.05*abr+.07*tek+.06*b+.05*hav)[...,None]*(.72+.28*dug)[...,None]; c=mix(c,c*.6+C(.16,.13,.10),.35*asin); h=.00060*dug+.00026*hav+.0006*b+.00045*W(1-K.m_('k'),3)-.0005*asin; kaydet('carpet',c,h,.90+.04*hav*.5,0,1.,1.1)
@is_
def tent():   # otağ: kızıl atlas, sırma aplike şemse, rumî ağ
    K=Kat(['alt','tea','kir','ak']); K.kw=.0010
    for ox,oy in((.25,.25),(.75,.75)):
        with K.ic(ox,oy,.25): 
            E=lambda r,n,d:(lambda p:(p.transform(skia.Matrix.Scale(1,1.25)),p)[1])(kutup(dilim(r,n,d,.6)))
            K.ciz(E(.88,16,.10),'alt'); K.ciz(E(.84,16,.10),'tea'); K.ciz(E(.66,16,.08),'alt'); K.ciz(E(.63,16,.08),'kir')
            for a in range(16):
                t=a*pi/8+pi/16
                with K.ic(.725*math.sin(t),-.725*1.25*math.cos(t),.15,t): (lale(K,'alt','kir') if a%2 else penc(K,'ak',6,'alt','kir'))
            for a in range(8):
                t=a*pi/4
                with K.ic(.42*math.sin(t),-.42*1.25*math.cos(t),.27,t): (hatayi(K,'alt','tea','ak','tea') if a%2==0 else karanfil(K,'alt','kir','tea'))
            with K.ic(0,0,.36): penc(K,'alt',8,'ak','tea')
            for sg in(-1,1):
                with K.ic(0,1.28*sg,.26,0 if sg<0 else pi): hatayi(K,'alt','tea','ak','tea')
    for ox,oy in((.75,.25),(.25,.75)):
        for a in range(4):
            with K.ic(ox,oy,1,a*pi/2+pi/4): helezon(K,0,-.10,.062,'alt','kir',1,pi/2,1.35,.040,6,lambda:penc(K,'alt',6,'tea','ak'),rumi,.50)
        with K.ic(ox,oy,.10): penc(K,'alt',8,'tea','ak')
    al,te,ak=K.m_('alt'),K.m_('tea'),K.m_('ak'); g=1000; w1=np.sin(X*2*pi*g/4)*.5+np.sin(Y*2*pi*g/4)*.5; tw=np.sin((X+Y)*2*pi*256); sir=np.sin((X*.5+Y)*2*pi*300); b=spec(1.6,1,24,s=111); ip=spec(.7,20,900,aniso=(.06,1),s=112); kiv=spec(1.7,1,12,s=113)
    c=mix(C(.47,.036,.030),C(.33,.018,.022),ss(-1.3,1.4,b)); c*=(1+.05*tw+.05*ip)[...,None]; c=mix(c,C(.025,.20,.215)*(1+.06*tw)[...,None],te); c=mix(c,C(.82,.77,.64),ak); c=mix(c,mix(C(.90,.665,.28),C(.62,.40,.12),ss(-.6,.8,sir+.4*ip)),al); c=mix(c,C(.10,.02,.02),K.m_('k')*.75)
    ap=np.clip(al+te+ak,0,1); h=.00016*tw+.00010*ip+.00085*kabar(ap,7)*ap+.00026*sir*al+.0018*kiv*.5; kaydet('tent',c,h,.60+.06*tw-.24*al+.05*ss(0,2,b),al*.80,2.,1.1)
@is_
def canvas():   # yelken bezi: kalın dokuma, dikiş, yeşil çizgi, yıpranma
    g=170; sx=np.sin(X*2*pi*g); sy=np.sin(Y*2*pi*g); ck=np.sign(np.sin(X*pi*g)*np.sin(Y*pi*g)); at=np.where(ck>0,np.abs(np.sin(X*pi*g)),np.abs(np.sin(Y*pi*g))); ip=spec(.7,16,900,aniso=(.06,1),s=122)*(ck>0)+spec(.7,16,900,aniso=(1,.06),s=123)*(ck<=0); b=spec(1.6,1,30,s=121); st=ss(.108,.100,np.abs(((X*2)%1)-.5)); st2=ss(.0035,.0015,np.abs(np.abs(((X*2)%1)-.5)-.128)); dk=ss(.004,.002,np.abs(X-.5))*(np.sin(Y*2*pi*90)>-.3); leke=ss(.6,2.1,spec(1.5,2,60,s=124)); kiv=spec(1.6,1,14,s=125)
    c=mix(C(.77,.70,.55),C(.62,.54,.395),ss(-1.3,1.6,b)); c=mix(c,C(.075,.215,.145),np.maximum(st*.93,st2*.9)); c*=(.80+.24*at+.06*ip)[...,None]; c=mix(c,C(.40,.32,.215),.38*leke); c=mix(c,C(.86,.80,.66),dk); h=.00042*at+.00012*ip+.0016*kiv*.5+.0009*ss(.03,.0,np.abs(X-.5))-.0006*dk; kaydet('canvas',c,h,.84+.05*(1-at),0,2.,1.1)
for n in(SEC or IS): IS[n]()
