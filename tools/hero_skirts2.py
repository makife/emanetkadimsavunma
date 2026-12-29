# 1.7 etekleri: her karakterin kesimi ayrı
UF=lambda t:float(ss(D2(80),D2(24),min(t,2*pi-t)))
# mehter: ayağa yakın, önden boydan açık bol cübbe eteği
part('etek4'); P,W_=skirt(D2(16),D2(344),lambda t:zF+.16,lambda t,v:(.185+.075*sid(t))*(1-.40*bkk(t))*v**.6,lambda t,v:.022*v**.7*math.sin(t*12+.6),WOOL,WOOL,120,24,5.,col=(.50,.045,.05),icol=(.62,.42,.10),trim=GOLD,trimw=.035,off=.010)
# bostancı: dizde biten, iki yanı kemere sokulmuş kısa etek, ardında iki uzun kuyruk
part('etek5'); P,W_=skirt(D2(20),D2(340),lambda t:zS+.10-.05*abs(math.cos(t*2)),lambda t,v:(.135+.055*sid(t))*(1-.42*bkk(t))*v**.6,lambda t,v:.016*v**.7*math.sin(t*18),WOOL,WOOL,120,14,5.,col=(.62,.075,.06),icol=(.05,.085,.21),trim=GOLD,trimw=.04)
for a,b in((D2(128),D2(176)),(D2(184),D2(232))): skirt(a,b,lambda t:zS-.22,lambda t,v:(.165+.05*sid(t))*(1-.38*bkk(t))*v**.6,lambda t,v:.010*v*math.sin(t*22),WOOL,WOOL,26,18,5.,col=(.055,.095,.24),icol=(.62,.075,.06),trim=GOLD,trimw=.03,off=.014)
# kemankeş: sol yanı uzun, sağ yanı kısa, çapraz kapanan etek
part('etek6'); P,W_=skirt(D2(6),D2(352),lambda t:zS+.12-.30*float(ss(D2(330),D2(60),t)),lambda t,v:(.125+.050*sid(t))*(1-.42*bkk(t))*v**.6,lambda t,v:.013*v**.7*math.sin(t*13+1),WOOL,WOOL,124,16,5.,col=(.10,.22,.09),icol=(.52,.36,.14),trim=LEATHER,trimw=.04,off=.004)
# casus: ince dört şerit, uçları sivri
part('etek7')
for a,b,h_ in((D2(24),D2(70),-.02),(D2(100),D2(174),-.24),(D2(186),D2(260),-.24),(D2(290),D2(336),-.02)): skirt(a,b,lambda t,a=a,b=b,h_=h_:zS+h_-.16*(1-abs(2*(t-a)/(b-a)-1)),lambda t,v:(.125+.05*sid(t))*(1-.40*bkk(t))*v**.6,lambda t,v:.008*v*math.sin(t*16),WOOL,WOOL,28,16,5.,col=(.060,.064,.075),icol=(.09,.03,.035),trim=LEATHER,trimw=.03)
# şehzade: ağır ak kemha, önde geniş açık, arkada kuyruklu; alttan ikinci al katman
part('etek8'); skirt(D2(30),D2(330),lambda t:zF+.10+.10*UF(t),lambda t,v:(.165+.08*sid(t))*(1-.42*bkk(t))*v**.62,lambda t,v:.010*v*math.sin(t*10),SILK,WOOL,110,22,1.15,col=(1.1,1.1,1.1),icol=(.55,.09,.07),trim=GOLD,trimw=.06,uvv=3.2,off=.012)
# ayıboğan: zımbalı kalın deri şeritler, altında ayı kürkü
part('etek9'); P,W_=skirt(D2(14),D2(346),lambda t:zW-.30-.04*math.sin(t*7),lambda t,v:(.100+.045*sid(t))*(1-.45*bkk(t))*v**.55,lambda t,v:.010*v*math.sin(t*17),FUR,FUR,120,10,3.5,col=(.60,.44,.34),icol=(.2,.15,.12)); fringe(P,W_,1300,.040,(.070,.042,.026),lambda u:(u,rng.choice([1.,rng.uniform(.4,1)],p=[.7,.3])))
for i in range(13):
    t=D2(18)+D2(324)*i/12; u=(t-D2(14))/D2(332); hw=.040
    G_=[[P(u+x*hw/D2(332)/.2,q,.015+.003*(1-abs(x))) for x in(-1,-.7,.7,1)] for q in np.linspace(0,1.12,8)]; grid(BODY,G_,lambda i_,j:(j*.12,i_*.2),LEATHER,(.60,.36,.24),lambda i_,j:skw(t,G_[i_][j][2]),flip=True); grid(BODY,[[p-np.array([math.sin(t),-math.cos(t),0])*.005 for p in r] for r in G_],lambda i_,j:(j*.12,i_*.2),LEATHER,(.25,.15,.1),lambda i_,j:skw(t,G_[i_][j][2]))
    for q in(.22,.48,.74,1.0): p=P(u,q,.020); lathe(BODY,[(.0105,-.002),(.009,.004),(.0002,.009)],p,np.array([math.sin(t),-math.cos(t),.1]),STEEL,skw(t,p[2]),8)
