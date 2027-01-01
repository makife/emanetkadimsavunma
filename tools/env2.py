# 2. mekân: Sahil Kalesi. Fırtınalı gün batımında deniz üstü tabya; savunulan: Şahi topu
from scene_lib import *
bpy.ops.wm.read_factory_settings(use_empty=True); rnd.seed(21); A=Acc(); S,TI,RE,WO,TE,CV,CP,DI,LE,GO=range(10)
# zemin ve platform
rings=[3.1,4.05,5.0,6.0,7.1,8.2,9.4,10.6,11.8,13.0]
for ra,rb in zip(rings,rings[1:]):
    rm=(ra+rb)/2; n=round(2*pi*rm/rnd.uniform(1.0,1.45)); o=rnd.random()
    for i in range(n):
        if rnd.random()<.03: continue
        slab(A,(i+o)/n*2*pi,(i+1+o)/n*2*pi,ra,rb,rnd.gauss(0,.009),dirt=max(0,(ra-8)/5)*.7)
UR=[2.9+.39*i for i in range(31)]; grid(A,[[(r*sin(j*pi/60),r*cos(j*pi/60),-.05) for j in range(120)] for r in UR],lambda i,j:(UR[i]*sin(j*pi/60)*.5,UR[i]*cos(j*pi/60)*.5),S,[[(.2,0,1,1)]*120]*31,closeu=True)
for (ra,rb,h,n) in((2.35,3.15,.17,18),(0.0,2.40,.36,12)):
    for i in range(n): slab(A,i/n*2*pi,(i+1)/n*2*pi,max(ra,.05),rb,h,bev=.03)
for i in range(24): slab(A,i/24*2*pi,(i+1)/24*2*pi,2.0,2.26,.375,TI,lambda u,v:(u/2.13/(2*pi)*9,(v-2.0)/.26*.25),bev=.004,thk=.05)
# mazgallı sur
R=13.7;W=cyl(R);C=2*pi*R;TH=1.2; gate=lambda u:abs((u/R+pi)%(2*pi)-pi)<.52; z=0.
low=lambda ph:.0 if not(abs(((ph-2.0)+pi)%(2*pi)-pi)<.30) else 1.
for h in(.42,.38,.40):
    u=rnd.uniform(0,.6); s0=u
    while u<C+s0-.05:
        u1=u+rnd.uniform(.8,1.5); u1=C+s0 if C+s0-u1<.5 else u1; m=(u+u1)/2
        if not gate(m) and not(low(m/R) and z>.3+.5*noise(m,3.)): prism(A,chip(box(u,z,u1,z+h)),W,rnd.gauss(0,.012)+(.06 if z==0 else 0),-TH,.03,dirt=max(0,1-z)*.7)
        u=u1
    z+=h
nm=26
for i in range(nm):
    u=(i+.5)*C/nm
    if gate(u) or low(u/R): continue
    w=.88; prism(A,Polygon([(u-w,1.2),(u,1.2),(u+w,1.2),(u+w,2.05),(u+w*.62,2.42),(u,2.72),(u-w*.62,2.42),(u-w,2.05)]),W,-.12,-.80,.045); prism(A,box(u-w-.05,1.16,u+w+.05,1.28),W,.03,-TH-.05,.03)
    prism(A,box(u-.09,1.45,u+.09,2.05),W,-.115,-.10,.004,tint=0.,dirt=1)
