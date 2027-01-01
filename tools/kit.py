# Mekân yapı takımı: zemin, kaide, kubbeli salon, çevre duvarı, direkler ve ortak eşya
from scene_lib import *
S,TI,RE,WO,TE,CV,CP,DI,LE,GO,MA,LF,PE,PL,LW,LM,SA,BK=range(18)
def ground(A,mat,rmax=17.5,amp=.0,z=-.05,uvs=.5,dirt=.3,step=.6,n=72,f=.45,flat=2.):
    R_=[.2+i*step for i in range(int(rmax/step)+1)]; gz=lambda x,y:z+amp*fbm(x*f,y*f,2)*min(1,max(0,(math.hypot(x,y)-flat)/3)); grid(A,[[(r*sin(j*2*pi/n),r*cos(j*2*pi/n),gz(r*sin(j*2*pi/n),r*cos(j*2*pi/n))) for j in range(n)] for r in R_],lambda i,j:(R_[i]*sin(j*2*pi/n)*uvs,R_[i]*cos(j*2*pi/n)*uvs),mat,[[(.6,0,dirt,1)]*n]*len(R_),closeu=True); return gz
def pave(A,rs,mats=(S,),skip=0.,w=(1.0,1.45),jit=.007,d=0.,dirt=.25):
    for k,(ra,rb) in enumerate(zip(rs,rs[1:])):
        rm=(ra+rb)/2; n=round(2*pi*rm/rnd.uniform(*w)); o=rnd.random(); m=mats[k%len(mats)]
        for i in range(n):
            if rnd.random()>=skip: slab(A,(i+o)/n*2*pi,(i+1+o)/n*2*pi,ra,rb,d+rnd.gauss(0,jit)*(0 if m==20 else 1),m,(lambda u,v:(u*.5,v*.5)) if m==20 else None,**({'bev':.004} if m==20 else {}),dirt=dirt)
def ngon(A,r0,z0,z1,mat,n=8,rin=.05,bev=.03,uv=None,ph=.5):
    for i in range(n): a0,a1=(i-ph)/n*2*pi,(i+1-ph)/n*2*pi; q=lambda r,a:(r*sin(a),r*cos(a)); prism(A,Polygon([q(rin,a0),q(r0,a0),q(r0,a1),q(rin,a1)]),lambda u,v,d:(u,v,d),z1,z0,bev,mat,uv)
def at_(a,cx=0,cy=0):
    X=np.array([cos(a),-sin(a),0]); Y=np.array([sin(a),cos(a),0]); return lambda u,r,z:tuple(np.array([cx,cy,0])+X*u+Y*r+np.array([0,0,z]))
def fr_(a): return np.stack([np.array([cos(a),-sin(a),0]),np.array([0,0,1.]),-np.array([sin(a),cos(a),0])],1)
def torch(A,x,y,z,FI,LMP,s=.5,e=130,a=None):
    lathe(A,[(0,-.14),(.05,-.1),(.10,.05),(.12,.08),(.08,.08),(0,.02)],(x,y,z),LE,10,tint=.2); FI.append((x,y,z+.03,s)); LMP.append((x,y,z+.3,e))
    if a is not None: rod(A,(x,y,z-.10),(x+sin(a)*.4,y+cos(a)*.4,z-.35),.022,LE,6)
def brazier(A,x,y,FI,LMP,h=.75,s=.7,e=170,mat=GO):
    lathe(A,[(0,0),(.26,0),(.22,.05),(.07,.12),(.05,h*.55),(.10,h*.70),(.07,h*.76),(.26,h*.92),(.30,h),(.26,h),(.18,h*.95),(0,h*.93)],(x,y,0),mat,16,uvs=1); FI.append((x,y,h-.02,s)); LMP.append((x,y,h+.4,e))
def barrel(A,x,y,z=0,s=1.): lathe(A,[(0,0),(.26*s,0),(.33*s,.25*s),(.34*s,.45*s),(.33*s,.65*s),(.26*s,.90*s),(.24*s,.90*s),(0,.86*s)],(x,y,z),WO,12,tint=.3); [lathe(A,[(.31*s,(q-.03)*s),(.338*s,(q-.03)*s),(.338*s,(q+.03)*s),(.31*s,(q+.03)*s)],(x,y,z),LE,12) for q in(.16,.73)]
def crate(A,x,y,z,s,rot=0): bx(A,(x,y,z+s/2),(s*1.2,s*.85,s),WO,rot,bev=.03,tint=rnd.uniform(.2,.7)); [bx(A,(x,y,z+q*s),(s*1.23,s*.88,s*.09),WO,rot,bev=.01,tint=.15) for q in(.1,.9)]
def sack(A,x,y,z,s,k=None):
    lathe(A,[(0,0),(.27*s,.02*s),(.31*s,.20*s),(.30*s,.34*s),(.33*s,.38*s),(.29*s,.38*s),(0,.36*s)],(x,y,z),CV,12,uvs=1.2)
