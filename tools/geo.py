import numpy as np, math, random
from shapely.geometry import Polygon, box, LineString
from shapely.ops import unary_union
from shapely import affinity
rnd=random.Random(5)
sin,cos,pi=math.sin,math.cos,math.pi
_g=np.random.default_rng(3).random((64,64,64))
def noise(x,y,z=0.):
    i,j,k=(math.floor(a) for a in(x,y,z)); f=[a-math.floor(a) for a in(x,y,z)]; f=[t*t*(3-2*t) for t in f]; s=0
    for a in(0,1):
        for b in(0,1):
            for c in(0,1): s+=_g[(i+a)%64,(j+b)%64,(k+c)%64]*(f[0] if a else 1-f[0])*(f[1] if b else 1-f[1])*(f[2] if c else 1-f[2])
    return s*2-1
def fbm(x,y,z=0.,o=4):
    s=0;a=.5
    for n in range(o): s+=a*noise(x,y,z); x*=2.03;y*=2.03;z*=2.03;a*=.5
    return s
class Acc:
    def __init__(s): s.v=[];s.f=[];s.uv=[];s.c=[];s.m=[]
    def add(s,verts,faces,uvs,cols,mat):
        o=len(s.v); s.v+=verts; s.c+=cols
        for f,u in zip(faces,uvs): s.f.append([i+o for i in f]); s.uv.append(u); s.m.append(mat)
def clean(p):
    P=[tuple(q) for q in p]; 
    if P[0]==P[-1]: P=P[:-1]
    out=[]
    for i,q in enumerate(P):
        a=out[-1] if out else P[-1]
        if math.dist(a,q)>.012: out.append(q)
    if len(out)>2 and math.dist(out[0],out[-1])<.012: out.pop()
    A=sum(out[i-1][0]*out[i][1]-out[i][0]*out[i-1][1] for i in range(len(out)))
    return out if A>0 else out[::-1]
def inset(P,b):
    n=len(P);R=[]
    for i in range(n):
        a,p,c=P[i-1],P[i],P[(i+1)%n]
        d1=np.subtract(p,a);d2=np.subtract(c,p);d1=d1/np.linalg.norm(d1);d2=d2/np.linalg.norm(d2)
        n1=np.array([-d1[1],d1[0]]);n2=np.array([-d2[1],d2[0]]);m=n1+n2;q=max(.35,m@n1) if m@n1>0 else .35
        R.append(tuple(np.array(p)+m/q*b))
    return R
def polys(g):
    if g.is_empty: return []
    if g.geom_type=='Polygon': return [g]
    return [p for p in getattr(g,'geoms',[]) if p.geom_type=='Polygon']
def prism(acc,poly,fmap,d0,d1,bev=.025,mat=0,uv=None,tint=None,rand=True,back=True,dirt=0.):
    if getattr(poly,'geom_type','Polygon')!='Polygon':
        for q in polys(poly): prism(acc,q,fmap,d0,d1,bev,mat,uv,tint,rand,back,dirt)
        return
    if getattr(poly,'is_empty',False): return
    P=clean(poly.exterior.coords if hasattr(poly,'exterior') else poly); n=len(P)
    if n<3: return
    b=min(bev,.3*math.sqrt(abs(Polygon(P).area)))
    I=inset(P,b)
    if not Polygon(I).is_valid: I=inset(P,b*.3)
    ou,ov=(rnd.random()*7,rnd.random()*7) if rand else (0,0)
    U=uv or (lambda a,b_:(a*.5+ou,b_*.5+ov))
    t=tint if tint is not None else rnd.uniform(.25,.95)
    rings=[(I,d0),(P,d0-b),(P,d1+b),(I,d1)] if back else [(I,d0),(P,d0-b),(P,d1)]
    V=[];Cc=[]
    for k,(Q,d) in enumerate(rings):
        for q in Q:
            V.append(tuple(fmap(q[0],q[1],d))); Cc.append((t,1. if k in(1,2) and (back or k==1) else 0.,dirt,1.))
    F=[list(range(n))];UV=[[U(*q) for q in I]]
    k=max(range(n),key=lambda i:abs(np.cross(np.subtract(P[i],P[i-1]),np.subtract(P[(i+1)%n],P[i]))) if 0 else abs((P[i][0]-P[i-1][0])*(P[(i+1)%n][1]-P[i][1])-(P[i][1]-P[i-1][1])*(P[(i+1)%n][0]-P[i][0])))
    p_,q_,r_=(np.array(fmap(*P[j%n],d0)) for j in(k-1,k,k+1)); nn=np.cross(q_-p_,r_-q_)
    sg=1 if (P[k][0]-P[k-1][0])*(P[(k+1)%n][1]-P[k][1])-(P[k][1]-P[k-1][1])*(P[(k+1)%n][0]-P[k][0])>0 else -1
    flip=sg*nn@(np.array(fmap(*P[k],d0))-np.array(fmap(*P[k],d1)))<0
    per=[0]
    for i in range(n): per.append(per[-1]+math.dist(P[i],P[(i+1)%n]))
    for k in range(len(rings)-1):
        for i in range(n):
            j=(i+1)%n; F.append([k*n+i,(k+1)*n+i,(k+1)*n+j,k*n+j])
            if k==0: UV.append([U(*I[i]),U(*P[i]),U(*P[j]),U(*I[j])])
            else:
                a,b2=rings[k][1],rings[k+1][1]; UV.append([U(per[i],a),U(per[i],b2),U(per[i+1],b2),U(per[i+1],a)])
    if back: F.append([3*n+i for i in range(n)][::-1]); UV.append([U(*I[i]) for i in range(n)][::-1])
    if flip: F=[f[::-1] for f in F];UV=[u[::-1] for u in UV]
    acc.add(V,F,UV,Cc,mat)
