# 6. mekân: karlı Kervansaray avlusu; savunulan: kervan ateşi
from scene_lib import *
bpy.ops.wm.read_factory_settings(use_empty=True); rnd.seed(66); A=Acc(); So=Acc(); LV=[]; S,TI,RE,WO,TE,CV,CP,DI,LE,GO,MA,LF,PE,PL,LW,LM=range(16)
UR=[.2+.5*i for i in range(34)]; grid(A,[[(r*sin(j*pi/40),r*cos(j*pi/40),-.07+.03*fbm(r*sin(j*pi/40)*.4,r*cos(j*pi/40)*.4,5)*(r>3)) for j in range(80)] for r in UR],lambda i,j:(UR[i]*sin(j*pi/40)*.5,UR[i]*cos(j*pi/40)*.5),S,[[(.4,0,.5,1)]*80]*34,closeu=True)
rr_=[2.5,3.5,4.5,5.6,6.8,8.0,9.3]
for ra,rb in zip(rr_,rr_[1:]):
    rm=(ra+rb)/2; n=round(2*pi*rm/rnd.uniform(1.0,1.5)); o=rnd.random()
    for i in range(n):
        if rnd.random()<.10: continue
        slab(A,(i+o)/n*2*pi,(i+1+o)/n*2*pi,ra,rb,rnd.gauss(0,.012),S,dirt=.4)
# ocak: taş halka, kütükler, üçayak ve kazan
for r0,h0,h1 in((2.3,-.1,.16),):
    for i in range(16): slab(A,i/16*2*pi,(i+1)/16*2*pi,1.35,r0,h1,S,bev=.03)
for k_,(z0,z1,r1) in enumerate(((.0,.30,1.42),(.30,.58,1.36))):
    for i in range(12): o=.5*k_; a0,a1=(i+o)/12*2*pi,(i+1+o)/12*2*pi; slab(A,a0+.01,a1-.01,1.02,r1,z1+rnd.gauss(0,.012),S,bev=.05,thk=z1-z0)
lathe(A,[(0,.24),(1.05,.20)],(0,0,0),DI,24,tint=0)
for i in range(11): t=i/11*2*pi+rnd.gauss(0,.1); rod(A,(.86*sin(t),.86*cos(t),.24),(-.10*sin(t),-.10*cos(t),1.0+.15*rnd.random()),.085,WO,8,tint=.0,r2=.06)
for i in range(3): t=i/3*2*pi+.5; rod(A,(1.55*sin(t),1.55*cos(t),.1),(-.04*sin(t),-.04*cos(t),3.35),.055,WO,8,r2=.04)
rod(A,(0,0,3.3),(0,0,2.5),.014,LE,5); lathe(A,[(0,1.72),(.28,1.75),(.42,1.92),(.44,2.12),(.38,2.28),(.42,2.32),(.35,2.32),(.0,2.2)],(0,0,.06),LE,20,tint=.1); P=[(.40*cos(t),0,2.32+.36*sin(t)) for t in np.linspace(0,pi,9)]
for p,q in zip(P,P[1:]): rod(A,p,q,.014,LE,5)
FI=[(0,0,.42,2.1),(.3,.2,.42,1.3),(-.32,.05,.42,1.4)]; LMP=[(0,0,1.5,900)]
for i in range(6):   # oturma kütükleri ve kilimler
    a=i/6*2*pi+.52; x,y=fl(a,3.5); M_=np.stack([np.array([sin(a),cos(a),0]),np.array([0,0,1.]),np.array([cos(a),-sin(a),0])],1)
    if i%2: lathe(A,[(0,-.65),(.20,-.65),(.21,0),(.20,.65),(0,.65)],(x,y,.19),WO,10,M_,1,.4)
    else: bx(A,(x,y,.12),(1.3,.9,.22),TE,-a,bev=.08,uvs=.6)
