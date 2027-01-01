# Rasathane: Blender'da modelleme, temizleme, UV, Cycles GI pişirme ve GLB aktarımı
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from geo import *
import bpy,bmesh,time,json
from mathutils import Vector
from mathutils.bvhtree import BVHTree
MODE=sys.argv[1] if len(sys.argv)>1 else 'geo'
STONE,TILE,RELIEF=0,1,2
bpy.ops.wm.read_factory_settings(use_empty=True)
A=Acc(); R=13.; NB=12; L=2*pi*R/NB; TH=1.4
cyl=lambda R:(lambda u,v,d:((R-d)*sin(u/R),(R-d)*cos(u/R),v))
W=cyl(R); wrap=lambda a:(a+pi)%(2*pi)-pi
def ztop(ph):
    ph=wrap(ph); D=lambda c,wd:math.exp(-(wrap(ph-c)/wd)**2)
    z=13-12.2*D(math.radians(-112),.62)-8.6*D(math.radians(68),.30)-3.2*D(math.radians(180),.35)
    z+=3.2*fbm(ph*3.1+9,2.2,1.)+.5*noise(ph*14,7.); k=min(1,max(0,(1.08-abs(ph))/.20)); return z*(1-k)+max(z,12.4)*k
keep=lambda u,z:z<ztop(u/R)
def inport(u): u=(u+pi*R)%(2*pi*R)-pi*R; return abs(u)<3.95
def tuv(rows,h,z0=0.,per=None):   # çini/oyma: h yüksekliğe tam sayıda sıra
    s=rows/4/h; return lambda u,v:(u*s,(v-z0)*s)
# --- duvar blokları
w,spr=2.25,4.2
op=unary_union([affinity.translate(unary_union([arch_poly(w,spr),Polygon(arch_curve(w,spr,extra=.55)).buffer(0)]),k*L) for k in range(-1,NB+1)])
z=0.;C=2*pi*R;below=None
sup=lambda u,z:z<min(ztop((u+q)/R) for q in(-2.4,-1.2,0,1.2,2.4))-.1
courses=[.72]+[rnd.choice([.46,.52,.58,.5]) for _ in range(20)]
for ci,h in enumerate(courses):
    if z>=8.1: break
    z1=min(z+h,8.1); z1=8.1 if 8.1-z1<.2 else z1
    u=rnd.uniform(0,.6); s0=u; now=[]
    while u<C+s0-.05:
        u1=u+rnd.uniform(.75,1.45); u1=C+s0 if C+s0-u1<.5 else u1
        for p in polys(box(u,z,u1,z1).difference(op)):
            c=p.centroid
            if p.area<.018 or inport(c.x) or not keep(c.x,c.y): continue
            x0,_,x1,_=p.bounds; near=abs((c.x+L/2)%L-L/2)<w+.75 and c.y>spr
            if below is not None and not(near and sup(c.x,c.y)) and sum(max(0,min(x1,b+o)-max(x0,a+o)) for a,b in below for o in(-C,0,C))<.4*(x1-x0): continue
            now.append((x0,x1)); off=rnd.gauss(0,.013)+(.09 if ci==0 else 0)
            prism(A,chip(p),W,off,-TH-rnd.gauss(0,.013),.05 if ci==0 else .028,dirt=max(0,1-z/2.2)*.8)
        u=u1
    z=z1; below=now