def grid(acc,pts,uvs,mat,cols=None,closeu=False,flip=False):
    nv,nu=len(pts),len(pts[0]); V=[tuple(p) for r in pts for p in r]; C=[tuple(c) for r in cols for c in r] if cols else [(.6,0,0,1)]*len(V)
    F=[];U=[]
    for i in range(nv-1):
        for j in range(nu if closeu else nu-1):
            k=(j+1)%nu; f=[i*nu+j,i*nu+k,(i+1)*nu+k,(i+1)*nu+j]; ju=j+1
            g=lambda a,b:uvs(a,b)
            u=[g(i,j),g(i,ju),g(i+1,ju),g(i+1,j)]
            if flip: f=f[::-1];u=u[::-1]
            F.append(f);U.append(u)
    acc.add(V,F,U,C,mat)
def lathe(acc,prof,center,mat,seg=20,axis=None,uvs=.5,tint=.6,phase=0.,flute=0):
    # prof: (r,h) alttan üste
    cx,cy,cz=center; R=axis if axis is not None else np.eye(3); L=[0]
    for a,b in zip(prof,prof[1:]): L.append(L[-1]+math.dist(a,b))
    pts=[]
    for r,h in prof:
        row=[]
        for j in range(seg):
            a=2*pi*j/seg+phase; row.append(np.array([cx,cy,cz])+R@np.array([r*cos(a),r*sin(a),h]))
        pts.append(row)
    rm=max(p[0] for p in prof)
    grid(acc,pts,lambda i,j:(2*pi*rm*j/seg*uvs,L[i]*uvs),mat,[[(tint,0,0,1)]*seg for _ in prof],closeu=True)
def arch_curve(w,spring,ratio=.6,extra=0.,n=12):
    # sivri kemer: sağ üzengiden sol üzengiye noktalar
    c=ratio*w; r=w+c+extra; top=math.acos(c/r); R=[(-c+r*cos(top*i/n),spring+r*sin(top*i/n)) for i in range(n+1)]
    return R+[(-x,z) for x,z in R[-2::-1]]
def arch_poly(w,spring,ratio=.6,extra=0.,base=0.):
    A=arch_curve(w,spring,ratio,extra); return unary_union([Polygon(A).buffer(0),box(-w,base,w,spring+.001)])
def voussoirs(w,spring,t,n,ratio=.6,extra=0.):
    c=ratio*w; r0=w+c+extra; r1=r0+t; a0=math.acos(c/r0); a1=math.acos(c/r1); out=[]
    for i in range(n):
        p0,p1=a0*i/n,a0*(i+1)/n; q0,q1=(a1*i/n,a1*(i+1)/n)
        m=lambda r,a:(-c+r*cos(a),spring+r*sin(a))
        last=i==n-1
        k=[m(r0,p0),m(r1,q0),m(r1,(q0+q1)/2),m(r1,q1),m(r0,p1),m(r0,(p0+p1)/2)]
        out.append(k); out.append([(-x,z) for x,z in k][::-1])
    return out
def chip(p):
    # köşe kırığı
    P=clean(p.exterior.coords)
    if len(P)!=4 or rnd.random()>.45: return p
    i=rnd.randrange(4);q=P[i];a=P[i-1];b=P[(i+1)%4];s=rnd.uniform(.04,.16)
    la,lb=math.dist(q,a),math.dist(q,b); s=min(s,la*.3,lb*.3)
    A=[q[k]+(a[k]-q[k])/la*s for k in(0,1)];B=[q[k]+(b[k]-q[k])/lb*s*rnd.uniform(.5,1.3) for k in(0,1)]
    M=[(A[k]+B[k])/2+(q[k]-(A[k]+B[k])/2)*rnd.uniform(-.1,.4) for k in(0,1)]
    return Polygon(P[:i]+[tuple(A),tuple(M),tuple(B)]+P[i+1:])