# revak: ayaklar, kemerler, arka duvar, kurşun-kar çatı
NB=20; PR=10.7; R=13.6; W=cyl(R); GT=[.94,-.94,1.88,-1.88,2.83,-2.83]; wa=pi/NB; H=4.3; SPR=2.15; half=PR*sin(wa); aw=half-.42; gk=lambda a:min(abs(((a-g)+pi)%(2*pi)-pi) for g in GT)<.05
skip=lambda a:abs((a+pi)%(2*pi)-pi)<.30
for i in range(NB):
    a=i*2*wa; X=np.array([cos(a),-sin(a)]); Y=np.array([sin(a),cos(a)]); AP=PR*cos(wa); f=lambda u,v,d:(X[0]*u+Y[0]*(AP+d*-1),X[1]*u+Y[1]*(AP-d),v)
    if not skip(a):
        for p in polys(box(-half,SPR,half,H).difference(Polygon(arch_curve(aw,SPR,extra=.30)).buffer(0))):
            for q0,q1 in((-half,0),(0,half)):
                for z0,z1 in((SPR,3.0),(3.0,3.65),(3.65,H)):
                    for pp in polys(p.intersection(box(q0,z0,q1,z1))): prism(A,pp,f,.36,-.36,.025,S)
        for p in voussoirs(aw,SPR,.30,6): prism(A,p,f,.40,-.40,.025,S)
        prism(A,box(-half-.03,H,half+.03,H+.20),f,.50,-.50,.03,S)
    b=a+wa
    if not(skip(a) and skip(a+2*wa)):
        cx,cy=fl(b,PR); Xb=np.array([cos(b),-sin(b)]);Yb=np.array([sin(b),cos(b)]); z=-.1; k_=0
        while z<SPR-.02:
            h_=min(.46,SPR-z); g=.08 if z<.3 else (.07 if z+h_>SPR-.05 else 0); prism(A,box(-.42-g,-.42-g,.42+g,.42+g),lambda u,v,d:(cx+Xb[0]*u+Yb[0]*v,cy+Xb[1]*u+Yb[1]*v,d),z+h_,z,.035,S,dirt=max(0,1-z)*.5); z+=h_
    if not skip(a):   # eğimli çatı
        q=lambda r,s,z:(r*sin(a+s*wa),r*cos(a+s*wa),z); 
        grid(A,[[q(r,s,z) for s in(-1,-.5,0,.5,1)] for r,z in((9.95,4.42),(9.95,4.52),(11.8,5.0),(13.9,5.5))],lambda i_,j:(j*.8,i_*1.2),LE,[[(.4+.4*(j%2),0,.1,1) for j in range(5)]]*4); grid(A,[[q(r,s,z) for s in(-1,0,1)] for r,z in((9.95,4.42),(13.6,4.62))],lambda i_,j:(j*.8,i_*1.6),WO,[[(.3,0,.2,1)]*3]*2,flip=True)
        for k2 in(-.6,0,.6): p0=q(10.4,k2,4.38);p1=q(13.6,k2,4.52); rod(A,p0,p1,.07,WO,6,tint=.3)
ops=unary_union([arcop(R,g,1.5,2.2) for g in GT]+[box(-4.2,-1,4.2,8)]+[arcop(R,i*2*wa-pi if i*2*wa>pi+.01 else i*2*wa,.55,1.25,base=-.1) for i in range(NB) if not skip(i*2*wa) and not gk(i*2*wa) and i%2==0 and 0]); ringwall(A,R,1.0,5.6,ops,S)
C=2*pi*R
for g in GT:
    for p in voussoirs(1.5,2.2,.36,8): prism(A,affinity.translate(Polygon(p),g*R,0),W,.05,-1.06,.03,S)
for i in range(NB):   # hücre kapıları
    a=(i*2*wa+pi)%(2*pi)-pi
    if skip(a) or gk(a) or i%2: continue
    u=a*R; prism(A,affinity.translate(arch_poly(.55,1.35),u,0),W,.03,-.02,.01,WO,lambda x,y:(y*.6,x*.6),tint=.2); 
    for p in voussoirs(.55,1.35,.2,5): prism(A,affinity.translate(Polygon(p),u,0),W,.08,-.02,.02,S)
    for zz in(.5,1.3): prism(A,box(u-.5,zz,u+.5,zz+.07),W,.05,.03,.006,LE)
# taçkapı
GY=13.0; F=lambda u,v,d:(u,GY-d,v); gw,gs=1.35,2.3; z=0.; big=arch_poly(2.0,4.0)
while z<8.6:
    h=rnd.choice([.5,.56]); u=-3.9
    while u<3.9:
        u1=min(3.9,u+rnd.uniform(.8,1.4)); u1=3.9 if 3.9-u1<.4 else u1
        for p in polys(box(u,z,u1,min(z+h,8.6)).difference(big)):
            if p.area>.02: prism(A,chip(p),F,rnd.gauss(0,.01),-1.6,.03,S,dirt=max(0,1-z/2)*.6)
        u=u1
    z+=h
for s in(-1,1):   # kabartma kuşak
    z=.3
    while z<7.8: prism(A,box(s*3.0-.42,z,s*3.0+.42,z+.84),F,.06,-.02,.01,RE,lambda u,v:((u-s*3+.42)/.84*.5,v/.84*.5)); z+=.84