for k in range(NB):
    c=k*L
    if k==0: continue
    akeep=ztop(c/R)>6.2
    for p in voussoirs(w,spr,.55,9):
        p=[(x+c,y) for x,y in p]; m=np.mean(p,0)
        if akeep or (m[1]<5.6 and keep(*m)): prism(A,p,W,.05+rnd.gauss(0,.008),-TH-.05,.03)
    for p in voussoirs(w-.24,spr,.26,8,ratio=.6*w/(w-.24)-.0,extra=-.0):   # iç kademe
        p=[(x+c,y) for x,y in p]; m=np.mean(p,0)
        if akeep or (m[1]<5.6 and keep(*m)): prism(A,p,W,-.38,-1.02,.025)
    for s in(-1,1):
        zz=.0
        while zz<spr-.01:                                    # iç söve
            z1=min(spr,zz+rnd.uniform(.6,.95)); z1=spr if spr-z1<.3 else z1
            if keep(c,zz+.4): prism(A,box(*sorted((c+s*(w-.26),c+s*w)),1,1) if 0 else box(min(c+s*(w-.26),c+s*(w+.02)),zz,max(c+s*(w-.26),c+s*(w+.02)),z1),W,-.38,-1.02,.025,dirt=max(0,1-zz/2)*.7)
            zz=z1
        # sütunçe
        if keep(c+s*w,4.4):
            for d in(-.2,-1.2):
                x,y,_=W(c+s*(w-.12),0,d); r=.13
                pf=[(.0,0),(.21,0),(.21,.14),(.17,.18),(.19,.24),(.145,.31),(r,.36),(r,1.95),(r+.025,1.98),(r+.025,2.05),(r,2.08),(r,3.62),(r+.03,3.65),(r+.03,3.71),(r,3.75),(.15,3.86),(.215,4.02),(.22,4.1),(.20,4.12),(.22,4.19),(0,4.19)]
                lathe(A,pf,(x,y,0),STONE,14,tint=.8)
        if keep(c+s*(w+.3),4.3) :
            prism(A,box(min(c+s*(w-.28),c+s*(w+.56)),4.02,max(c+s*(w-.28),c+s*(w+.56)),4.24),W,.10,-TH-.1,.035)
# --- friz ve kornişler
def band(z0,z1,d0,d1,mat,rows=0,step=.78,bev=.03):
    n=round(C/step); st=C/n
    per=round(C*(rows/4/(z1-z0))) if rows else 0
    U=(lambda u,v:(u/C*per,(v-z0)*rows/4/(z1-z0))) if rows else None
    for i in range(n):
        u=(i+.5)*st
        if (inport(u) and z0<12.3) or not sup(u,(z0+z1)/2) : continue
        m=[(i*st,z0),(u,z0),((i+1)*st,z0),((i+1)*st,z1),(u,z1),(i*st,z1)]
        prism(A,Polygon(m),W,d0+(0 if rows else rnd.gauss(0,.006)),d1,bev,mat,U)
band(8.1,8.24,.12,-TH-.1,STONE,bev=.045); band(8.24,8.98,.0,-TH,TILE,2,bev=.008); band(8.98,9.14,.10,-TH-.08,STONE,bev=.045)
band(9.14,10.05,.02,-TH,RELIEF,2,bev=.01); band(10.05,10.24,.16,-TH-.12,STONE,bev=.05); band(10.24,10.55,.32,-TH-.24,STONE,step=1.1,bev=.08)
# --- kubbe: kaburgalar, göz halkası, örtü
r0,zb,ro,zt=12.7,10.5,3.4,17.2
def dome(t):  # t 0..1 → (r,z)
    a=t*pi/2*.97; e=.93; return ro-.0+(r0-ro)*cos(a)**e, zb+(zt-zb)*sin(a)
ds=[dome(i/200) for i in range(201)]; LL=[0]
for a_,b_ in zip(ds,ds[1:]): LL.append(LL[-1]+math.dist(a_,b_))
DL=LL[-1]
def dpos(s): i=np.interp(s,LL,range(201)); return np.interp(i,range(201),[q[0] for q in ds]),np.interp(i,range(201),[q[1] for q in ds])
def dmap(ph0):
    def f(u,v,d):
        r,z=dpos(v); r2,z2=dpos(min(v+.05,DL)); r1,z1=dpos(max(v-.05,0)); t=np.array([r2-r1,z2-z1]);t/=np.linalg.norm(t); nn=np.array([-t[1],t[0]]); nn=nn if nn[0]<0 else -nn
        r+=nn[0]*d; z+=nn[1]*d; return (r*sin(ph0)+u*cos(ph0), r*cos(ph0)-u*sin(ph0), z)
    return f
