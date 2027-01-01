# 37-41. mekânlar: Çanakkale siperleri, hudut karakolu, savaş gemisi güvertesi, hava üssü hangarı, gece İstiklal Caddesi
from envs5 import *
MT=np.eye(3)
def loft(A,sec,m,uvs=.5,n=18,e=2.4,tint=.6,uc=True):   # kesit: (P(u,v)->nokta, yarı en, yarı boy, üs)
    th=[(i+.5)/n*2*pi for i in range(n)]; sg=lambda q,p:math.copysign(abs(q)**p,q); L=[0]; C=[N3(s[0](0,0)) for s in sec]
    for a,b in zip(C,C[1:]): L.append(L[-1]+np.linalg.norm(b-a))
    P=[[s[0](s[1]*sg(sin(t),2/(s[3] if len(s)>3 else e)),s[2]*sg(cos(t),2/(s[3] if len(s)>3 else e))) for t in th] for s in sec]; rm=max(s[1]+s[2] for s in sec)*.5
    k=len(P)//2; yon=N3(P[min(k,len(P)-1)][n//3])-C[min(k,len(P)-1)]; gn(A,P,lambda i,j:(j/n*2*pi*rm*uvs,L[i]*uvs),m,[[(tint,0,.1,1)]*n]*len(P),yon,True)
    if uc:
        for q,d in((0,-1),(-1,1)):
            V=P[q]; f=list(range(n)); nn=np.cross(N3(V[1])-N3(V[0]),N3(V[2])-N3(V[1])); dr=(C[1]-C[0])*-1 if q==0 else C[-1]-C[-2]; f=f if nn@dr>0 else f[::-1]; A.add([tuple(v) for v in V],[f],[[(V[i][0]*uvs,V[i][2]*uvs+V[i][1]*uvs) for i in f]],[(tint,0,.1,1)]*n,m)
