# giysi, deri, zırh, çelik dokuları
from doku_kit import *
SEC=sys.argv[1:]; IS={}
def is_(f): IS[f.__name__]=f; return f
@is_
def silk():   # kemha: çintemani ve hatayî şemse, sırma tel dokuma (renk parlaklıktan boyanır)
    K=Kat(['alt','ak']); K.kw=.0014
    def sem(x,y,s):
        with K.ic(x,y,s):
            E=lambda r,n,d:(lambda p:(p.transform(skia.Matrix.Scale(1,1.28)),p)[1])(kutup(dilim(r,n,d,.6)))
            K.ciz(E(.80,12,.12),'alt'); 
            for S in K.L.values(): pass
            K.ciz(E(.72,12,.12),'bos') if 'bos' in K.L else None
            K.ciz(E(.66,12,.12),'ak',.6)
    K.L['zem']=skia.Surface.MakeRaster(skia.ImageInfo.MakeN32Premul(N,N)); K.L['zem'].getCanvas().clear(0)
    for ox,oy in((.25,.25),(.75,.75)):
        E=lambda r,n,d:(lambda p:(p.transform(skia.Matrix.Scale(1,1.28)),p)[1])(kutup(dilim(r,n,d,.6)))
        with K.ic(ox,oy,.255):
            K.ciz(E(.90,12,.12),'alt'); K.ciz(E(.82,12,.12),'zem'); K.ciz(E(.58,12,.10),'alt'); K.ciz(E(.52,12,.10),'zem')
            for a in range(12):
                t=a*pi/6+pi/12
                with K.ic(.68*math.sin(t),-.68*1.28*math.cos(t),.17,t): (lale(K,'alt','ak') if a%2 else penc(K,'ak',6,'alt','zem'))
            with K.ic(0,.02,.88): hatayi(K,'alt','ak','zem','alt')
            for sg in(-1,1):
                with K.ic(0,1.33*sg,.28,0 if sg<0 else pi): hatayi(K,'alt','ak','zem','alt')
    for ox,oy in((.75,.25),(.25,.75)):   # çintemani: üç benek, iki dalga
        for bx,by in((0,-.058),(-.056,.038),(.056,.038)):
            with K.ic(ox+bx,oy+by,.074): K.ciz(daire(.62),'alt'); K.ciz(daire(.40,.0,.13),'zem'); K.ciz(daire(.20,.0,.20),'ak')
        for a in range(4):
            with K.ic(ox,oy,1,a*pi/2+pi/4): helezon(K,0,-.175,.046,'alt','ak',1,pi/2,1.2,.050,4,lambda:penc(K,'alt',5,'ak','zem'),saz,.60)
    al,ak,ko=K.m_('alt'),K.m_('ak'),K.m_('k'); g=256; tw=np.sin((X*2+Y)*2*pi*g); sir=np.sin((X-Y*2)*2*pi*220); ip=spec(.7,20,900,aniso=(1,18),s=501); b=spec(1.6,1,24,s=502); kiv=spec(1.7,1,12,s=503)
    c=np.ones((N,N,3),np.float32)*.24; c*=(1+.10*tw+.06*ip+.05*b)[...,None]; c=mix(c,C(.80,.775,.70)*(1+.05*tw)[...,None],ak); c=mix(c,mix(C(.94,.72,.34),C(.66,.44,.15),ss(-.5,.9,sir+.5*ip)),al); c=mix(c,c*.28,ko*.8); ap=np.clip(al+ak,0,1)
    kaydet('silk',c,.000050*tw+.00003*ip+.00030*kabar(ap,8)*ap+.00007*sir*al-.00008*ko,.60+.05*tw-.27*al-.04*ak+.03*b,al*.85,.30,1.15)
@is_
def wool():   # çuha: keçeleşmiş çapraz dokuma, hav
    g=128; d=((X+Y)*g)%1; ba=np.sin(d*pi); h1=spec(.35,120,1000,s=511); h2=spec(.9,40,400,s=512); hv=cizik(15000,514,(.004,.022),.8,w=(1,1.6)); hk=cizik(9000,515,(.004,.018),.8,w=(1,1.6))
    v=.50*(1+.07*(ba-.6)+.050*h1+.030*h2)+.055*hv-.045*hk; kaydet('wool',np.stack([v,v*.99,v*.97],-1),.000045*ba+.00003*h1+.00003*h2+.00005*hv,.90-.04*ba+.03*h1,0,.12,1.,.5)
