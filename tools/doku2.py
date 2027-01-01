# doğa ve küçük eşya dokuları
from doku_kit import *
SEC=sys.argv[1:]; IS={}
def is_(f): IS[f.__name__]=f; return f
@is_
def dirt():   # toprak: çakıl, kuru çatlak, kök, ot kırığı
    b=spec(1.6,2,40,s=401); m=spec(1.3,8,220,s=402); k=spec(.5,60,900,s=403); h=.006*b+.0042*m+.0009*k; c=mix(C(.34,.255,.165),C(.215,.15,.095),ss(-1.5,1.5,b+.5*m)); c*=(1+.07*k+.05*m)[...,None]; r=.93+.02*k
    d,_=worley(190,404,2,wx=.006*b,wy=.006*m*.3); cat=ss(.045,0,d[1]-d[0])*ss(-.1,1.1,spec(1.6,1,14,s=405)); h-=.007*cat; c=mix(c,c*.40,cat*.85)
    for n,s,H,lo in((7000,406,.0030,.2),(1900,407,.0070,.5),(420,408,.0135,.9)):
        d,i=worley(n,s,2,wx=.045/math.sqrt(n)*spec(1.5,int(n**.5*.8),int(n**.5*5)+40,s=s+50),wy=.045/math.sqrt(n)*spec(1.5,int(n**.5*.8),int(n**.5*5)+40,s=s+60)); rr=np.random.default_rng(s); v=rr.random(n)[i[0]]; var=rr.random(n)[i[0]]<.34; rad=.26+.26*v; u_=np.clip(np.minimum((rad-d[0])/rad,(d[1]-d[0])*1.1/rad),0,1); kp=np.sqrt(np.clip(1-(1-u_)**2.6,0,1))*var; kp=kp*(1+.10*m*.3); g=mix(C(.52,.46,.38),C(.33,.31,.29),rr.random(n)[i[0]]); g*=(.82+.36*rr.random(n)[i[0]]+.05*k)[...,None]; q=ss(0,.22,kp); h=np.maximum(h,h*.3+H*kp-.001) if 0 else h*(1-q)+(h*.35+H*kp)*q; c=mix(c,g,q); r=r*(1-q)+.72*q
        c=mix(c,c*.55,ss(rad+.20,rad,d[0])*(1-q)*var*.8)
    ot=cizik(1500,409,(.004,.02),1,w=(1.5,4)); c=mix(c,C(.48,.40,.22),ot*.75); kaydet('dirt',c,h+.0015*ot,r,0,3.,1.)
@is_
def sand():   # kum: rüzgâr dalgaları, tane pırıltısı
    wx=spec(1.8,1,12,s=421); wy=spec(1.8,1,12,s=422); f=(Y*26+.9*wy+.55*wx+.10*spec(1.4,4,60,s=423)); p=f%1; dal=np.where(p<.68,ss(0,.68,p),1-ss(.68,1,p)); t=spec(.12,300,1000,s=424); o=spec(.7,40,700,s=425); gen=ss(-1.1,.7,spec(1.7,1,8,s=426))
    c=mix(C(.77,.625,.425),C(.66,.505,.325),ss(-1.4,1.4,spec(1.6,1,30,s=427)-.9*dal*gen)); c*=(1+.055*t+.03*o)[...,None]; par=ss(2.6,3.2,t); c=mix(c,C(.97,.93,.82),par*.8); c=mix(c,C(.28,.20,.14),ss(2.7,3.3,-t)*.7); kaydet('sand',c,.0105*dal*gen+.0006*o+.0004*t+.004*spec(1.7,1,20,s=428),.90-.35*par,0,3.,1.)
def yaprak(r,L,w,egim):   # bıçak biçimli ot
    a=np.array([0,0]); pts=[]; 
    for t in np.linspace(0,1,9): pts.append((egim*t*t*L,-t*L,w*(1-t**1.8)))
    return pts