# iki burç
def tower(cx,cy,R0,H,kon):
    B=2*pi*R0; f=lambda u,v,d:(cx+(R0+d)*sin(u/R0),cy+(R0+d)*cos(u/R0),v); z=-1.2; k=0
    while z<H:
        h=rnd.choice([.5,.56,.62]); n=round(B/1.25); o=rnd.random()
        for i in range(n):
            u0,u1=(i+o)/n*B,(i+1+o)/n*B; um=(u0+u1)/2
            if H*.55<z<H*.55+1.3 and i%5==2: prism(A,box(u0+.42,z,u1-.42,min(z+h,H)),f,-.35,-.5,.01,tint=0.,dirt=1); prism(A,box(u0,z,u0+.42,min(z+h,H)),f,0,-.5,.03); prism(A,box(u1-.42,z,u1,min(z+h,H)),f,0,-.5,.03); continue
            prism(A,chip(Polygon([(u0,z),(um,z),(u1,z),(u1,min(z+h,H)),(um,min(z+h,H)),(u0,min(z+h,H))])),f,rnd.gauss(0,.014)+.10*max(0,1-(z+1.2)/2),-.5,.03,dirt=max(0,1-z/3)*.6)
        z+=h;k+=1
    for za,zb,d,m,rw in((H,H+.16,.16,S,0),(H+.16,H+.86,.05,TI,2),(H+.86,H+1.02,.18,S,0),(H+1.02,H+1.24,.34,S,0)):
        n=24
        for i in range(n):
            u0,u1=i/n*B,(i+1)/n*B; um=(u0+u1)/2; U=(lambda u,v,za=za,zb=zb:(u/B*round(B*rw/4/(zb-za)),(v-za)*rw/4/(zb-za))) if rw else None; prism(A,Polygon([(u0,za),(um,za),(u1,za),(u1,zb),(um,zb),(u0,zb)]),f,d,-.5,.03 if not rw else .006,m,U)
    zt=H+1.24; n=36; P=[]
    for i in range(11): q=i/10; r=(R0+.42)*(1-q)**.96+.05; P.append([(cx+r*(1+.018*(j%2))*sin(j*2*pi/n),cy+r*(1+.018*(j%2))*cos(j*2*pi/n),zt+kon*q-.10*(1-q)*0) for j in range(n)])
    grid(A,P,lambda i,j:(j/n*6,i*.45),LE,[[(.5+.3*(j%2),0,.1,1) for j in range(n)] for _ in P],closeu=True,flip=True); alem(A,(cx,cy,zt+kon-.05),2.2)
tower(-5.7,14.6,2.9,8.2,5.2); tower(5.7,14.6,2.9,8.2,5.2)
# kapı
GY=13.2; F=lambda u,v,d:(u,GY-d,v); gw,gs=1.75,3.1; op=unary_union([arch_poly(gw,gs),Polygon(arch_curve(gw,gs,extra=.5)).buffer(0)]); z=0.
while z<7.0:
    h=rnd.choice([.5,.55]); u=-3.3
    while u<3.3:
        u1=min(3.3,u+rnd.uniform(.8,1.4)); u1=3.3 if 3.3-u1<.4 else u1
        for p in polys(box(u,z,u1,min(z+h,7.)).difference(op)):
            if p.area>.02: prism(A,chip(p),F,rnd.gauss(0,.012),-2.2,.03,dirt=max(0,1-z/2)*.6)
        u=u1
    z+=h
for p in voussoirs(gw,gs,.5,10): prism(A,p,F,.07,-2.25,.035)
for x0 in np.arange(-3.0,2.9,.75): prism(A,box(x0,5.75,x0+.75,6.5),F,.03,-.3,.006,TI,lambda u,v:(u/.75*.5,(v-5.75)/.75*.5))
prism(A,box(-3.1,5.6,3.1,5.75),F,.13,-.3,.04); prism(A,box(-3.1,6.5,3.1,6.65),F,.13,-.3,.04)
for x in np.arange(-2.7,2.8,1.08): prism(A,[(x-.4,7.),(x+.4,7.),(x+.4,7.6),(x+.25,7.85),(x,8.05),(x-.25,7.85),(x-.4,7.6)],F,-.05,-.7,.04)
for s in(-1,1): # açık ahşap kapı kanatları
    for i in range(5): bx(A,(s*(1.72),GY+.9+.33*i,1.75),(.10,.31,3.5),WO,bev=.012,dirt=.3)
    for zz in(.6,1.75,2.9): bx(A,(s*1.66,GY+1.56,zz),(.05,1.7,.12),LE,bev=.01)