rib_t={}
for k in range(NB):
    ph=(k+.5)*2*pi/NB; q=abs(wrap(ph)); ok=min(ztop(ph+d) for d in(-.05,0,.05))>10.7; tm=0. if not ok else (1. if q<math.radians(50) else rnd.uniform(.16,.34)); rib_t[k]=tm; s=0
    while s<DL*tm-.1:
        s1=min(DL,s+rnd.uniform(.55,.8)); s1=DL if DL-s1<.3 else s1
        if not(q<.3 and dpos((s+s1)/2)[1]<12.5):
            prism(A,box(-.34,s,.34,s1),dmap(ph),.34+rnd.gauss(0,.008),-.32,.05)
            prism(A,box(-.17,s,.17,s1),dmap(ph),.50,.3,.05)
        s=s1
on=44
for i in range(on):
    a0,a1=(i/on-.5)*2*pi,((i+1)/on-.5)*2*pi; am=(a0+a1)/2
    if abs(am)<math.radians(50)+.04*rnd.random():
        fm=lambda u,v,d:(v*sin(u),v*cos(u),zt+d); prism(A,[(a1,3.05),(a0,3.05),(a0,3.95),(a1,3.95)] and Polygon([(a0,3.05),(a1,3.05),(a1,3.95),(a0,3.95)]),fm,.32,-.42,.05,uv=lambda u,v:(u*1.8,v*.5))
nt=15
for j in range(nt):
    s0,s1=DL*j/nt,DL*(j+1)/nt; r,zz=dpos((s0+s1)/2); n=max(12,round(2*pi*r/1.15)); o=rnd.random()
    for i in range(n):
        p0,p1=(i+o)/n*2*pi,(i+1+o)/n*2*pi; pm=wrap((p0+p1)/2)
        lim=.74*math.exp(-(pm/.92)**4)+.24*fbm(pm*2.4,3.3,.5)*1.6
        if math.exp(-(pm/.92)**4)<.42 or (j+.5)/nt>lim or (abs(pm)<.34 and zz<12.6): continue
        pmid=(p0+p1)/2; hw=math.tan((p1-p0)/2)
        rr0,_=dpos(s0); rr1,_=dpos(s1)
        prism(A,Polygon([(-rr0*hw-.014,s0-.012),(rr0*hw+.014,s0-.012),(rr1*hw+.014,s1+.012),(-rr1*hw-.014,s1+.012)]),dmap(pmid),rnd.gauss(0,.012),-.3,.03)
# --- taç kapı
PY=11.75; F=lambda u,v,d:(u,PY-d,v)
pw,ps=2.4,6.0; hw,ht=4.15,12.5
parch=unary_union([arch_poly(pw,ps),Polygon(arch_curve(pw,ps,extra=.5)).buffer(0)])
def strip(x0,x1,z0,z1,d0,d1,mat=STONE,uv=None,step=.9,bev=.03,vert=True):
    a,b=(z0,z1) if vert else (x0,x1); n=max(1,round((b-a)/step))
    for i in range(n):
        q0,q1=a+(b-a)*i/n,a+(b-a)*(i+1)/n
        prism(A,box(x0,q0,x1,q1) if vert else box(q0,z0,q1,z1),F,d0+(0 if uv else rnd.gauss(0,.006)),d1,bev,mat,uv,dirt=max(0,1-q0/2.5)*.7 if vert else 0)
