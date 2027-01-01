# 4. mekân: Has Bahçe. Bahar günü lale bahçesi; savunulan: Lale Çeşmesi
from scene_lib import *
bpy.ops.wm.read_factory_settings(use_empty=True); rnd.seed(44); A=Acc(); So=Acc(); LV=[]; S,TI,RE,WO,TE,CV,CP,DI,LE,GO,MA,LF,PE,PL,LW,LM=range(16)
gz=lambda x,y:.03*fbm(x*.5,y*.5,2)
R_=[.3+i*.6 for i in range(28)]; n=72; grid(A,[[(r*sin(j*2*pi/n),r*cos(j*2*pi/n),gz(r*sin(j*2*pi/n),r*cos(j*2*pi/n))-.03) for j in range(n)] for r in R_],lambda i,j:(R_[i]*sin(j*2*pi/n)*.66,R_[i]*cos(j*2*pi/n)*.66),LW,[[(.6,0,.05,1)]*n]*len(R_),closeu=True)
def ringpave(ra,rb,w,mat,skip=0.,dd=.03):
    rm=(ra+rb)/2; k=round(2*pi*rm/w); o=rnd.random()
    for i in range(k):
        if rnd.random()<skip: continue
        slab(A,(i+o)/k*2*pi,(i+1+o)/k*2*pi,ra,rb,dd+rnd.gauss(0,.006),mat)
ringpave(2.4,3.3,1.0,MA); ringpave(3.3,3.62,.5,TI,dd=.034); ringpave(3.62,4.5,1.1,MA); ringpave(10.9,11.9,1.2,S,.02); ringpave(11.9,12.8,1.2,S,.02)
for a in range(4):   # dört ana yol
    an=a*pi/2; c_,s_=cos(an),sin(an); y=4.52
    while y<10.86:
        l=rnd.uniform(.7,1.0); l=10.88-y if 10.88-y-l<.4 else l
        for x0,x1 in((-1.15,-.05),(-.05,1.15)) if rnd.random()<.6 else ((-1.15,.25),(.25,1.15)): prism(A,box(x0,y,x1,y+l),lambda u,v,d:(u*c_+v*s_,-u*s_+v*c_,d),.03+rnd.gauss(0,.006),-.25,.02,S)
        y+=l
# çeşme: sekizgen çinili havuz, kat kat mermer kaseler
def octo(r0,z0,z1,mat,uv=None,rin=.05,bev=.03):
    for i in range(8):
        a0,a1=(i-.5)/8*2*pi,(i+.5)/8*2*pi; q=lambda r,a:(r*sin(a),r*cos(a)); prism(A,Polygon([q(rin,a0),q(r0,a0),q(r0,a1),q(rin,a1)]),lambda u,v,d:(u,v,d),z1,z0,bev,mat,uv)
octo(2.58,-.1,.17,MA); octo(2.06,.17,.30,MA); octo(1.66,.30,.36,MA)
for i in range(8):
    a0,a1=(i-.5)/8*2*pi,(i+.5)/8*2*pi; q=lambda r,a:np.array([r*sin(a),r*cos(a)]); P0,P1=q(1.62,a0),q(1.62,a1); L=np.linalg.norm(P1-P0); t=(P1-P0)/L; nn=np.array([sin(i/8*2*pi),cos(i/8*2*pi)]); F=lambda u,v,d:(*(P0+t*u+nn*d),v); prism(A,box(0,.36,L,.92),F,0,-.14,.01,TI,lambda u,v:(u/L*.5,(v-.36)/.56*.25)); prism(A,box(-.04,.92,L+.04,1.02),F,.07,-.22,.025,MA)
    for e in(P0,): rod(A,(*e,.34),(*e,1.0),.07,MA,8,tint=.9)