def cuval1(A,c,a,L=.62,w=.36,h=.20,m=CU,til=0.):   # kum torbası
    at=at_(a,c[0],c[1]); o=rnd.random()*9; n=8; sg=lambda q,p:math.copysign(abs(q)**p,q); S_=((-.50,.50),(-.43,.90),(0,1.06),(.43,.90),(.50,.50)); P=[[at(L*s,w*.5*k*sg(sin(t),.75)+.012*fbm(s*6+o,t,o),c[2]+h*.5*k**.6*sg(cos(t),.75)+til*s-.03*(1-abs(s)*2)) for t in [(i+.5)/n*2*pi for i in range(n)]] for s,k in S_]
    t=rnd.uniform(.3,.95); gn(A,P,lambda i,j:(j/n*1.0+o,S_[i][0]*L*1.0+o),m,[[(t,0,.25*(1-cos((j+.5)/n*2*pi))*.5,1) for j in range(n)]]*5,N3([cos(a)*0+sin(a)*w*sin((n//3+.5)/n*2*pi),cos(a)*w*sin((n//3+.5)/n*2*pi),0]),True)
    for q in(0,-1): V=P[q]; A.add([tuple(v) for v in V],[list(range(n)),list(range(n))[::-1]],[[(j*.03,.0) for j in range(n)]]*2,[(t,0,.5,1)]*n,m)
def torba(A,at,a,u0,u1,k,r=0.,z=0.,cift=True,m=CU):   # torba siperi: şaşırtmalı sıralar
    n=max(1,round((u1-u0)/.60))
    for j in range(k):
        for i in range(n-(j%2)):
            u=u0+(i+.5+.5*(j%2))*(u1-u0)/n
            for q in((-.18,.18) if cift and j<k-1 else (0,)): cuval1(A,at(u+rnd.gauss(0,.02),r+q,z+.10+j*.185),a+rnd.gauss(0,.05),m=m)
def torbay(A,R,a0,a1,k,z=0.,cift=True):   # yay boyunca
    n=max(1,round(abs(a1-a0)*R/.60))
    for j in range(k):
        for i in range(n-(j%2)):
            a=a0+(i+.5+.5*(j%2))*(a1-a0)/n
            for q in((-.18,.18) if cift and j<k-1 else (0,)): x,y=fl(a,R+q); cuval1(A,(x,y,z+.10+j*.185),a+rnd.gauss(0,.05))
def tel(So,p,q,r=.34,ad=.26):   # dikenli tel kangalı
    p,q=N3(p),N3(q); L=np.linalg.norm(q-p); d=(q-p)/L; x=np.cross(d,[0,0,1.]); x/=np.linalg.norm(x); y=np.cross(x,d); n=int(L/ad*9); W=[p+d*L*i/n+(x*sin(i*2*pi/9)+y*cos(i*2*pi/9))*r*(1+.1*sin(i*.7)) for i in range(n+1)]
    for i,(a,b) in enumerate(zip(W,W[1:])): rod(So,a,b,.008,LE,3); i%2 or rod(So,a+N3([.05,.02,.04]),a-N3([.05,.02,.04]),.006,LE,3)
def ag(So,P4,m=KF,sark=.5,n=12,y=9):   # kamuflaj ağı: sarkık örtü, parça parça yaprak
    a,b,c,d=map(N3,P4); f=lambda s,t:tuple((a+(b-a)*s)*(1-t)+(d+(c-d)*s)*t-N3([0,0,sark*sin(pi*s)*sin(pi*t)+.10*fbm(s*5,t*5,1)])); strip(So,[[f(i/n,j/y) for i in range(n+1)] for j in range(y+1)],m,lambda i,j:(j/n*np.linalg.norm(b-a)*.45,i/y*np.linalg.norm(d-a)*.45))
    for _ in range(90): s,t=rnd.random(),rnd.random(); p=N3(f(s,t)); u=N3([rnd.gauss(0,.16),rnd.gauss(0,.16),-rnd.uniform(.05,.22)]); v=N3([rnd.gauss(0,.12),rnd.gauss(0,.12),.02]); strip(So,[[tuple(p),tuple(p+v)],[tuple(p+u),tuple(p+u+v*.6)]],m,lambda i,j,o=rnd.random():(o+j*.1,o+i*.1))
def teker(A,at,u,r,z,R=.52,w=.34,m=BZ):   # u ekseninde dönen tekerlek
    M=np.stack([N3(at(0,1,0))-N3(at(0,0,0)),N3([0,0,1.]),N3(at(1,0,0))-N3(at(0,0,0))],1); lathe(A,[(0,-w*.35),(R*.55,-w*.35),(R*.62,-w*.5),(R*.92,-w*.5),(R,-w*.34),(R,w*.34),(R*.92,w*.5),(R*.62,w*.5),(R*.55,w*.35),(0,w*.35)],at(u,r,z),m,20,M,1.2,.25); lathe(A,[(0,-w*.42),(R*.30,-w*.42),(R*.5,-w*.30),(R*.5,w*.30),(R*.30,w*.42),(0,w*.42)],at(u,r,z),CE,14,M,1.)
def projektor(A,x,y,h,a,LMP,e=260,kol=2,k=1.):   # aydınlatma direği
    at,b=Y(a,x,y); rod(A,(x,y,-.2),(x,y,h),.09*k,CE,8,r2=.06*k); lathe(A,[(0,0),(.26*k,0),(.24*k,.10),(.12*k,.16),(0,.2)],(x,y,0),BE,10); b(A,0,-.05,h,.55*kol*k,.08,.08,CE)
    for i in range(kol): u=(i-(kol-1)/2)*.55*k; b(A,u,-.16,h+.02,.44*k,.20,.34*k,CE,tilt=-.5 if 0 else 0); F=lambda q,v,d,u=u:at(u+q,-.26-d,h+.02+v); prism(A,box(-.18*k,-.13*k,.18*k,.13*k),F,.02,-.02,.01,VI,lambda u_,v_:(.5505+u_*.004%.004,.9625+v_*.004%.004),tint=1.)
    LMP.append(at(0,-1.0,h-.3)+(e,))
def sandik(A,at,a,u,r,z,s=1.,m=WO,ac=False): bx(A,at(u,r,z+.17*s),(.95*s,.42*s,.34*s),m,-a,bev=.02,tint=.3); [bx(A,at(u+q*s,r,z+.17*s),(.06*s,.45*s,.36*s),CE,-a,bev=.01) for q in(-.34,.34)]; [rod(A,at(u+q*s,r,z+.24*s),at(u+q*1.08*s,r,z+.24*s),.02,CE,5) for q in(-.49,.49)]
def varil(A,x,y,z=0.,m=CE): lathe(A,[(0,0),(.29,0),(.29,.02),(.28,.05),(.28,.27),(.30,.29),(.28,.31),(.28,.56),(.30,.58),(.28,.60),(.28,.83),(.29,.86),(.27,.87),(0,.85)],(x,y,z),m,18,uvs=.9,tint=rnd.random())
def harpgemisi(A,x,y,a,s,cag=0,z=0.):   # ufuktaki zırhlı / firkateyn
    at=at_(a,x,y); P=lambda r,zz:(lambda u,v:at(u*s,r*s,z+(zz+v)*s)); loft(A,[(P(-11,1.3),.15,1.5),(P(-8.5,1.1),1.1,1.4,3),(P(-3,1.0),1.75,1.3,4),(P(4,1.0),1.75,1.3,4),(P(9,1.1),1.3,1.3,4),(P(11,1.2),.9,1.2,4)],CE,.12,12); b=lambda u,r,zz,w,d,h,m=CE:bx(A,at(u*s,r*s,z+zz*s),(w*s,d*s,h*s),m,-a,bev=.06*s,uvs=.2)
    b(0,0,2.9,2.4,8,1.2); b(0,-2.5,4.2,1.9,3,1.6); b(0,-2.4,5.5,1.3,1.6,1.1); rod(A,at(0,-1.6*s,z+4*s),at(0,-1.6*s,z+11*s),.16*s,CE,6)
    if cag==0: [lathe(A,[(.55*s,0),(.50*s,3.4*s),(.6*s,3.5*s)],at(0,q*s,z+3.4*s),CE,12) for q in(.9,2.8)]; [(lathe(A,[(.95*s,0),(.9*s,.8*s),(0,.95*s)],at(0,q*s,z+2.4*s),CE,10),[rod(A,at(w*s,q*s,z+2.9*s),at(w*s,(q+e)*s,z+3.3*s),.13*s,CE,6) for w in(-.35,.35)]) for q,e in((-6.5,-2.6),(6.3,2.6))]
    else: b(0,2.2,4.3,2.0,2.4,1.6); lathe(A,[(.0,0),(.6*s,0),(.55*s,.7*s),(0,.9*s)],at(0,-2.4*s,z+6.2*s),MA,10); lathe(A,[(.55*s,0),(.45*s,.6*s),(0,.7*s)],at(0,-6.4*s,z+2.4*s),CE,10); rod(A,at(0,-6.6*s,z+2.9*s),at(0,-8.6*s,z+3.3*s),.09*s,CE,5); b(0,7,2.5,2.6,4,.4)
def helikopter(A,So,x,y,a,m=KF):   # genel maksat helikopteri
    at,b=Y(a,x,y); P=lambda r,z:(lambda u,v:at(u,r,z+v)); loft(A,[(P(-3.0,1.05),.18,.16),(P(-2.7,1.15),.55,.40,2.6),(P(-2.0,1.35),.92,.72,3),(P(-1.0,1.55),1.10,.95,3.6),(P(.9,1.55),1.10,.95,3.6),(P(1.9,1.7),.85,.72,3),(P(2.8,1.95),.42,.42),(P(5.6,2.25),.24,.26),(P(6.3,2.4),.12,.16)],m,.45,20)
    loft(A,[(P(-1.1,2.6),.35,.18),(P(-.6,2.68),.58,.30,3),(P(.9,2.68),.58,.30,3),(P(1.8,2.5),.3,.2)],m,.5,14); f=lambda s:(lambda u,v,d:at(s*(1.07+d),u,v))
    loft(A,[(P(-2.86,1.28),.34,.22),(P(-2.45,1.50),.70,.42,2.6),(P(-1.75,1.78),.94,.54,3),(P(-1.35,1.86),.98,.52,3)],IC,.5,16,tint=.2); [prism(A,box(-.75,1.25,.55,2.15),f(s),.05,-.1,.05,IC if 0 else BZ) for s in(-1,1)]; [prism(A,box(.62,.85,.68,2.35),f(s),.06,-.1,.01,CE) for s in(-1,1)]
    prism(A,Polygon([(5.3,2.3),(6.35,2.3),(7.0,4.1),(6.45,4.15)]),lambda u,v,d:at(d,u,v),.09,-.09,.04,m); b(A,0,6.1,2.55,2.5,.55,.07,m); rod(A,at(0,.0,2.9),at(0,.0,3.35),.12,CE,10); lathe(A,[(0,-.1),(.30,-.06),(.30,.06),(0,.1)],at(0,0,3.32),CE,12)
    for i in range(4):
        t=i*pi/2+.5; q=[(.2,-.02),(4.6,-.16)]; c,s_=sin(t),cos(t); Pp=Polygon([(.25,-.17),(4.9,-.17),(5.0,.10),(.25,.17)]); prism(So,Pp,lambda u,v,d,c=c,s_=s_:at(u*c+v*s_,u*s_-v*c,3.34+d-.012*u*u),.025,-.025,.01,CE)
        t2=i*pi/2+.3; rod(So,at(.20,6.72,3.75),at(.20,6.72+.85*sin(t2),3.75+.85*cos(t2)),.045,CE,5)
    for u,r in((-1.05,-1.2),(1.05,-1.2),(0,4.9)): teker(A,at,u,r,.30 if r<2 else .26,.30,.2); rod(A,at(u,r,.35),at(u*.8,r-.1,1.2 if r<2 else 2.1),.07,CE,7)
def jet(A,So,x,y,a,m=CE,s=1.,ac=True):   # kurgu savaş uçağı
    at,b=Y(a,x,y); P=lambda r,z:(lambda u,v:at(u*s,r*s,(z+v)*s)); loft(A,[(P(-7.4,1.72),.02,.02),(P(-6.4,1.72),.22,.20),(P(-5.2,1.75),.46,.42),(P(-3.6,1.82),.66,.62),(P(-1.8,1.80),.95,.72,3),(P(.6,1.78),1.25,.68,3.2),(P(3.4,1.80),1.10,.66,3),(P(5.2,1.86),.72,.60),(P(6.2,1.90),.58,.55)],m,.5,22)
    lathe(A,[(.50,.0),(.60,.15),(.52,.95),(.40,.98),(.40,.3),(0,.28)],at(0,6.1*s,1.9*s),BZ if 0 else LE,18,np.stack([N3([cos(a),-sin(a),0]),N3([0,0,1.]),N3([sin(a),cos(a),0])],1)*s)
    loft(A,[(P(-5.0,2.10),.10,.06),(P(-4.5,2.28),.34,.26),(P(-3.7,2.42),.44,.42),(P(-2.8,2.40),.42,.36),(P(-1.9,2.28),.22,.16)],IC,.5,16,tint=.15); H=lambda zz:(lambda u,v,d:at(u*s,v*s,(zz+d)*s))
    for q in(-1,1):
        prism(A,Polygon([(q*.9,-1.9),(q*1.2,-1.0),(q*4.9,2.3),(q*4.9,3.1),(q*1.0,3.5)]),H(1.78),.07,-.07,.04,m); prism(A,Polygon([(q*.6,4.2),(q*2.6,5.6),(q*2.6,6.3),(q*.6,6.2)]),H(1.86),.05,-.05,.03,m); [rod(A,at(q*4.92*s,1.3*s,1.78*s),at(q*4.92*s,3.9*s,1.78*s),.09*s,MA,8)]
        for u,r in((2.5,1.6),(3.7,2.3)): rod(A,at(q*u*s,(r-1.6)*s,1.42*s),at(q*u*s,(r+1.1)*s,1.42*s),.10*s,MA,9); [bx(A,at(q*u*s,(r+.9)*s,1.42*s),(w*s,.3*s,h*s),MA,-a,bev=.01) for w,h in((.5,.02),(.02,.5))]; bx(A,at(q*u*s,r*s,1.6*s),(.07*s,.9*s,.26*s),m,-a,bev=.01)
        prism(A,Polygon([(3.6,0),(5.9,0),(6.4,1.9),(5.3,1.95)]),lambda u,v,d,q=q:at((q*(.62+.20*v)+d)*s,u*s,(2.25+v)*s),.05,-.05,.03,m); bx(A,at(q*.98*s,-1.7*s,1.45*s),(.42*s,2.0*s,.62*s),m,-a,bev=.06); bx(A,at(q*.98*s,-2.72*s,1.45*s),(.34*s,.08*s,.52*s),BZ,-a,bev=.01)
        teker(A,at,q*1.1*s,1.2*s,.34*s,.34*s,.2*s); rod(A,at(q*1.1*s,1.2*s,.34*s),at(q*.8*s,1.0*s,1.3*s),.07*s,CE,7)
    teker(A,at,0,-3.6*s,.27*s,.27*s,.16*s); rod(A,at(0,-3.6*s,.27*s),at(0,-3.5*s,1.4*s),.06*s,CE,7)
    if ac: [rod(A,at(-.78*s,(-3.9+k)*s,.0),at(-.62*s,(-3.9+k)*s,2.15*s),.03,GO,6) for k in(0,.5)]; [rod(A,at((-.78+.16*q/7)*s,-3.9*s,2.15*s*q/7),at((-.78+.16*q/7)*s,-3.4*s,2.15*s*q/7),.022,GO,5) for q in range(1,7)]
def cizgi(A,a,r0,r1,w=.16,m=MA,z=.03): x0,y0=fl(a,r0); x1,y1=fl(a,r1); L=r1-r0; bx(A,((x0+x1)/2,(y0+y1)/2,z-.02),(w,L,.05),m,-a,bev=.004,tint=.9)

def e37():   # ÇANAKKALE SİPERLERİ
    A,So,FI,LMP,LV=start(237); gz=ground(A,DI,16.9,.10,-.05,.5,.5,f=.45,flat=5.); G=[.66,-.66,1.45,-1.45,2.3,-2.3]
    # sahil topu: döner mermi kaideli ağır tabya topu, mataforası ve mermisi
    lathe(A,[(0,.02),(2.55,.02),(2.55,.16),(2.35,.20),(2.35,.05),(0,.05)],(0,0,0),CE,40,uvs=.5); lathe(A,[(0,.0),(2.2,.0),(2.2,.20),(1.7,.24),(1.6,.46),(0,.48)],(0,0,0),BE,32,uvs=.5); [lathe(A,[(0,0),(.06,0),(.06,.05),(0,.07)],(*fl(i*pi/12,2.05),.2),LE,7) for i in range(24)]
    a0=.42; at,b=Y(a0,0,0)
    for s in(-1,1): prism(A,Polygon([(-1.45,.46),(1.5,.46),(1.15,1.1),(.35,1.95),(-.25,1.95),(-1.0,1.2)]),lambda u,v,d,s=s:at(s*(.52+d),u,v),.09,-.09,.03,CE); [lathe(A,[(0,0),(.05,0),(.045,.04),(0,.05)],at(s*.61,u,v),LE,6,np.stack([N3(at(0,1,0))-N3(at(0,0,0)),N3([0,0,1.]),(N3(at(1,0,0))-N3(at(0,0,0)))*s],1)) for u,v in((-1.1,.7),(-.5,.7),(.1,.7),(.7,.7),(1.2,.7),(-.7,1.2),(.6,1.4))]
    ax=N3(at(0,1,0))-N3(at(0,0,0)); ax=ax*cos(.24)+N3([0,0,sin(.24)]); ux=N3(at(1,0,0))-N3(at(0,0,0)); M=np.stack([ux,np.cross(ax,ux),ax],1); c=at(0,0,1.95); lathe(A,[(0,-1.55),(.30,-1.55),(.34,-1.45),(.44,-1.40),(.44,-.55),(.40,-.5),(.40,.30),(.35,.36),(.34,1.5),(.29,1.56),(.27,2.9),(.24,3.0),(.235,3.55),(.27,3.62),(.27,3.78),(.15,3.80),(.15,2.5),(0,2.5)],c,CE,24,M,.6,.35); lathe(A,[(.455,-1.0),(.47,-.98),(.47,-.86),(.455,-.84)],c,GO,24,M); lathe(A,[(.41,.0),(.43,.02),(.43,.12),(.41,.14)],c,GO,24,M)
    [rod(A,at(s*.44,0,1.95),at(s*.72,0,1.95),.17,CE,14) for s in(-1,1)]; M2=np.stack([ax,np.cross(ux,ax),ux],1)
    for s in(-1,1): C=N3(at(s*.82,-.75,1.25)); [rod(A,tuple(C+(N3(at(0,1,0))-N3(at(0,0,0)))*.32*sin(t)+N3([0,0,.32*cos(t)])),tuple(C+(N3(at(0,1,0))-N3(at(0,0,0)))*.32*sin(t+.524)+N3([0,0,.32*cos(t+.524)])),.028,LE,6) for t in np.arange(0,6.28,.524)]; [rod(A,tuple(C),tuple(C+(N3(at(0,1,0))-N3(at(0,0,0)))*.32*sin(t)+N3([0,0,.32*cos(t)])),.016,LE,5) for t in np.arange(0,6.28,1.047)]
    rod(A,at(.9,-1.2,.3),at(.9,-1.35,2.9),.06,CE,8); P=[at(.9-.5*(1-cos(t)),-1.35+.0*t,2.9+.45*sin(t)) for t in np.linspace(0,pi,9)]; [rod(A,p,q,.05,CE,7) for p,q in zip(P,P[1:])]; rod(So,P[-1],at(-.1,-1.35,1.95),.012,LE,4)
    mermi=lambda x,y,z,M=MT,s=1.:(lathe(A,[(0,0),(.15*s,0),(.16*s,.03*s),(.16*s,.42*s),(.13*s,.62*s),(.06*s,.80*s),(0,.86*s)],(x,y,z),CE,14,M,1.,.3),lathe(A,[(.161*s,.06*s),(.168*s,.07*s),(.168*s,.11*s),(.161*s,.12*s)],(x,y,z),GO,14,M))
    mermi(*at(-.1,-1.5,1.05)); LMP+=[(*at(1.3,-1.8,2.0),60),(*at(-1.6,1.4,2.0),50)]
    for a in(2.9,-2.6,1.2,-1.1): x,y=fl(a,3.5); [mermi(x+.36*(i%3),y+.34*(i//3),.0) for i in range(5)]
    # siperler: torba göğüs siperi, ahşap kaplama, ateş basamağı, mazgallar, irtibat yolları
    R=12.9; cut=.155; seg=sorted(G); ar=[]
    for i,g in enumerate(seg): h=seg[(i+1)%6]+(2*pi if i==5 else 0); ar.append((g+cut,h-cut))
    for p0,p1 in ar:
        torbay(A,R-.35,p0,p1,5,.55); W=cyl(R+.15); n=int((p1-p0)*R/.30)
        for i in range(n): a=p0+(i+.5)*(p1-p0)/n; x,y=fl(a,R-.62); rod(A,(x,y,-.2),(x+rnd.gauss(0,.01),y,.62+rnd.uniform(-.05,.1)),.06,WO,6,tint=rnd.random())   # kazık kaplama
        for z in(.12,.32,.5): Q=[fl(p0+(p1-p0)*k/14,R-.69) for k in range(15)]; [rod(A,(*p,z),(*q,z+rnd.gauss(0,.01)),.035,WO,5,tint=.3) for p,q in zip(Q,Q[1:])]
        m=40; gn(A,[[(*fl(p0+(p1-p0)*j/m,r),z+.14*fbm(j*.5,r,p0)) for j in range(m+1)] for r,z in((R-.6,.55),(R+.3,.95),(R+1.5,1.15),(R+3.0,.55),(R+4.4,.0))],lambda i,j:(j*.3,i*.5),DI,[[(.6,0,.2,1)]*(m+1)]*5,(0,0,1))
        for k in range(int((p1-p0)*R/2.6)):   # mazgal kalkanları ve tüfek
            a=p0+(k+.75)*(p1-p0)/max(1,int((p1-p0)*R/2.6)); x,y=fl(a,R-.55); at2,b2=Y(a,x,y); b2(A,0,-.12,1.30,.62,.05,.42,CE); b2(A,0,-.16,1.30,.18,.03,.12,BZ)
            if k%2==0: rod(A,at2(.02,-.55,1.22),at2(0,.9,1.42),.020,LE,6); prism(A,Polygon([(-1.05,-.10),(-.55,.02),(.1,.03),(.1,-.03),(-.5,-.05),(-1.05,-.24)]),lambda u,v,d:at2(d,u,1.22+v+.13*(u+.5)),.025,-.025,.01,WO,tint=.3)
        for k in range(int((p1-p0)*R/1.9)): a=p0+(k+.5)*(p1-p0)/int((p1-p0)*R/1.9); x,y=fl(a,R+3.2); rod(A,(x,y,.2),(x+rnd.gauss(0,.08),y,1.75),.05,WO,5,tint=.2)
        Q=[fl(p0+(p1-p0)*k/6,R+3.2) for k in range(7)]; [tel(So,(*p,1.15),(*q,1.15),.38,.34) for p,q in zip(Q,Q[1:])]; [rod(So,(*p,z),(*q,z),.008,LE,3) for p,q in zip(Q,Q[1:]) for z in(.8,1.55)]
    for g in G:   # irtibat yolu: iki yanı torbalı, tahta zeminli
        for s in(-1,1): x,y=fl(g,0); at2,b2=Y(g,0,0); [torba(A,lambda u,r,z,s=s:at2(s*(1.72+r),12.5+u+0,z),g+pi/2,0,4.4,5,0.,.0) ]
        for k in range(20): x,y=fl(g,11.9+k*.27); bx(A,(x,y,.015),(1.9,.20,.05),WO,-g+rnd.gauss(0,.03),bev=.01,tint=rnd.random())
        for s in(-1,1): x,y=at2(s*1.72,12.2,0)[:2]; rod(A,(x,y,-.2),(x,y,2.35),.07,WO,7); hang(So,(x-.0,y,2.15),2.35,.6) if 0 else None; FI.append((x,y,2.42,.28)); lathe(A,[(0,-.05),(.09,0),(.11,.07),(0,.05)],(x,y,2.35),LE,9); LMP.append((x*.97,y*.97,2.75,100))
    # sahra eşyası: cephane sandıkları, karavana, sancak sehpası, sıhhiye sedyesi, top mermileri
    for i,a in enumerate((.0,1.05,-1.05,1.9,-1.9,2.75,-2.75)):
        x,y=fl(a,11.2); at2,b2=Y(a,x,y)
        if i%3==0: sandik(A,at2,a,-.5,.2,0); sandik(A,at2,a,.55,.25,0); sandik(A,at2,a,.0,.25,.35)
        elif i%3==1: varil(A,x,y); [rod(A,at2(.55+.28*sin(t),.0+.28*cos(t),0),at2(.55,0,.95),.025,WO,5) for t in(0,2.1,4.2)]; lathe(A,[(0,.0),(.16,.03),(.19,.16),(.17,.24),(.19,.26),(0,.22)],at2(.55,0,.42),LE,14); FI.append((*at2(.55,0,.10)[:2],.12,.32)); LMP.append((*at2(.55,-.3,.0)[:2],.6,70))
        else: [b2(A,s*.28,.1,.32,.05,2.0,.06,WO) for s in(-1,1)]; b2(A,0,.1,.33,.55,1.6,.04,CV); [rod(A,at2(s*.28,q,0),at2(s*.28,q,.32),.03,WO,5) for s in(-1,1) for q in(-.6,.8)]
    for i in range(300):   # gelincikler: siperlerin çiçeği
        a=rnd.random()*6.28; r=rnd.choice([rnd.uniform(3.4,11.2),rnd.uniform(17.2,26)]); 
        if r<12 and fbm(sin(a)*r*.4,cos(a)*r*.4,7)<.02: continue
        x,y=fl(a,r); z=gz(x,y) if r<17 else .2; h=rnd.uniform(.26,.46); rod(So,(x,y,z-.05),(x+.03,y,z+h),.007,LF,3)
        for k in range(4): t=k*1.571+a; c_=N3([x+.03,y,z+h]); e1=N3([sin(t),cos(t),.35])*.10; e2=N3([cos(t),-sin(t),0])*.085; strip(So,[[tuple(c_),tuple(c_+e1*.6+e2),],[tuple(c_+e1*.6-e2),tuple(c_+e1)]],PE,lambda i_,j_:(.06+.03*j_,.35+.5*i_))
    for a in(.33,1.72,-1.72,-2.9): moloz(A,a,11.9,4,.6,(DI,S),(.1,.3))
    rod(A,(-3.2,14.9,-.2),(-3.2,14.9,8.6),.07,WO,10); lathe(A,[(0,-.08),(.11,0),(0,.1)],(-3.2,14.9,8.68),GO,12)   # bayrak direği
    # kıyıda hisar, boğazda düşman zırhlıları, karşı yaka
    def burc(x,y,r,hh): vring(A,x,y,[(r*1.06,-6),(r,hh),(r*1.05,hh+.3),(r*1.05,hh+1.1),(r*.9,hh+1.1),(r*.9,hh+.1),(.1,hh+.1)],S,26,.35); [bx(A,(x+r*.98*sin(t),y+r*.98*cos(t),hh+1.7),(1.3,.9,1.3),S,-t,bev=.06,uvs=.4) for t in np.arange(0,6.28,6.2832/14)]
    x,y=fl(-.50,60); burc(x,y,8,12); [burc(x+13*sin(q),y+13*cos(q),7,6) for q in(.5,2.6,4.7)]
    for (x,y,a,s) in((20,150,1.3,2.6),(75,190,1.75,2.8),(-60,230,1.45,2.8),(130,240,1.2,3.0),(-5,290,1.6,3.0)): harpgemisi(A,x,y,a,s,0,-7.4)
    def th(x,y):
        r=math.hypot(x,y); k=min(1,max(0,(y-24)/18)); k=k*k*(3-2*k); far=min(1,max(0,(y-330)/90)); s=min(1,max(0,(r-20)/130)); return -.1+.9*fbm(x*.06,y*.06,3)*min(1,(r-16.5)/8)*(1-k)-11*k+far*(13+46*max(0,.5+fbm(x*.006,y*.006,4)))+(1-k)*s*26*max(0,.45+fbm(x*.011,y*.011,3))*(y<20)
    run('env37',A,th,36,LMP,FI,So,rad=(16.8,900,240,130),grass=(8000,-.05))

def zirhli(A,x,y,a,m=KF):   # lastik tekerlekli zırhlı araç
    at,b=Y(a,x,y); F=lambda u,v,d:at(d,u,v); prism(A,Polygon([(-3.1,1.05),(-2.9,.75),(2.9,.75),(3.15,1.2),(3.1,2.45),(2.9,2.6),(-.9,2.6),(-1.55,1.85),(-3.0,1.62)]),F,1.18,-1.18,.10,m); prism(A,Polygon([(-2.8,.8),(2.8,.8),(2.6,.55),(-2.6,.55)]),F,.7,-.7,.05,CE)
    for s in(-1,1):
        f=lambda u,v,d,s=s:at(s*(1.18+d),u,v); [teker(A,at,s*1.08,r,.62,.62,.40) for r in(-2.0,1.9)]; [prism(A,Polygon([(r-.85,1.05),(r-.55,1.42),(r+.55,1.42),(r+.85,1.05),(r+.95,1.05),(r+.62,1.52),(r-.62,1.52),(r-.95,1.05)]),f,.10,-.3,.02,m) for r in(-2.0,1.9)]; [prism(A,box(r-.26,1.75,r+.26,2.2),f,.03,-.05,.02,IC,tint=.1) for r in(-.5,.4,1.3,2.2)]; prism(A,box(-.9,1.0,-.1,2.35),f,.03,-.05,.03,m); rod(A,at(s*1.22,-1.55,2.1),at(s*1.5,-1.65,2.2),.03,CE,5); bx(A,at(s*1.55,-1.65,2.1),(.06,.16,.34),CE,-a,bev=.02); lathe(A,[(0,-.03),(.13,-.03),(.13,.05),(0,.06)],at(s*.85,-3.05,1.35),MA,12,np.stack([N3(at(1,0,0))-N3(at(0,0,0)),N3([0,0,1.]),N3(at(0,0,0))-N3(at(0,1,0))],1))
    g=lambda u,v,d:at(u,-1.55+.87*(v-1.85)-d*.75,v+d*.6); [prism(A,box(s*.55-.46,1.95,s*.55+.46,2.48),g,.05,-.05,.02,IC,tint=.1) for s in(-1,1)]; b(A,0,-3.1,1.0,2.3,.25,.35,CE); lathe(A,[(0,0),(.55,0),(.55,.12),(.40,.42),(0,.45)],at(0,.3,2.6),m,14); b(A,0,-.1,3.0,.55,.55,.5,CE); rod(A,at(0,-.3,3.05),at(0,-2.0,3.12),.045,CE,8); rod(So_:=A,at(.9,2.6,2.6),at(.95,2.7,4.6),.012,CE,4)
def e38():   # HUDUT KARAKOLU
    A,So,FI,LMP,LV=start(238); gz=ground(A,BE,13.4,0,-.05,.5,.4); ground(A,DI,17.0,.12,-.12,.5,.4,f=.4,flat=13); G=[.62,-.62,1.40,-1.40,2.3,-2.3]
    for i in range(-6,7):   # beton plakalar ve derzler
        for j in range(-6,7):
            x,y=i*2.05,j*2.05
            if 2.6<math.hypot(x,y)<13.2: bx(A,(x,y,-.03+rnd.gauss(0,.004)),(2.01,2.01,.10),BE,rnd.choice([0,pi/2]),bev=.02,tint=rnd.uniform(.3,.9),dirt=.3,uv=lambda u,v,o=rnd.random():(u*.5+o,v*.5))
    for r0,r1,m in((6.3,6.55,MA),(5.55,5.68,MA)): bordur(A,r0,r1,64,(m,),.028,.001)
    # telsiz kulesi: kafes direk, çanak antenler, ikaz lambası
    ngon(A,2.3,-.1,.28,BE); ngon(A,1.7,.28,.5,BE); K_=lambda z:1.05*(1-z/9.5)+.14; cs=[(-1,-1),(1,-1),(1,1),(-1,1)]; Z=np.arange(.5,7.6,.9)
    for z0,z1 in zip(Z,Z[1:]):
        for q in range(4): p,n_=cs[q],cs[(q+1)%4]; P=lambda c,z:(c[0]*K_(z),c[1]*K_(z),z); rod(A,P(p,z0),P(p,z1),.055,CE,7); rod(A,P(p,z0),P(n_,z1),.026,CE,5); rod(A,P(n_,z0),P(p,z1),.026,CE,5); rod(A,P(p,z1),P(n_,z1),.03,CE,5)
    def canak(c,a,r,eg=.3): at=at_(a,c[0],c[1]); n_=N3(at(0,cos(eg),0))-N3(at(0,0,0))+N3([0,0,sin(eg)]); u=N3(at(1,0,0))-N3(at(0,0,0)); M=np.stack([u,np.cross(n_,u),n_],1); lathe(A,[(0,-.02)]+[(r*q,.35*r*q*q-.02) for q in np.linspace(.2,1,6)]+[(r*1.02,.36*r)]+[(r*q,.35*r*q*q+.01) for q in np.linspace(1,.0,6)],c,MA,24,M,.8); [rod(A,tuple(N3(c)+M@N3([r*.9*sin(t),r*.9*cos(t),.3*r])),tuple(N3(c)+n_*r*.95),.014,CE,4) for t in(0,2.1,4.2)]; lathe(A,[(0,0),(.06,0),(.06,.12),(0,.14)],tuple(N3(c)+n_*r*.9),CE,8,M)
    for z,a,r in((2.6,2.6,.62),(3.7,-1.6,.55),(4.7,.6,.45),(5.5,3.4,.38)): x,y=fl(a,K_(z)*1.25); canak((x,y,z),a,r)
    for i in range(6): a=i*pi/3; x,y=fl(a,.42); rod(A,(x,y,6.1),(x,y,7.3),.05,MA,6)
    rod(A,(0,0,7.3),(0,0,9.6),.035,CE,6); lathe(So,[(0,0),(.11,0),(.12,.12),(.06,.22),(0,.23)],(0,0,9.5),LM,10); bx(A,(0,-1.25,.95),(1.15,.55,.9),CE,0,bev=.03); bx(A,(0,-1.54,1.0),(.9,.04,.6),VI,0,bev=.005,uv=lambda u,v:(u*.40+.76,v*.45+.24)); LMP+=[(0,-2.5,1.7,110),(0,2.3,3.,90)]
    # çevre: içi taş dolu sepet duvarlar, torbalar, beton mevziler, gözetleme kuleleri
    R=13.3; seg=sorted(G)
    for i,g in enumerate(seg):
        h=seg[(i+1)%6]+(2*pi if i==5 else 0); p0,p1=g+.15,h-.15; n=max(1,round((p1-p0)*R/1.15)); 
        for k in range(n):
            a=p0+(k+.5)*(p1-p0)/n; x,y=fl(a,R+.1)
            if abs(((a+pi)%(2*pi))-pi)<.40: continue
            for z,w in((0,1.12),(1.05,1.08)):
                if z and k%4==3: continue
                bx(A,(x,y,z+.52),(w,1.05,1.04),CU,-a+rnd.gauss(0,.02),bev=.10,uvs=.9,tint=rnd.uniform(.4,.9)); at2=at_(a,x,y); [rod(A,at2(u,-.535,z+.03),at2(u,-.535,z+1.02),.010,CE,4) for u in np.linspace(-w/2+.05,w/2-.05,6)]; [rod(A,at2(-w/2+.03,-.535,z+q),at2(w/2-.03,-.535,z+q),.010,CE,4) for q in(.08,.30,.52,.74,.96)]
                blob(A,(x,y,z+1.0),.50,DI,sz=.28,rough=.3,seg=(9,5),seed=k+z)
            if k%2==0: torba(A,at2,a,-.5,.5,1,-.1,2.1,False)
        Q=[fl(p0+(p1-p0)*k/5,R+.3) for k in range(6)]; [tel(So,(*p,2.55),(*q,2.55),.34,.36) for p,q in zip(Q,Q[1:]) if abs(math.atan2(*p))>.5 or p[1]<0]
    for g in G:   # kapı: beton ayak, çelik kiriş, ikaz şeridi, bariyer
        x,y=fl(g,13.4); at2,b2=Y(g,x,y); [b2(A,s*1.95,0,1.6,.55,.9,3.3,BE,bev=.05) for s in(-1,1)]; b2(A,0,0,3.35,4.6,.55,.42,CE,bev=.03); F=lambda u,v,d:at2(u,-d,v); [prism(A,Polygon([(-2.1+i*.42,3.2),(-1.9+i*.42,3.2),(-1.75+i*.42,3.5),(-1.95+i*.42,3.5)]),F,.30,.25,.004,GO) for i in range(10)]; [rod(A,at2(s*1.6,-.5,0),at2(s*1.6,-.5,1.0),.08,GO if 0 else CE,8) for s in(-1,1)]
        for s in(-1,1): prism(A,box(s*1.95-.15,2.35,s*1.95+.15,2.65),F,.52,.40,.03,VI,lambda u,v:(.5505+u*.004%.004,.9625+v*.004%.004),tint=1.); LMP.append(at2(s*1.9,-.9,2.5)+(85,))
    # kuzeyde karakol binası: kalıp izli beton, çelik kepenk, ışıklı pencereler, çatıda torbalı mevzi
    at,b=Y(0,0,14.2); F=lambda u,v,d:at(u,-d,v); w=5.2; wn=[affinity.translate(box(-.65,0,.65,.75),u,1.5) for u in(-3.7,-1.95,1.95,3.7)]; prism(A,box(-w,-.2,w,3.3).difference(unary_union(wn+[box(-.75,-.5,.75,2.3)])),F,0,-4.2,.05,BE,lambda u,v:(u*.5,v*.5)); [prism(A,q.buffer(.0),F,-.25,-.3,.01,VI,lambda u,v,i=i:((u*.31)%.4+.55,(v-1.5)*.35+.05)) for i,q in enumerate(wn)]; [cerceve(A,F,*q.bounds[:2],*q.bounds[2:],.08,.06,-.2,CE) for q in wn]; prism(A,box(-.7,0,.7,2.25),F,-.3,-.4,.02,CE); [rod(A,F(u+q,1.5,-.1),F(u+q,2.25,-.1),.018,CE,5) for u in(-3.7,-1.95,1.95,3.7) for q in(-.35,0,.35)]
    prism(A,box(-w-.3,3.3,w+.3,3.62),F,.5,-4.4,.05,BE); prism(A,box(-1.2,2.5,1.2,2.68),F,1.2,-.1,.03,BE); torba(A,at,0,-w,w,4,.0,3.62); torba(A,at,0,-2.6,-.95,5,-.55); torba(A,at,0,.95,2.6,5,-.55); [LMP.append(at(u,-.9,2.0)+(60,)) for u in(-3.7,-1.95,1.95,3.7)]; LMP.append(at(0,-1.2,2.2)+(120,))
    ag(So,[at(-5.4,-.3,5.2),at(-.6,-.6,5.0),at(-.9,4.,5.6),at(-5.4,4.,5.4)]); [rod(A,at(u,r,3.5),at(u,r,z),.05,WO,6) for u,r,z in((-5.4,-.3,5.2),(-.6,-.6,5.0),(-.9,4,5.6),(-5.4,4,5.4))]
    rod(A,at(3.1,.6,3.5),at(3.1,.6,9.2),.07,CE,10); lathe(A,[(0,-.08),(.11,0),(0,.1)],at(3.1,.6,9.25),GO,12)
    for a in(1.02,-1.02,2.75,-2.75):   # gözetleme kulesi
        x,y=fl(a,16.2); at2,b2=Y(a,x,y); [rod(A,at2(u,r,-.3),at2(u*.8,r*.8,4.4),.11,CE,8) for u in(-1.1,1.1) for r in(-1.1,1.1)]; [rod(A,at2(-1.1*s,-1.05,q),at2(1.0*s,-1.0,q+1.9),.04,CE,5) for s in(-1,1) for q in(.2,2.3)]; b2(A,0,0,4.5,2.8,2.8,.22,BE); torba(A,lambda u,r,z:at2(u,-1.15+r,z),a,-1.25,1.25,4,0,4.62,False); [torba(A,lambda u,r,z,s=s:at2(s*(1.2+r),u,z),a+pi/2,-1.1,1.1,4,0,4.62,False) for s in(-1,1)]; [rod(A,at2(u,r,4.6),at2(u,r,6.9),.06,CE,6) for u in(-1.2,1.2) for r in(-1.2,1.2)]; b2(A,0,0,7.0,3.3,3.3,.14,CE,tilt=.06); projektor(A,*at2(0,-1.35,0)[:2],6.1,a,LMP,210,1,.8) if 0 else (b2(A,0,-1.5,5.9,.42,.3,.36,CE),prism(A,box(-.17,-.13,.17,.13),lambda u,v,d:at2(u,-1.68-d,5.9+v),.02,-.02,.01,VI,lambda u,v:(.5505+u*.004%.004,.9625+v*.004%.004),tint=1.),LMP.append(at2(0,-2.3,5.4)+(330,)))
    for a,m in((1.0,0),(-1.02,1)): x,y=fl(a,10.9); at2,b2=Y(a,x,y); [sandik(A,at2,a,u,.3,z,1.,KF) for u,z in((-.6,0),(.5,0),(-.1,.36))]; varil(A,*at2(1.5,.3,0)[:2]); varil(A,*at2(1.55,-.35,0)[:2])
    zirhli(A,*fl(1.87,15.6),1.87+pi/2-.25); helikopter(A,So,*fl(-1.9,20.5),-1.9-.6)
    for a in(1.85,-1.85,2.72,-2.72): x,y=fl(a,11.6); torba(A,at_(a,x,y),a,-1.3,1.3,4); [torba(A,lambda u,r,z,s=s:at_(a,x,y)(s*(1.3+r),-.55+u,z),a+pi/2,-.5,.5,4,0,0,False) for s in(-1,1)]
    x,y=fl(pi,12.1); at2,b2=Y(pi,x,y); torba(A,at2,pi,-2.2,2.2,4)
    for i in range(34): a=rnd.random()*6.28; r=rnd.uniform(24,75); x,y=fl(a,r); (servi_(So,A,x,y,rnd.uniform(5,11),i,(8,5)) if r>28 else tas(A,x,y,.2,rnd.uniform(.6,2.2),S,i))
    run('env38',A,lambda x,y,d=dag(-.5,210,.0065,34,330):d(x,y)+min(1,max(0,(math.hypot(x,y)-17)/12))*1.6*fbm(x*.08,y*.08,3),37,LMP,FI,So,rad=(16.9,900,260,150),grass=(1400,.25))

def e39():   # SAVAŞ GEMİSİ GÜVERTESİ
    A,So,FI,LMP,LV=start(239); G=[1.20,-1.20,1.95,-1.95,2.75,-2.75]; I=lambda u,v,d:(u,v,d)
    hull=Polygon([(-14.6,-46),(14.6,-46),(15.6,-20),(15.6,26),(12.5,44),(6,60),(1.2,68),(-1.2,68),(-6,60),(-12.5,44),(-15.6,26),(-15.6,-20)])
    st_=3.1
    for i in range(-5,5):   # kaymaz kaplamalı güverte sacları
        for j in range(-15,22): q=box(i*st_+.01,j*st_+.01,(i+1)*st_-.01,(j+1)*st_-.01).intersection(hull); [prism(A,p,I,rnd.gauss(0,.002),-.25,.012,AS if (abs(i+.5)<4.6) else CE,lambda u,v:(u*.5,v*.5)) for p in polys(q) if p.area>.3]
    for i in range(-5,5):   # bağlama gözleri
        for j in range(-4,5): x,y=i*st_+st_/2,j*st_+st_/2; 3.2<math.hypot(x,y)<14 and lathe(A,[(0,.006),(.10,.006),(.13,.018),(.17,.018),(.19,.0)],(x,y,0),CE,14)
    def ser(p,q,w,m=MA,z=.016): p,q=N3([*p,0.]),N3([*q,0.]); L=np.linalg.norm(q-p); a=math.atan2(q[0]-p[0],q[1]-p[1]); c=(p+q)/2; bx(A,(c[0],c[1],z-.03),(w,L,.06),m,-a,bev=.004,tint=.95)
    bordur(A,7.6,7.95,72,(MA,),.018,.0005); bordur(A,5.2,5.32,60,(MA,),.018,.0005)
    for p,q in(((-2.0,-4.9),(-2.0,4.9)),((2.0,-4.9),(2.0,4.9)),((-1.8,3.4),(1.8,3.4)) ,((-1.8,-3.4),(1.8,-3.4))): ser(p,q,.42)
    for x in(-12.2,12.2): ser((x,-44),(x,42),.22); 
    for j in range(-14,18): j_=j*3.0; (abs(j_)>8.5) and ser((0,j_),(0,j_+1.6),.22)
    for s in(-1,1): ser((s*10.6,-40),(s*10.6,24),.10,MA)
    # merkez: radar küresi, oluklu çelik kaide, kablo tavaları
    lathe(A,[(0,0),(2.1,0),(2.1,.16),(1.75,.22),(1.60,.30),(1.45,1.15),(1.62,1.22),(1.62,1.34),(0,1.36)],(0,0,0),CE,24,uvs=.6); [rod(A,(*fl(i*pi/12,1.60),.28),(*fl(i*pi/12,1.50),1.18),.035,CE,5) for i in range(24)]; [lathe(A,[(0,0),(.055,0),(.05,.05),(0,.06)],(*fl(i*pi/12+.13,1.92),.18),LE,6) for i in range(24)]
    C=N3([0,0,2.62]); g5=(1+5**.5)/2; V=[N3(v)/math.sqrt(1+g5*g5) for v in((-1,g5,0),(1,g5,0),(-1,-g5,0),(1,-g5,0),(0,-1,g5),(0,1,g5),(0,-1,-g5),(0,1,-g5),(g5,0,-1),(g5,0,1),(-g5,0,-1),(-g5,0,1))]; T=[(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1)]
    for t in T:
        a,b_,c=[V[i] for i in t]; n=3; pt=lambda i,j:(lambda q:q/np.linalg.norm(q))(a*(n-i-j)/n+b_*i/n+c*j/n)
        for i in range(n):
            for j in range(n-i):
                for tr in(((i,j),(i+1,j),(i,j+1)),((i+1,j),(i+1,j+1),(i,j+1))):
                    if max(p+q for p,q in tr)>n: continue
                    P=[pt(*q) for q in tr]; m_=sum(P)/3; In=[C+1.38*(m_+(p-m_)*.93)*1.012 for p in P]; Ou=[C+1.38*p for p in P]; o=len(A.v); W_=[tuple(q) for q in In+Ou]; fs=[[0,1,2],[3,4,1,0],[4,5,2,1],[5,3,0,2]]; nn=np.cross(In[1]-In[0],In[2]-In[0])@m_; fs=fs if nn>0 else [f[::-1] for f in fs]; A.add(W_,fs,[[(W_[k][0]*.4+W_[k][1]*.3,W_[k][2]*.4) for k in f] for f in fs],[(.9,.0,0,1)]*3+[(.5,0,.5,1)]*3,MA)
    for i in range(8): a=(i+.5)*pi/4; x,y=fl(a,1.52); bx(A,(x,y,.72),(.34,.10,.22),VI,-a,bev=.01,uv=lambda u,v,i=i:(u*.5+.62+.1*(i%3),v*.6+.18)); 
    LMP+=[(0,-2.5,1.8,90),(0,2.5,1.8,90)]
    # kenar: güvenlik ağları, puntel ve tel korkuluk, can simidi, hortum dolabı
    for s in(-1,1):
        for y in np.arange(-44,42,2.0):
            x=s*(15.35 if -20<y<26 else 14.3); rod(A,(x,y,0),(x,y,1.1),.035,CE,6)
            if abs(y)<30: strip(So,[[(x+s*.1,y,-.1),(x+s*.1,y+1.9,-.1)],[(x+s*1.3,y,.18),(x+s*1.3,y+1.9,.18)]],KF,lambda i,j:(i*.5,j*.7)); rod(A,(x,y,-.15),(x+s*1.3,y,.18),.03,CE,5)
        for z in(.4,.75,1.08): [rod(So,(s*15.35,y,z),(s*15.35,y+4,z),.012,CE,4) for y in np.arange(-20,26,4.)]
    def simit(x,y,z,a): at=at_(a,x,y); M=np.stack([N3(at(1,0,0))-N3(at(0,0,0)),N3([0,0,1.]),N3(at(0,0,0))-N3(at(0,1,0))],1); lathe(A,[(.26+.085*sin(t),.085*cos(t)) for t in np.linspace(0,2*pi,9)],at(0,0,z),TE,20,M,1.2); [lathe(A,[(.26+.09*sin(t),.09*cos(t)) for t in np.linspace(0,2*pi,9)],at(0,0,z),MA,20,M) for _ in()]
    # sancak tarafında üst yapı: köprüüstü, camlar, radar direği, baca
    X0=12.9; at=at_(pi/2,X0,0); b=lambda u,r,z,w,d,h,m=CE,**k:bx(A,at(u,r,z),(w,d,h),m,-pi/2,**k); F=lambda u,v,d:at(u,-d,v)
    kat=[(-9.5,9.5,0,3.2,.0),(-7.5,7.0,3.2,6.0,.25),(-5.5,1.5,6.0,8.4,.1)]
    for i,(u0,u1,z0,z1,dd) in enumerate(kat): prism(A,box(u0,z0-.1,u1,z1),F,-dd,-4.6+dd,.08,CE,lambda u,v:(u*.5,v*.5)); prism(A,box(u0-.15,z1-.12,u1+.15,z1+.06),F,.12-dd,-4.8+dd,.03,CE); [rod(A,F(q,z1+.06,-dd),F(q,z1+.95,-dd),.025,CE,5) for q in np.linspace(u0,u1,int(u1-u0)+1)]; rod(So,F(u0,z1+.95,-dd),F(u1,z1+.95,-dd),.018,CE,5); rod(So,F(u0,z1+.5,-dd),F(u1,z1+.5,-dd),.014,CE,4)
    for i in range(11): u=-5.2+i*.62; prism(A,box(u-.25,6.9,u+.25,7.75),F,-.05,-.2,.02,VI,lambda a_,b_,u=u:((a_-u)*.3+.75,(b_-6.9)*.34+.07),tint=.6); cerceve(A,F,u-.25,6.9,u+.25,7.75,.05,.0,-.2,CE)
    for u in(-7.6,-2.4,3.0,7.8):   # su geçirmez kapılar
        prism(A,affinity.translate(box(-.38,-.85,.38,.85).buffer(.12),u,1.25),F,.09,-.1,.03,CE,tint=.9); prism(A,affinity.translate(box(-.28,-.75,.28,.75).buffer(.1),u,1.25),F,.14,-.1,.03,CE,tint=.3); c=F(u,1.25,.20); [rod(A,tuple(N3(c)+N3([0,.16*sin(t),.16*cos(t)])),tuple(N3(c)+N3([0,.16*sin(t+.785),.16*cos(t+.785)])),.018,GO,5) for t in np.arange(0,6.28,.785)]; prism(A,box(u-.2,2.5,u+.2,2.72),F,.16,-.05,.03,VI,lambda a_,b_:(.5505+a_*.004%.004,.9625+b_*.004%.004),tint=1.); LMP.append(F(u,2.3,.8)+(75,))
    for u in(-5.,.3,5.4): simit(X0-.12,u if 0 else -u,1.5,pi/2); 
    for u,z in((-9,1.4),(-.9,1.9),(6.2,1.0)): [rod(A,F(u+q,.1,.08),F(u+q,3.1,.08),.05,CE,7,tint=.9) for q in(0,.16,.3)]; prism(A,box(u+.5,z,u+1.3,z+.9),F,.22,-.05,.03,TE if 0 else CE,tint=1.)
    for z0,w in((8.4,1.1),(11.2,.75)): bx(A,(X0+2.4,1.9,z0+1.3),(w,w,2.9),CE,0,bev=.08)
    bx(A,(X0+2.4,1.9,10.9),(3.0,2.2,.18),CE,0,bev=.04); rod(A,(X0+2.4,1.9,14),(X0+2.4,1.9,18),.09,CE,7); bx(A,(X0+2.4,1.9,14.3),(.5,3.6,.55),CE,.5,bev=.05); [rod(A,(X0+2.4,1.9+s*.2,15.5),(X0+2.4,1.9+s*1.5,15.9),.04,CE,5) for s in(-1,1)]; lathe(A,[(0,-.2),(.75,-.1),(.95,.4),(.75,1.0),(0,1.25)],(X0+2.3,-1.,9.0),MA,20); prism(A,Polygon([(-7.0,6.0),(-4.9,6.0),(-4.5,9.4),(-6.2,9.6)]),lambda u,v,d:F(u+0,v,d),-1.2,-3.6,.15,CE); [rod(A,F(-5.9+q*.5,9.3,-2.4),F(-5.9+q*.5,10.1,-2.4),.16,BZ,10) for q in(0,1)]; [prism(A,box(-9.3+.0,3.5,-7.9,4.7),F,-1.2,-3.4,.1,CE) for _ in(0,)]
    def ciws(x,y,z,a): at=at_(a,x,y); lathe(A,[(0,0),(.85,0),(.85,.25),(.62,.32),(.55,.7),(0,.72)],(x,y,z),CE,20); [bx(A,at(s*.42,0,z+1.15),(.18,.8,1.0),CE,-a,bev=.05) for s in(-1,1)]; lathe(A,[(0,0),(.36,0),(.38,1.0),(.30,1.3),(.12,1.45),(0,1.48)],at(0,.25,z+1.3),MA,16); [rod(A,at(.07*sin(t),-.2,z+1.2+.07*cos(t)),at(.07*sin(t),-1.7,z+1.35+.07*cos(t)),.025,LE,5) for t in np.arange(0,6.28,1.05)]; lathe(A,[(.12,-.05),(.13,0),(.12,.05)],at(0,-1.5,z+1.33),CE,10,np.stack([N3(at(1,0,0))-N3(at(0,0,0)),N3([0,0,1.]),N3(at(0,0,0))-N3(at(0,1,0))],1))
    ciws(X0+2.2,-8.3,3.26,pi/2+.5); ciws(-13.6,11.5,0,-.6); ciws(-13.6,-12.4,0,-2.4)
    # iskele tarafı: güdümlü mermi lançerleri, vinç, römork, yakıt arabası
    for y in(-4.,4.): at2=at_(-pi/2,-14.2,y); bx(A,at2(0,0,.2),(2.6,1.2,.4),CE,pi/2,bev=.04); [[rod(A,at2(u,.75,.75+.52*v),at2(u,-.95,1.35+.52*v),.24,CE,14,tint=.9) for u in(-.9,-.3,.3,.9)] for v in(0,1)]; [bx(A,at2(u,0,1.1),(.10,1.4,1.7),CE,pi/2,.0,bev=.03) for u in(-1.25,0,1.25)]
    helikopter(A,So,-3.2,20.5,pi-.35,CE); helikopter(A,So,6.3,29.5,pi+.3,CE); jet(A,So,-8.5,31,pi-.3,CE,.95,False); helikopter(A,So,0,-24,.1,CE)
    for a in G:
        x,y=fl(a,12.5) if abs(math.sin(a)*12.5)<12 else (math.copysign(12.0,sin(a)),12.5*cos(a))
    for x,y,a in((-11.3,-7.9,.3),(-11.6,8.,-.5),(10.4,-10.5,.2),(8.2,10.8,.1),(-7.5,-11.2,1.)): at2=at_(a,x,y); [sandik(A,at2,a,u,0,z,1.,CE) for u,z in((-.55,0),(.55,0),(.1,.36))]; varil(A,*at2(1.5,.1,0)[:2])
    for x,y in((-9.8,11.),(11.,10.6),(-11.2,1.2)): at2=at_(rnd.random()*3,x,y); bx(A,at2(0,0,.55),(1.1,2.0,.5),GO,0,bev=.08,uvs=.6); [teker(A,at2,s*.5,r,.24,.24,.18) for s in(-1,1) for r in(-.65,.65)]; rod(A,at2(.35,.5,.8),at2(.35,.35,1.25),.02,LE,5)
    for x,y in((-11.9,-15),(-11.9,15),(11.6,15.5),(11.2,-15.5)): projektor(A,x,y,6.5,math.atan2(x,y),LMP,150,2)
    # borda ve filo
    for P0,P1 in zip(list(hull.exterior.coords),list(hull.exterior.coords)[1:]): p,q=N3(P0),N3(P1); L=np.linalg.norm(q-p); nx=max(2,int(L/6)); cen=N3([0,10.]); gn(A,[[(*(lambda w:cen+(w-cen)*k)(p+(q-p)*i/nx),z) for i in range(nx+1)] for z,k in((-.1,1.),(-2.5,1.0),(-6.5,.93),(-10.5,.84))],lambda i,j,L=L:(j/nx*L*.3,i*1.0),CE,[[(.6,0,.1,1)]*(nx+1)]*4,(p[1]-q[1],q[0]-p[0],0) if N3([p[1]-q[1],q[0]-p[0]])@((p+q)/2-cen)>0 else (q[1]-p[1],p[0]-q[0],0))
    for (x,y,a,s) in((-95,120,.15,3.),(110,170,-.1,3.2),(-60,240,.1,3.),(150,20,.1,3.),(-170,-30,.0,3.2)): harpgemisi(A,x,y,a+pi,s,1,-9.5)
    def th(x,y): r=math.hypot(x,y); f=min(1,max(0,(r-420)/160)); return -16+f*(22+50*max(0,.5+fbm(x*.005,y*.005,3)))*(y<80)
    run('env39',A,th,38,LMP,FI,So,rad=(17.5,900,160,90),grass=(0,1))

def e40():   # HAVA ÜSSÜ HANGARI
    A,So,FI,LMP,LV=start(240); G=[.62,-.62,1.571,-1.571,2.42,-2.42]; I=lambda u,v,d:(u,v,d); HW=19.; 
    for i in range(-8,8):   # cilalı beton zemin
        for j in range(-8,8): x0,y0=i*2.4,j*2.4; prism(A,box(x0+.01,y0+.01,x0+2.39,y0+2.39),I,rnd.gauss(0,.0015),-.25,.008,BE,lambda u,v,o=rnd.random():(u*.42+o,v*.42),tint=rnd.uniform(.4,.9),dirt=.15)
    def ser(p,q,w,m=MA,z=.014): p,q=N3([*p,0.]),N3([*q,0.]); L=np.linalg.norm(q-p); a=math.atan2(q[0]-p[0],q[1]-p[1]); c=(p+q)/2; bx(A,(c[0],c[1],z-.03),(w,L,.06),m,-a,bev=.003,tint=.9)
    for p,q,w in(((-11.9,-18),(-11.9,19),.16),((11.9,-18),(11.9,19),.16),((0,4.5),(0,19),.22)): ser(p,q,w)
    bordur(A,4.9,5.1,64,(MA,),.016,.0005); [slab(A,i/40*2*pi,(i+.5)/40*2*pi,7.9,8.15,.015,MA,bev=.004,sub=1,thk=.1) for i in range(40)]
    # merkez: bakım sehpasında insansız hava aracı
    for s in(-1,1):
        for r in(-1.1,1.2): [rod(A,(s*.55+q,r,.0),(s*.35,r,1.15),.05,GO,7) for q in(-.25,.25)]; bx(A,(s*.35,r,1.18),(.34,.3,.10),BZ,0,bev=.03)
        bx(A,(s*.45,.05,.30),(.09,2.6,.09),GO,0,bev=.01)
    P=lambda r,z:(lambda u,v:(u,-r,z+v)); loft(A,[(P(3.0,1.62),.04,.04),(P(2.75,1.66),.26,.24),(P(2.3,1.72),.38,.36),(P(1.5,1.66),.36,.32),(P(.3,1.58),.33,.28),(P(-1.2,1.58),.26,.24),(P(-2.2,1.62),.18,.18),(P(-2.5,1.62),.06,.06)],CE,.8,20,tint=.9); lathe(A,[(0,-.18),(.10,-.15),(.16,-.02),(.14,.08),(0,.1)],(0,-2.35,1.26),BZ,14); 
    for s in(-1,1): prism(A,Polygon([(s*.25,-.42),(s*4.5,-.02),(s*4.5,.28),(s*.25,.38)]),lambda u,v,d:(u,v,1.84+d+.03*abs(u)),.045,-.045,.03,CE,tint=.9); rod(A,(s*.95,.2,1.86),(s*.85,2.9,1.72),.06,CE,8); prism(A,Polygon([(2.55,0),(3.05,0),(3.25,.85),(2.9,.85)]),lambda u,v,d,s=s:(s*(.85-.5*v)+d,u,1.72+v),.03,-.03,.02,CE); [rod(A,(s*u,-.55,1.60),(s*u,.55,1.60),.085,MA,9) for u in(1.5,2.3)]; [bx(A,(s*u,.0,1.74),(.05,.5,.16),CE,0,bev=.01) for u in(1.5,2.3)]; rod(A,(s*1.9,.0,.0),(s*1.9,.0,1.6),.03,GO,6)
    M=np.stack([N3([1.,0,0]),N3([0,0,1.]),N3([0,1.,0])],1); lathe(A,[(0,0),(.08,.02),(.05,.16),(0,.2)],(0,2.5,1.62),LE,10,M); [rod(So,(0,2.62,1.62),(.62*sin(t),2.62,1.62+.62*cos(t)),.035,BZ,5) for t in(.4,2.5,4.6)]; LMP+=[(0,-2.8,3.4,260),(0,2.6,3.4,220)]
    # kemer çatı: çelik makaslar, trapez sac, asma projektörler
    zc=lambda x:6.2+5.6*(1-(x/HW)**2)**.5*1.0 if abs(x)<HW else 6.2; nx=34; X=np.linspace(-HW,HW,nx+1)
    gn(A,[[(x,y,zc(x)+.10*(i%2)) for i,x in enumerate(X)] for y in np.linspace(-19.5,21,10)],lambda i,j:(j*.56,i*2.2),CE,[[(.55,0,.1,1)]*(nx+1)]*10,(0,0,-1))
    for y in np.arange(-19,21.5,5.0):
        T=np.linspace(-HW+.1,HW-.1,21); lo=lambda x:(x,y,zc(x)-.25); hi=lambda x:(x*.965,y,zc(x)-1.25)
        for i in range(20): rod(A,lo(T[i]),lo(T[i+1]),.085,CE,6); rod(A,hi(T[i]),hi(T[i+1]),.07,CE,6); rod(A,(lo if i%2 else hi)(T[i]),(hi if i%2 else lo)(T[i+1]),.04,CE,5)
        for s in(-1,1): bx(A,(s*(HW-.35),y,3.1),(.5,.45,6.4),CE,0,bev=.03); bx(A,(s*(HW-.35),y,.25),(.9,.9,.5),BE,0,bev=.04)
        if abs(y)<17:
            for x in(-10.5,-3.6,3.6,10.5): z=zc(x)-2.0; rod(So,(x,y,z+.3),(x,y,z+.9),.02,CE,4); lathe(A,[(.12,.30),(.20,.22),(.42,.02),(.44,-.05)],(x,y,z),CE,18); lathe(A,[(.42,-.04),(0,-.04)][::-1],(x,y,z),LM,18,uvs=.3,tint=1.); lathe(A,[(0,-.05),(.40,-.05)][::-1],(x,y,z),LM,18,uvs=.3,tint=1.); LMP.append((x,y,z-.5,330))
    # yan duvarlar: beton etek, sac kaplama, pencere kuşağı, kapılar
    for s in(-1,1):
        at=at_(s*pi/2,s*HW,0); F=lambda u,v,d,at=at:at(u,-d,v); gd=[box(-1.8,-.3,1.8,3.4)]; prism(A,box(-19.5,-.2,21,2.2).difference(gd[0]),F,0,-.5,.03,BE); prism(A,box(-19.5,2.2,21,6.6).difference(gd[0]),F,-.08,-.4,.02,CE,lambda u,v:(u*.5,v*.5)); silme(A,F,-19.5,21,2.15,PRF[:6]+[(0,.22)],CE,n=20)
        for u in np.arange(-17.3,20,2.5): abs(u)>2.4 and (prism(A,box(u-.95,4.3,u+.95,5.5),F,-.02,-.3,.01,IC,lambda a_,b_:(a_*.3,b_*.3),tint=1.),cerceve(A,F,u-.95,4.3,u+.95,5.5,.07,.04,-.1,CE),[prism(A,box(u+q-.02,4.3,u+q+.02,5.5),F,.02,-.1,.004,CE) for q in(-.3,.3)])
        [prism(A,box(q-.18,-.1,q+.18,3.5),F,.16,-.6,.04,GO) for q in(-1.95,1.95)]; prism(A,box(-2.1,3.4,2.1,3.75),F,.16,-.6,.04,GO); [prism(A,box(1.9,-.1,6.,3.5),lambda u,v,d,q=q,at=at:at(q*(1.85-d),u-1.5,v),0,-.3,.02,BE) for q in(-1,1)]; prism(A,box(-.3,2.3,.3,2.55),lambda u,v,d:F(u,v+1.35,d),.25,-.05,.03,VI,lambda u,v:(.5505+u*.004%.004,.9625+v*.004%.004),tint=1.); LMP.append(F(0,3.2,1.2)+(110,))
        for k,u in enumerate((-8.2,-6.6,-5.0,4.4,6.0,7.6)):   # takım dolabı, tezgâh, mühimmat arabası
            if k%3==0: b_=lambda uu,r,z,w,d,h,m,**q:bx(A,F(u+uu,z,r),(w,d,h),m,-s*pi/2,**q); b_(0,.55,.55,1.35,.7,1.0,CE,bev=.03,tint=.9); [b_(0,.92,.25+i*.2,1.2,.03,.16,CE,bev=.01,tint=.3) for i in range(4)]; [rod(A,F(u-.5+i*.1,1.06,.6),F(u-.5+i*.1,1.06+.2+.05*(i%3),.6),.014,GO if i%2 else CE,5) for i in range(9)]
            elif k%3==1: [rod(A,F(u-.95,.75,.55+.28*i),F(u+.95,.75,.55+.28*i),.10,MA,10) for i in range(3)]; [bx(A,F(u+q,.45,.85),(.10,1.0,.5),GO,-s*pi/2,bev=.02) for q in(-.6,.6)]; at2=at_(s*pi/2,*F(u,0,.85)[:2]); [teker(A,at2,q,r,.16,.16,.1) for q in(-.7,.7) for r in(-.4,.4)]
            else: varil(A,*F(u,0,.6)[:2]); varil(A,*F(u+.65,0,.6)[:2]); sandik(A,at_(s*pi/2,*F(u+.2,0,1.3)[:2]),s*pi/2,0,0,0)
    # güney duvarı: kontrol odası, camlı galeri, büyük kırmızı fon üstünde ay yıldız
    F=lambda u,v,d:(-u,-19.4+d,v); z1=11.6; prism(A,Polygon([(-HW,-.2)]+[(x,zc(x)+.3) for x in np.linspace(-HW,HW,25)]+[(HW,-.2)]),F,0,-.4,.02,CE,lambda u,v:(u*.5,v*.5)); prism(A,box(-9,-.1,9,3.2),F,2.6,-.1,.05,BE,lambda u,v:(u*.5,v*.5)); prism(A,box(-9.2,3.2,9.2,3.4),F,2.9,-.1,.03,CE)
    for i in range(8): u=-7.7+i*2.2; prism(A,box(u-.95,1.1,u+.95,2.6),F,2.66,2.5,.01,VI,lambda a_,b_,u=u,i=i:((a_-u+.95)/1.9*.45+.525,(b_-1.1)/1.5*.38+.03),tint=.8); cerceve(A,F,u-.95,1.1,u+.95,2.6,.08,2.74,2.5,CE); LMP.append(F(u,1.8,3.5)+(38,))
    [rod(A,F(u,3.4,2.8),F(u,4.3,2.8),.03,GO,5) for u in np.linspace(-9,9,19)]; [rod(A,F(-9,z,2.8),F(9,z,2.8),.03,GO,6) for z in(3.85,4.3)]
    # jetler, çekici, merdiven
    jet(A,So,-14.6,9.,pi+.55,CE,.9); jet(A,So,14.6,9.,pi-.55,CE,.9); jet(A,So,-14.4,-10.3,-.85,CE,.86); jet(A,So,14.4,-10.3,.85,CE,.86)
    jet(A,So,-7,38,pi,CE); jet(A,So,8,46,pi+.1,CE); helikopter(A,So,26,52,2.3)
    for s in(-1,1):   # açık kapı kanatları ve apron
        at=at_(0,s*15.2,20.6); prism(A,box(-3.8,-.1,3.8,8.2),lambda u,v,d:at(u,-d,v),0,-.35,.03,CE,lambda u,v:(u*.5,v*.5)); [prism(A,box(q-.1,0,q+.1,8.2),lambda u,v,d:at(u,-d,v),.12,-.1,.02,CE) for q in(-3.6,-1.8,0,1.8,3.6)]
    prism(A,Polygon([(x,zc(x)+.3) for x in np.linspace(-HW,HW,25)]+[(HW,8.0),(-HW,8.0)]).buffer(0),lambda u,v,d:(u,20.8+d,v),.2,-.2,.02,CE,lambda u,v:(u*.5,v*.5)); rod(A,(-HW,20.5,8.05),(HW,20.5,8.05),.16,CE,8)
    for i in range(-10,10):
        for j in range(0,14): x0,y0=i*5,19.5+j*5; prism(A,box(x0+.03,y0,x0+4.97,y0+4.97),I,-.03,-.3,.01,AS if abs(x0+2.5)<14 and j>5 else BE,lambda u,v:(u*.4,v*.4),back=False)
    ser((0,19.5),(0,88),.3,MA,.0)
    for s in(-1,1): [(lathe(A,[(0,0),(.12,0),(.10,.14),(0,.18)],(s*13,y,0),LM,8),LMP.append((s*12.6,y,.5,18))) for y in np.arange(24,84,8.)]; projektor(A,s*22,26,11,s*.5,LMP,500,4,1.3)
    x,y=-30,80; lathe(A,[(2.2,0),(1.9,14),(3.4,15.6),(3.9,16)],(x,y,-.2),BE,16,uvs=.3); lathe(A,[(3.7,16),(4.3,18.4)],(x,y,-.2),IC,16,uvs=.2); lathe(A,[(4.4,18.4),(4.2,19),(1,19.6),(0,19.6)],(x,y,-.2),CE,16); rod(A,(x,y,19),(x,y,25),.12,CE,6)
    for i in range(3): X1=38+i*2; y=40+i*26; prism(A,Polygon([(q,5.*(1-(q/9)**2)**.5) for q in np.linspace(-9,9,17)]),lambda u,v,d,X1=X1,y=y:(X1+d,y+u,v-.1),0,-22,.1,BE); prism(A,box(-6,0,6,3.4),lambda u,v,d,X1=X1,y=y:(X1+d,y+u,v-.1),.06,-.2,.03,CE)
    def th(x,y): r=math.hypot(x,y); s=min(1,max(0,(r-130)/260)); return -.25+s*s*80*max(0,.45+fbm(x*.006,y*.006,4))
    run('env40',A,th,39,LMP,FI,So,spp=120,rad=(22.,900,160,90),grass=(0,1))

def e41():   # GECE İSTİKLAL CADDESİ
    A,So,FI,LMP,LV=start(241); G=[.60,-.60,1.571,-1.571,2.45,-2.45]
    ground(A,BZ,17.2,dirt=.3); I=lambda u,v,d:(u,v,d)
    for i in range(-16,17):   # ıslak granit plak: yelpaze dizili
        for j in range(-20,21):
            x,y=(i+.5*(j%2))*.98,j*.72; 
            if 2.9<math.hypot(x,y)<15.5 and abs(x)>1.15: prism(A,box(x-.475,y-.345,x+.475,y+.345),I,rnd.gauss(0,.003),-.2,.018,(S,S,BZ,S,MA)[int(rnd.random()*4.3)],lambda u,v,o=rnd.random()*7:(u*.5+o,v*.5+o),tint=rnd.uniform(.3,.9),dirt=.2)
    for j in range(-40,110):   # hat arası parke
        y=j*.42
        if y>40: break
        for i in range(6):
            x=-1.02+i*.41
            if math.hypot(x,y)>2.2: prism(A,box(x-.19,y-.195,x+.19,y+.195),I,rnd.gauss(0,.003),-.2,.03,BZ,tint=rnd.uniform(.2,.9),back=False)
    for s in(-1,1): bx(A,(s*.50,12,.0),(.075,62,.05),CE,0,bev=.008,tint=1.,uvs=1.); bx(A,(s*.44,12,-.005),(.035,62,.03),LE,0,bev=.004)
    # kırmızı nostaljik tramvay (hat boyunca, emanet)
    Z=.42; F=lambda s:(lambda u,v,d:(s*(1.02+d),u,v)); L=2.75; bx(A,(0,0,Z),(1.9,5.3,.16),CE,0,bev=.03); [lathe(A,[(0,-.05),(.30,-.05),(.33,0),(.30,.05),(0,.05)],(s*.52,y,.33),CE,18,np.stack([N3([0,1.,0]),N3([0,0,1.]),N3([1.,0,0])],1)) for s in(-1,1) for y in(-1.1,1.1)]; bx(A,(0,0,.34),(1.5,3.0,.22),LE,0,bev=.03)
    for s in(-1,1):
        f=F(s); prism(A,box(-2.1,.5,2.1,1.28),f,.02,-.10,.02,TE,lambda u,v:(u*.02+.1,v*.02+.1),tint=.9); prism(A,box(-2.1,1.24,2.1,1.34),f,.06,-.1,.02,GO); cerceve(A,f,-1.95,.62,1.95,1.14,.025,.04,-.05,GO); gul(A,f,0,.88,.17,.05,GO,8,2)
        for i in range(6): u=-1.75+i*.70; prism(A,box(u-.29,1.40,u+.29,2.22),f,-.02,-.06,.005,VI,lambda a_,b_,u=u:((a_-u)*.06+.315,(b_-1.4)*.02+.962),tint=.5)
        for i in range(7): u=-2.1+i*.70; prism(A,box(u-.05,1.3,u+.05,2.3),f,.02,-.10,.015,WO,tint=.4)
        prism(A,box(-2.1,2.24,2.1,2.5),f,.02,-.10,.02,TE,lambda u,v:(u*.02+.1,v*.02+.1),tint=.9); [rod(A,(s*.95,q*L*.97,.5),(s*.95,q*L*.97,2.45),.035,GO,7) for q in(-1,1)]; [rod(A,(s*.6,q*2.72,1.15),(s*.6,q*2.72,2.4),.02,GO,6) for q in(-1,1)]
    for q in(-1,1):
        g=lambda u,v,d,q=q:(u,q*(2.62+d),v); prism(A,box(-.92,.5,.92,1.22),g,.05,-.05,.06,TE,lambda u,v:(u*.02+.1,v*.02+.1),tint=.9); prism(A,box(-.95,1.2,.95,1.28),g,.09,-.05,.02,GO); lathe(A,[(0,-.02),(.15,-.02),(.17,.04),(.12,.08),(0,.09)],(0,q*2.70,.92),LM,16,np.stack([N3([1.,0,0]),N3([0,0,1.]),N3([0,q*1.,0])],1),.4,1.); [prism(A,box(u-.27,1.40,u+.27,2.2),lambda u_,v,d,q=q:(u_,q*(2.05+d),v),0,-.05,.01,VI,lambda a_,b_:(a_*.02+.315,(b_-1.4)*.02+.962),tint=.5) for u in(-.6,0,.6)]; prism(A,box(-.5,2.6,.5,2.86),g,-.3,-.42,.02,VI,lambda u,v:(u*.3+.25,v*.1+.06)); bx(A,(0,q*2.78,.38),(1.5,.10,.14),WO,0,bev=.03)
        rod(A,(-.7,q*2.5,2.48),(.7,q*2.5,2.48),.04,GO,6); LMP.append((0,q*3.7,1.2,85))
    gn(A,[[(u,y,2.50+.24*cos(u/1.12*1.45)+(.0 if abs(y)<2.7 else -.10)) for u in np.linspace(-1.12,1.12,9)] for y in(-2.85,-2.65,0,2.65,2.85)],lambda i,j:(j*.14,i*.7),CE,[[(.9,0,0,1)]*9]*5,(0,0,1)); gn(A,[[(u,y,2.47) for u in(-1.1,1.1)] for y in(-2.85,2.85)],lambda i,j:(j,i*3),WO,[[(.5,0,0,1)]*2]*2,(0,0,-1)); prism(A,box(-.5,-1.9,.5,1.9),I,2.98,2.7,.04,CE); rod(A,(0,.6,2.98),(0,-.9,4.55),.03,CE,6); rod(A,(-.35,-.9,4.55),(.35,-.9,4.55),.025,GO,6); LMP+=[(0,0,2.1,120),(1.9,0,1.9,45),(-1.9,0,1.9,45)]
    rod(So,(0,-22,4.62),(0,46,4.62),.014,LE,4); [rod(So,(-11.,y,5.6),(0,y,4.64),.010,LE,3) or rod(So,(11.,y,5.6),(0,y,4.64),.010,LE,3) for y in(-9,9,24)]
    # cepheler: kesme taş zemin, ışıklı vitrin, döküm balkon, akant konsol, alınlıklı pencere, dantel korniş
    def cephe(a,r,w,k,kat=3,z0=0.,sade=False,xy=None):
        x,y=xy or fl(a,r); at,b=Y(a,x,y); F=lambda u,v,d:at(u,-d,z0+v); h0=3.5; hk=2.9; m=(SV,S,SV,MA)[k%4]; nw=max(2,round(w/1.55)); H=h0+kat*hk
        sh=[box(-w/2+.35+q*(w-.7)/2+.12,.45 if q else 0.,-w/2+.35+(q+1)*(w-.7)/2-.12,2.75) for q in(0,1)]; prism(A,box(-w/2,-.3,w/2,h0).difference(unary_union(sh)),F,.10,-.9,.03,(S,MA,BZ,S)[k%4],lambda u,v:(u*.5,v*.5))
        for q,s_ in enumerate(sh):
            u0,v0,u1,v1=s_.bounds; kk=(k+q)%3; prism(A,box(u0,v0,u1,v1),F,-.25,-.35,.01,VI,lambda u,v,kk=kk,u0=u0,v0=v0,u1=u1,v1=v1:((u-u0)/(u1-u0)*.49+.5*(kk%2)+.005,(v-v0)/(v1-v0)*.49+.5*(int(kk<2))+.005),tint=.9); cerceve(A,F,u0,v0,u1,v1,.07,.16,-.3,(WO,GO,LE)[kk%3]); um=(u0+u1)/2
            if not sade: tab=box(um-.9,2.86,um+.9,3.28); prism(A,tab,F,.20,.05,.03,BZ,tint=.1); prism(A,tab.buffer(-.07),F,.23,.1,.01,VI,lambda u,v,kk=kk:(u*.03+.5*(kk%2)+.25,v*.02+.02+.5*(int(kk<2))),tint=1.); LMP.append(at(um,-1.3,z0+2.1)+(150 if abs(r)<16 else 60,))
            if not sade and kk%3!=1: tente(A,So,lambda u,rr,z,um=um:at(um+u,rr-.2,z0+z),u1-u0+.2,.95,2.86,(TE,CV)[kk%2],.42,False)
        bx(A,at(0,3.1 if not sade else 3.6,z0+H/2+.1),(w-.04,4.6 if not sade else 5.8,H-.1),m,-a,bev=.02,uvs=.4)
        silme(A,F,-w/2-.05,w/2+.05,h0-.12,[(d+.10,h) for d,h in PRF],MA)
        for t in range(kat):
            zb=h0+t*hk; wn=[affinity.translate(arch_poly(.42,1.55,ratio=.0 if t%2 else .3,base=0) if t==1 else box(-.42,0,.42,1.95),-w/2+(i+.5)*w/nw,zb+.45) for i in range(nw)]; prism(A,box(-w/2,zb,w/2,zb+hk).difference(unary_union(wn)),F,0,-.6,.01,m,lambda u,v:(u*.4,v*.4),tint=.85)
            for i,q in enumerate(wn):
                u=-w/2+(i+.5)*w/nw; yan=(i*7+t*5+k*3)%5<3; prism(A,q,F,-.18,-.26,.005,VI if yan else IC,lambda a_,b_,u=u,zb=zb,i=i:((a_-u)*.12+.12+.5*((i+t)%2),(b_-zb-.45)*.035+.91),tint=.3 if yan else .05); prism(A,box(u-.025,zb+.45,u+.025,zb+2.4).intersection(q),F,-.12,-.2,.005,WO); prism(A,box(u-.42,zb+1.55,u+.42,zb+1.61),F,-.12,-.2,.005,WO)
                if sade: continue
                cerceve(A,F,u-.44,zb+.45,u+.44,zb+2.38,.10,.07,-.1,MA) if t!=1 else [prism(A,affinity.translate(Polygon(p),u,zb+.45),F,.09,-.1,.02,MA) for p in voussoirs(.44,1.55,.16,5,ratio=.3)]
                if t==0: prism(A,Polygon([(u-.68,zb+2.48),(u+.68,zb+2.48),(u,zb+2.86)]),F,.16,-.05,.03,MA); gul(A,lambda a_,b_,d:F(a_,b_,d+.16),u,zb+2.60,.10,.05,MA,6,2)
                elif t==2: prism(A,box(u-.62,zb+2.48,u+.62,zb+2.60),F,.18,-.05,.03,MA); [yapr(A,F,u+s*.50,zb+2.14,0,.34,.10,.12,MA,0,3) for s in(-1,1)]
                silme(A,F,u-.60,u+.60,zb+.25,PRF[:6]+[(0,.22)],MA,n=2)
                if t==1 or (t==0 and i%2==k%2):   # döküm balkon
                    prism(A,box(u-.72,zb+.22,u+.72,zb+.36),F,.72,-.05,.03,MA); [yapr(A,lambda a_,b_,d,s=s,u=u:F(u+s*.5+a_,zb+.22-.0-b_*.9,d+.1+b_*0+(.34-b_)*.9*0),0,0,0,.42,.12,.16,MA,0,3) for s in(-1,1)]; [rod(A,F(u-.68+q*1.36/8,zb+.36,.67),F(u-.68+q*1.36/8,zb+1.1,.67),.014,LE,4) for q in range(9)]; rod(A,F(u-.70,zb+1.12,.67),F(u+.70,zb+1.12,.67),.025,LE,5); [rod(A,F(u+s*.69,zb+1.12,0),F(u+s*.69,zb+1.12,.67),.025,LE,5) for s in(-1,1)]; [lathe(A,[(.085*sin(t_)+.0,.012*cos(t_)) for t_ in(0,1.57,3.14)],F(u-.51+q*.34,zb+.74,.67),LE,8,fr_(a)) for q in range(4)]
            if not sade: [prism(A,box(s*(w/2-.20)-.16,zb,s*(w/2-.20)+.16,zb+hk-.1),F,.10,-.05,.02,MA) for s in(-1,1)]; [(gul(A,lambda a_,b_,d:F(a_,b_,d+.10),s*(w/2-.20),zb+hk-.42,.13,.06,MA,8,2)) for s in(-1,1)]; silme(A,F,-w/2,w/2,zb+hk-.16,PRF[:6]+[(0,.22)],MA)
        silme(A,F,-w/2-.1,w/2+.1,H-.05,[(d*2.2,h*1.4) for d,h in PRF],MA); prism(A,box(-w/2,H+.3,w/2,H+.85),F,.05,-.5,.03,m)
        if not sade: [prism(A,box(u-.07,H-.25,u+.07,H+.05),F,.24,-.05,.02,MA) for u in np.linspace(-w/2+.2,w/2-.2,int(w/.42))]; prism(A,Polygon([(-1.3,H+.8),(1.3,H+.8),(1.1,H+1.15),(.5,H+1.35),(0,H+1.75),(-.5,H+1.35),(-1.1,H+1.15)]),F,.12,-.4,.04,MA); gul(A,lambda a_,b_,d:F(a_,b_,d+.12),0,H+1.15,.26,.10,MA,10,2)
        bx(A,at(0,2.9,z0+H+.2),(w+.02,5.0,.14),LE,-a,bev=.01)
    ang=[(1.085,4.9),(-1.085,4.9),(2.01,4.9),(-2.01,4.9),(pi,7.4)]; k=0
    for a,w in ang: cephe(a,13.4,w,k,3); k+=1
    for s in(-1,1): cephe(0,0,4.6,k+(s>0),3,0.,False,None) if 0 else cephe(s*pi/2*.0+s*.30,13.9,3.2,k+(s>0),3)
    k+=2
    for j in range(5):   # kuzeye uzanan cadde
        for s in(-1,1): cephe(s*pi/2,0,7.2,k,rnd.choice([3,4,3]),0.,j>0,(s*6.2,20.5+j*7.3)); k+=1
    for g in G:   # ara sokak: kemerli pasaj girişi
        x,y=fl(g,13.6); at,b=Y(g,x,y); F=lambda u,v,d:at(u,-d,v); W_=2.25; ac=arch_poly(1.5,2.3,base=-.3); prism(A,box(-W_,-.2,W_,5.2).difference(ac),F,.05,-.8,.03,S,lambda u,v:(u*.5,v*.5)); [prism(A,Polygon(p),F,.16,-.9,.025,MA) for p in voussoirs(1.5,2.3,.28,9)]; silme(A,F,-W_,W_,5.05,PRF,MA); yapr(A,F,0,3.6,0,.75,.24,.22,MA,0,4); [gul(A,F,s*1.75,4.3,.26,.12,MA,8,2) for s in(-1,1)]; prism(A,box(-1.1,4.4,1.1,4.9),F,.14,0,.02,VI,lambda u,v,g=g:(u*.03+.25+.5*(g>0),v*.02+.52),tint=1.); LMP.append(at(0,-1.3,3.6)+(140,))
        for s in(-1,1): prism(A,box(.8,-.2,5.5,5.0),lambda u,v,d,s=s:at(s*(1.55-d),u,v),0,-.5,.02,TU); [prism(A,box(u-.5,.6,u+.5,2.2),lambda a_,v,d,s=s:at(s*(1.55-d),a_,v),.02,-.1,.01,VI,lambda a_,b_:(a_*.05%.3+.05,b_*.03+.90)) for u in(2.0,3.8)]; LMP.append(at(0,2.8,2.6)+(90,))
        [rod(So,at(-1.5,r,3.9),at(1.5,r,3.9),.008,LE,3) or [lathe(So,[(0,-.07),(.045,-.04),(.05,.0),(.02,.05),(0,.06)],at(u,r,3.84),LM,7) for u in np.linspace(-1.2,1.2,7)] for r in(1.2,2.6)]
    # sokak feneri, çelenkli ışık dizileri, simitçi arabası, kestaneci, bank, çiçekçi
    for a in(.90,-.90,1.32,-1.32,2.22,-2.22,.20,-.20):
        x,y=fl(a,11.9); lathe(A,[(0,0),(.20,0),(.20,.20),(.13,.28),(.10,.55),(.06,.62),(.05,2.9),(.08,2.98),(.05,3.05),(0,3.05)],(x,y,0),LE,12,uvs=1.); at=at_(a,x,y); [ [rod(A,at(s*.55*sin(t)*1,0,2.9+.35*(1-cos(t))),at(s*.55*sin(t+.4),0,2.9+.35*(1-cos(t+.4))),.02,LE,5) for t in np.arange(0,1.5,.4)] for s in(-1,1)]
        for u,z in((-.55,3.12),(.55,3.12),(0,3.35)): c=at(u,0,z); lathe(So,[(.05,0),(.13,.05),(.17,.20),(.13,.34),(.04,.40)],c,LM,12,uvs=.5,tint=1.); lathe(A,[(.14,.34),(.17,.37),(.05,.48),(0,.52)],c,LE,10); lathe(A,[(0,-.04),(.06,-.02),(.07,.03)],c,LE,8)
        LMP.append((x*.96,y*.96,3.4,210))
    for i in range(10):   # ışık perdesi
        y=-10+i*2.5 if i<9 else 17; X=np.linspace(-10.5,10.5,23); f=lambda x:6.2-1.1*(1-(x/10.5)**2); [rod(So,(a_,y,f(a_)),(b_,y,f(b_)),.008,LE,3) for a_,b_ in zip(X,X[1:])]; [lathe(So,[(0,-.10),(.05,-.06),(.055,-.01),(.02,.05),(0,.06)],(x,y,f(x)-.02),LM,7,tint=1.) for x in X[::1]]; LMP.append((0,y,4.7,85))
    def araba(x,y,a,k):
        at,b=Y(a,x,y); b(A,0,0,.72,1.5,.75,.46,TE,bev=.03,uv=lambda u,v:(u*.02+.1,v*.02+.1),tint=.95); b(A,0,0,.97,1.6,.85,.06,GO); [teker(A,at_(a+pi/2,x,y),s*.0+q*.42,s*.45,.30,.30,.06,WO) for s in(-1,1) for q in(-1,1)]; [rod(A,at(s*.7,q*.36,.95),at(s*.7,q*.36,2.15),.022,GO,6) for s in(-1,1) for q in(-1,1)]; tente(A,So,lambda u,r,z:at(u,r+.55,z),1.8,1.1,2.35,TE if k else CV,.12,False); 
        if k==0: [[lathe(A,[(.085+.03*sin(t),.03*cos(t)) for t in np.linspace(0,6.283,7)],at(-.55+i*.22,-.2+.2*j,1.03+.055*q),WO,12,uvs=3,tint=.9) for q in range(3)] for i in range(6) for j in range(3)]
        else: lathe(A,[(0,1.0),(.34,1.0),(.38,1.08),(.34,1.08),(0,1.04)],at(0,0,0),LE,16); [lathe(So,[(0,-.03),(.04,-.01),(.03,.03),(0,.04)],at(rnd.gauss(0,.14),rnd.gauss(0,.14),1.10),WO,6) for _ in range(26)]; FI.append(at(0,0,1.06)+(.16,))
        hang(So,at(0,-.2,1.85),2.2,.6); LMP.append(at(0,-.6,1.7)+(85,))
    araba(*fl(1.0,10.6),1.0,0); araba(*fl(-1.05,10.7),-1.05,1); araba(*fl(-2.85,10.9),-2.85,0)
    for a in(2.0,-2.0,2.85): x,y=fl(a,11.2); at,b=Y(a,x,y); [b(A,0,-.16+q*.13,.46,1.7,.10,.05,WO) for q in range(4)]; [b(A,0,.30,.62+q*.16,1.7,.04,.11,WO) for q in range(3)]; [(b(A,s*.7,.05,.22,.06,.5,.44,LE),b(A,s*.7,.33,.75,.05,.06,.7,LE)) for s in(-1,1)]
    for a in(1.27,-1.25): x,y=fl(a,11.3); at,b=Y(a,x,y); [ (lathe(A,[(0,0),(.15,0),(.19,.30),(.16,.30),(0,.27)],at(u,r,.0+.28*(r>0)),CE,10),blob(So,at(u,r,.48+.28*(r>0)),.20,PE,seed=u*9+a+r,uv=(lambda i,j,c=int(abs(u*11+r*7))%6:(c/8+.06,.5)))) for u in(-.6,-.2,.2,.6) for r in(-.2,.22)]
    tower(A,-26,64,6.5,24,0,S,LE,21.5,n=24); lathe(A,[(6.9,26),(4,32),(.3,40),(0,40)],(-26,64,0),LE,20); 
    for i in range(70):   # damlar ve uzak ışıklar
        a=rnd.random()*6.28; r=rnd.uniform(24,90); x,y=fl(a,r)
        if abs(x)<13 and y>0 or r<27: continue
        h=rnd.uniform(11,19); w=rnd.uniform(6,10); bx(A,(x,y,h/2-2),(w,w,h),(SV,S,BE,TU)[i%4],-a,bev=.08,uvs=.3); at=at_(a,x,y); [prism(A,box(u-.35,z,u+.35,z+1.1),lambda p,q,d:at(p,-w/2-d,q),.03,-.02,.01,VI,lambda p,q,o=rnd.choice([.1,.6]):(p*.05+o+.05,q*.01%.05+.92)) for u in np.arange(-w/2+1,w/2,1.6) for z in np.arange(1.5,h-4,2.8) if rnd.random()<.42]
    run('env41',A,lambda x,y:-.2+min(1,max(0,(math.hypot(x,y)-90)/200))*18*max(0,.4+fbm(x*.01,y*.01,3)),40,LMP,FI,So,rad=(17.2,900,140,80),grass=(0,1))
if __name__=='__main__': globals()['e'+sys.argv[1]]()