for s in(-1,1):
    X=lambda a,b:tuple(sorted((s*a,s*b)))
    strip(*X(hw,3.88),.6,ht,.16,-1.6,bev=.05)
    strip(*X(3.88,3.40),.6,11.3,.0,-.5,RELIEF,lambda u,v,o=s*3.64:((v)/ .96*.333*1,(u-o)/.96*.333+.5/3),step=1.44,bev=.01)
    strip(*X(3.40,3.28),.6,11.3,.10,-.5,step=1.2,bev=.035)
    strip(*X(3.28,2.80),.6,10.9,.02,-.5,TILE,lambda u,v,o=s*3.04:((u-o)/.48*.5,v/.48*.5),step=1.44,bev=.008)
    strip(*X(2.80,2.40),.6,10.5,.07,-.5,step=.8,bev=.035)
    prism(A,box(*(lambda q:(q[0],0,q[1],.6))(X(hw+.08,2.36))),F,.26,-1.6,.06,dirt=.8)
    x=s*2.42; lathe(A,[(0,.6),(.24,.6),(.24,.8),(.18,.86),(.21,.95),(.15,1.05),(.14,1.1),(.14,3.3),(.18,3.33),(.18,3.42),(.14,3.46),(.14,5.5),(.18,5.53),(.18,5.6),(.15,5.66),(.18,5.8),(.27,5.96),(.27,6.1),(.24,6.13),(.27,6.2),(0,6.2)],(x,PY-.08,0),STONE,18,tint=.85)
strip(-hw,hw,11.75,ht,.0,-1.6,RELIEF,lambda u,v:(u/.75*.333*1,(v-11.75)/.75*.333),step=1.6,bev=.01,vert=False)
strip(-hw-.1,hw+.1,ht,ht+.22,.2,-1.7,vert=False,bev=.06); strip(-hw-.22,hw+.22,ht+.22,ht+.55,.38,-1.8,vert=False,step=1.2,bev=.09)
strip(-3.88,3.88,11.3,11.75,.12,-1.6,vert=False,bev=.05); strip(-3.40,3.40,10.9,11.3,.05,-.5,vert=False,bev=.04); 
strip(-2.8,2.8,10.5,10.9,.07,-.5,vert=False,bev=.035)
# mukarnas dişli korniş taç
for i in range(17):
    x=-4.1+i*8.2/16; prism(A,[(x-.2,ht+.55),(x+.2,ht+.55),(x+.2,ht+.85),(x+.07,ht+1.0),(x,ht+1.22),(x-.07,ht+1.0),(x-.2,ht+.85)],F,.3,-.1,.03)
for sx in(-1,1):   # köşebentler
    q=box(0,ps,2.4,10.5) if sx>0 else box(-2.4,ps,0,10.5)
    for p in polys(q.difference(Polygon(arch_curve(pw,ps,extra=.5)).buffer(0))): 
        for gx in range(-4,4):
            for gz in range(8,16):
                for c in polys(p.intersection(box(gx*.72,gz*.72,gx*.72+.72,gz*.72+.72))):
                    if c.area>.004: prism(A,c,F,.0,-.5,.006,TILE,lambda u,v:(u/.36*.25,v/.36*.25))
for p in voussoirs(pw,ps,.5,13): prism(A,p,F,.09+rnd.gauss(0,.006),-.55,.035)
N_=cyl(pw+.0); nic=lambda u,v,d:((pw-d)*cos(u/pw),PY+.0+(pw-d)*sin(u/pw),v) # yarım daire niş, u 0..pi*pw
CU=pi*pw; dw,dsp=.92,2.3
dop=affinity.translate(unary_union([arch_poly(dw,dsp),Polygon(arch_curve(dw,dsp,extra=.3)).buffer(0)]),CU/2)
def nband(z0,z1,mat=STONE,d=0.,uv=None,n=12,bev=.025,sub=1):
    o=0 if uv else rnd.random()*.4
    for i in range(n):
        a,b=CU*i/n,CU*(i+1)/n
        for p in polys(Polygon([(a,z0),((a+b)/2,z0),(b,z0),(b,z1),((a+b)/2,z1),(a,z1)]).difference(dop)):
            if p.area>.01: prism(A,p,nic,d,-.4,bev,mat,uv,dirt=max(0,1-z0/2.5)*.6)
