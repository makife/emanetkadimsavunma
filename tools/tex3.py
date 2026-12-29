# 1.5 dokuları: mermer, yaprak, taç yaprağı/kumaş paleti, kalem işi sıva, çim, mozaik cam, ve yeni kahraman dokuları (kürk, pars)
src=open('tools/textures.py').read(); src=src[:src.index('# --- ortak')].replace('N=1024','N=512'); exec(src)
# mermer 2 m
b=spec(1.7,1,30,s=201); w1=spec(1.5,1,14,s=202); w2=spec(1.5,1,14,s=203); v=np.abs(np.sin((X*3+Y*2)*2*np.pi*1+w1*1.7+w2*.6)); vn=ss(.10,.0,v)*ss(-.6,1.2,spec(1.4,2,30,s=204)); v2=np.abs(np.sin((X*2-Y*3)*2*np.pi+w2*2.1)); vn=np.maximum(vn,.5*ss(.05,0,v2))
c=mix(C(.70,.68,.64),C(.58,.57,.55),ss(-1.2,1.4,b)); c=mix(c,C(.34,.35,.38),.55*vn); c=mix(c,C(.50,.42,.30),.35*ss(.9,2.2,spec(1.3,3,90,s=205))); save('marble',c,.0006*b-.0004*vn+.0002*spec(.6,20,200,s=206),.38+.05*b+.1*vn,0.,1.,2.)
# yaprak kümesi 1 m: üst üste küçük yapraklar
r_=np.random.default_rng(7); H=np.zeros((N,N)); T_=np.zeros((N,N)); 
for k in range(1500):
    cx,cy=r_.random(2); a=r_.normal(1.57,.8); l=r_.uniform(.022,.040); z=k/1500; dx=((X-cx+.5)%1)-.5; dy=((Y-cy+.5)%1)-.5; m=(np.abs(dx)<.05)&(np.abs(dy)<.05); u=dx*np.cos(a)+dy*np.sin(a); w=-dx*np.sin(a)+dy*np.cos(a); q=np.abs(w)<l*.38*np.clip(1-(u/l)**2,0,1); m&=q; H=np.where(m,z*.7+.3*np.clip(1-np.abs(w)/(l*.4),0,1),H); T_=np.where(m,r_.random(),T_)
c=mix(C(.050,.105,.030),C(.17,.25,.065),T_); c*=(.25+.95*ss(.0,.9,H))[...,None]; save('leaf',c,.010*gaussian_filter(H,.8,mode='wrap'),.62+.1*T_,0.,1.,1.)
# palet: 8 dikey şerit (u): kırmızı, sarı, beyaz, mor, erguvan pembesi, turuncu, çivit, zümrüt. v: dipten uca
P=[(.60,.030,.028),(.85,.55,.06),(.80,.76,.68),(.24,.05,.30),(.70,.18,.42),(.85,.26,.04),(.045,.10,.34),(.03,.27,.17)]; c=np.zeros((N,N,3)); i=np.clip((X*8).astype(int),0,7)
for k,p in enumerate(P): c[i==k]=p
st=spec(1.0,8,120,aniso=(1,.12),s=211); c*=(1+.10*st)[...,None]; c*=(.62+.5*np.clip(1-Y,0,1))[...,None]; wv=np.sin(X*2*np.pi*128)*np.sin(Y*2*np.pi*128); save('petal',c*(1+.05*wv)[...,None],.0004*st+.0002*wv,.62+.04*st,0.,1.,1.)
# kalem işi sıva 3 m: krem zemin, kırmızı-lacivert madalyon ve kuşak
g=np.zeros((N,N)); r1=np.zeros((N,N)); bl=np.zeros((N,N))
for ox,oy in((.25,.25),(.75,.75)):
    px=(((X-ox+.5)%1)-.5)*4; py=(((Y-oy+.5)%1)-.5)*4; r=np.hypot(px,py); th=np.arctan2(py,px); r1=np.maximum(r1,ss(.03,.012,np.abs(r-.70-.05*np.cos(th*12)))); bl=np.maximum(bl,ss(.02,0,np.abs(r-.58)-.02)); bl=np.maximum(bl,ss(.01,-.01,r-(.20+.10*np.cos(th*8)))); g=np.maximum(g,ss(.01,-.01,r-(.08+.03*np.cos(th*8))))
    for k in range(8):
        a=k*np.pi/4; q=np.abs(((th-a+np.pi)%(2*np.pi))-np.pi); r1=np.maximum(r1,ss(.012,-.006,np.hypot((r-.42)*.8,q*r)-.075))
        g=np.maximum(g,ss(.012,.004,np.abs(q*r-.04*np.sin((r-.2)*14)))*ss(.27,.30,r)*ss(.55,.52,r))
b=spec(1.6,1,40,s=221); c=mix(C(.66,.57,.42),C(.54,.45,.31),ss(-1.2,1.5,b)); fd=.55+.45*ss(-1.2,.6,spec(1.4,3,60,s=222)); c=mix(c,C(.46,.075,.045),r1*fd); c=mix(c,C(.06,.13,.28),bl*fd); c=mix(c,C(.72,.50,.20),g*fd); save('plaster',c,.0012*b+.0003*spec(.8,20,200,s=223),.86+0*b,0.,1.,3.)
# çim 1.5 m
h=np.zeros((N,N)); n1=spec(.9,30,250,aniso=(1,.35),s=231); n2=spec(.9,30,250,aniso=(.35,1),s=232); h=np.maximum(n1,n2); big=spec(1.6,1,20,s=233); c=mix(C(.070,.120,.028),C(.21,.30,.075),ss(-.6,2.,h)); c=mix(c,C(.20,.19,.06),.35*ss(.5,1.8,big)); save('lawn',c,.004*ss(-1,2.5,h)+.002*big,.88+0*h,0.,1.,1.5)
# mozaik cam 0.5 m
d,idx=worley(260,s=241); e=ss(.05,.12,d[1]-d[0]); col=np.array([(.80,.10,.05),(.95,.55,.08),(.05,.35,.60),(.06,.50,.38),(.90,.80,.55),(.55,.08,.30)]); ii=idx if idx.ndim==2 else idx[0]; c=col[(ii.astype(int)*7)%6]*e[...,None]+C(.10,.07,.04)*(1-e[...,None]); save('lamp',c,.002*e,.30+.3*(1-e),0.,1.,.5)
def S(n,*a,**k): save('h_'+n,*a,**k)
f1=spec(1.0,12,220,aniso=(1,.10),s=251); f2=spec(1.2,3,40,aniso=(1,.3),s=252)
c=mix(C(.16,.095,.055),C(.40,.28,.17),ss(-1.4,1.8,f1+.6*f2)); S('fur',c,.0026*f1,.88+.04*f1,0.,1.,.25)
# pars: gül benekler
d,_=worley(70,s=261); c=mix(C(.62,.36,.13),C(.74,.50,.24),ss(-1,1.5,f2)); th=spec(1.2,4,20,s=262); sp=ss(.04,.0,np.abs(d[0]-.30-.05*th)-.055)*ss(-.9,-.3,spec(1.2,6,24,s=263)); c=mix(c,C(.40,.19,.06),ss(.30,.18,d[0])); c=mix(c,C(.035,.022,.016),sp); c*=(1+.13*f1)[...,None]; S('pars',c,.0020*f1,.80+.04*f1,0.,1.,.30)
