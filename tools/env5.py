# 5. mekân: Kapalıçarşı. Kubbeli bedesten; savunulan: hazine sandığı
from scene_lib import *
bpy.ops.wm.read_factory_settings(use_empty=True); rnd.seed(55); A=Acc(); So=Acc(); S,TI,RE,WO,TE,CV,CP,DI,LE,GO,MA,LF,PE,PL,LW,LM=range(16)
UR=[.2+.5*i for i in range(31)]; grid(A,[[(r*sin(j*pi/36),r*cos(j*pi/36),-.05) for j in range(72)] for r in UR],lambda i,j:(UR[i]*sin(j*pi/36)*.5,UR[i]*cos(j*pi/36)*.5),S,[[(.2,0,1,1)]*72]*31,closeu=True)
rr_=[2.6,3.5,4.4,5.4,6.5,7.6,8.7,9.9,11.1,12.3,13.6,15.2]
for ra,rb in zip(rr_,rr_[1:]):
    rm=(ra+rb)/2; n=round(2*pi*rm/rnd.uniform(1.0,1.4)); o=rnd.random(); m=MA if ra in(3.5,7.6) else S
    for i in range(n): slab(A,(i+o)/n*2*pi,(i+1+o)/n*2*pi,ra,rb,rnd.gauss(0,.006),m,dirt=.25)
for r0,h0,h1 in((2.84,-.1,.17),(1.95,.17,.34)):
    for i in range(8):
        a0,a1=(i-.5)/8*2*pi,(i+.5)/8*2*pi; q=lambda r,a:(r*sin(a),r*cos(a)); prism(A,Polygon([q(.05,a0),q(r0,a0),q(r0,a1),q(.05,a1)]),lambda u,v,d:(u,v,d),h1,h0,.03,MA)
for i in range(8): prism(A,Polygon([fl((i-.5)/8*2*pi,1.42),fl((i-.5)/8*2*pi,1.72),fl((i+.5)/8*2*pi,1.72),fl((i+.5)/8*2*pi,1.42)]),lambda u,v,d:(u,v,d),.352,.30,.004,TI,lambda u,v:(u*.5,v*.5))
# hazine sandığı
cz=.35; w,d,h=1.55,.95,.62
for x0 in np.linspace(-w/2,w/2,8)[:-1]:
    for y in(-d/2+.035,d/2-.035): bx(A,(x0+w/14,y,cz+h/2),(w/7-.004,.07,h),WO,bev=.008,tint=rnd.uniform(.2,.6))
for s in(-1,1): bx(A,(s*(w/2-.035),0,cz+h/2),(.07,d,h),WO,bev=.01,tint=.4)
bx(A,(0,0,cz+.05),(w,d,.1),WO)
for x in(-.62,0,.62):
    for y in(-1,1): bx(A,(x,y*(d/2+.008),cz+h/2),(.09,.02,h+.02),GO,bev=.006); 
for zc in(.03,h-.03):
    for y in(-1,1): bx(A,(0,y*(d/2+.006),cz+zc),(w+.03,.02,.06),GO,bev=.006)
    for s in(-1,1): bx(A,(s*(w/2+.006),0,cz+zc),(.02,d+.03,.06),GO,bev=.006)