for i,(a,b) in enumerate([(0,.6),(.6,1.1),(1.1,1.62),(1.62,2.12),(2.12,2.62),(2.62,3.12),(3.12,3.62)]): nband(a,b,n=9+i%2,d=.08 if i==0 else rnd.gauss(0,.008))
nband(3.62,3.76,d=.07,bev=.04); nband(3.76,4.56,TILE,uv=lambda u,v:(u/CU*5.0,(v-3.76)/.8*.5),bev=.006); nband(4.56,4.7,d=.07,bev=.04); nband(4.7,5.3,RELIEF,uv=lambda u,v:(u/CU*4.0,(v-4.7)/.6*.333),bev=.006)
for p in voussoirs(dw,dsp,.3,7): prism(A,[(x+CU/2,y) for x,y in p],nic,.06,-.4,.025)
prism(A,box(CU/2-1.0,0,CU/2+1.0,3.7),nic,-.42,-.6,.01,tint=.1,dirt=1)
# mukarnas
cc=.6*pw; rr=pw+cc; prof=lambda z:max(.05,math.sqrt(max(0,rr*rr-(z-ps)**2))-cc) if z>ps else pw
zz=[5.3,5.95,6.65,7.3,7.92,8.48,8.98,9.36]; tiers=len(zz)-1
for t in range(tiers):
    z0,z1=zz[t],zz[t+1]; ra,rb=prof(z0)-.02*t,prof(z1)-.05; n=[14,14,12,11,9,7,4][t]; M=12;H=10; ph=(t%2)*.5
    pts=[];ang=[]
    for iv in range(H+1):
        v=iv/H; row=[]
        for iu in range(n*M+1):
            x=iu/M+ph; c=abs((x%1)*2-1); lim=1-c**1.7                 # sivri hücre sınırı
            lim=max(0.,1-c**1.35)*.97; q=v/lim if lim>1e-3 else 9
            if q<1: r=ra+.20*(1-c*c)*math.sqrt(max(0,1-q**2))*(1-.3*v)+ (0)+ (rb-ra)*(max(0,q-.6)/.4)**2*.35
            else: r=ra+(rb-ra)*min(1,.35+.65*((v-lim)/(1-lim+1e-6))**.55)
            a=pi*iu/(n*M); row.append((r*cos(a),PY+r*sin(a),z0+(z1-z0)*v))
        pts.append(row)
    o1,o2=rnd.random(),rnd.random()
    grid(A,pts,lambda i,j,n=n,ra=ra,z0=z0,z1=z1:(pi*ra*j/(n*M)*.5+o1,(z0+(z1-z0)*i/H)*.5+o2),STONE,[[(.75,1. if abs(abs((iu/M+ph)%1*2-1))>.93 else 0.,0,1) for iu in range(n*M+1)] for _ in range(H+1)],flip=True)
    a_=[(rb*cos(pi*i/24),PY+rb*sin(pi*i/24),z1) for i in range(25)]; b_=[(max(.02,prof(z1)-.02*(t+1)+ .22)*cos(pi*i/24),PY+(prof(z1)-.02*(t+1)+.22)*sin(pi*i/24),z1) for i in range(25)]
    grid(A,[a_,b_],lambda i,j:(j*.1,i*.2),STONE,flip=True)
# --- zemin
fl=lambda u,v,d:(v*sin(u),v*cos(u),d)
rings=[4.9,5.75,6.55,7.3]+[8.05,8.95,9.9,10.85,11.8,12.75,13.6,14.6]
def slab(a0,a1,ra,rb,d=0.,mat=STONE,uv=None,bev=.02,sub=2,**k):
    P=[(a0+(a1-a0)*i/sub,ra) for i in range(sub+1)]+[(a1-(a1-a0)*i/sub,rb) for i in range(sub+1)]
    # φ koordinatını metreye çevirerek pah uygula
    rm=(ra+rb)/2; prism(A,Polygon([(p*rm,r) for p,r in P]),lambda u,v,dd:fl(u/rm,v,dd),d,-.3,bev,mat,uv or None,back=False,**k)
