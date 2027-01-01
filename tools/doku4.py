# mekân yenilemesi için ek dokular: kabuk, kaldırım (çakıl), tuğla, kiremit, bazalt
from doku_kit import *
SEC=sys.argv[1:]; IS={}
def is_(f): IS[f.__name__]=f; return f
@is_
def bark():   # çınar/çam kabuğu: v boyunca derin yarıklar, pul pul levhalar, yosun ve liken
    wx=spec(1.7,1,14,aniso=(1,.5),s=601)*.022; m=spec(1.3,6,260,s=602); d,i=worley(64,603,2,sx=3.2,sy=1,wx=wx+.006*m*.3,wy=.03*wx); e=d[1]-d[0]; lev=ss(.0,.26,e)**.8; r_=np.random.default_rng(604).random(64)[i[0]]; lif=spec(.9,10,900,aniso=(1,7),s=605); b=spec(1.6,1,30,s=606)
    d2,_=worley(420,607,2,sx=2.2,sy=1,wx=wx); cat=ss(.06,0,d2[1]-d2[0])*lev*.6; h=.030*lev+.0035*m*lev+.0022*lif+.006*r_*lev-.005*cat
    c=mix(C(.27,.205,.15),C(.46,.385,.305),np.clip(r_*.7+.15*b+.12*lif,0,1)); c=mix(c,C(.60,.545,.44),.55*ss(.55,.9,r_)*ss(0,1.2,b)); c=mix(c,C(.060,.040,.028),(1-lev)*.92); c*=(1+.07*lif+.06*m)[...,None]
    yos=ss(.5,1.6,spec(1.5,2,80,s=608)+.5*(1-lev)); c=mix(c,C(.13,.175,.055)*(1+.15*m)[...,None],yos*.75); lik=ss(.10,.05,worley(300,609,1)[0][0]/3)*0; c=mix(c,C(.50,.54,.44),ss(1.5,2.2,spec(1.4,4,160,s=610))*.6*lev); kaydet('bark',c,h,.86+.05*yos,0,1.5,.9,.9)
@is_
def cobble():   # podima: dik dizilmiş dere çakılı, mermer şeritli yıldız desen
    wx=spec(1.5,4,60,s=621)*.0016; wy=spec(1.5,4,60,s=622)*.0016; d,i=worley(2600,623,2,wx=wx,wy=wy); rr=np.random.default_rng(624); ton=rr.random((2600,3))[i[0]]; e=d[1]-d[0]; t=np.clip(e*1.5,0,1); kub=np.sqrt(np.clip(1-(1-t)**2,0,1)); u,v=X*2,Y*2; y=yildiz_(u,v); bant=ss(.050,.044,np.abs(y)); ic=y<0
    k=spec(.6,50,900,s=625); koyu=mix(C(.155,.165,.18),C(.27,.27,.275),ton[...,0]); acik=mix(C(.66,.625,.56),C(.80,.78,.73),ton[...,1]); kiz=mix(C(.42,.27,.20),C(.52,.38,.29),ton[...,2]); c=np.where(ic[...,None],koyu,kiz*.45+acik*.55); c=mix(c,acik*1.06,bant); c=np.where((np.hypot((u%1)-.5,(v%1)-.5)<.13)[...,None],acik,c); c=c*(1+.05*k)[...,None]; c=mix(c,C(.30,.265,.215)*(1+.08*k)[...,None],1-ss(.02,.16,e)); kaydet('cobble',c,.0125*kub*(.8+.4*ton[...,1])+.0006*k*(1-kub),.52+.34*(1-ss(.02,.2,e))+.06*ton[...,0],0,1.6,1.)