lathe(A,[(.0,-.02),(.11,-.02),(.12,.0),(.09,.02),(.03,.035),(0,.04)],(0,-d/2-.02,cz+h*.62),GO,18,np.array([[1,0,0],[0,0,-1],[0,1,0]]).T,1,.9)
ln=10; LR=d/2; tl=D2(-62)   # açık kapak (arkaya yatık yarım silindir)
def lid(a,x,r=LR): p=np.array([x,-LR+LR-r*cos(a),r*sin(a)*.8]); M_=np.array(Euler((tl,0,0)).to_matrix()); q=M_@(p-np.array([0,LR,0])); return tuple(q+np.array([0,LR,cz+h+.02]))
for r_,fp in((LR,False),(LR-.05,True)): grid(A,[[lid(pi*i/ln,x,r_) for x in np.linspace(-w/2,w/2,9)] for i in range(ln+1)],lambda i,j:(j*.2,i*.14),WO,[[(.35+.3*(i%2),0,.1,1)]*9 for i in range(ln+1)],flip=fp)
for s in(-1,1): grid(A,[[lid(pi*i/ln,s*w/2,r_) for i in range(ln+1)] for r_ in(LR,.02)],lambda i,j:(j*.1,i*.4),WO); grid(A,[[lid(pi*i/ln,s*w/2,r_) for i in range(ln+1)] for r_ in(LR,.02)],lambda i,j:(j*.1,i*.4),WO,flip=True)
for x in(-.62,0,.62):
    for fp in(0,1): grid(A,[[lid(pi*i/ln,x+dx,LR+.012-fp*.004) for dx in(-.045,.045)] for i in range(ln+1)],lambda i,j:(j*.1,i*.1),GO,[[(.9,0,0,1)]*2]*(ln+1),flip=bool(fp))
P=[[(w*.47*(2*j/16-1),d*.45*(2*i/10-1),cz+h-.10+.26*max(0,1-(2*j/16-1)**2)*max(0,1-(2*i/10-1)**2)+.03*noise(i*.9,j*.9)) for j in range(17)] for i in range(11)]; grid(A,P,lambda i,j:(j*.1,i*.1),GO,[[(rnd.uniform(.5,1),0,.25*rnd.random(),1) for _ in range(17)] for _ in range(11)])
def coin(p,t=None):
    n=np.array([rnd.gauss(0,.35),rnd.gauss(0,.35),1]) if t is None else np.array(t,float); n/=np.linalg.norm(n); x=np.cross(n,[1,.1,0]);x/=np.linalg.norm(x); lathe(So,[(0,.004),(.030,.004),(.036,.006),(.038,0),(.036,-.006),(0,-.004)],p,GO,9,np.stack([x,np.cross(n,x),n],1),1,rnd.uniform(.7,1))
for _ in range(150): i,j=rnd.randrange(1,10),rnd.randrange(1,16); q=np.array(P[i][j]); coin(q+[rnd.gauss(0,.03),rnd.gauss(0,.03),.012])
for _ in range(110): a=rnd.random()*6.28; r=rnd.uniform(.9,1.75); x,y=fl(a,r); coin((x*.95+0,y*.8,.362+.006*rnd.random()),(rnd.gauss(0,.08),rnd.gauss(0,.08),1))
for x,y,s in((-.98,-.45,.55),(1.02,.25,.65),(.95,-.55,.42),(-1.05,.5,.6)): pot(A,x,y,.34,s,GO if x<0 else TI)
for k,(x,y) in enumerate(((.35,-.1),(-.3,.05),(.05,.2),(-.5,-.15))): lathe(So,[(0,0),(.045,.03),(.05,.06),(.02,.09),(0,.095)],(x,y,P[5][8][2]-.02),LM,8,tint=.9)
# 8 ayak + kemerler
PR=7.6; PH=4.0; pa=[(i+.5)*pi/4 for i in range(8)]; pw=.62
for a in pa:
    cx,cy=fl(a,PR); X=np.array([cos(a),-sin(a)]); Y=np.array([sin(a),cos(a)]); z=0.; f=lambda s,t,dx,dy:None
    while z<PH-.05:
        h_=min(.52,PH-z); g=.0 if z>.5 else .07
        for sx in(-1,1):
            o=rnd.uniform(-.12,.12) if sx<0 else o
            lo,hi=(-pw-g,o) if sx<0 else (o,pw+g); prism(A,box(lo,-pw-g,hi,pw+g),lambda u,v,d:(cx+X[0]*u+Y[0]*v,cy+X[1]*u+Y[1]*v,d),z+h_,z,.03,S if int(z/.52)%2 else MA,dirt=max(0,1-z)*.4)
        z+=h_
    for zz,g,hh in((PH,.10,.12),(PH+.12,.17,.14)): prism(A,box(-pw-g,-pw-g,pw+g,pw+g),lambda u,v,d:(cx+X[0]*u+Y[0]*v,cy+X[1]*u+Y[1]*v,d),zz+hh,zz,.03,MA)