for ra,rb in zip(rings,rings[1:]):
    if ra==7.3: continue
    rm=(ra+rb)/2; n=round(2*pi*rm/rnd.uniform(1.0,1.35)); o=rnd.random()
    for i in range(n):
        a0,a1=(i+o)/n*2*pi,(i+1+o)/n*2*pi; am=wrap((a0+a1)/2)
        ru=max(0,1-ztop(am)/8)
        if ra>10 and rnd.random()<.05+.22*ru: continue
        dz=rnd.gauss(0,.006)+(rnd.gauss(-.02,.03)*ru if ra>9 else 0)
        slab(a0,a1,ra,rb,dz,dirt=max(0,(ra-9)/5)*.7+.3*ru)
T=48
for i in range(T): slab(i/T*2*pi,(i+1)/T*2*pi,7.3,8.05,.004,TILE,lambda u,v:(u/7.675/(2*pi)*33,(v-7.3)/.75*.5),bev=.006)
grid(A,[[(r*sin(j*pi/32),r*cos(j*pi/32),-.05) for j in range(64)] for r in(4.5,14.55)],lambda i,j:((4.5,14.55)[i]*sin(j*pi/32)*.5,(4.5,14.55)[i]*cos(j*pi/32)*.5),STONE,[[(.2,0,1,1)]*64]*2,closeu=True)
# havuz
for i in range(28): slab(i/28*2*pi,(i+1)/28*2*pi,4.12,4.95,.36+rnd.gauss(0,.004),bev=.035,dirt=.25)
wl=[[(4.2*sin(a),4.2*cos(a),z_) for a in [j*2*pi/96 for j in range(96)]] for z_ in(-.75,.32)]
grid(A,wl,lambda i,j:(j/96*14,i*.5),TILE,closeu=True)
prism(A,Polygon([(4.3*cos(i*pi/32),4.3*sin(i*pi/32)) for i in range(64)]),lambda u,v,d:(u,v,d),-.70,-.9,.01,TILE,lambda u,v:(u*.42,v*.42),back=False)
lathe(A,[(1.5,-.75),(1.5,-.2),(1.42,-.12),(1.2,-.12),(1.2,.16),(1.12,.24),(.86,.24),(.74,.32),(.62,.55),(.56,.9),(.62,1.0),(.74,1.06),(.74,1.16),(0,1.16)],(0,0,0),STONE,8,tint=.8,phase=pi/8)
# --- moloz
def rubble(x,y,z,s,flat=False):
    a=rnd.random()*2*pi; e=[rnd.gauss(0,.12 if flat else .5),rnd.gauss(0,.12 if flat else .5),a]
    from mathutils import Euler; M=np.array(Euler(e).to_matrix()); P=box(-s*rnd.uniform(.5,.9),-s*.5,s*rnd.uniform(.4,.8),s*.45); h=s*rnd.uniform(.5,.9)
    P=chip(P); prism(A,P,lambda u,v,d:tuple(np.array([x,y,z+h*.38])+M@np.array([u,v,d-h/2])),h,0,.045*min(1,s*1.5),dirt=.5)
for i in range(120):
    ph=rnd.uniform(-pi,pi); z_=ztop(ph)
    if rnd.random()>max(0,1-z_/9): continue
    r=rnd.choice([rnd.uniform(10.6,12.6),rnd.uniform(14.6,18)]); rubble(r*sin(ph),r*cos(ph),-.05 if r<14 else -.25,rnd.choice([.22,.3,.45,.7,.85]),rnd.random()<.6)