# cebeci: üst üste binen çelik pullardan ağır etek
part('etek10'); P,W_=skirt(D2(12),D2(348),lambda t:zS+.02,lambda t,v:(.125+.055*sid(t))*(1-.42*bkk(t))*v**.6,lambda t,v:0.,MAIL,LEATHER,110,12,9.,col=(.6,.6,.6),icol=(.3,.2,.15))
for r_ in range(6):
    n=30
    for i in range(n):
        t0=D2(14)+D2(332)*(i+(.5 if r_%2 else 0))/n; t1=t0+D2(332)/n*.94
        if t1>D2(347): continue
        v0=.02+r_*.158; Q=[[P((t0+(t1-t0)*x-D2(12))/D2(336),v0+.195*y*(1-.16*abs(2*x-1)**3),.006+.011*y) for x in(0,.5,1)] for y in(0,.5,1)]; tm=(t0+t1)/2; grid(BODY,Q,lambda i_,j:(j*.12,i_*.12),STEEL if r_<5 else GOLD,(.95,.95,.95),lambda i_,j,Q=Q:skw(tm,Q[i_][j][2]),flip=True)
# bacıyân: üç etek — önde iki dar, arkada bir geniş ipek parça
part('etek11')
for a,b,h_,f_ in((D2(14),D2(88),-.24,.165),(D2(272),D2(346),-.24,.165),(D2(80),D2(280),-.30,.15)): skirt(a,b,lambda t,h_=h_:zS+h_,lambda t,v,f_=f_:(f_+.06*sid(t))*(1-.40*bkk(t))*v**.6,lambda t,v:.012*v**.7*math.sin(t*12),SILK,WOOL,20 if b-a<1.5 else 66,20,1.2,col=(1,1,1),icol=(.75,.52,.15),trim=GOLD,trimw=.055,uvv=3.)
# avcı hatun: kısa kürk kenarlı deri etek, ardında pars kuyruğu gibi tek uzun post
part('etek12'); P,W_=skirt(D2(16),D2(344),lambda t:zS+.17-.05*math.sin(t*2.5+.4),lambda t,v:(.115+.05*sid(t))*(1-.45*bkk(t))*v**.55,lambda t,v:.009*v*math.sin(t*15),LEATHER,LEATHER,110,10,4.,col=(.60,.34,.20),icol=(.3,.18,.1)); fringe(P,W_,1100,.030,(.40,.29,.18),lambda u:(u,1.))
P,W_=skirt(D2(140),D2(226),lambda t:zS-.20-.10*(1-abs((t-pi)/D2(43))),lambda t,v:.14*(1-.40*bkk(t))*v**.6,lambda t,v:.010*v*math.sin(t*14),PARS,FUR,40,18,1.1,uvv=2.,col=(1.2,1.12,1.0),icol=(.5,.4,.3),off=.016); fringe(P,W_,300,.022,(.35,.22,.10),lambda u:(u,1.))
part('base')