lathe(A,[(0,.80),(1.5,.80),(1.5,.78)],(0,0,0),LE,24,tint=.0)
lathe(A,[(0,.6),(.36,.6),(.34,.86),(.20,.98),(.15,1.20),(.19,1.32),(.24,1.38),(.60,1.50),(.86,1.66),(.90,1.74),(.86,1.75),(.80,1.69),(0,1.62)],(0,0,0),MA,28,uvs=1,tint=.9); lathe(A,[(0,1.70),(.79,1.70)],(0,0,0),LE,20,tint=0)
lathe(A,[(0,1.6),(.17,1.62),(.12,1.80),(.10,2.0),(.13,2.12),(.34,2.22),(.48,2.34),(.50,2.40),(.46,2.41),(0,2.33)],(0,0,0),MA,24,uvs=1,tint=.9); lathe(A,[(0,2.37),(.44,2.37)],(0,0,0),LE,16,tint=0)
lathe(A,[(0,2.3),(.10,2.34),(.07,2.46),(.055,2.58),(.09,2.66),(.12,2.76),(.09,2.88),(.03,2.96),(0,2.97)],(0,0,0),GO,16); alem(A,(0,0,2.93),.9)
def curl(p,q,w=.012):  # su perdeleri
    p,q=np.array(p),np.array(q)
for R0,z0,z1,R1,k in((.88,1.72,.80,1.12,14),(.48,2.38,1.70,.63,10)):
    for i in range(k):
        t=i/k*2*pi; sd=.022; strip(So,[[(((R0+(R1-R0)*v**.5)*sin(t+w*sd)),((R0+(R1-R0)*v**.5)*cos(t+w*sd)),z0+(z1-z0)*v**1.7) for w in(-1,1)] for v in np.linspace(0,1,7)],MA,lambda i,j:(j*.03,i*.2),(1,1,0,1))
# lale tarhları
def tulip(x,y,z,k,h,open_=.5):
    lean=rnd.gauss(0,.04),rnd.gauss(0,.04); t=np.array([x+lean[0],y+lean[1],z+h]); 
    P=[[(x+lean[0]*q+.007*sin(a),y+lean[1]*q+.007*cos(a),z+h*q) for a in(0,2.1,4.2)] for q in(0,.5,1)]; grid(So,P,lambda i,j:(.90,.3),PE,[[(.5,0,0,1)]*3]*3,closeu=True)
    for s in(0,1):
        a=rnd.random()*6.28; d=np.array([sin(a),cos(a),0]); e=np.array([cos(a),-sin(a),0]); l=h*rnd.uniform(.6,.85); strip(So,[[tuple(np.array([x,y,z])+d*(.03+.10*v*v)+np.array([0,0,l*v*(1-.25*v)])+e*w*.022*sin(pi*(.12+.86*v))) for w in(-1,1)] for v in(0,.4,.75,1)],PE,lambda i,j:(.93,.2+.2*i),(.6,0,0,1))
    r=.040*rnd.uniform(.85,1.2); a0=rnd.random()*3; pr=[(.006,0),(r*.85,.018),(r*1.05,.045),(r*.85+.012*open_,.078)]; m=6
    P=[[tuple(t+np.array([sin(a0+j/m*2*pi)*R*(1+.10*(j%2)),cos(a0+j/m*2*pi)*R*(1+.10*(j%2)),zz+(.022 if i==3 and j%2==0 else 0)])) for j in range(m)] for i,(R,zz) in enumerate(pr)]; U=lambda i,j:(k/8+.03+.06*((j%2)),.75-.2*i); grid(So,P,U,PE,[[(.9,0,0,1)]*m]*4,closeu=True); 
    So.add([P[1][0],P[1][2],P[1][4]],[[0,1,2]],[[(k/8+.06,.95)]*3],[(.1,0,0,1)]*3,PE)