def carpet(So,x,y,w,h,a,z=.03): c,s=cos(a),sin(a); f=lambda u,v:(x+(u-.5)*w*c-(v-.5)*h*s,y+(u-.5)*w*s+(v-.5)*h*c); grid(So,[[(*f(i/6,j/8),z+.004*sin(i*2+j)) for i in range(7)] for j in range(9)],lambda i,j:(j/6,i/8),CP,[[(.8,0,0,1)]*7]*9)
def cushion(A,x,y,z,s,rot,mat=TE): bx(A,(x,y,z+.09*s),(.62*s,.62*s,.19*s),mat,rot,bev=.08*s,uvs=.8)
def minar(A,X,Y,z,s): lathe(A,[(.95*s,-3*s),(.95*s,15*s),(1.5*s,15.6*s),(1.5*s,16.4*s),(.8*s,16.4*s),(.75*s,22*s),(1.0*s,22.2*s),(.0,28*s)],(X,Y,z),S,10); alem(A,(X,Y,z+27.8*s),3*s)
def kul(A,x,y,z,s,mn=2):
    bx(A,(x,y,z+3*s),(14*s,14*s,10*s),S,.2); lathe(A,[(6.2*s*cos(t),6.4*s*sin(t)) for t in np.linspace(0,1.55,8)],(x,y,z+9*s),LE,20); lathe(A,[(6.4*s,-1.4*s),(6.4*s,.1*s)],(x,y,z+9*s),S,20)
    for a in range(4): lathe(A,[(3.6*s*cos(t),3.6*s*sin(t)) for t in np.linspace(0,1.55,6)],(x+8*s*sin(a*pi/2+.2),y+8*s*cos(a*pi/2+.2),z+6.4*s),LE,14)
    for a in range(mn): minar(A,x+(-1)**a*10*s,y+(-1 if a>1 else 1)*9*s,z,s)
GT8=[pi/4,-pi/4,3*pi/4,-3*pi/4]; isg=lambda a:any(abs(((a-g)+pi)%(2*pi)-pi)<.05 for g in GT8)
def panel(A,at,rr,x0,x1,z0,z1,mat,uv,n=7,m=7,tint=.7):   # içe bakan, ışığı düzgün taşısın diye bölünmüş düzlem
    X=np.linspace(x0,x1,n); Z=np.linspace(z0,z1,m); grid(A,[[at(x,rr,z) for x in X] for z in Z],lambda i,j:uv(X[j],Z[i]),mat,[[(tint,0,.1,1)]*n]*m)