@is_
def leather():   # deri: gözenek taneleri, kırışık, dikiş, altın soğuk baskı
    w1=spec(1.5,3,80,s=521)*.004; d,_=worley(5200,522,2,wx=w1,wy=w1[::-1]); t=np.clip((d[1]-d[0])*1.3,0,1)**.6; d2,_=worley(150,523,2,wx=w1*4,wy=w1[::-1]*4); kir=ss(.055,0,d2[1]-d2[0])*ss(-.3,1,spec(1.5,2,30,s=524)); b=spec(1.6,1,40,s=525); k=spec(.5,60,900,s=526); cz=cizik(260,527,(.03,.2),.7); asin=ss(.5,2.,spec(1.5,2,50,s=528)); go=ss(.05,.02,worley(2600,529,1)[0][0])
    v=mix(C(.50,.47,.44),C(.34,.315,.295),ss(-1.4,1.4,b)); v=mix(v,v*.45,(1-t)*.75); v=mix(v,v*.45,kir*.8); v=mix(v,C(.66,.60,.53),.45*asin*t+.35*cz); v*=(1+.05*k)[...,None]; kaydet('leather',v,.00030*t-.00042*kir+.00010*b-.00010*cz-.00012*go+.00001*k,.50-.13*t+.18*kir+.12*asin+.06*cz,0,.25,1.)
@is_
def mail():   # örme zırh: birbirine geçen perçinli halkalar
    nx,ny=12,14; h=np.full((N,N),-1.,np.float32); idx=np.zeros((N,N),np.float32); r0=.55; tel=.165; r=np.random.default_rng(531); U=X*nx; V=Y*ny; per=np.zeros((N,N),np.float32)
    for row in range(-1,ny+1):
        o=.5*(row%2)
        for col in range(-1,nx+1):
            cx,cy=col+o,row+.5; x0,x1=int((cx-.75)/nx*N),int((cx+.75)/nx*N); y0,y1=int((cy-.95)/ny*N),int((cy+.95)/ny*N); iy=np.arange(y0,y1)%N; ix=np.arange(x0,x1)%N; xx,yy=np.meshgrid((np.arange(x0,x1)+.5)/N*nx-cx,(np.arange(y0,y1)+.5)/N*ny-cy); yy=yy*.86; q=np.hypot(xx,yy); k=np.abs(q-r0); z=np.sqrt(np.clip(1-(k/tel)**2,0,1))*.5; m=k<tel; tilt=(.55*yy/r0)*(1 if row%2 else -1); zz=np.where(m,z+tilt*.55+.5,-1); g=np.ix_(iy,ix); u=zz>h[g]; h[g]=np.where(u,zz,h[g]); idx[g]=np.where(u,((row%ny)*31+(col%nx)*17)%23/23,idx[g]); p=np.hypot(xx-r0*(.0),yy-r0)<.10; per[g]=np.where(u&m&p,1,per[g]*(~(u&m)))
    bos=h<-.5; H=np.where(bos,-.25,h+.18*per); H=W(H,1.2); k=spec(.7,40,900,s=532); pas=ss(.8,2.1,spec(1.5,3,90,s=533))*(~bos); c=mix(C(.60,.61,.63),C(.40,.405,.42),idx)*(1+.05*k)[...,None]*(.62+.45*np.clip(H,0,1.1))[...,None]; c=mix(c,C(.30,.16,.085),pas*.55); c=np.where(bos[...,None],C(.030,.026,.024),c); c=mix(c,C(.80,.58,.26),per*.85*(~bos)); kaydet('mail',c,.0022*H,np.where(bos,.9,.27+.08*idx+.35*pas+.03*k),np.where(bos,0,1-.5*pas),.08,.85,.8)
@is_
def steel():   # Şam çeliği: su gibi harelenen damar, altın kakma rumî kuşak
    w=spec(1.7,2,40,s=541); w2=spec(1.5,4,120,s=542); f=(Y*40+.9*w+.30*w2); q=.5+.5*np.sin(f*2*pi); q2=.5+.5*np.sin((f*2.7+.8*w2)*2*pi); dam=np.clip(.62*ss(.25,.75,q)+.38*ss(.3,.7,q2),0,1); fr=spec(.7,20,1000,aniso=(1,24),s=543); k=spec(.6,60,1000,s=544); K=Kat(['a','c']); K.kw=.0012
    for i in range(4):
        x=(i+.5)/4
        with K.ic(x,.5,.082): penc(K,'a',8,'c','a')
        for f_ in(-1,1):
            with K.ic(x+f_*.058,.5,.105,f_*pi/2): rumi(K,'a','c',1)
            with K.ic(x+f_*.058,.5,.105,f_*pi/2,-1): rumi(K,'a','c',1)
    P=skia.Path()
    for y in(.405,.595): K.ciz(poli([(-.1,y),(1.1,y)],False),'a',0,.0060); K.ciz(poli([(-.1,y+(.012 if y>.5 else -.012)),(1.1,y+(.012 if y>.5 else -.012))],False),'a',0,.0025)
    a,ko=K.m_('a'),K.m_('k'); ku=ss(.400,.406,Y)*ss(.600,.594,Y); cz=cizik(500,545,(.03,.25),.5); pas=ss(1.7,2.8,spec(1.4,3,120,s=546))
    c=mix(C(.50,.51,.53),C(.70,.71,.725),dam); c=mix(c,C(.20,.205,.225),ku*.60); c*=(1+.03*fr+.02*k)[...,None]; c=mix(c,C(.96,.73,.34)*(1+.03*k)[...,None],a); c=mix(c,C(.05,.045,.05),ko*.7); c=mix(c,C(.27,.19,.14),pas*.4)
    kaydet('steel',c,.000016*dam+.000012*fr+.00013*kabar(a,6)*a-.00005*ko-.000030*cz,.18+.10*(1-dam)+.03*fr*.5+.12*ku*(1-a)-.05*a+.10*cz+.3*pas,1-.4*pas,.20,1.1,.7)