for i in range(8): prism(A,box(-3.42+i*.855,7.75,-3.42+(i+1)*.855,8.45),F,.07,-.02,.01,RE,lambda u,v:(u*.6,v*.6))
for p in voussoirs(2.0,4.0,.36,10): prism(A,p,F,.09,-.5,.025,S)
B2=lambda u,v,d:(u,GY+1.25-d,v)
for i in range(4):
    for j in range(13):
        c=box(-2.05+i*1.025,j*.55,-2.05+(i+1)*1.025,(j+1)*.55).difference(arch_poly(gw,gs))
        for p in polys(c): prism(A,p,B2,0,-.4,.02,S)
for p in voussoirs(gw,gs,.34,8): prism(A,p,B2,.06,-.42,.02,S)
for k_ in range(6):   # mukarnas basamakları
    z=4.4+k_*.36; n=11-k_; wd=1.95*math.sqrt(max(.05,1-(k_/6.6)**2)); dp=.18+.18*k_
    for i in range(n): x=-wd+(i+.5)*2*wd/n; lathe(A,[(.0,-.24),(.05,-.20),(wd/n*.95,.04),(wd/n*.98,.12),(wd/n*.98,.30),(0,.30)],(x,GY+1.25-dp,z),S,8,uvs=1,tint=.8); 
    prism(A,box(-wd-.05,z+.10,wd+.05,z+.46),lambda u,v,d:(u,GY+1.25-dp+.05-d,v),.0,-dp-.1,.01,S)
for s in(-1,1): prism(A,affinity.translate(box(-gw,0,-.04,3.3).intersection(arch_poly(gw-.02,gs-.02)) if s<0 else box(.04,0,gw,3.3).intersection(arch_poly(gw-.02,gs-.02)),0,0),lambda u,v,d:(u,GY+1.40-d,v),0,-.12,.02,WO,lambda x,y:(y*.5,x*.5),tint=.3)
for s in(-1,1):
    for zz in(.5,1.4,2.3): prism(A,box(min(.06*s,gw*.93*s),zz,max(.06*s,gw*.93*s),zz+.10),lambda u,v,d:(u,GY+1.40-d,v),.03,0,.008,LE)
for x in(-3.9,-2.6,-1.3,0,1.3,2.6,3.9): prism(A,Polygon([(x-.45,8.6),(x+.45,8.6),(x+.45,9.1),(x,9.5),(x-.45,9.1)]),F,.0,-.5,.04,S)
def tw(cx,cy,R0,H_):
    f=lambda u,v,d:(cx+(R0+d)*sin(u/R0),cy+(R0+d)*cos(u/R0),v); B=2*pi*R0; z=-1
    while z<H_:
        h=rnd.choice([.55,.6]); n=round(B/1.2); o=rnd.random()
        for i in range(n): u0,u1=(i+o)/n*B,(i+1+o)/n*B; m=(u0+u1)/2; prism(A,Polygon([(u0,z),(m,z),(u1,z),(u1,min(z+h,H_)),(m,min(z+h,H_)),(u0,min(z+h,H_))]),f,rnd.gauss(0,.014),-.4,.03,S,dirt=max(0,1-z/3)*.5)
        z+=h
    lathe(A,[(R0+.3,-.05),(R0+.34,.1),(R0+.15,.35),(.04,2.6)],(cx,cy,H_),LE,20,uvs=.6); alem(A,(cx,cy,H_+2.5),1.4)
tw(-5.3,13.9,1.5,7.2); tw(5.3,13.9,1.5,7.2)
# meşaleler, denkler, fıçılar, araba
for i in range(NB):
    b=(2*i+1)*wa
    if i%3==1 and not skip(b): x,y=fl(b,PR-.62); rod(A,(*fl(b,PR-.40),1.75),(x,y,2.05),.03,LE,6); lathe(A,[(0,-.12),(.06,-.08),(.11,.06),(.09,.06),(0,0)],(x,y,2.1),LE,10); FI.append((x,y,2.12,.42)); LMP.append((x,y,2.4,110))
for s in(-1,1): x=s*2.45; rod(A,(x,GY-.1,2.7),(x,GY-.42,3.0),.035,LE,6); lathe(A,[(0,-.14),(.08,-.1),(.14,.08),(.11,.08),(0,0)],(x,GY-.45,3.05),LE,10); FI.append((x,GY-.45,3.08,.55)); LMP.append((x,GY-.6,3.4,150))
for a,r in((.62,9.2),(-.66,9.1),(1.42,9.0),(-1.45,9.2),(2.36,9.1),(-2.38,9.0),(.45,12.3),(-.45,12.3),(1.55,12.2),(-1.55,12.3),(2.5,12.2)):
    x,y=fl(a,r)
    for j in range(rnd.randint(2,4)): bx(A,(x+rnd.gauss(0,.35)*(j>0),y+rnd.gauss(0,.35)*(j>0),.28 if j<2 else .80),(rnd.uniform(.8,1.1),.62,.54),(CV,TE,CV,CP)[j],a+rnd.gauss(0,.4),bev=.12,uvs=.8)
    lathe(A,[(0,0),(.26,0),(.33,.25),(.34,.45),(.33,.65),(.26,.90),(.24,.90),(0,.86)],(x+.9*cos(a),y-.9*sin(a),0),WO,14,uvs=1,tint=.3); 
    for zz in(.15,.72): lathe(A,[(.305,-.03),(.335,-.03),(.335,.03),(.305,.03)],(x+.9*cos(a),y-.9*sin(a),zz),LE,14)