def hall(A,So,bay,pier='pier',mp=(S,MA),mv=(RE,MA),pl=PL,wall=S,dome_holes=False,win=True,lamps=True,PR=7.6,PH=4.0,DH=4.3,cols=GO,gates=GT8,gw=1.75):
    """kubbeli salon: 8 ayak, kemerler, pencereli kasnak, kubbe, çevre tonozu, 16 göz; kapılar köşegenlerde"""
    pa=[(i+.5)*pi/4 for i in range(8)]; pw=.62 if pier=='pier' else .36
    for a in pa:
        cx,cy=fl(a,PR); X=np.array([cos(a),-sin(a)]); Y=np.array([sin(a),cos(a)]); f=lambda u,v,d:(cx+X[0]*u+Y[0]*v,cy+X[1]*u+Y[1]*v,d)
        if pier=='pier':
            z=0.
            while z<PH-.05:
                h_=min(.52,PH-z); g=.0 if z>.5 else .07; o=rnd.uniform(-.12,.12)
                for lo,hi in((-pw-g,o),(o,pw+g)): prism(A,box(lo,-pw-g,hi,pw+g),f,z+h_,z,.03,mp[int(z/.52)%len(mp)],dirt=max(0,1-z)*.4)
                z+=h_
        else: column(A,cx,cy,0,PH,.30,mp[0])
        for zz,g,hh in((PH,.10,.12),(PH+.12,.17,.14)): prism(A,box(-pw-g,-pw-g,pw+g,pw+g),f,zz+hh,zz,.03,mp[-1])
    SP=PH+.26; ch=2*PR*sin(pi/8); aw=ch/2-pw-.02; AP=PR*cos(pi/8); TOP=SP+aw*1.25+.7
    for i in range(8):
        a=i*pi/4; X=np.array([cos(a),-sin(a)]); Y=np.array([sin(a),cos(a)]); f=lambda u,v,d:(X[0]*u+Y[0]*(AP-d),X[1]*u+Y[1]*(AP-d),v)
        for p in polys(box(-ch/2,SP,ch/2,TOP).difference(Polygon(arch_curve(aw,SP,ratio=.35,extra=.42)).buffer(0))):
            for q in range(4): prism(A,p.intersection(box(-ch/2+q*ch/4,SP,-ch/2+(q+1)*ch/4,TOP)),f,.40,-.40,.02,pl,lambda u,v:(u*.33,v*.33))
        for k,p in enumerate(voussoirs(aw,SP,.42,8,ratio=.35)): prism(A,p,f,.46,-.46,.02,mv[(k//2)%len(mv)])
    DR=6.75*PR/7.6; W=lambda u,v,d:((DR-d)*sin(u/DR),(DR-d)*cos(u/DR),v); C=2*pi*DR; nw=16; z0=TOP; H1=1.7
    grid(A,[[tuple(np.array(fl(j/64*2*pi,1))*(AP/cos(((j/64*2*pi+pi/8)%(pi/4))-pi/8)*(1-t)*.985+DR*t))+(TOP-.9*(1-t)**2,) for j in range(64)] for t in(0,.35,.7,1)],lambda i,j:(j/64*14,i*.3),pl,[[(.7,0,0,1)]*64]*4,closeu=True,flip=True)
    op=unary_union([arcop(DR,(i+.5)/nw*2*pi-pi,.62,z0+.75,base=z0+.28) for i in range(nw)]) if win else Polygon()
    for i in range(32):
        u0,u1=-C/2+i*C/32,-C/2+(i+1)*C/32; prism(A,box(u0,z0,u1,z0+H1).difference(op),W,0,-.7,.012,pl,lambda u,v:(u*.33,v*.33)); prism(A,box(u0,z0-.12,u1,z0+.12),W,.14,-.1,.02,mp[-1]); prism(A,box(u0,z0+H1-.08,u1,z0+H1+.10),W,.14,-.1,.02,cols)
    if win:
        for i in range(nw):
            uc=((i+.5)/nw*2*pi-pi)*DR
            for dx in(-.31,0,.31): prism(A,box(uc+dx-.02,z0+.28,uc+dx+.02,z0+1.35),W,-.30,-.36,.004,WO)
            for zz in(.62,.95): prism(A,box(uc-.6,z0+zz-.02,uc+.6,z0+zz+.02),W,-.30,-.36,.004,WO)
    DZ=z0+H1+.1; nd=64 if dome_holes else 48; nt=18 if dome_holes else 11; T=np.linspace(0,pi/2*.86,nt)
    for R_,hh,fl_,m,uvk in((DR+.02,DH,False,pl,.24),(DR+.5,DH+.4,True,LE,.6)):
        V=[((R_)*cos(t)*sin(j/nd*2*pi),(R_)*cos(t)*cos(j/nd*2*pi),DZ+hh*sin(t)) for t in T for j in range(nd)]; F=[];U=[]
        for i in range(nt-1):
            for j in range(nd):
                if dome_holes and i%3==1 and i<15 and (j+(i//3)*2)%4==0: continue
                k=(j+1)%nd; q=[i*nd+j,i*nd+k,(i+1)*nd+k,(i+1)*nd+j]; u=[(j/nd*12,i*uvk),((j+1)/nd*12,i*uvk),((j+1)/nd*12,(i+1)*uvk),(j/nd*12,(i+1)*uvk)]
                if fl_: q=q[::-1];u=u[::-1]
                F.append(q);U.append(u)
        A.add(V,F,U,[(.8,0,0,1)]*len(V),m)
    tz=lambda r:4.6+2.85*math.sqrt(max(0,1-min(1,max(0,(r-7.9)/5.75))**2)); n=96; rs=[7.9,8.3,8.9,9.6,10.4,11.2,12.0,12.7,13.2,13.65]
    grid(A,[[(r*sin(j/n*2*pi),r*cos(j/n*2*pi),tz(r)) for j in range(n)] for r in rs],lambda i,j:(j/n*22,i*.23),pl,[[(.7,0,.1,1)]*n]*len(rs),closeu=True,flip=True); grid(A,[[(r*sin(j/n*2*pi),r*cos(j/n*2*pi),z) for j in range(n)] for r,z in((7.3,TOP+.1),(9.5,TOP+.0),(15.2,6.1))],lambda i,j:(j/n*30,i*2),LE,None,closeu=True)
    R=13.6; W=cyl(R); bays=[]; ops=[]
    for i in range(16):
        a=(i*pi/8+pi)%(2*pi)-pi; g=any(abs(((a-q)+pi)%(2*pi)-pi)<.05 for q in gates); bays.append((i,a,g))
        for aa in((a,-a) if abs(abs(a)-pi)<.01 else (a,)): ops.append(arcop(R,aa,gw if g else 1.95,2.1 if g else 1.75,base=-.1 if g else .75))
    ringwall(A,R,1.0,4.7,unary_union(ops),wall,width=(.9,1.6),dirt=.4); k=0
    for i,a,g in bays:
        X=np.array([cos(a),-sin(a)]); Y=np.array([sin(a),cos(a)]); at=at_(a)
        if g:
            for p in voussoirs(gw,2.1,.40,8): prism(A,affinity.translate(Polygon(p),a*R,0),W,.10,-1.05,.03,mp[-1])
            for s in(-1,1): prism(A,box(R+.9,-.2,R+4.5,4.6),lambda u,v,d,s=s:(X[0]*s*(gw+.2-d)+Y[0]*u,X[1]*s*(gw+.2-d)+Y[1]*u,v),0,-.6,.02,wall)
            prism(A,box(-2.2,R+.9,2.2,R+4.5),lambda u,v,d:(X[0]*u+Y[0]*v,X[1]*u+Y[1]*v,d),4.9,4.6,.02,wall); continue
        for p in voussoirs(1.95,1.75,.30,9): prism(A,affinity.translate(Polygon(p),a*R,0),W,.08,-.5,.025,mv[k%len(mv)])
        panel(A,at,R+1.75,-2.1,2.1,-.1,5.0,pl,lambda u,v:(u*.33,v*.33),9,10); 
        for s in(-1,1): Zs=np.linspace(-.1,5.,9); Rs=np.linspace(R+.2,R+1.8,4); grid(A,[[at(s*2.05,rr_,z) for rr_ in Rs] for z in Zs],lambda i,j:(Rs[j]*.5,Zs[i]*.5),wall,[[(.4,0,.1,1)]*4]*9,flip=s>0)
        bx(A,at(0,R+1.0,4.85),(4.2,1.7,.1),wall,-a); bay(k,a,at,R,-a); k+=1
    return {'bay':[tuple(np.array(fl(a_,R-.1))*1.)+(3.0,) for i_,a_,g_ in bays if not g_],'pa':pa,'AP':AP,'TOP':TOP,'DZ':DZ,'SP':SP,'aw':aw,'tz':tz}
def flat_th(z=-.1,hill=3.,r0=24.,sea=None):
    def th(x,y):
        r=math.hypot(x,y); s=min(1,max(0,(r-r0)/60)); return z+s*(hill*fbm(x*.02,y*.02,3))-s
    return th
def run(name,A,th,sky,LMP,FI=(),So=None,LV=(),**k):
    import re; t=open('src/sky.js').read(); E=re.findall(r'sun: new THREE.Vector3\(([^)]*)\).*?col: new THREE.Vector3\(([^)]*)\).multiplyScalar\(([\d.]+)\)',t)[sky]; s=[float(q) for q in E[0].split(',')]; c=[float(q)*float(E[2]) for q in E[1].split(',')]
    json.dump([[x,z,-y,q] for x,y,z,q in FI][:32],open(f'work/{name}_fires.json','w')); json.dump([[float(q) for q in l] for l in LMP],open(f'work/{name}_lmp.json','w')); finish(A,name,th,tuple(s),tuple(c),sky,LMP,soft=So,leaves=LV,**k)
def start(seed): bpy.ops.wm.read_factory_settings(use_empty=True); rnd.seed(seed); return Acc(),Acc(),[],[],[]