# ŞAHİ TOPU: tunç namlu, kitabeli kuşaklar, ahşap kundak. namlu denize (-y) bakar
def cannon(o,ang,sc,big=False):
    ca,sa=cos(ang),sin(ang); el=D2(7 if big else 4); ax=np.array([sa*cos(el),ca*cos(el),sin(el)]); x=np.array([ca,-sa,0.]); y=np.cross(ax,x); Rm=np.stack([x,y,ax],1); L=3.3*sc if big else 2.2*sc; r=.40*sc if big else .21*sc; pr=[(0,-.24),(.20,-.24),(.30,-.17),(.16,-.09),(.55,-.05),(1.0,0),(1.03,.03),(1.03,.07),(.97,.09)]+[(q,z) for q,z in((.96,.22),(1.02,.225),(1.02,.255),(.95,.26),(.90,.42),(.96,.425),(.96,.46),(.88,.465),(.80,.70),(.86,.705),(.86,.735),(.79,.74),(.76,.90),(.88,.93),(.97,.955),(.97,.99),(.80,1.0),(.52,1.0),(.50,.93),(.48,.7),(0,.7))]
    c=np.array(o)-ax*L*.42; lathe(A,[(a*r,z*L) for a,z in pr],c,GO,32 if big else 18,Rm,1.6,tint=.45,flute=0)
    if big:
        for zq in(.33,.58): 
            for i in range(16): t=i/16*2*pi; p=c+ax*L*zq+(x*cos(t)+y*sin(t))*r*(.93 if zq<.4 else .845); lathe(A,[(.045,-.01),(.04,.012),(.02,.022),(0,.026)],p,GO,8,np.stack([ax,np.cross(x*cos(t)+y*sin(t),ax),x*cos(t)+y*sin(t)],1),3,tint=1.)
    for s in(-1,1): rod(A,np.array(o)+x*s*r*.8,np.array(o)+x*s*(r+.20*sc),.075*sc*(1.3 if big else 1),GO,10)
    # kundak
    w=r+.10*sc; fz=ax*[1,1,0]; fz/=np.linalg.norm(fz); 
    for s in(-1,1):
        p0=np.array(o)+x*s*w; Q=Polygon([(-1.15*sc,-.62*sc),(1.0*sc,-.62*sc),(1.0*sc,-.30*sc),(.62*sc,.10*sc),(.14*sc,.12*sc),(-.10*sc,-.02*sc),(-.55*sc,-.10*sc),(-1.15*sc,-.36*sc)]) if not big else Polygon([(-1.35*sc,-.80*sc),(1.35*sc,-.80*sc),(1.35*sc,-.42*sc),(.80*sc,.08*sc),(.18*sc,.12*sc),(-.14*sc,-.02*sc),(-.70*sc,-.10*sc),(-1.35*sc,-.46*sc)])
        prism(A,Q,lambda u,v,d,p0=p0,s=s:tuple(p0+fz*u+np.array([0,0,v])+x*s*d),.07*sc,-.07*sc,.02,WO,lambda a,b:(a+2,b),dirt=.15)
        for u in((-.8,.7) if not big else(-.95,0,.95)): 
            wr=(.24 if not big else .30)*sc; pc=p0+x*s*.13*sc+fz*u*sc+np.array([0,0,-(.62 if not big else .80)*sc]); zf=wr-(pc[2]-0); pc[2]=o[2]-(.62 if not big else .80)*sc; lathe(A,[(0,-.05*sc),(wr*.95,-.05*sc),(wr,-.03*sc),(wr,.03*sc),(wr*.95,.05*sc),(wr*.3,.05*sc),(wr*.25,.09*sc),(0,.09*sc)],pc,WO,16,np.stack([fz,np.cross(x*s,fz),x*s],1),2,tint=.4)
    for u in(-.8,.1,.8): bx(A,np.array(o)+fz*u*sc*1.1+np.array([0,0,-.52*sc]),(2*w,.16*sc,.14*sc),WO,-ang,bev=.015)
cannon((0,0,1.89),pi,1.38,True)
for ph in(1.35,1.75,-1.35,-1.80,2.55,-2.55,pi):
    r=11.45; cannon((r*sin(ph),r*cos(ph),.86),ph,1.0)
    x,y=(r-.2)*sin(ph+.17),(r-.2)*cos(ph+.17)
    for lay,n in((0,3),(1,2),(2,1)):
        for i in range(n):
            for j in range(n): lathe(A,[(.115*sin(a),-.115*cos(a)) for a in np.linspace(0,pi,7)],(x+(i-(n-1)/2)*.225,y+(j-(n-1)/2)*.225,.12+lay*.165),LE,9,tint=.25)