def wheel(c,ax,r):
    ax=np.array(ax,float);ax/=np.linalg.norm(ax); u=np.array([0,0,1.]); v=np.cross(ax,u); n=20; P=[[tuple(np.array(c)+(u*cos(j/n*2*pi)+v*sin(j/n*2*pi))*(r+dr)+ax*dz) for j in range(n)] for dr,dz in((-.10,-.05),(0,-.05),(0,.05),(-.10,.05),(-.10,-.05))]; grid(A,P,lambda i,j:(j*.2,i*.1),WO,[[(.3,0,.1,1)]*n]*5,closeu=True)
    for i in range(8): t=i/8*2*pi; rod(A,c,np.array(c)+(u*cos(t)+v*sin(t))*(r-.07),.035,WO,6)
    lathe(A,[(0,-.14),(.11,-.12),(.13,0),(.11,.12),(0,.14)],c,WO,10,np.stack([u,v,ax],1))
for a,r,rt in((1.15,8.4,.5),(-2.05,8.3,-.4)):
    x,y=fl(a,r); c_,s_=cos(rt),sin(rt); L=lambda u,v,z:(x+u*c_-v*s_,y+u*s_+v*c_,z)
    for v in(-.45,-.15,.15,.45): bx(A,L(0,v,.86),(2.3,.28,.07),WO,rt,bev=.01,tint=rnd.random())
    for v in(-.6,.6): bx(A,L(0,v,1.12),(2.3,.06,.12),WO,rt); [rod(A,L(u,v,.85),L(u,v,1.35),.03,WO,6) for u in(-1.05,-.35,.35,1.05)]; bx(A,L(0,v,1.34),(2.3,.06,.08),WO,rt); wheel(L(0,v*1.3,.62),(-s_,c_,0),.62)
    rod(A,L(1.1,-.35,.85),L(2.7,-.1,.12),.05,WO,7); rod(A,L(1.1,.35,.85),L(2.7,.1,.12),.05,WO,7)
    for k_ in range(4): bx(A,L(-.7+.47*k_,rnd.gauss(0,.12),1.16),(.55,.75,.5),(CV,TE)[k_%2],rt+rnd.gauss(0,.2),bev=.12,uvs=.8)
# karla ağırlaşmış çamlar
def pine(x,y,z,h):
    rod(A,(x,y,z-.5),(x,y,z+h*.3),.05*h**.7,WO,7)
    for k_ in range(7):
        q=k_/7; r=h*.24*(1-q)**.85+.12; zc=z+h*(.16+.80*q); n=12; ph=rnd.random()*3; P=[[(x+sin(ph+j/n*2*pi)*r*s*(1+.22*(j%2)),y+cos(ph+j/n*2*pi)*r*s*(1+.22*(j%2)),zc+dz*h-.03*h*(j%2)*(s>.5)) for j in range(n)] for s,dz in((.02,.13),(.5,.055),(1.,-.02),(.45,.0))]; grid(A,P,lambda i,j:(j/n*4*r*.6,i*.45),LF,[[(rnd.uniform(.2,.8),0,.2,1)]*n]*4,closeu=True,flip=True)
def th(x,y):
    r=math.hypot(x,y); s=min(1,max(0,(r-20)/50)); m=min(1,max(0,(r-120)/330)); rid=lambda f,z:1-abs(fbm(x*f+3,y*f+7,z,5))*2.2; return -.08-.05*min(1,max(0,(r-16)/3))+s*(4*fbm(x*.02,y*.02,3)+.6*fbm(x*.09,y*.09,3)-1)+m*m*(3-2*m)*(max(0,rid(.0045,11)-.05)**1.4*210+8*rid(.02,6))
for i in range(34):
    a=rnd.uniform(-pi,pi); r=rnd.uniform(17.5,42); x,y=fl(a,r); pine(x,y,th(x,y),rnd.uniform(6,11))
import zengin
zengin.ENR['env6'](A,So,FI,LMP,[])
json.dump([[x,z,-y,s] for x,y,z,s in FI][:24],open('work/env6_fires.json','w'))
finish(A,'env6',th,(.72,.34,-.42),(2.6,1.87,1.46),4,LMP,rad=(16.0,900,220,120),grass=(0,1),soft=So,target=(0,0,5))