def kurk(ad,renk,sd,yat=.5,n=60000,L0=(.016,.034)):
    r=np.random.default_rng(sd); im=np.zeros((N,N,3),np.float32); D=np.zeros((N,N),np.float32); y_=np.sort(r.random(n)); f1=spec(1.6,2,14,s=sd+1); im[:]=renk(Y*0+.5,Y)*.25; A=(im*255).astype(np.uint8).copy(); Dd=np.zeros((N,N),np.uint8)
    for k in range(n):
        q=k/n; x,y=r.random(2); iy,ix=int(y*N),int(x*N); a=pi/2+yat*f1[iy,ix]*.6+r.normal()*.16; L=r.uniform(*L0)*N; c=renk(np.array([[x]]),np.array([[y]]))[0,0]*(.34+.80*q)*r.uniform(.8,1.2); cu=r.normal()*.25; P=np.array([(x*N+math.cos(a+cu*t)*L*t,y*N+math.sin(a+cu*t)*L*t) for t in(0,.25,.5,.75,1)])
        for ox in(-N,0,N):
            for oy in(-N,0,N):
                Q=P+[ox,oy]
                if Q[:,0].max()<0 or Q[:,0].min()>N or Q[:,1].max()<0 or Q[:,1].min()>N: continue
                I=np.round(Q*16).astype(np.int32); cv2.polylines(A,[I],False,tuple(float(v) for v in np.clip(c*255,0,255)),2 if k%3 else 3,cv2.LINE_AA,4); cv2.polylines(Dd,[I],False,int(50+190*q),2,cv2.LINE_AA,4)
    return A.astype(np.float32)/255,Dd.astype(np.float32)/255
@is_
def fur():   # samur/kakım: kat kat tüy
    b=spec(1.5,2,40,s=551); f=lambda x,y:np.ones(x.shape+(3,),np.float32)*C(.64,.585,.52); A,D=kurk('fur',f,552); A*=(1+.10*b)[...,None]; kaydet('fur',A,.0026*W(D,1.),.66-.08*D,0,.25,.75,.9)
@is_
def pars():   # pars postu: gül benek
    r=np.random.default_rng(561); d,i=worley(70,562,2,wx=spec(1.5,3,50,s=563)*.010,wy=spec(1.5,3,50,s=564)*.010); th=spec(1.4,4,90,s=565); hal=ss(.42,.36,d[0]+.05*th)*ss(.17,.24,d[0]+.05*th)*ss(-.95,-.55,th+.5*np.sin(i[0])); kuc=ss(.16,.11,worley(260,566,1)[0][0])*ss(.50,.60,d[0]); ic_=ss(.24,.15,d[0]); ben=np.clip(hal+kuc,0,1); tab=mix(C(.80,.56,.27),C(.90,.74,.50),ss(-1,1.3,spec(1.6,1,10,s=567))); tab=mix(tab,C(.62,.36,.13),ic_*.6); tab=mix(tab,C(.060,.036,.024),ben)
    def f(x,y): return tab[np.clip((y*N).astype(int),0,N-1),np.clip((x*N).astype(int),0,N-1)]
    A,D=kurk('pars',f,568,.3,70000,(.008,.017)); kaydet('pars',A,.0014*W(D,1.),.64-.08*D,0,.30,.75,.9)
@is_
def kiv():   # kumaş kırışığı: gerilme hatları ve yumuşak katlar (yalnız normal/yükseklik)
    wx=spec(1.8,1,8,s=581)*.045; wy=spec(1.8,1,8,s=582)*.045; h=np.zeros((N,N),np.float32)
    for k,(a,b,w) in enumerate(((3,1,1.),(2,-3,.9),(1,4,.7),(5,2,.55),(4,-5,.45),(7,3,.3),(3,8,.3))):
        g=np.abs(np.sin(((X+wx*(1+.2*k))*a+(Y+wy*(1+.3*k))*b)*pi+k*1.7)); kat=np.exp(-(g/.34)**1.8); h+=w*kat*ss(-.3,1.2,spec(1.7,1,9,s=590+k))
    h=W(h,26); kaydet('kiv',np.ones((N,N,3),np.float32)*.5,.0085*h+.0010*spec(1.6,3,40,s=588),.8,0,.55,1.,0)
for n in(SEC or IS): IS[n]()