def yildiz_(px,py,a=.33): x=np.abs((px%1)-.5); y=np.abs((py%1)-.5); return np.minimum(np.maximum(x,y),(x+y)/math.sqrt(2))-a
@is_
def brick():   # Bizans/Osmanlı almaşığı: ince tuğla, kalın horasan derz
    sat=20; fy=(Y*sat+.05*spec(1.6,2,20,s=641)*.5)%1; iy=np.floor(Y*sat+.05*spec(1.6,2,20,s=641)*.5).astype(int)%sat; n=5; q=(X*n+.5*(iy%2)+.02*spec(1.5,2,30,s=642)); fx=q%1; ix=np.floor(q).astype(int)%n; rr=np.random.default_rng(643); ton=rr.random((sat,n,3))[iy,ix]; m=spec(1.3,6,240,s=644); k=spec(.5,60,900,s=645)
    ke=np.minimum(np.minimum(fx,1-fx)*(1/n),np.minimum(fy,1-fy)*(1/sat)*1.0)+.0011*m; T=ss(.0085,.0125,ke); kir=ss(1.5,1.9,spec(1.4,3,120,s=646)+.6*(ton[...,2]-.5)); T=T*(1-.9*kir); c=mix(C(.47,.215,.135),C(.60,.335,.215),ton[...,0]); c=mix(c,C(.33,.145,.10),.7*ss(.75,.95,ton[...,1])); c=c*(1+.07*m+.05*k)[...,None]; har=C(.70,.615,.51)*(1+.07*k+.05*m)[...,None]; har=mix(har,C(.50,.25,.17),ss(.10,.04,worley(7000,647,1)[0][0]*1.)*0+ss(1.2,2.2,k)*.45); c=mix(har,c,T); c=mix(c,C(.34,.32,.28),.35*ss(.6,2.,spec(1.6,2,40,s=648))); kaydet('brick',c,.0085*T+.0011*m+.0005*k-.003*ss(1.4,2.4,m)*T,.86+.03*k,0,1.4,1.)
@is_
def roof():   # alaturka kiremit: oluklu sıralar
    n=8; s=6; iy=np.floor(Y*s).astype(int)%s; fy=(Y*s)%1; rr=np.random.default_rng(661); kay=(rr.random((s,n))-.5)*.07; ix=np.floor(X*n).astype(int)%n; fx=(X*n)%1; ton=rr.random((s,n,3))[iy,ix]; fx2=np.clip(fx+kay[iy,ix]*ss(0,.2,np.minimum(fx,1-fx)),0,1); ust=np.sqrt(np.clip(1-((fx2-.5)/.34)**2,0,1)); a=np.abs(fx2-.5)<.34; alt=-.55*np.sqrt(np.clip(1-((np.minimum(fx2,1-fx2))/.20)**2,0,1)); m=spec(1.3,6,200,s=662); k=spec(.5,60,900,s=663); h=np.where(a,.25+ust,alt)*.030+.020*fy
    c=mix(C(.46,.20,.115),C(.64,.345,.20),ton[...,0]); c=mix(c,C(.35,.27,.20),.6*(ton[...,1]>.8)); c=c*(1+.08*m+.05*k)[...,None]; c=mix(c,C(.33,.33,.25),.6*ss(.6,1.7,spec(1.5,3,90,s=664)+.3*(1-fy))); c=mix(c,c*.35,np.where(a,0,.75)); c=mix(c,c*.25,ss(.06,.0,fy)*.8); kaydet('roof',c,h+.0011*m,.83+.03*k,0,1.5,.8)
@is_
def basalt():   # volkanik kesme taş: gözenekli koyu gri, ince tarak izi
    b=spec(1.6,1,30,s=681); m=spec(1.3,6,220,s=682); k=spec(.5,60,1000,s=683); g=np.zeros((N,N),np.float32)
    for n,s,w in((9000,684,.30),(2400,685,.34),(500,686,.30)): d,i=worley(n,s,1,wx=.0012*m,wy=.0012*b); v=np.random.default_rng(s).random(n)[i[0]]; g=np.maximum(g,ss(w*(.3+.7*v),w*(.3+.7*v)*.55,d[0])*(v>.45))
    tar=np.sin((X*.8+Y)*2*pi*90+.8*m)*ss(-.2,1.,spec(1.6,1,12,s=687)); c=mix(C(.185,.18,.178),C(.315,.305,.295),ss(-1.6,1.6,b+.4*m)); c=mix(c,C(.34,.25,.19),.35*ss(.8,2.,spec(1.5,2,50,s=688))); c*=(1+.07*k+.05*m)[...,None]; c=mix(c,c*.35,g*.8); lik=ss(1.25,1.8,spec(1.35,5,160,s=689)); c=mix(c,C(.56,.55,.44),lik*.55); c=mix(c,C(.62,.42,.14),ss(1.9,2.3,spec(1.3,6,160,s=690))*.7); kaydet('basalt',c,.0016*m+.0006*k-.0055*g+.0006*tar+.0008*lik,.80+.05*k*.5-.05*tar*.3,0,2.,1.)
for n in(SEC or IS): IS[n]()