ax=lambda a,t:np.array([[cos(a)*cos(t),-sin(a),cos(a)*sin(t)],[sin(a)*cos(t),cos(a),sin(a)*sin(t)],[-sin(t),0,cos(t)]])
for (x,y,a,l) in[(-9.6,-6.6,.5,2.3),(-11.0,2.6,1.9,1.6),(10.6,5.2,-.5,1.9)]:
    lathe(A,[(0,-l/2),(.26,-l/2),(.30,-l/2+.04)]+[(.30,-l/2+.04+(l-.08)*i/5) for i in range(1,6)]+[(.26,l/2),(0,l/2)],(x,y,.27),STONE,16,ax(a,pi/2+.03),tint=.7)
# ---------- Blender ağı
def mkobj(acc,name,mats):
    me=bpy.data.meshes.new(name); me.from_pydata(acc.v,[],acc.f); 
    uv=me.uv_layers.new(name='UVMap'); uv.data.foreach_set('uv',np.array([q for u in acc.uv for q in u],np.float32).ravel())
    ca=me.color_attributes.new('Color','BYTE_COLOR','POINT'); ca.data.foreach_set('color_srgb' if 0 else 'color',np.array(acc.c,np.float32).ravel())
    for m in mats: me.materials.append(m)
    me.polygons.foreach_set('material_index',acc.m); me.polygons.foreach_set('use_smooth',[True]*len(acc.f))
    o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o); return o
def mat(name,col):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=.9; b.inputs['Specular IOR Level'].default_value=.1; return m
def mean(n):
    import cv2; im=cv2.imread(f'work/doku/{n}_A.png')[::8,::8,::-1][...,-3:]/255.; return tuple((im**2.2).mean((0,1)))
mats=[mat('stone',mean('stone')),mat('tile',mean('tile')),mat('relief',mean('relief'))]
def purge(o):
    # gömülü/görünmez yüzleri at, normalleri dışa çevir
    bm=bmesh.new(); bm.from_mesh(o.data); 
    bvh=BVHTree.FromBMesh(bm,epsilon=0); dirs=[Vector(d).normalized() for d in[(1,1,1),(-1,1,1),(1,-1,1),(-1,-1,1),(1,1,-1),(-1,1,-1),(1,-1,-1),(-1,-1,-1),(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]]
    dead=[]
    for f in bm.faces:
        n=f.normal; c=f.calc_center_median(); vis=False
        if n.length<.5: dead.append(f);continue
        for p in [c]+[c.lerp(v.co,.96) for v in f.verts]+[f.verts[i-1].co.lerp(f.verts[i].co,.5).lerp(c,.05) for i in range(len(f.verts))]:
            q=p+n*.003
            for d in [n]+[x for x in dirs if x.dot(n)>.25]:
                if bvh.ray_cast(q,d,.35)[0] is None: vis=True;break
            if vis:break
        if c.z<-.2 and n.z<-.5: vis=False
        if not vis: dead.append(f)
    print('faces',len(bm.faces),'dead',len(dead)); bmesh.ops.delete(bm,geom=dead,context='FACES'); bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>4]); bm.to_mesh(o.data); bm.free()