def barrel(x,y,s=1.,z=0.): 
    pr=[(0,0),(.26,0),(.30,.12),(.335,.38),(.335,.46),(.30,.74),(.26,.86),(.24,.86),(.235,.82),(0,.82)]; lathe(A,[(a*s,b*s) for a,b in pr],(x,y,z),WO,14,uvs=1.2,tint=.5)
    for a,b in((.292,.09),(.325,.26),(.325,.56),(.292,.75)): lathe(A,[(a*s,b*s-.02),(a*s+.014,b*s-.018),(a*s+.014,b*s+.018),(a*s,b*s+.02)],(x,y,z),LE,14,tint=.3)
for ph,r in((.72,11.6),(.79,11.4),(.76,10.8),(-.74,11.6),(-.82,11.5),(2.15,11.9),(-2.16,11.8),(-2.22,11.3)): barrel(r*sin(ph),r*cos(ph),rnd.uniform(.95,1.15))
for ph,r,s in((-.70,10.8,.7),(-.77,10.5,.55),(.88,11.7,.75),(2.2,11.4,.6)):
    c=(r*sin(ph),r*cos(ph),s/2); a=rnd.random(); bx(A,c,(s,s,s),WO,a,bev=.02)
    for k in(-1,1):
        for t in(0,pi/2): bx(A,(c[0]+cos(a+t)*k*s*.505,c[1]+sin(a+t)*k*s*.505,c[2]),(.03,s*1.02,.09),WO,a+t,bev=.008,tint=.2); bx(A,(c[0]+cos(a+t)*k*s*.505,c[1]+sin(a+t)*k*s*.505,c[2]+s*.42),(.03,s*1.02,.09),WO,a+t,bev=.008,tint=.2)
def flag(x,y,h,ph,w=2.2,hh=1.2,m=TE):
    rod(A,(x,y,0),(x,y,h),.055,WO,8,r2=.035); alem(A,(x,y,h),.9)
    for o in(0,.012): grid(A,[[(x+sin(ph)*w*u/16+cos(ph)*.16*sin(u*.62+v*.2)*(u/16)**.6+o*cos(ph),y+cos(ph)*w*u/16-sin(ph)*.16*sin(u*.62+v*.2)*(u/16)**.6-o*sin(ph),h-.12-hh*v/6-.10*(u/16)**2) for u in range(17)] for v in range(7)],lambda i,j:(j/16*.5*w,i/6*.5*hh),m,[[(.8,0,0,1)]*17]*7,flip=o>0)
for ph in(1.05,-1.05,2.3,-2.3): flag(12.6*sin(ph),12.6*cos(ph),5.6,-.6)
LM=[]
for x in(-2.45,2.45): # kapı fenerleri
    rod(A,(x,GY-.02,3.0),(x,GY-.45,3.12),.03,LE,6); lathe(A,[(0,0),(.13,.02),(.15,.08),(.12,.10),(.12,.34),(.16,.36),(.05,.50),(0,.56)],(x,GY-.45,2.62),GO,8); LM.append((x,GY-.55,2.75,90))
def th(x,y):
    r=math.hypot(x,y); a=math.atan2(x,y); q=r+3*fbm(x*.1,y*.1,3); s=min(1,max(0,(q-15.5)/9)); s=s*s*(3-2*s); rid=lambda f,z:1-abs(fbm(x*f+3,y*f+7,z,5))*2.2
    h=-.30-s*(16+4*rid(.06,2))+s*(1-s)*9*rid(.15,5); nth=max(0,cos(a))**.7; m=min(1,max(0,(r-30)/40)); m2=min(1,max(0,(r-230)/250)); 
    h+=nth*(1-min(1,max(0,(r-40)/50)))*s*13; h+=m2*m2*(max(0,rid(.0052,4)-.1)**1.4*120*(.35+.65*nth)+2); return h-(6 if r>60 else 0)*(1-m2)
import zengin
FI_=[]; LMP_=[]; So=Acc(); zengin.ENR['env2'](A,So,FI_,LMP_,[])
finish(A,'env2',th,(.80,.26,.54),(8.0,3.76,1.76),1,LM+[(0,-2.6,2.3,150)],grass=(5000,.16),ivy=[(-.48,6.5,9,4),(.47,7.2,9,5),(-.62,5,10,3),(1.55,2.4,10,1.8),(-1.6,2.4,10,1.8)],soft=So)