SP=PH+.26; ch=2*PR*sin(pi/8); aw=ch/2-pw-.02; AP=PR*cos(pi/8); TOP=SP+aw*1.25+.7
for i in range(8):   # ayaklar arası sivri kemer
    a=i*pi/4; X=np.array([cos(a),-sin(a)]); Y=np.array([sin(a),cos(a)]); f=lambda u,v,d:(X[0]*u+Y[0]*(AP-d),X[1]*u+Y[1]*(AP-d),v)
    for p in polys(box(-ch/2,SP,ch/2,TOP).difference(Polygon(arch_curve(aw,SP,ratio=.35,extra=.42)).buffer(0))): 
        for q in range(4): 
            for pp in polys(p.intersection(box(-ch/2+q*ch/4,SP,-ch/2+(q+1)*ch/4,TOP))): prism(A,pp,f,.40,-.40,.02,PL,lambda u,v:(u*.33,v*.33))
    for k,p in enumerate(voussoirs(aw,SP,.42,8,ratio=.35)): prism(A,p,f,.46,-.46,.02,RE if (k//2)%2 else MA)
    for s in(-1,1):   # kemerden küreye geçiş (pandantif)
        pass
# kasnak ve pencereli kubbe
DR=6.75; W=lambda u,v,d:((DR-d)*sin(u/DR),(DR-d)*cos(u/DR),v); C=2*pi*DR; nw=16; z0=TOP; H1=1.7
grid(A,[[tuple(np.array(fl(j/64*2*pi,1))*(AP/cos(((j/64*2*pi+pi/8)%(pi/4))-pi/8)*(1-t)*.985+DR*t))+(TOP-.9*(1-t)**2,) for j in range(64)] for t in(0,.35,.7,1)],lambda i,j:(j/64*14,i*.3),PL,[[(.7,0,0,1)]*64]*4,closeu=True,flip=True)
op=unary_union([arcop(DR,(i+.5)/nw*2*pi-pi,.62,z0+.75,base=z0+.28) for i in range(nw)])
for i in range(32): u0,u1=-C/2+i*C/32,-C/2+(i+1)*C/32; 
for i in range(32):
    u0,u1=-C/2+i*C/32,-C/2+(i+1)*C/32; 
    for p in polys(box(u0,z0,u1,z0+H1).difference(op)): prism(A,p,W,0,-.7,.012,PL,lambda u,v:(u*.33,v*.33))
    prism(A,box(u0,z0-.12,u1,z0+.12),W,.14,-.1,.02,MA); prism(A,box(u0,z0+H1-.08,u1,z0+H1+.10),W,.14,-.1,.02,GO)
for i in range(nw):  # pencere şebekesi
    uc=((i+.5)/nw*2*pi-pi)*DR
    for dx in(-.31,0,.31): prism(A,box(uc+dx-.02,z0+.28,uc+dx+.02,z0+1.35),W,-.30,-.36,.004,WO)
    for zz in(.62,.95): prism(A,box(uc-.6,z0+zz-.02,uc+.6,z0+zz+.02),W,-.30,-.36,.004,WO)
nd=48; DZ=z0+H1+.1
D_=[[((DR+.02)*cos(t)*sin(j/nd*2*pi),(DR+.02)*cos(t)*cos(j/nd*2*pi),DZ+4.3*sin(t)) for j in range(nd)] for t in np.linspace(0,pi/2*.86,11)]; grid(A,D_,lambda i,j:(j/nd*12,i*.24),PL,[[(.8,0,0,1)]*nd]*11,closeu=True); D2_=[[((DR+.5)*cos(t)*sin(j/nd*2*pi),(DR+.5)*cos(t)*cos(j/nd*2*pi),DZ+4.7*sin(t)) for j in range(nd)] for t in np.linspace(0,pi/2*.87,9)]; grid(A,D2_,lambda i,j:(j/nd*20,i*.7),LE,None,closeu=True,flip=True)
for i in range(24):  # kubbe kuşakları
    a=i/24*2*pi; pts=[((DR-.03)*cos(t)*sin(a),(DR-.03)*cos(t)*cos(a),DZ+4.27*sin(t)) for t in np.linspace(.02,pi/2*.84,8)]
    if i%3==0:
        for p,q in zip(pts,pts[1:]): rod(A,p,q,.05,GO,5,tint=.7)
# çevre tonozu
n=96; tz=lambda r:4.6+2.85*math.sqrt(max(0,1-min(1,max(0,(r-7.9)/5.75))**2))
rs=[7.9,8.3,8.9,9.6,10.4,11.2,12.0,12.7,13.2,13.65]; grid(A,[[(r*sin(j/n*2*pi),r*cos(j/n*2*pi),tz(r)) for j in range(n)] for r in rs],lambda i,j:(j/n*22,i*.23),PL,[[(.7,0,.1,1)]*n]*len(rs),closeu=True,flip=True)
grid(A,[[(r*sin(j/n*2*pi),r*cos(j/n*2*pi),z) for j in range(n)] for r,z in((7.3,TOP+.1),(9.5,TOP+.0),(15.2,6.1))],lambda i,j:(j/n*30,i*2),LE,None,closeu=True)
for i in range(16):  # tonoz kaburgaları
    a=(i+.5)*pi/8; w_=.17
    for r0,r1 in zip(rs,rs[1:]): 
        P0=[(r,tz(r)-.02) for r in(r0,r1)]; q=lambda r,z,s,d:(r*sin(a)+s*w_*cos(a),r*cos(a)-s*w_*sin(a),z-d); grid(A,[[q(*P0[k],s,d_) for s,d_ in((-1,0),(-1,.16),(1,.16),(1,0))] for k in(0,1)],lambda i_,j:(j*.2,i_*.4),MA,[[(.8,0,0,1)]*4]*2,flip=True)
# dış duvar: 16 göz, dört kapı
R=13.6; W=cyl(R); GT=[pi/4,-pi/4,3*pi/4,-3*pi/4]; isg=lambda a:any(abs(((a-g)+pi)%(2*pi)-pi)<.05 for g in GT); bw=R*pi/8
ops=[]
for i in range(16):
    a=(i*pi/8+pi)%(2*pi)-pi; g=isg(a)
    for k in(0,1) if abs(abs(a)-pi)<.01 else (0,): aa=a if k==0 else -a; ops.append(arcop(R,aa,1.75 if g else 1.95,2.1 if g else 1.75,base=-.1 if g else .75))
ops=unary_union(ops); ringwall(A,R,1.0,4.7,ops,S,width=(.9,1.6),dirt=.4)
FI=[];LMP=[(0,0,2.4,260)]
def shelf(a,k):   # dükkân: tezgâh, raflar ve mallar
    X=np.array([cos(a),-sin(a),0]); Y=np.array([sin(a),cos(a),0]); at=lambda u,r,z:tuple(X*u+Y*r+np.array([0,0,z])); rot=-a
    bx(A,at(0,R+.35,.70),(3.8,1.1,.10),WO,rot,bev=.02,tint=.6); bx(A,at(0,R-.12,.36),(3.8,.10,.66),WO,rot,bev=.02,tint=.3)
    for u in(-1.2,-.4,.4,1.2): bx(A,at(u,R-.18,.38),(.66,.03,.44),TI if k%2 else WO,rot,bev=.012,uvs=.6)
    Xs=np.linspace(-2.1,2.1,9); Zs=np.linspace(-.1,5.,10); grid(A,[[at(x_,R+1.75,z_) for x_ in Xs] for z_ in Zs],lambda i_,j_:(Xs[j_]*.33,Zs[i_]*.33),PL,[[(.7,0,.1,1)]*9]*10); 
    for s in(-1,1): prism(A,box(R+.2,-.1,R+1.8,5.0),lambda u,v,d:at(s*(2.05-d),u,v),0,-.1,.01,WO,lambda u,v:(v*.5,u*.5),tint=.3)
    bx(A,at(0,R+1.0,4.85),(4.2,1.7,.1),WO,rot)
    for z in(1.55,2.15,2.75): bx(A,at(0,R+1.45,z),(3.9,.5,.05),WO,rot,bev=.01,tint=.6)
    if k%4==0:    # kumaş topları
        for z in(1.58,2.18,2.78):
            u=-1.75
            while u<1.75:
                r=rnd.uniform(.09,.13); c=rnd.randrange(8); U=lambda i,j,c=c:(c/8+.02+.085*((j*.41)%1),.15+.5*((i*.31)%1))
                M_=np.stack([X,np.array([0,0,1.]),-Y],1); lathe(So,[(0,0),(r,.0),(r,.52),(0,.52)],at(u+r,R+1.72,z+r),PE,9,M_,1,.8); 
                So.uv[-27:]=[[(c/8+.02+.08*((q*37%10)/10),.2+.5*((q*13%10)/10)) for q in range(4)] for _ in range(27)]; u+=2*r+.015
        for q in range(3):   # tezgâhta açılmış kumaş
            c=(k+q*3)%8; u=-1.2+q*1.2; strip(So,[[at(u+w_*.30,R+.80-t*1.02 if t<1 else R-.22-.02*sin(t*9+w_*2),.77+.012*sin(t*8+w_*3) if t<1 else .77-(t-1)*.62) for w_ in np.linspace(-1,1,7)] for t in(0,.35,.7,.97,1.0,1.35,1.8)],PE,lambda i,j,c=c:(c/8+.02+.085*(j/6),.15+i*.1),(.8,0,0,1))
    elif k%4==1:  # bakır ve pirinç
        for z in(.76,1.58,2.18,2.78):
            for q in range(6): u=-1.6+q*.64+rnd.gauss(0,.05); pot(So if z>1 else A,*at(u,R+(1.45 if z>1 else .35),z),rnd.uniform(.55,.85),GO)
        for q in range(4): p=at(-1.4+q*.9,R+.25,3.3); lathe(So,[(.0,0),(.20,.0),(.24,.02),(.22,.03),(.06,.05),(0,.05)],p,GO,16,np.stack([X,np.array([0,0,1.]),-Y],1),2)
    elif k%4==2:  # baharat ve çini
        for q in range(5):
            u=-1.55+q*.78; c=[1,5,0,7,4][q]; lathe(A,[(0,0),(.27,.02),(.31,.20),(.30,.34),(.33,.38),(.29,.38),(0,.36)],at(u,R+.35,.75),CV,14,uvs=1.2); lathe(So,[(.28,.36),(.19,.46),(.07,.56),(0,.58)],at(u,R+.35,.75),PE,14,tint=.9); m=14*3; So.uv[-m:]=[[(c/8+.03+.07*((g*7%5)/5),.35+.3*((g*3%7)/7)) for g in range(4)] for _ in range(m)]
        for z in(1.58,2.18,2.78):
            for q in range(7): u=-1.65+q*.55; pot(So,*at(u,R+1.45,z),rnd.uniform(.55,.8),TI if q%2 else MA,2.)
    else:   # halılar
        for q,(u,z) in enumerate(((-1.25,1.05),(0,1.05),(1.25,1.05))): 
            strip(So,[[at(u+(g-.5)*1.15,R+1.2+.02*sin(g*7+t*5),z+2.6*(1-t)) for g in np.linspace(0,1,5)] for t in np.linspace(0,1,7)],CP,lambda i,j:(j/4,i/6),(.8,0,0,1))
        for q in range(6): u=-1.6+q*.62; M_=np.stack([X,np.array([0,0,1.]),-Y],1); lathe(So,[(0,-.45),(.13,-.45),(.13,.45),(0,.45)],at(u,R+.35,.89),CP,12,M_,1.1)
k=0
for i in range(16):
    a=i*pi/8
    if isg(a):
        for p in voussoirs(1.75,2.1,.40,8): prism(A,affinity.translate(Polygon(p),((a+pi)%(2*pi)-pi)*R,0),W,.10,-1.05,.03,MA)
        X=np.array([cos(a),-sin(a)]); Y=np.array([sin(a),cos(a)])
        for s in(-1,1): prism(A,box(R+.9,-.2,R+4.5,4.6),lambda u,v,d,s=s:(X[0]*s*(1.95-d)+Y[0]*u,X[1]*s*(1.95-d)+Y[1]*u,v),0,-.6,.02,S)
        prism(A,box(-2.2,R+.9,2.2,R+4.5),lambda u,v,d:(X[0]*u+Y[0]*v,X[1]*u+Y[1]*v,d),4.9,4.6,.02,S)
        continue
    for p in voussoirs(1.95,1.75,.30,9): prism(A,affinity.translate(Polygon(p),((a+pi)%(2*pi)-pi)*R,0),W,.08,-.5,.025,RE if k%2 else MA)
    shelf(a,k); k+=1; p=fl(a,12.0); q_=fl(a,12.5)
    FI.append((*fl(a,12.0),2.92,.16)); LMP.append((*fl(a,12.0),2.9,70)); hang(So,(*fl(a,12.0),3.0),tz(12.0),1.2)
for a in pa:
    p=fl(a+pi/8,AP); hang(So,(*p,4.15),SP+aw*1.2,1.5); FI.append((*p,4.05,.18)); LMP.append((*p,4.0,80))
# avize: halka ve kandiller
rod(So,(0,0,6.6),(0,0,DZ+4),.02,GO,6)
for r_,z in((2.6,6.0),(1.5,6.5)):
    P=[[((r_+dr)*sin(j/40*2*pi),(r_+dr)*cos(j/40*2*pi),z+dz) for j in range(40)] for dr,dz in((-.03,0),(0,.05),(.03,0),(0,-.05),(-.03,0))]; grid(So,P,lambda i,j:(j*.2,i*.05),GO,None,closeu=True)
    for i in range(6): a=i/6*2*pi; rod(So,(r_*sin(a),r_*cos(a),z),(0,0,8.2),.010,GO,4)
    for i in range(10 if r_>2 else 6): a=i/(10 if r_>2 else 6)*2*pi+.1; hang(So,(r_*sin(a),r_*cos(a),z-.34),z,.62)
LMP.append((0,0,5.6,800)); LMP.append((0,0,9.2,420))
# yerde halılar, yığınlar
def carpet(x,y,w,h,a,z=.03): c,s=cos(a),sin(a); f=lambda u,v:(x+(u-.5)*w*c-(v-.5)*h*s,y+(u-.5)*w*s+(v-.5)*h*c); grid(So,[[(*f(i/8,j/12),z+.004*sin(i*2+j)) for i in range(9)] for j in range(13)],lambda i,j:(j/8,i/12),CP,[[(.8,0,0,1)]*9]*13)
for a in range(4): carpet(*fl(a*pi/2,4.7),2.0,3.0,-a*pi/2)
for a in(pi/2,-pi/2,.02): carpet(*fl(a,10.3),2.2,3.2,-a)
for a,r in((.40,9.0),(-.42,8.9),(1.95,9.0),(-1.95,9.1)):
    x,y=fl(a,r)
    for j in range(3): bx(A,(x+rnd.gauss(0,.05),y+rnd.gauss(0,.05),.12+.17*j),(1.1,.8,.16),TE if j%2 else CP,a+rnd.gauss(0,.15),bev=.05,uvs=.7)
for a,r in((1.18,9.4),(-1.18,9.4),(2.74,9.6),(-2.74,9.6)):
    x,y=fl(a,r); 
    for dx,dy,s in((0,0,1.),(.55,.2,.75),(.1,.6,.6)): pot(A,x+dx,y+dy,0,s*1.25,TI if s>.7 else GO)
def th(x,y): r=math.hypot(x,y); s=min(1,max(0,(r-24)/60)); return -.1+s*(3*fbm(x*.02,y*.02,3))-s
import zengin
zengin.ENR['env5'](A,So,FI,LMP,[])
json.dump([[x,z,-y,s] for x,y,z,s in FI][:24],open('work/env5_fires.json','w'))
finish(A,'env5',th,(-.50,.78,.36),(11,9.0,6.2),5,LMP,spp=160,rad=(15.0,900,160,80),grass=(0,1),soft=So,target=(0,0,3))