if __name__=='__main__':
    t0=time.time(); E=mkobj(A,'env',mats); purge(E); print('purge',time.time()-t0)
    bpy.context.view_layer.objects.active=E; E.select_set(True)
    bm=bmesh.new(); bm.from_mesh(E.data)
    for e in bm.edges:
        if len(e.link_faces)==2 and e.calc_face_angle(0)>math.radians(56): e.smooth=False
    bm.to_mesh(E.data); bm.free()
    m=E.modifiers.new('wn','WEIGHTED_NORMAL'); m.weight=100; m.keep_sharp=True; bpy.ops.object.modifier_apply(modifier='wn')
    # arazi
    T_=Acc(); na,nr=260,150; rad=[14.2*(900/14.2)**(i/(nr-1)) for i in range(nr)]; pts=[]
    def th(x,y):
        r=math.hypot(x,y); a=math.atan2(x,y); q=r+4*fbm(x*.09,y*.09,3)+2.5*noise(a*3,5)
        s=min(1,max(0,(q-19)/16)); s=s*s*(3-2*s); rid=lambda f,z:1-abs(fbm(x*f+3,y*f+7,z,5))*2.2
        h=-.28+.35*fbm(x*.5,y*.5,1)*min(1,(r-14)/3)-s*(58+16*rid(.03,2))+s*(1-min(1,max(0,(q-60)/40)))*7*rid(.12,9)
        m=min(1,max(0,(r-170)/330)); m=m*m*(3-2*m)
        h+=m*(max(0,rid(.0042,4)-.15)**1.6*205*(.75+.35*sin(a*2+1)))+m*(16*rid(.018,6)+5*rid(.05,2)); return h
    pts=[[(r*sin(j*2*pi/na),r*cos(j*2*pi/na),th(r*sin(j*2*pi/na),r*cos(j*2*pi/na))) for j in range(na)] for r in rad]
    grid(T_,pts,lambda i,j:(0,0),0,closeu=True); Tm=mat('rock',(.33,.27,.21)); To=mkobj(T_,'terrain',[Tm]); 
    if To.data.polygons[0].normal.z<0: To.data.flip_normals()
    # bitki örnekleme
    bm=bmesh.new(); bm.from_mesh(E.data); bv=BVHTree.FromBMesh(bm); bt=BVHTree.FromPolygons([v.co for v in To.data.vertices],[p.vertices for p in To.data.polygons])
    ivy=[];grass=[]
    def leafat(ph,z):
        o=Vector((9*sin(ph),9*cos(ph),z)); h=bv.ray_cast(o,Vector((sin(ph),cos(ph),0)),5.8)
        if h[0] is None or (abs(h[0].x)<4.4 and h[0].y>9): return
        n=h[1] if h[1].dot(o-h[0])>0 else -h[1]; ivy.append([*h[0],*n,rnd.uniform(.6,1.25)])
    for ph0 in [-2.75,-2.6,-1.25,-1.1,-.95,1.55,1.4,.95,.85,2.2,2.35,-.42,.44]+[rnd.uniform(-pi,pi) for _ in range(9)]:
        z=min(ztop(ph0)-.1,10.3); 
        if z<1: continue
        ln=rnd.uniform(2.2,6.5); 
        for b in range(4):
            ph=ph0+rnd.gauss(0,.04); zz_=z; g=rnd.gauss(0,.25)
            for i in range(int(ln*rnd.uniform(.4,1)/.05)):
                zz_-=.05; g+=rnd.gauss(0,.12); g*=.95; ph+=g*.05/13
                if zz_<.1: break
                for _ in range(2): leafat(ph+rnd.gauss(0,.009),zz_+rnd.gauss(0,.10))
    for i in range(9000):
        ph=rnd.uniform(-pi,pi); r=rnd.choice([rnd.uniform(9.5,13),rnd.uniform(14,20),rnd.uniform(14,17)]); x,y=r*sin(ph),r*cos(ph)
        dn=fbm(x*.6,y*.6,8)+ (.16 if r>14 else -.12+.25*max(0,1-ztop(ph)/8))
        if dn<.10: continue
        a=bv.ray_cast(Vector((x,y,1.2)),Vector((0,0,-1)),3); b=bt.ray_cast(Vector((x,y,1.2)),Vector((0,0,-1)),9)
        zc=max([h[0].z for h in(a,b) if h[0] is not None],default=None)
        if zc is None or zc>.12 or zc<-4: continue
        grass.append([x,y,zc,rnd.uniform(.5,1.2)*(1 if r>14 else .6)])
    print('ivy',len(ivy),'grass',len(grass)); yup=lambda q:[q[0],q[2],-q[1]]
    np.savez('work/plants.npz',ivy=np.array([yup(i)+yup(i[3:])+[i[6]] for i in ivy],np.float32),grass=np.array([yup(g)+[g[3]] for g in grass],np.float32))
    bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('work/env.blend')); print('tris',sum(len(p.vertices)-2 for p in E.data.polygons),'verts',len(E.data.vertices),time.time()-t0)