@is_
def lawn():   # çimen: binlerce tek tek çizilen ot, yonca, çiçek
    r=np.random.default_rng(431); S=skia.Surface.MakeRaster(skia.ImageInfo.MakeN32Premul(N,N)); D=skia.Surface.MakeRaster(skia.ImageInfo.MakeN32Premul(N,N)); g=S.getCanvas(); dg=D.getCanvas(); g.clear(skia.ColorSetRGB(20,26,10)); dg.clear(0xFF000000); b=spec(1.6,1,20,s=432)
    nn=26000
    for k in range(nn):
        q=k/nn; x,y=r.random(2)*N; a=r.random()*2*pi; L=r.uniform(.016,.042)*N*(1-.25*q); w=r.uniform(.0009,.0021)*N; eg=r.normal()*.5; bb=b[int(y),int(x)]; e=r.random(); col=np.array([.17,.30,.055])*(1-e)+np.array([.36,.47,.13])*e; col=col*(.35+.85*q)*(1+.13*bb); col=col*(1-.55*(r.random()<.06))+np.array([.50,.42,.20])*.55*(1 if r.random()<.05 else 0); P=yaprak(r,L,w,eg); ca,sa=math.cos(a),math.sin(a); T=lambda X_,Y_:(x+X_*ca-Y_*sa,y+X_*sa+Y_*ca)
        poly=[T(px-pw,py) for px,py,pw in P]+[T(px+pw,py) for px,py,pw in P[::-1]]; mid=[T(px,py) for px,py,_ in P]; xs=[p[0] for p in poly]; ys=[p[1] for p in poly]
        for ox in(-N,0,N):
            if max(xs)+ox<0 or min(xs)+ox>N: continue
            for oy in(-N,0,N):
                if max(ys)+oy<0 or min(ys)+oy>N: continue
                pt=poli([(u+ox,v+oy) for u,v in poly]); cc=np.clip(col*255,0,255).astype(int); e1=mid[0]; e2=mid[-1]; sh=skia.GradientShader.MakeLinear(points=[skia.Point(e1[0]+ox,e1[1]+oy),skia.Point(e2[0]+ox,e2[1]+oy)],colors=[skia.ColorSetRGB(*[int(v*.45) for v in cc]),skia.ColorSetRGB(*[int(min(255,v*1.15)) for v in cc])]); g.drawPath(pt,skia.Paint(AntiAlias=True,Shader=sh)); z=int(40+190*q); dg.drawPath(pt,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear(points=[skia.Point(e1[0]+ox,e1[1]+oy),skia.Point(e2[0]+ox,e2[1]+oy)],colors=[skia.ColorSetRGB(z//2,0,0),skia.ColorSetRGB(z,0,0)])))
                mp=poli([(u+ox,v+oy) for u,v in mid],False); g.drawPath(mp,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w*.35,Color=skia.ColorSetARGB(90,*[int(min(255,v*1.5+12)) for v in cc])))
    A=S.toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3].astype(np.float32)/255; H=D.toarray(colorType=skia.kRGBA_8888_ColorType)[...,0].astype(np.float32)/255; c=A
    kaydet('lawn',c,.016*W(H,1.2),.70-.10*H,0,1.5,.8,.8)
@is_
def leaf():   # yaprak/sarmaşık kümesi: her yaprakta damar ve parlak mum tabakası
    r=np.random.default_rng(441); A=np.zeros((N,N,3),np.float32)+C(.020,.034,.012); H=np.zeros((N,N),np.float32); rg=np.full((N,N),.85,np.float32); nn=1500
    for k in range(nn):
        q=k/nn; L=r.uniform(.05,.085)*N*(1-.15*q); x,y=r.random(2)*N; a=r.random()*2*pi; R=int(L*.62); yy,xx=np.mgrid[-R:R+1,-R:R+1].astype(np.float32); ca,sa=math.cos(a),math.sin(a); u=(xx*ca+yy*sa)/L; v=(-xx*sa+yy*ca)/L+.5; w=.27*np.sin(np.clip(v,0,1)*pi)**.75*(1.25-.5*v); m=(v>0)&(v<1)&(np.abs(u)<w*(1+.05*np.sin(v*70))); 
        if not m.any(): continue
        t=np.abs(u)/(w+1e-5); dm=np.exp(-(u/.010)**2)+.6*np.exp(-((((v+np.abs(u)*.85)*9)%1-.5)/.10)**2)*(t>.03); e=r.random(); col=np.array([.065,.165,.035])*(1-e)+np.array([.19,.31,.065])*e; col=col*(.40+.80*q); 
        if r.random()<.05: col=np.array([.40,.28,.07])*(.5+.6*q)
        cc=col*(1+.35*np.clip(dm,0,1)[...,None]*np.array([1,1,.6]))*(1-.25*t[...,None]**3); hh=.25+.75*q+.10*(1-t*t)-.03*dm; ix=(np.arange(-R,R+1)+int(y))%N; iy=(np.arange(-R,R+1)+int(x))%N; g=np.ix_(ix,iy); M=m.astype(np.float32); s=A[g]; s=s*(1-.0*M[...,None]); A[g]=np.where(m[...,None],cc,s); H[g]=np.where(m,hh,H[g]); rg[g]=np.where(m,.38+.12*t+.1*dm,rg[g])
    kaydet('leaf',1.35*A*(1+.03*spec(.5,60,900,s=442))[...,None],.030*W(H,1.3),rg,0,1.,.55,.8)
@is_
def petal():   # 8 renk şeridi; v: dip→uç; damar, saydam uç, kadife gölge
    R=[(.62,.035,.05),(.90,.66,.06),(.90,.875,.82),(.30,.09,.48),(.86,.36,.50),(.90,.34,.05),(.10,.11,.46),(.05,.40,.27)]; c=np.zeros((N,N,3),np.float32); i=np.floor(X*8).astype(int)%8; fx=(X*8)%1; v=1-Y; b=spec(1.3,4,200,s=451); dam=np.abs(np.sin((fx-.5)*(1-.35*v)*pi*17)); d1=ss(.30,0,dam)
    for k,q in enumerate(R):
        q=C(*q); dip=mix(np.ones((N,N,3),np.float32)*q*.42,np.ones((N,N,3),np.float32)*q,ss(.0,.55,v)); uc=mix(dip,np.clip(q*1.18+C(.07,.06,.05),0,1)*np.ones((N,N,3),np.float32),ss(.55,1,v)); dipr=C(.80,.70,.18) if k in(0,3,4,6) else C(.25,.33,.08); uc=mix(uc,dipr*np.ones((N,N,3),np.float32),.75*ss(.20,.02,v+.03*b)); c=np.where((i==k)[...,None],uc,c)
    c=mix(c,c*.62,d1*.42*ss(1,.3,v)+.10*d1); c*=(1+.022*b)[...,None]; c*=(1-.22*(np.abs(fx-.5)*2)**4)[...,None]; kaydet('petal',c,-.0004*d1+.00005*b,.55+.05*b*.5,0,.3,.8)
@is_
def lead():   # kurşun kaplama: dikme kenetler, çekiç, yağmur izi
    n=4; fx=(X*n)%1; ix=np.floor(X*n).astype(int); fy=(Y*2+.5*(ix%2))%1; b=spec(1.6,1,30,s=461); d,_=worley(700,462,1); dv=np.clip(1-d[0],0,1)**1.4; dik=ss(.060,.045,np.minimum(fx,1-fx)); ek=ss(.022,.012,np.minimum(fy,1-fy)); ak=spec(1.2,3,160,aniso=(1,10),s=463); k=spec(.6,50,900,s=464); ok=ss(.4,1.9,spec(1.4,2,90,s=465)+.5*ak)
    c=mix(C(.255,.275,.30),C(.375,.395,.41),ss(-1.3,1.4,b+.6*ak)); c=mix(c,C(.53,.55,.545),.50*ok); c=mix(c,C(.13,.14,.15),.55*ss(.10,.05,np.minimum(fx,1-fx))*(1-dik)+.5*ek); c*=(1+.05*k)[...,None]; cz=cizik(300,466,(.02,.12),.6); kaydet('lead',c,.010*np.sqrt(np.clip(1-(np.minimum(fx,1-fx)/.060)**2,0,1))+.0042*ek*.5+.0011*dv+.0014*b+.00008*k-.0002*cz,.46+.22*ok+.05*k*.4-.1*dik,.75*(1-.7*ok),1.,.9)
@is_
def lamp():   # cami kandili: mineli cam, içten ışık
    K=Kat(['m','k2','a'],n=N); K.kw=.0022
    for i in range(3):
        for j in range(3):
            with K.ic((i+.5)/3,(j+.5)/3,.28): (hatayi(K,'m','k2','a','a') if (i+j)%2 else penc(K,'k2',8,'a','m'))
            for f in(-1,1):
                with K.ic((i)/3,(j+.5)/3+.0,.16,f*.9,f): rumi(K,'a','m',1)
    b=spec(1.5,2,60,s=471); c=mix(C(1.,.80,.47),C(.93,.60,.26),ss(-1.3,1.4,b)); 
    for k,v in(('m',(.06,.22,.72)),('k2',(.80,.10,.05)),('a',(1.,.86,.45)),('k',(.30,.14,.04))): c=mix(c,C(*v),K.m_(k))
    kaydet('lamp',c,.0008*W(K.m_('m')+K.m_('k2')+K.m_('a'),3)+.0004*b,.12+.1*K.m_('a'),.6*K.m_('a'),.5,1.)
@is_
def books():   # üç raf: deri cilt, altın şirazeli sırt, sayfa payı
    r=np.random.default_rng(481); A=np.zeros((N,N,3),np.float32)+C(.030,.018,.012); H=np.zeros((N,N),np.float32); rg=np.full((N,N),.8,np.float32); me=np.zeros((N,N),np.float32); ren=[(.27,.045,.035),(.05,.10,.16),(.075,.14,.07),(.32,.17,.07),(.12,.065,.045),(.42,.27,.12),(.20,.05,.09),(.055,.055,.06)]; k=spec(.8,20,900,s=482); raf=N//3
    K=Kat(['a'],n=N,sar=False); K.kw=0
    for s in range(3):
        y1=(s+1)*raf-int(.030*N); A[y1:(s+1)*raf]=C(.235,.135,.07); H[y1:(s+1)*raf]=1.1; rg[y1:(s+1)*raf]=.5; x=0
        while x<N-4:
            w=int(r.uniform(.014,.040)*N); w=w if N-x-w>.014*N else N-x; h=int(r.uniform(.72,.93)*(raf-.03*N)); y0=y1-h; col=C(*ren[r.integers(8)])*r.uniform(.7,1.3); xx=np.linspace(-1,1,w)[None]; prof=np.sqrt(np.clip(1-xx**2*.96,0,1)); g=np.s_[y0:y1,x:x+w]; a_=(.55+.45*prof)*(1+.10*k[g]); A[g]=col*a_[...,None]; H[g]=.55+.40*prof*r.uniform(.8,1.1)+.012*k[g]; rg[g]=.42+.05*k[g]
            n=r.integers(3,6)
            for b in range(1,n+1):
                yb=y0+int(h*b/(n+1)); t=max(2,int(.0030*N)); H[yb-t:yb+t,x:x+w]+=.09*prof; 
                for o in(-t-2,t+1): A[yb+o:yb+o+2,x+1:x+w-1]=C(.80,.57,.22); me[yb+o:yb+o+2,x+1:x+w-1]=1; rg[yb+o:yb+o+2,x+1:x+w-1]=.28
            if w>.019*N and r.random()<.8:
                for b in range(n+1):
                    if (b+.5)/(n+1)*h: 
                        with K.ic((x+w/2)/N,(y0+h*(b+.5)/(n+1))/N,min(w*.62,h/(n+1)*.55)/N): (penc(K,'a',6) if b%2 else lale(K,'a','a'))
            x+=w
    a=K.m_('a')*(H<1.05); A=mix(A,C(.80,.57,.22),a*.9); me=np.maximum(me,a*.9); rg=rg*(1-a)+.30*a; kaydet('books',A,.020*H+.0002*a,rg,me,1.,.8)
@is_
def ice():   # kar/buz: rüzgâr kabuğu, kristal, mavi derinlik
    b=spec(1.7,1,30,s=491); m=spec(1.35,6,240,s=492); k=spec(.25,200,1000,s=493); rz=spec(1.7,2,60,aniso=(1.6,1),s=494); buz=ss(.9,1.7,spec(1.6,2,40,s=495)); d,_=worley(140,496,2,wx=.006*b,wy=.006*m*.3); cat=ss(.03,0,d[1]-d[0])*buz; par=ss(2.3,3.,k)
    c=mix(C(.86,.895,.94),C(.72,.79,.88),ss(-1.2,1.8,-b-.5*rz)); c=mix(c,C(.42,.60,.71),buz*.75); c=mix(c,C(.82,.90,.95),cat*.8); c*=(1+.02*k)[...,None]; c=mix(c,C(1,1,1),par*.9); kaydet('ice',c,.006*b+.0018*m*(1-.8*buz)+.0042*rz*(1-.7*buz)+.0002*k*(1-.7*buz)-.0015*cat,.62-.47*buz-.3*par+.03*m,0,1.,.45,.10)
for n in(SEC or IS): IS[n]()