ci=0
for q in range(4):
    for (ra,rb,a0,a1) in((5.0,6.6,.30,1.27),(7.5,9.6,.20,.74),(7.5,9.6,.84,1.37)):
        a0+=q*pi/2; a1+=q*pi/2; m=8
        for r0,r1 in((ra,ra+.16),(rb-.16,rb)):
            for i in range(m): slab(A,a0+(a1-a0)*i/m,a0+(a1-a0)*(i+1)/m,r0,r1,.15,MA,thk=.4)
        for s,a in((1,a0),(-1,a1)): 
            w=.16/((ra+rb)/2); slab(A,min(a,a+s*w),max(a,a+s*w),ra+.16,rb-.16,.15,MA,thk=.4)
        grid(A,[[(r*sin(a),r*cos(a),.09+.02*noise(r*4,a*30)) for a in np.linspace(a0,a1,14)] for r in np.linspace(ra+.1,rb-.1,6)],lambda i,j:(i*.12,j*.1),DI,[[(.35,0,.4,1)]*14]*6)
        cols=[(0,1),(1,0),(4,2),(3,2),(5,1),(0,2),(4,3),(2,5),(1,3),(0,5),(3,4),(2,0)][ci%12]; ci+=1; r=ra+.32; row=0
        while r<rb-.26:
            a=a0+.32/r+(row%2)*.11/r
            while a<a1-.28/r: tulip(r*sin(a)+rnd.gauss(0,.025),r*cos(a)+rnd.gauss(0,.025),.09,cols[(row//2)%2],rnd.uniform(.26,.36),rnd.random()); a+=.225/r
            r+=.225; row+=1
# bahçe duvarı: çini nişli, dört kemerli kapı
R=13.9; G=[1.20,-1.20,2.2,-2.2]; ops=unary_union([arcop(R,g,1.25,1.7) for g in G]+[box(-4.7,-1,4.7,6)]); H=2.55
ringwall(A,R,.7,H,ops,S); C=2*pi*R; W=cyl(R)
for g in G:
    for p in voussoirs(1.25,1.7,.34,7): prism(A,affinity.translate(Polygon(p),g*R,0),W,.05,-.78,.03,MA)
    prism(A,box(g*R-1.95,2.55,g*R+1.95,3.35).difference(affinity.translate(arch_poly(1.6,1.7),g*R,0)),W,.03,-.74,.03,S)
    for s in(-1,1): column(A,*fl((g*R+s*1.72)/R,R-.28),0,2.4,.13,MA)
    for i in range(-2,3): prism(A,box(g*R+i*.74-.34,3.35,g*R+i*.74+.34,3.6+.10*(2-abs(i))),W,.09,-.80,.03,MA)
nq=44
for i in range(nq):
    u=-C/2+(i+.5)*C/nq; ph=u/R
    if abs(ph)<.34 or any(abs(ph-g)<.15 for g in G): continue
    w=C/nq/2-.14; U=lambda a,b,u=u,w=w:((a-u+w)/(2*w)*.5,(b-.9)/(2*w)*.5)
    prism(A,box(u-w,.9,u+w,.9+2*w*.75),W,.022,-.02,.006,TI,U); prism(A,box(u-w-.07,.83,u+w+.07,.9),W,.05,-.02,.012,MA); prism(A,box(u-w-.07,.9+1.5*w,u+w+.07,.97+1.5*w),W,.05,-.02,.012,MA)
ng=64
for i in range(ng):
    u0,u1=-C/2+i*C/ng,-C/2+(i+1)*C/ng
    if abs((u0+u1)/2/R)<.34 or any(abs((u0+u1)/2/R-g)<.135 for g in G): continue
    prism(A,box(u0,H,u1,H+.14),W,.12,-.82,.03,MA)
# köşk
KY=14.4; hw=4.4; px=lambda u,v,d:(u,v,d)
for z0,z1,o in((-.1,.18,.70),(.18,.36,.35),(.36,.54,.0)): 
    for i in range(6): prism(A,box(-hw-o+(2*hw+2*o)*i/6,KY-2.5-o,-hw-o+(2*hw+2*o)*(i+1)/6,KY+2.4),px,z1,z0,.03,MA)
FY=KY-2.2
for x in(-3.9,-1.35,1.35,3.9): column(A,x,FY,.54,3.0,.17,MA)
Ff=lambda u,v,d:(u,FY-.18-d,v)
for a,b in((-3.9,-1.35),(-1.35,1.35),(1.35,3.9)):
    m=(a+b)/2; w=(b-a)/2; sp=box(a,3.54,b,4.75).difference(affinity.translate(arch_poly(w-.17,3.45,ratio=.25),m,0)); 
    for p in polys(sp): prism(A,p,Ff,0,-.36,.02,MA)
    for p in voussoirs(w-.17,3.45,.16,9,ratio=.25): prism(A,affinity.translate(Polygon(p),m,0).intersection(box(a-.2,3.3,b+.2,4.75)) if 1 else p,Ff,.03,-.39,.012,MA)
for i in range(12): x0=-4.1+i*8.2/12; prism(A,box(x0,4.75,x0+8.2/12,5.25),Ff,.03,-.42,.008,TI,lambda u,v:((u+4.1)/8.2*4.5,(v-4.75)/.5*.25+.25))
for i in range(12):
    x0=-4.2+i*.7
    for j in range(2): prism(A,box(x0,.54+j*1.4,x0+.7,1.94+j*1.4),lambda u,v,d:(u,KY+1.5-d,v),0,-.3,.008,TI,lambda u,v:(u*.5,v*.5))
    prism(A,box(x0,3.34,x0+.7,5.0),lambda u,v,d:(u,KY+1.5-d,v),0,-.3,.02,PL,lambda u,v:(u*.33,v*.33))
for s in(-1,1):
    for i in range(5): y0=KY-1.2+i*.56; prism(A,box(y0,.54,y0+.56,5.0),lambda u,v,d,s=s:(s*(4.15-d),u,v),0,-.3,.02,S if i%2 else MA)
bx(A,(0,KY+.8,.85),(5.6,1.1,.6),TE,bev=.08,uvs=.5); 
for x in(-2.2,-1.1,0,1.1,2.2): bx(A,(x,KY+1.25,1.32),(.9,.28,.55),TE,tilt=-.2,bev=.1,uvs=.6)
RF=[(5.75,3.95),(4.6,2.75),(2.4,1.6),(2.2,1.45)]   # geniş ahşap saçak ve kurşun çatı
zz=[5.22,5.62,6.35,6.42]; Q=lambda k,s:[(sx*RF[k][0],KY-.2+sy*RF[k][1],zz[k]+s) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]
def sub(P,m=10): return [tuple(np.array(P[i])*(1-t)+np.array(P[(i+1)%4])*t) for i in range(4) for t in np.arange(m)/m]
grid(A,[sub(Q(k,0)) for k in range(4)],lambda i,j:(j*.5,i*1.2),LE,[[(.4+.4*(j%2),0,.1,1) for j in range(40)]]*4,closeu=True,flip=False); grid(A,[sub(Q(0,0)),sub(Q(0,-.16)),sub([(sx*4.1,KY-.2+sy*2.5,5.2) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))])],lambda i,j:(j*.4,i*1.),WO,[[(.8,0,0,1)]*40]*3,closeu=True,flip=True)
lathe(A,[(2.1,0),(2.1,.55),(2.2,.60),(2.2,.70)],(0,KY-.2,6.35),MA,32); lathe(A,[(2.25*cos(t),.68+1.75*sin(t)) for t in np.linspace(0,pi/2*.98,12)],(0,KY-.2,6.35),LE,32); alem(A,(0,KY-.2,8.72),2.6)
grid(A,[[(4.1*(2*j/12-1),KY-2.3+3.9*i/6,5.1+.4*sin(pi*i/6)*sin(pi*j/12)) for j in range(13)] for i in range(7)],lambda i,j:(j*.23,i*.22),PL,[[(.8,0,0,1)]*13]*7,flip=True)
for x in(-2.6,0,2.6): hang(So,(x,KY-.9,3.2),5.2,1.3)
# ağaçlar: serviler, erguvan, çalı
for ph,r,h,w in((.44,16.0,9.5,1.0),(-.44,16.0,9.8,1.0),(.62,16.6,8.4,.9),(-.62,16.4,8.8,.95),(.86,16.2,7.6,.9),(-.86,16.3,7.9,.9),(1.62,16.0,8.6,.95),(-1.62,16.1,8.8,1.),(1.85,16.6,7.8,.9),(-1.85,16.4,8.0,.9),(2.62,16.2,8.8,1.),(-2.62,16.4,8.4,.9),(2.95,16.6,9.2,1.),(-2.9,16.2,8.9,1.)): x,y=fl(ph,r); cypress(A,x,y,h,w,0.,LV)
for ph,r in((.78,12.95),(-.78,12.95),(1.72,12.95),(-1.72,12.95),(2.72,12.95),(-2.72,12.95)):
    x,y=fl(ph,r); rod(A,(x,y,-.1),(x+.1,y,1.5),.13,WO,8,r2=.09); c=np.array([x+.1,y,1.5]); pk=ph in(.78,-.78,2.72,-2.72)
    for i in range(5): a=i/5*6.28+ph; e=c+np.array([sin(a)*.75,cos(a)*.75,.75+.3*(i%2)]); rod(A,c-[0,0,.1],e,.05,WO,6,r2=.02)
    for i in range(8):
        a=i/7*6.28; q=c+np.array([sin(a)*.72*(i<7),cos(a)*.72*(i<7),.95+.35*(i%2)+(.55 if i==7 else 0)]); 
        if pk: blob(So,q,.62,PE,seed=i,rough=.45,seg=(12,8),uv=lambda i,j:(.51+.10*((j*.31)%1),.1+.5*((i*.27)%1)))
        else: blob(So,q,.66,LF,seed=i,rough=.4,seg=(12,8),uvs=2)
        if pk:
            for _ in range(95): v=np.array([rnd.gauss(0,1) for _ in range(3)]);v/=np.linalg.norm(v); c2=q+v*.62*rnd.uniform(.85,1.18); e1=np.cross(v,[.3,.2,1.])+np.array([rnd.gauss(0,.4) for _ in range(3)]);e1/=np.linalg.norm(e1);e2=np.cross(v,e1); z=rnd.uniform(.05,.09); u_=.51+.09*rnd.random(); w_=.05+.5*rnd.random(); So.add([tuple(c2+e1*z),tuple(c2+e2*z+v*z*.6),tuple(c2-e1*z),tuple(c2-e2*z+v*z*.6)],[[0,1,2,3]],[[(u_,w_)]*4],[(1,0,0,1)]*4,PE)
        for _ in range(0 if pk else 46): v=np.array([rnd.gauss(0,1) for _ in range(3)]);v/=np.linalg.norm(v); LV.append((*(q+v*.66),*v,rnd.uniform(1.0,1.6)))
for i in range(30):   # duvar dibi şimşir
    ph=i/30*2*pi+.1
    if abs((ph+pi)%(2*pi)-pi)<.45 or any(abs(((ph-g)+pi)%(2*pi)-pi)<.17 for g in G): continue
    x,y=fl(ph,13.15); blob(A,(x,y,.28),.42,LF,seed=i,rough=.25,seg=(12,7),uvs=2.2)
# uzakta külliye siluetleri
def kul(x,y,z,s,mn=2):
    bx(A,(x,y,z+3*s),(14*s,14*s,10*s),S,.2); lathe(A,[(6.2*s*cos(t),6.4*s*sin(t)) for t in np.linspace(0,1.55,9)],(x,y,z+9*s),LE,24); lathe(A,[(6.4*s,-1.4*s),(6.4*s,.1*s)],(x,y,z+9*s),S,24); alem(A,(x,y,z+15.3*s),5*s)
    for a in range(4): X,Y=x+8*s*sin(a*pi/2+.2),y+8*s*cos(a*pi/2+.2); lathe(A,[(3.6*s*cos(t),3.6*s*sin(t)) for t in np.linspace(0,1.55,7)],(X,Y,z+6.4*s),LE,16)
    for a in range(mn): X,Y=x+(-1)**a*10*s,y+(-1 if a>1 else 1)*9*s; lathe(A,[(.95*s,-3*s),(.95*s,15*s),(1.5*s,15.6*s),(1.5*s,16.4*s),(.8*s,16.4*s),(.75*s,22*s),(1.0*s,22.2*s),(.0,28*s)],(X,Y,z),S,12); alem(A,(X,Y,z+27.8*s),3*s)
kul(-95,190,-4,1.7,4); kul(120,175,0,1.1,2); kul(-190,70,2,1.2,2); kul(190,-60,0,1.4,4)
def th(x,y):
    r=math.hypot(x,y); s=min(1,max(0,(r-20)/60)); m=min(1,max(0,(r-260)/400)); return -.08+gz(x,y)*(r<18)-.05*min(1,max(0,(r-16)/3))+s*(5*fbm(x*.012,y*.012,3)+.8*fbm(x*.06,y*.06,3)-2.5)+m*m*(3-2*m)*(70*max(0,.55+fbm(x*.0035,y*.0035,3,5)))
import zengin
zengin.ENR['env4'](A,So,[],[],LV)
finish(A,'env4',th,(-.62,.66,.42),(8.2,7.4,5.9),3,[(0,0,2.9,120)],rad=(16.2,900,220,110),grass=(7000,.0),soft=So,leaves=LV,target=(0,0,3))
