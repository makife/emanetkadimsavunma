# 17-26. mekânlar
from kit import *
from envs import chim; from shapely.geometry import Point
IC=18
def vring(A,cx,cy,prof,mat,n=40,uvs=.4,tint=.7,bump=0.,sc=1.): # dışa bakan dönel yüzey (hafif bozuk)
    grid(A,[[(cx+sin(j/n*2*pi)*(r+bump*fbm(sin(j/n*2*pi)*2+cx,cos(j/n*2*pi)*2,z)),cy+cos(j/n*2*pi)*(r+bump*fbm(sin(j/n*2*pi)*2+cx,cos(j/n*2*pi)*2,z)),z) for j in range(n)] for r,z in prof],lambda i,j:(j/n*2*pi*max(p[0] for p in prof)*uvs,sum(math.dist(prof[k],prof[k+1]) for k in range(i))*uvs),mat,[[(tint,0,.15,1)]*n]*len(prof),closeu=True,flip=True)
def arc(z0,z1,r0,r1,n=6): return [(r0+(r1-r0)*q,z0+(z1-z0)*q) for q in np.linspace(0,1,n)]
def tower(A,x,y,r,h,z=0.,mat=S,dome=LE,bal=None,win=3,n=28):
    vring(A,x,y,arc(z,z+h,r*1.05,r,int(h/1.2)+2),mat,n); 
    if bal: lathe(A,[(r,bal-.5),(r+.6,bal-.05),(r+.6,bal+.1),(r,bal+.1)],(x,y,z),MA,n); [rod(A,(x+(r+.5)*sin(i/16*2*pi),y+(r+.5)*cos(i/16*2*pi),z+bal+.1),(x+(r+.5)*sin(i/16*2*pi),y+(r+.5)*cos(i/16*2*pi),z+bal+.8),.05,MA,6) for i in range(16)]; lathe(A,[(r+.44,bal+.78),(r+.6,bal+.78),(r+.6,bal+.9),(r+.44,bal+.9)],(x,y,z),MA,n)
    lathe(A,[(r+.02,h-.1),(r+.28,h),(r+.28,h+.2),(r,h+.25)]+[(r*1.02*cos(t),h+.25+r*1.25*sin(t)) for t in np.linspace(.05,1.52,9)],(x,y,z),dome,n,uvs=.6); alem(A,(x,y,z+h+.2+r*1.25),r*.9)
def boat(A,cx,cy,rt,s,z,sail=False):
    c,ss=cos(rt),sin(rt); Pp=[[(cx+c*(w*.55*s*(1-abs(t)**2.5)**.7)-ss*t*1.8*s,cy+ss*(w*.55*s*(1-abs(t)**2.5)**.7)+c*t*1.8*s,z+s*(.42*abs(w)**2+.30*abs(t)**3)) for w in np.linspace(-1,1,9)] for t in np.linspace(-.99,.99,13)]
    for f in(False,True): grid(A,Pp,lambda i,j:(i*.25,j*.12),WO,None,flip=f)
    for t in(-.8,.4): bx(A,(cx-ss*t*s,cy+c*t*s,z+.32*s),(.95*s,.2*s,.05),WO,rt)
    if sail: rod(A,(cx,cy,z),(cx,cy,z+3.4*s),.06*s,WO,7); strip(A,[[(cx-ss*(u*1.7-.3)*s*(1-v),cy+c*(u*1.7-.3)*s*(1-v),z+(.8+2.4*v)*s+.0*u) for u in np.linspace(0,1,6)] for v in np.linspace(0,1,6)],CV,lambda i,j:(j*.3,i*.3))
def city(A,zc=-1.,r0=150,r1=230,n=70,seed=1):
    for i in range(n):
        a=rnd.random()*6.28; r=rnd.uniform(r0,r1); x,y=fl(a,r); h=rnd.uniform(4,9); w=rnd.uniform(6,11); bx(A,(x,y,zc+h/2-6),(w,w,h+26),S if i%3 else WO,rnd.random()*3,bev=.1)
def seabed(isl,far=1.,z=-.3):
    def th(x,y): r=math.hypot(x,y); s=min(1,max(0,(r-isl)/3)); f=min(1,max(0,(r-130)/160)); return z-6*s+far*f*f*(26*max(0,.55+fbm(x*.006,y*.006,4,4)))
    return th
def parapet(A,R,G,mat=S,h=1.0,w=1.5,cren=True):
    C=2*pi*R; W=cyl(R); n=48
    for i in range(n):
        a=((i+.5)/n*2*pi+pi)%(2*pi)-pi
        if min(abs(((a-g)+pi)%(2*pi)-pi) for g in G)*R<w: continue
        u=a*R; prism(A,box(u-C/n/2,-.1,u+C/n/2,h*(1 if not cren or i%2 else .72)),W,0,-.55,.04,mat,dirt=.4); prism(A,box(u-C/n/2,h*(1 if not cren or i%2 else .72),u+C/n/2,h*(1 if not cren or i%2 else .72)+.12),W,.07,-.62,.03,MA)
def post(A,x,y,FI,LMP,h=2.3,e=120): rod(A,(x,y,0),(x,y,h),.06,WO,7); torch(A,x,y,h+.1,FI,LMP,.5,e)
def e17():   # KIZ KULESİ: denizin ortasında fener
    A,So,FI,LMP,LV=start(217); ground(A,S,15.2,z=-.07,dirt=.7); pave(A,[2.3,3.4,4.6,5.9,7.2,8.6,10.,11.4,12.8,14.6],(S,S,MA),.01,dirt=.4); ngon(A,2.2,-.1,.18,MA); ngon(A,1.75,.18,.36,S)
    vring(A,0,0,arc(-6,0,15.6,14.9,4),S,64); lathe(A,[(0,.36),(.95,.36),(.95,.52),(.62,.62),(.50,.8),(.42,1.5),(.50,1.62),(.78,1.72),(.78,1.82),(0,1.82)],(0,0,0),MA,12,uvs=.8)
    for i in range(8): x,y=fl(i/8*2*pi,.62); rod(A,(x,y,1.8),(x,y,2.85),.035,GO,6)
    for z in(1.86,2.35,2.84): lathe(A,[(.58,z-.03),(.67,z-.03),(.67,z+.03),(.58,z+.03)],(0,0,0),GO,16)
    lathe(A,[(.80,2.86),(.80,2.92),(.60,3.05),(.42,3.3),(.12,3.5),(0,3.52)],(0,0,0),LE,16); alem(A,(0,0,3.5),1.0); lathe(So,[(0,1.84),(.30,1.86),(.36,2.2),(.22,2.55),(0,2.6)],(0,0,0),LM,12); FI.append((0,0,2.0,.55)); LMP+=[(0,0,2.4,520),(0,-1.6,1.6,160)]
    # kule
    bx(A,(0,16.2,2.4),(6.4,5.2,5.2),S,bev=.08,uvs=.4); lathe(A,[(3.4,5.0),(3.7,5.05),(3.7,5.25),(3.2,5.3)],(0,16.2,0),MA,4,phase=pi/4); tower(A,0,16.2,1.75,8.6,5.2,MA,LE,5.6)
    for u in(-1.9,0,1.9):
        F=lambda a,v,d:(u+a,13.6-d,v); prism(A,arch_poly(.5,1.35),F,.04,-.12,.02,WO if u==0 else LM,lambda a,v:(v*.6,a*.6),tint=.4); [prism(A,p,F,.12,-.1,.02,MA) for p in voussoirs(.5,1.35,.2,6)]; LMP.append((u,13.0,1.5,40))
    for i in range(10): a=i/10*2*pi; x,y=1.78*sin(a),16.2+1.78*cos(a); bx(A,(x,y,8.2),(.42,.10,1.0),LM,-a,bev=.02)
    G=[1.05,-1.05,1.8,-1.8,2.6,-2.6]; parapet(A,13.6,G+[0],S,.95)
    for a in(.55,-.55,1.42,-1.42,2.2,-2.2,3.05): x,y=fl(a,12.7); post(A,x,y,FI,LMP)
    for a,r,s in((1.05,17.6,1.3),(-1.8,18.0,1.2),(2.6,17.5,1.4)): x,y=fl(a,r); boat(A,x,y,-a+.6,s,-1.75,True)
    for a in(.85,-.8,2.35,-2.4): x,y=fl(a,11.4); barrel(A,x,y); crate(A,x+.8,y,0,.7,a); [lathe(So,[(.30,.06+.09*j),(.40,.02+.09*j),(.40,.10+.09*j),(.30,.12+.09*j)],(x,y+.95,0),CV,14,uvs=2) for j in range(3)]
    kul(A,-150,190,-6,1.3,4); kul(A,160,150,-6,1.0,2); kul(A,-60,-210,-6,1.1,2); city(A)
    run('env17',A,seabed(15.4),16,LMP,FI,So,rad=(15.4,900,200,110),grass=(0,1))
def e18():   # TOPHANE DÖKÜMHANESİ
    A,So,FI,LMP,LV=start(218); ground(A,S,15.5,dirt=1.); pave(A,[2.9,4.,5.2,6.4,7.7,9.,10.3,11.6,13.,15.2],(S,),.02,dirt=.8,jit=.008)
    ngon(A,2.7,-.1,.22,S); lathe(A,[(1.9,.2),(1.95,.9),(1.75,1.0),(1.75,.2)],(0,0,0),S,20,uvs=.8)
    for i in range(6): a=i/6*2*pi; x,y=fl(a,1.45); bx(A,(x,y,.75),(.34,.34,1.1),LE,-a,bev=.05)
    lathe(A,[(0,.75),(.7,.78),(1.15,1.05),(1.38,1.5),(1.42,2.0),(1.56,2.08),(1.56,2.2),(1.36,2.2),(1.26,2.02),(1.2,1.9)],(0,0,0),LE,30,uvs=.8); lathe(So,[(0,1.98),(.7,1.99),(1.28,1.97)],(0,0,0),LM,24,uvs=.25,tint=1.)
    for s in(-1,1): lathe(A,[(.16,-.05),(.26,0),(.16,.05)],(s*1.55,0,1.75),GO,12,np.array([[1,0,0],[0,0,1],[0,-1,0]],float).T)
    LMP+=[(0,0,3.0,900),(0,-2.2,1.2,160),(0,2.2,1.2,160)]; FI+=[(0,0,2.0,1.1),(.5,.4,2.0,.7),(-.5,-.4,2.0,.7)]
    def cannon(at,rot,u,r,z,s=1.):
        M=np.stack([np.array([sin(rot),-cos(rot),0]),np.array([0,0,1.]),np.array([cos(rot),sin(rot),0])],1); lathe(A,[(0,-.95),(.10,-.92),(.13,-.84),(.22,-.8),(.23,-.3),(.26,-.28),(.26,-.18),(.20,-.15),(.18,.55),(.23,.62),(.23,.75),(.14,.76),(.12,.6),(0,.58)],at(u,r,z),GO if s>0 else LE,16,M,1.)
    def bay(k,a,at,R,rot):
        if k%2==0:   # fırın
            bx(A,at(0,R+1.1,1.3),(3.6,1.2,2.6),S,rot,bev=.05,uvs=.5); f=lambda u,v,d:at(u,R+.5-d,v); prism(A,affinity.translate(arch_poly(.55,.5),0,.5),f,.05,-.05,.02,LM,lambda u,v:(u*.4,v*.4),tint=1.); [prism(A,affinity.translate(Polygon(p),0,.5),f,.16,0,.02,RE) for p in voussoirs(.55,.5,.26,7)]; FI.append((*at(0,R+.42,.55)[:2],.55,.7)); LMP.append((*at(0,R-.4,1.0)[:2],1.0,240)); bx(A,at(0,R+1.1,3.4),(1.3,1.0,1.8),S,rot,bev=.05)
        else:
            for z in(.34,.80): [cannon(at,rot,u,R+.8,z) for u in((-.9,.9) if z<.5 else (0,))]
            bx(A,at(0,R+.8,.08),(3.6,.9,.14),WO,rot); [lathe(A,[(.14*cos(t),.14*sin(t)) for t in np.linspace(-1.5,1.5,7)],at(-1.5+.29*q,R+.25,.15),LE,10) for q in range(6)]
    H=hall(A,So,bay,mp=(S,S),mv=(RE,S),pl=S,wall=S)
    for a in H['pa']: p=fl(a+pi/8,H['AP']); hang(So,(*p,4.4),H['SP']+H['aw']*1.2,1.1); LMP.append((*p,4.2,70))
    for a in(.38,-.4,1.96,-1.94,pi/2,-pi/2): x,y=fl(a,10.2); bx(A,(x,y,.62),(.55,.32,.30),LE,-a,bev=.05); bx(A,(x,y,.24),(.4,.4,.5),WO,-a,bev=.04); rod(A,(x+.5,y,.0),(x+.35,y+.1,.9),.03,WO,6); barrel(A,x+1.0*cos(a),y-1.0*sin(a),0,.9)
    LMP.append((0,0,7.5,500)); LMP+=[(*p,60) for p in H['bay']]
    run('env18',A,flat_th(),17,LMP,FI,So,spp=130,rad=(15,900,140,70),grass=(0,1))
def tpil(A,x,y,h,a,s=1.,rel=True):   # T biçimli dikilitaş
    at=at_(a,x,y); f=lambda u,v,d:at(u,d,v); w=.62*s; prism(A,Polygon([(-w*.5,-.1),(w*.5,-.1),(w*.46,h-.75*s),(-w*.46,h-.75*s)]),f,.20*s,-.20*s,.05,S,dirt=.4); prism(A,Polygon([(-w*1.05,h-.75*s),(w*1.05,h-.78*s),(w*1.1,h-.05),(-w*1.02,h)]),f,.24*s,-.24*s,.07,S,tint=.4)
    if rel:
        for sg in(-1,1):   # kabartma: tilki, turna, kollar
            g=lambda u,v,d,sg=sg:at(u*sg,sg*(.20*s+d),v); zz=h*.45; prism(A,Polygon([(-.16,zz),(.10,zz+.02),(.18,zz+.16),(.24,zz+.14),(.20,zz+.05),(.13,zz-.06),(.12,zz-.22),(.08,zz-.22),(.06,zz-.08),(-.10,zz-.08),(-.13,zz-.22),(-.17,zz-.22),(-.17,zz-.05),(-.27,zz+.10)]),g,.035,-.01,.01,S,tint=.95); prism(A,box(-w*.42,h*.68,w*.42,h*.68+.05),g,.025,-.01,.008,S,tint=.9); [prism(A,affinity.translate(Point(0,0).buffer(.05),-.18+.12*q,h*.75),g,.03,-.01,.01,S,tint=.95) for q in range(4)]
def e19():   # GÖBEKLİTEPE
    A,So,FI,LMP,LV=start(219); gz=ground(A,SA,17.5,.12,-.05,.33,.1,f=.4); pave(A,[1.6,2.5,3.5,4.6],(S,),.10,d=-.0,jit=.015); ngon(A,1.55,-.1,.16,S)
    for s in(-1,1): tpil(A,s*.62,0,4.0,pi/2,1.15)
    lathe(A,[(0,.16),(.34,.16),(.40,.3),(.36,.34),(.26,.3),(0,.26)],(0,-1.1,0),S,12); FI.append((0,-1.1,.32,.45)); LMP+=[(0,-1.5,1.0,200),(0,0,2.8,160)]
    G=[.62,-.62,1.4,-1.4,2.3,-2.3]
    R=12.9; C=2*pi*R; top=Polygon([(-C/2,20)]+[(-C/2+C*i/60,1.15+.9*abs(noise(i*.5,3.3))) for i in range(61)]+[(C/2,20)]); ringwall(A,R,.8,2.6,unary_union([box(g*R-1.5,-1,g*R+1.5,9) for g in G]+[top.buffer(0)]),S,course=(.2,.3),width=(.35,.8),jit=.03,bev=.03,dirt=.5)
    for i in range(18):
        a=((i+.5)/18*2*pi+pi)%(2*pi)-pi
        if min(abs(((a-g)+pi)%(2*pi)-pi) for g in G)<.17: continue
        x,y=fl(a,12.75); tpil(A,x,y,rnd.uniform(3.0,3.9),a+rnd.gauss(0,.06),1.,i%2==0)
    for a,r in((.3,9.2),(-1.0,9.6),(1.85,9.4),(-1.9,9.2),(2.8,9.6)): x,y=fl(a,r); tpil(A,x,y,rnd.uniform(2.3,2.9),a+.4,.85)
    for i in range(3): a=[1.05,-2.75,.05][i]; x,y=fl(a,10.8); bx(A,(x,y,.25),(2.2,.8,.45),S,a,.06,bev=.07); 
    for a in(.95,-.95,1.85,-1.85,2.7,-2.75,.0): x,y=fl(a,11.6); [rod(A,(x+.3*sin(k*2.1),y+.3*cos(k*2.1),-.05),(x-.05*sin(k*2.1),y-.05*cos(k*2.1),1.3),.026,WO,6) for k in range(3)]; torch(A,x,y,1.4,FI,LMP,.5,90)
    for i in range(60): x,y=fl(rnd.random()*6.28,rnd.uniform(3,15)); lathe(A,[(0,-.1),(.13,-.04),(.16,.03),(.08,.10),(0,.11)],(x,y,gz(x,y)+.02),S,6,phase=rnd.random()*3,uvs=1)
    # koca dilek ağacı
    x,y=9.5,17.5; rod(A,(x,y,-.5),(x+.3,y,3.0),.35,WO,9,r2=.22); T=[(x+.3+1.3*sin(i*1.26),y+1.3*cos(i*1.26),4.0+.4*(i%2)) for i in range(5)]+[(x+.3,y,5.0)]
    for i,e in enumerate(T): rod(A,(x+.3,y,2.8),e,.14,WO,6,r2=.05); blob(So,e,1.15,LF,seed=i,rough=.42,seg=(11,8),uvs=1.5,sz=.72)
    def th(x,y): r=math.hypot(x,y); s=min(1,max(0,(r-17)/50)); return -.08+gz(x,y)*(r<18)+s*(5*fbm(x*.015,y*.015,3)-6*s)+min(1,max(0,(r-200)/250))*34*max(0,.4+fbm(x*.005,y*.005,5))
    run('env19',A,th,18,LMP,FI,So,rad=(16.8,900,220,120),grass=(5200,.0))
def basin(A,So,x,y,z,r,rim=.22,seed=0,water=True):   # traverten havuz
    n=34; w=lambda j:1+.10*fbm(sin(j/n*2*pi)*1.8+seed,cos(j/n*2*pi)*1.8)+.03*sin(j/n*2*pi*11+seed); P=[]
    for q,zz in((1.16,-1.6),(1.12,-.5),(1.05,-.15),(1.02,-.02),(.98,rim*.35),(.93,rim*.2),(.88,-.10)): P.append([(x+sin(j/n*2*pi)*r*q*w(j)*(1+.02*(j%2)*(zz<0)),y+cos(j/n*2*pi)*r*q*w(j)*(1+.02*(j%2)*(zz<0)),z+zz) for j in range(n)])
    grid(A,P,lambda i,j:(j/n*r*2.4,i*.3),MA,[[(1,0,0,1)]*n]*len(P),closeu=True,flip=True)
    if water: grid(A,[[(x+sin(j/n*2*pi)*r*q*w(j),y+cos(j/n*2*pi)*r*q*w(j),z+.02) for j in range(n)] for q in(.02,.5,.95)],lambda i,j:(sin(j/n*2*pi)*r*[.02,.5,.95][i]*.5,cos(j/n*2*pi)*r*[.02,.5,.95][i]*.5),IC,[[(1,0,0,1)]*n]*3,closeu=True)
def e20():   # PAMUKKALE
    A,So,FI,LMP,LV=start(220); gz=ground(A,MA,17.5,.07,-.04,.30,.0,f=.5); pave(A,[2.7,3.6],(MA,),.0,dirt=0)
    for z,r in((.32,2.2),(.85,1.35),(1.4,.75)): basin(A,So,0,0,z,r,.16,z*3)
    lathe(A,[(.0,1.4),(.18,1.42),(.10,1.7),(.16,1.9),(.10,2.0),(0,1.95)],(0,0,0),MA,14); LMP.append((0,0,2.4,120))
    for i in range(18): t=i/18*2*pi; strip(So,[[(((.10+.6*v**.6)*sin(t+w*.05)),((.10+.6*v**.6)*cos(t+w*.05)),1.98-.55*v**1.8) for w in(-1,1)] for v in np.linspace(0,1,6)],MA,lambda i,j:(j*.03,i*.2),(1,1,0,1))
    G=[.62,-.62,1.4,-1.4,2.3,-2.3]
    for i in range(30):   # çevrede basamak basamak teraslar
        a=((i+.5)/30*2*pi+pi)%(2*pi)-pi
        if min(abs(((a-g)+pi)%(2*pi)-pi) for g in G)<.15: continue
        for k,(rr,z,r) in enumerate(((14.4,.45,1.35),(16.4,1.25,1.5),(18.4,2.1,1.6))): x,y=fl(a+.05*k,rr); basin(A,So,x,y,z+rnd.uniform(-.1,.12),r*rnd.uniform(.85,1.1),.18,i+k*7)
    for a,r,s in((.32,10.4,.9),(-1.0,10.8,1.0),(1.85,10.6,1.0),(-1.9,10.4,.9),(2.9,10.8,1.0)): x,y=fl(a,r); basin(A,So,x,y,.16,s,.14,a*5)
    for a,r,h in((.95,12.2,4.4),(1.08,12.6,2.6),(-.95,12.4,3.6),(-1.8,12.3,4.4),(-1.95,12.5,4.4),(1.95,12.4,1.7),(2.7,12.2,4.4),(2.82,12.4,4.4)):   # antik sütunlar
        x,y=fl(a,r); lathe(A,[(0,-.1),(.48,-.1),(.48,.16),(.40,.22),(.36,.36)],(x,y,0),MA,16); lathe(A,[(.32-.05*q,.36+(h-.36)*q) for q in np.linspace(0,1,6)],(x,y,0),MA,20,flute=.02); 
        if h>4: lathe(A,[(.27,h),(.33,h+.05),(.30,h+.12),(.48,h+.42),(.52,h+.45),(.52,h+.56),(0,h+.56)],(x,y,0),MA,12)
    for a0,a1 in((-1.8,-1.95),(2.7,2.82)): p=fl(a0,12.3); q=fl(a1,12.45); bx(A,((p[0]+q[0])/2,(p[1]+q[1])/2,5.15),(math.dist(p,q)+1.0,.7,.42),RE,math.atan2(q[1]-p[1],q[0]-p[0]),bev=.04)
    for a in(.0,1.0,-1.05,2.0,-2.05,3.1): x,y=fl(a,9.0); bx(A,(x,y,.22),(.7,.7,.4),MA,a,bev=.06) if a else None
    for a in(.3,-.3,1.05,-1.05,1.85,-1.85,2.7,-2.7): x,y=fl(a,11.9); brazier(A,x,y,FI,LMP,.9,.5,70,GO)
    def th(x,y): r=math.hypot(x,y); s=min(1,max(0,(r-17)/50)); return -.08+gz(x,y)*(r<18)+s*(4*fbm(x*.015,y*.015,3)-3)+min(1,max(0,(r-120)/250))*48*max(0,.4+fbm(x*.005,y*.005,3))
    run('env20',A,th,19,LMP,FI,So,rad=(16.8,900,220,120),grass=(2600,.55))
def dev(A,x,y,a,s,seed,hat=0,z=0.,tilt=0.):   # dev taş baş
    at=at_(a+pi,x,y); n=30; m=22; P=[]
    for i in range(m+1):
        v=i/m; ph=(v-.5)*pi*.985; row=[]
        for j in range(n):
            t=j/n*2*pi; r=cos(ph)**.62; X=.62*r*sin(t); Y=.72*r*cos(t); Z=1.05+1.02*sin(ph); fr=max(0,cos(t)); zf=Z
            g=lambda cx,cz,wx,wz:math.exp(-((X-cx)/wx)**2-((zf-cz)/wz)**2)*(cos(t)>.15)
            Y+=.22*g(0,1.05,.085,.30)+.10*g(0,.92,.13,.09)-.10*g(.21,1.22,.13,.085)-.10*g(-.21,1.22,.13,.085)+.09*g(0,1.40,.42,.07)+.07*g(0,.70,.18,.05)+.05*g(0,.60,.16,.04)-.05*g(0,.655,.17,.025)+.10*g(0,.32,.34,.24)*(1+.25*sin(X*42)*sin(zf*30))
            q=1+.03*fbm(X*4+seed,Y*4,Z*4); row.append(at(X*q*s,(Y*q+tilt*(Z-1))*s,z+Z*s))
        P.append(row)
    grid(A,P,lambda i,j:(j/n*2.2*s,i/m*1.4*s),S,[[(.75,0,.25*(1-i/m),1)]*n for i in range(m+1)],closeu=True,flip=True)
    c=at(0,tilt*s,0); 
    if hat==0: lathe(A,[(.62*s,1.50*s),(.66*s,1.55*s),(.62*s,1.68*s),(.48*s,2.2*s),(.26*s,2.75*s),(0,2.95*s)],(c[0],c[1],z),S,18,uvs=.5)
    elif hat==1: lathe(A,[(.64*s,1.48*s),(.68*s,1.52*s),(.70*s,1.98*s),(.62*s,2.05*s),(0,2.05*s)],(c[0],c[1],z),S,18,uvs=.5); [prism(A,affinity.translate(Point(0,0).buffer(.09*s),q*.24*s,1.75*s),lambda u,v,d:at(u,.62*s*math.sqrt(max(0,1-(u/(.72*s))**2))+d+tilt*s*.7,z+v),.10*s,-.05,.02,S,tint=.95) for q in(-1,0,1)]
    else: vring(A,c[0],c[1],[(.60*s,z+1.4*s),(.70*s,z+1.6*s),(.62*s,z+1.95*s),(.3*s,z+2.15*s),(.02,z+2.18*s)],S,22,.6,bump=.10*s)
def e21():   # NEMRUT DAĞI
    A,So,FI,LMP,LV=start(221); gz=ground(A,S,17.5,.13,-.05,.5,.5,f=.5); pave(A,[2.3,3.3,4.4,5.6],(S,),.12,jit=.02,dirt=.4)
    for r0,z0,z1 in((2.25,-.1,.2),(1.8,.2,.42),(1.35,.42,.64)): ngon(A,r0,z0,z1,S,4)
    lathe(A,[(0,.64),(.5,.64),(.42,.8),(.30,.95),(.28,1.5),(.42,1.62),(.74,1.85),(.82,2.0),(.74,2.02),(.6,1.9),(0,1.8)],(0,0,0),S,18,uvs=.8); FI+=[(0,0,1.85,.95),(.25,.1,1.85,.6)]; LMP+=[(0,0,2.6,520),(0,-1.8,1.4,120)]
    G=[1.25,-1.25,1.95,-1.95,2.65,-2.65]
    for i,(a,s,h) in enumerate(((0,1.55,0),(.24,1.35,1),(-.24,1.4,2),(.48,1.25,0),(-.48,1.3,1))): x,y=fl(a,15.0); ngon_=bx(A,(x*1.02,y*1.02,.35),(2.5*s,2.2*s,.9),S,-a,bev=.08); dev(A,x,y,a,s,i*3.1,h,.75)
    for a,r,s,h,t in((.95,11.4,1.0,1,.25),(-1.0,11.6,1.1,0,-.2),(1.6,11.8,.95,2,.1),(-1.6,11.6,1.0,1,.2),(2.3,11.8,1.05,0,-.15),(-2.3,11.7,1.0,2,.15)): x,y=fl(a,r); dev(A,x,y,a+rnd.gauss(0,.2),s,a*5,h,-.12,t)
    for a in(.78,-.78,1.42,-1.42,2.1,-2.1,2.95,-2.95): x,y=fl(a,12.3); lathe(A,[(0,0),(.34,0),(.30,.12),(.20,.2),(.18,.9),(.32,1.05),(.34,1.15),(.2,1.12),(0,1.05)],(x,y,-.05),S,12); FI.append((x,y,1.05,.55)); LMP.append((x,y,1.5,110))
    for i in range(110): x,y=fl(rnd.random()*6.28,rnd.uniform(3,16)); q=rnd.uniform(.5,1.6); lathe(A,[(0,-.1*q),(.15*q,-.04*q),(.18*q,.04*q),(.09*q,.12*q),(0,.13*q)],(x,y,gz(x,y)),S,6,phase=rnd.random()*3,uvs=1)
    for i in range(14):
        a=((i+.5)/14*2*pi+pi)%(2*pi)-pi
        if abs(a)<.75 or min(abs(((a-g)+pi)%(2*pi)-pi) for g in G)<.16: continue
        x,y=fl(a,14.2); at=at_(a,x,y); prism(A,Polygon([(-.7,-.1),(.7,-.1),(.66,2.1),(.3,2.5),(-.5,2.35),(-.7,1.9)]),lambda u,v,d:at(u,d,v),.2,-.2,.05,RE,lambda u,v:(u*.5,v*.5))
    def th(x,y): r=math.hypot(x,y); s=min(1,max(0,(r-18)/60)); return -.1+gz(x,y)*(r<18)+s*(6*fbm(x*.02,y*.02,3)-9*s)-min(1,max(0,(r-90)/80))*40+(lambda q:0 if q>66 else (66-q)*.92*(1+.10*fbm(x*.09,y*.09,3))+6*max(0,1-q/66))(math.hypot(x,y-88))+min(1,max(0,(r-200)/250))*70*max(0,.35+fbm(x*.005,y*.005,5))
    run('env21',A,th,20,LMP,FI,So,rad=(16.8,900,240,120),grass=(1500,.0))
def kumbet(A,x,y,a,r,h,FI,LMP,door=True):   # Harran kümbet evi
    at=at_(a+pi,x,y); z=0; vring(A,x,y,[(r*1.02,-.2),(r,.6),(r*.98,1.3),(r*.93,1.6)]+[(r*(.93-.80*q**1.15)*(1+.012*(i%2)),1.6+(h-1.6)*q) for i,q in enumerate(np.linspace(.06,1,13))],SA,26,.4,bump=.03); lathe(A,[(r*.15,h-.1),(r*.17,h+.05),(.1,h+.2),(0,h+.22)],(x,y,0),SA,9)
    for i in range(10): t=i/10*2*pi+.2; q=.35+.3*(i%3)/3; rr=r*(.93-.80*q**1.15); zz=1.6+(h-1.6)*q; rod(A,(x+rr*.8*sin(t),y+rr*.8*cos(t),zz),(x+(rr+.22)*sin(t),y+(rr+.22)*cos(t),zz),.045,S,5)
    if door: f=lambda u,v,d:at(u,r*.97+d,v); prism(A,arch_poly(.42,1.05),f,.05,-.3,.02,WO,lambda u,v:(v*.6,u*.6),tint=.25); [prism(A,p,f,.12,-.3,.03,S) for p in voussoirs(.42,1.05,.2,6)]
def e22():   # HARRAN
    A,So,FI,LMP,LV=start(222); gz=ground(A,SA,17.5,.10,-.04,.33,.05,f=.4); pave(A,[1.9,2.8,3.8],(S,),.08,jit=.015,dirt=0); ngon(A,1.8,-.1,.2,S)
    lathe(A,[(0,.2),(.42,.2),(.55,.34),(1.02,.9),(1.15,1.45),(1.02,1.95),(.62,2.35),(.50,2.5),(.52,2.66),(.72,2.8),(.72,2.9),(.52,2.88),(.40,2.6),(0,2.5)],(0,0,0),SA,30,uvs=.5,tint=.3)
    for z,m in((1.0,GO),(1.42,TI),(1.9,GO)): r={1.0:1.06,1.42:1.17,1.9:1.06}[z]; lathe(A,[(r-.03,z-.06),(r+.02,z-.05),(r+.02,z+.05),(r-.03,z+.06)],(0,0,0),m,30,uvs=1)
    for s in(-1,1): tubep=[(s*(.62+.42*sin(q*pi)),0,2.30+.42*q-.0) for q in np.linspace(0,1,7)]; [rod(A,p,q,.06,SA,7,tint=.3) for p,q in zip(tubep,tubep[1:])]
    lathe(So,[(0,2.62),(.42,2.60)],(0,0,0),PE,14,tint=1); LMP.append((0,-1.7,1.8,140))
    G=[.55,-.55,1.35,-1.35,2.2,-2.2]
    for i,a in enumerate((0,.27,-.27,.82,1.08,-.82,-1.08,1.62,1.9,-1.62,-1.9,2.48,2.76,-2.48,-2.76,3.08)): x,y=fl(a,14.9+.5*(i%2)); kumbet(A,x,y,a,1.75+.2*(i%3),5.2+.6*(i%3),FI,LMP,i%2==0)
    for a in(0,.95,-.95,1.76,-1.76,2.62,-2.62): 
        for d in(-1,1): x,y=fl(a+d*.13,13.3); rod(A,(x,y,-.1),(x,y,2.3),.055,WO,7)
        p,q=fl(a-.13,13.3),fl(a+.13,13.3); r_,s_=fl(a-.13,15.2),fl(a+.13,15.2); strip(A,[[tuple(np.array([*p,2.3])*(1-u)*(1-v)+np.array([*q,2.3])*u*(1-v)+np.array([*r_,2.7])*(1-u)*v+np.array([*s_,2.7])*u*v-np.array([0,0,.28*sin(pi*u)])) for u in np.linspace(0,1,9)] for v in np.linspace(0,1,5)],(TE,CV,CP)[int(abs(a)*3)%3],lambda i,j:(j*.25,i*.3))
    for a,r in((.4,10.8),(-.35,11),(1.6,10.9),(-1.1,10.9),(1.05,10.7),(-1.95,11),(2.5,10.8),(-2.5,10.9)):
        x,y=fl(a,r); k=rnd.randrange(3)
        if k==0: [pot(A,x+dx,y+dy,gz(x,y),s,SA if s>1.2 else TI) for dx,dy,s in((0,0,1.7),(.75,.2,1.2),(.2,.75,1.0))]
        elif k==1: [sack(A,x+dx,y+dy,0,1.2) for dx,dy in((0,0),(.7,.1),(.3,.6))]; crate(A,x-.9,y,0,.6,a)
        else: bx(A,(x,y,.55),(1.5,.8,.08),WO,-a); [rod(A,(x+cos(a)*s*.6,y-sin(a)*s*.6,0),(x+cos(a)*s*.6,y-sin(a)*s*.6,.55),.05,WO,6) for s in(-1,1)]; pot(So,x,y,.6,.6,GO); pot(So,x+.4,y,.6,.5,TI)
    for a in(.42,-.42,1.2,-1.2,2.05,-2.05,2.95): x,y=fl(a,12.2); post(A,x,y,FI,LMP,2.0,70)
    for a,r in((.42,17.5),(-1.5,18),(2.35,17.8)): x,y=fl(a,r); rod(A,(x,y,-.3),(x+.2,y,2.6),.16,WO,8,r2=.10); [ (rod(A,(x+.2,y,2.4),e,.07,WO,5,r2=.03),blob(So,e,.9,LF,seed=i+a,rough=.42,seg=(10,7),uvs=1.5,sz=.7)) for i,e in enumerate([(x+.2+.9*sin(q*1.5),y+.9*cos(q*1.5),3.3+.3*(q%2)) for q in range(4)])]
    def th(x,y): r=math.hypot(x,y); s=min(1,max(0,(r-18)/50)); return -.08+gz(x,y)*(r<18)+s*(2.5*fbm(x*.02,y*.02,3)-1)+min(1,max(0,(r-220)/250))*22*max(0,.4+fbm(x*.005,y*.005,5))
    run('env22',A,th,21,LMP,FI,So,rad=(16.8,900,220,120),grass=(1400,.1))
def mill(A,So,x,y,a,s,z=0.,ph=.3,sail=True):   # yel değirmeni
    at=at_(a+pi,x,y); vring(A,x,y,arc(z-.3,z+4.2*s,1.75*s,1.5*s,8),PL if False else MA,28,.4,tint=.95); vring(A,x,y,[(1.85*s,z+4.1*s),(1.9*s,z+4.2*s),(1.0*s,z+5.3*s),(.05,z+5.9*s)],WO,20,.6,tint=.3)
    f=lambda u,v,d:at(u,1.72*s+d,z+v); prism(A,arch_poly(.42*s,1.1*s),f,.06,-.2,.02,WO,lambda u,v:(v*.6,u*.6),tint=.25); prism(A,affinity.translate(arch_poly(.2*s,.25*s),0,2.6*s),lambda u,v,d:at(u,1.58*s+d,z+v),.06,-.2,.02,TI)
    c=np.array(at(0,2.25*s,z+4.7*s)); rod(A,at(0,.4*s,z+4.7*s),tuple(c),.13*s,WO,8); X=np.array(at(1,0,0))-np.array(at(0,0,0)); Z=np.array([0,0,1.])
    for i in range(8):
        t=ph+i/8*2*pi; d=X*sin(t)+Z*cos(t); e=X*sin(t+.62)+Z*cos(t+.62); q=c+d*2.9*s; rod(A,tuple(c),tuple(q),.045*s,WO,6); rod(So,tuple(q),tuple(c+(X*sin(t+pi/4)+Z*cos(t+pi/4))*2.9*s),.012*s,CV,4)
        if sail: strip(So,[[tuple(c+(d*u+e*v*.62*u)*2.75*s+np.array(at(0,.12*sin(pi*v)*s,0))-np.array(at(0,0,0))) for v in np.linspace(0,1,4)] for u in np.linspace(.14,1,7)],CV,lambda i,j:(j*.12,i*.3),(.95,0,0,1))
def e23():   # YEL DEĞİRMENLERİ
    A,So,FI,LMP,LV=start(223); gz=ground(A,S,17.0,.05,-.05,.5,.2,f=.4); pave(A,[2.6,3.6,4.7,5.9,7.2,8.5,9.9,11.4],(S,MA),.05,jit=.01,dirt=.2); ngon(A,2.5,-.1,.18,S)
    mill(A,So,0,.0,0,.72,.18,.2); LMP.append((0,-2.0,1.6,120))
    for a,s,ph in((0,1.25,.1),(.42,1.15,.5),(-.42,1.2,.3),(-.95,1.05,.6)): x,y=fl(a,17.0+1.5*(a==0)); mill(A,So,x,y,a,s,.0,ph)
    G=[.72,-.72,1.5,-1.5,2.35,-2.35]; parapet(A,14.0,G+[0,.42,-.42],MA,.8,1.6,False)
    for a,r in((1.1,12.4),(-1.15,12.2),(1.9,12.3),(-1.95,12.4),(2.8,12.2),(-2.85,12.4),(.25,12.8)):   # begonvil, zeytin, un çuvalı
        x,y=fl(a,r); k=int(abs(a)*7)%3
        if k==0: [sack(A,x+dx,y+dy,0,1.3) for dx,dy in((0,0),(.75,.1),(.35,.6),(-.6,.3))]; lathe(A,[(0,0),(.55,0),(.6,.12),(.55,.24),(.1,.24),(0,.24)],(x-1.2,y,0),S,16)
        elif k==1: pot(A,x,y,0,2.0,SA); rod(A,(x,y,1.),(x,y,1.9),.05,WO,6); [blob(So,(x+.35*sin(q*2.1),y+.35*cos(q*2.1),2.0+.25*(q%2)),.45,PE,seed=q+a,rough=.4,seg=(9,7),uv=pal(1+q%2)) for q in range(4)]
        else: rod(A,(x,y,-.2),(x+.2,y,1.7),.17,WO,8,r2=.1); [ (rod(A,(x+.2,y,1.5),e,.06,WO,5,r2=.03),blob(So,e,.75,LF,seed=i+a,rough=.42,seg=(10,7),uvs=1.5,sz=.75)) for i,e in enumerate([(x+.2+.7*sin(q*1.5),y+.7*cos(q*1.5),2.3+.3*(q%2)) for q in range(4)])]
    for a in(.95,-.95,1.72,-1.72,2.6,-2.6,3.1): x,y=fl(a,12.9); post(A,x,y,FI,LMP,2.1,60)
    for a,r in((1.5,40),(1.9,60),(2.3,48),(-1.7,55),(-2.2,45)): x,y=fl(a,r); boat(A,x,y,a,2.4,-13.2,True)
    for i in range(46): a=rnd.uniform(1.2,5.1); r=rnd.uniform(19,27); x,y=fl(a,r); lathe(A,[(0,-3),(1.5,-2.5),(1.7,-1.2),(.9,.0),(0,.1)],(x,y,-1.2-(r-19)*.9),S,7,phase=i,uvs=.5)
    def th(x,y): r=math.hypot(x,y); up=min(1,max(0,(y-10)/14)); s=min(1,max(0,(r-17)/14)); f=min(1,max(0,(r-200)/200)); return -.1+gz(x,y)*(r<18)+(1-up)*(-17*s)+up*s*(3*fbm(x*.02,y*.02,3)-min(1,max(0,(y-60)/60))*22)+f*f*34*max(0,.45+fbm(x*.005,y*.005,4))
    run('env23',A,th,22,LMP,FI,So,rad=(16.8,900,220,120),grass=(3200,-.1))
def e24():   # TAŞ KÖPRÜ
    A,So,FI,LMP,LV=start(224); ground(A,S,14.6,z=-.07,dirt=.5); pave(A,[2.2,3.3,4.5,5.8,7.1,8.5,9.9,11.3,12.8,14.4],(S,),.0,dirt=.35); vring(A,0,0,arc(-9,0,15.4,14.5,6),S,64); ngon(A,2.1,-.1,.2,MA); ngon(A,1.65,.2,.4,S)
    # köprü feneri: kubbeli taş kandillik
    for i in range(6): x,y=fl(i/6*2*pi+pi/6,1.05); column(A,x,y,.4,1.9,.11,MA)
    lathe(A,[(1.25,2.3),(1.38,2.36),(1.38,2.55),(1.22,2.6)]+[(1.2*cos(t),2.6+1.0*sin(t)) for t in np.linspace(.05,1.52,8)],(0,0,0),LE,24,uvs=.8); alem(A,(0,0,3.6),1.2); lathe(A,[(0,.4),(.45,.4),(.40,.55),(.2,.7),(.18,1.05),(.42,1.2),(.46,1.3),(0,1.25)],(0,0,0),MA,14); FI.append((0,0,1.25,.6)); LMP+=[(0,0,1.8,380),(0,-1.9,1.4,120)]
    G=[pi/2,-pi/2,1.05,-1.05,2.1,-2.1]; parapet(A,13.7,G[:2]+G[2:],S,.95,1.9,False)
    for s in(-1,1):   # iki yana kemerli köprü
        prof=lambda x:.0+3.0*sin(min(1,max(0,(x-14)/36))*pi)*.9
        X=np.linspace(13.9,50,25)
        grid(A,[[(s*x,y,prof(x)) for x in X] for y in(-2.6,-1.3,0,1.3,2.6)],lambda i,j:(X[j]*.5,i*.65),S,[[(.6,0,.3,1)]*25]*5,flip=s<0)
        for sy in(-1,1):
            f=lambda u,v,d:(s*u,sy*(2.6+d),v); pl=Polygon([(x,prof(x)+.0) for x in X]+[(50,-10),(13.9,-10)]).buffer(0); ar=unary_union([Point(32,-7.5).buffer(11.5,24)]); [prism(A,p,f,0,-.4,.03,S,lambda u,v:(u*.4,v*.4)) for p in polys(pl.difference(ar))]
            for x0,x1 in zip(X,X[1:]): prism(A,Polygon([(x0,prof(x0)),(x1,prof(x1)),(x1,prof(x1)+.9),(x0,prof(x0)+.9)]),f,.12,-.35,.03,S); prism(A,Polygon([(x0,prof(x0)+.9),(x1,prof(x1)+.9),(x1,prof(x1)+1.03),(x0,prof(x0)+1.03)]),f,.2,-.43,.02,MA)
        T=np.linspace(.02,pi-.02,21); grid(A,[[(s*(32-11.5*cos(t)),y,-7.5+11.5*sin(t)*.985) for t in T] for y in(-2.6,0,2.6)],lambda i,j:(j*.8,i*1.2),S,[[(.5,0,.4,1)]*21]*3,flip=s>0)
        for sy in(-1,1): bx(A,(s*51,sy*4.2,3),(4,3.6,13),S,0,bev=.08); lathe(A,[(3.1,0),(3.2,.2),(1.6,1.8),(0,3)],(s*51,sy*4.2,9.5),LE,4,phase=pi/4)
        prism(A,box(-2.5,4,2.5,8).difference(affinity.translate(arch_poly(1.9,1.2),0,3.0)),lambda u,v,d:(s*(50+d),u,v),.5,-.5,.05,S)
    for a in(.45,-.45,0,2.7,-2.7,pi): x,y=fl(a,12.8); post(A,x,y,FI,LMP,2.2)
    for a,r in((.62,11.6),(-.7,11.7),(2.5,11.5),(-2.45,11.7)): x,y=fl(a,r); crate(A,x,y,0,.8,a); barrel(A,x+.9*cos(a),y-.9*sin(a)); sack(A,x-.7*cos(a),y+.7*sin(a),0,1.1)
    for i in range(44):   # iki yakada evler
        s=-1 if i%2 else 1; x=s*rnd.uniform(58,100); y=rnd.uniform(-90,110); h=rnd.uniform(4,7); w=rnd.uniform(5,8); z=3+(abs(x)-58)*.22; bx(A,(x,y,z+h/2-7),(w,w*.9,h+18),MA if i%3 else S,0,bev=.08,uvs=.3); [grid(A,[[(x+u*w*.58,y+q*w*.55*(1-k),z+h+2+w*.28*k) for u in(-1,1)] for k in(0,1)],lambda i,j:(j*2,i),S,[[(.1,0,.4,1)]*2]*2,flip=q>0) for q in(-1,1)]
    minar(A,64,46,4,1.0); minar(A,-68,-30,4,.9); boat(A,7,28,.3,1.6,-3.9,True); boat(A,-9,-30,-.4,1.5,-3.9)
    def th(x,y): b=min(1,max(0,(abs(x)-46)/12)); r=math.hypot(x,y); m=min(1,max(0,(abs(x)-90)/200)); return -9+b*12+b*2*fbm(x*.03,y*.03,3)+m*70*max(.1,.5+fbm(x*.006,y*.006,3))
    run('env24',A,th,23,LMP,FI,So,rad=(15.2,900,220,130),grass=(0,1))
def e25():   # DARPHANE
    A,So,FI,LMP,LV=start(225); ground(A,S,15.5); pave(A,[2.7,3.7,4.7,5.8,6.9,8.0,9.2,10.4,11.6,12.8,15.2],(S,MA,S),dirt=.15,jit=.003)
    ngon(A,2.6,-.1,.2,MA); ngon(A,2.1,.2,.36,WO)
    for s in(-1,1): bx(A,(s*.95,0,1.45),(.42,.62,2.2),WO,bev=.05,tint=.3); bx(A,(s*.95,0,2.5),(.5,.72,.16),GO,bev=.02)
    bx(A,(0,0,2.72),(2.5,.62,.44),WO,bev=.05,tint=.4); bx(A,(0,0,.62),(1.7,.9,.52),LE,bev=.06); lathe(A,[(0,.88),(.30,.88),(.30,.98),(0,1.0)],(0,0,0),GO,20); lathe(A,[(0,1.3),(.24,1.3),(.24,1.45),(.13,1.5),(.13,3.3),(.2,3.35),(.2,3.5),(0,3.52)],(0,0,0),LE,16)
    for i in range(26): z=1.52+i*.045; lathe(A,[(.12,z),(.165,z+.02),(.12,z+.04)],(0,0,0),GO,14)
    rod(A,(-1.9,0,3.42),(1.9,0,3.42),.06,WO,8); [lathe(A,[(.0,-.17),(.12,-.12),(.17,0),(.12,.12),(0,.17)],(s*1.9,0,3.42),LE,12) for s in(-1,1)]; LMP+=[(0,-1.8,2.2,320),(0,1.8,2.2,160)]
    def heap(x,y,z,r,h,n=150):
        vring(So,x,y,[(r,z),(r*.72,z+h*.45),(r*.36,z+h*.82),(.02,z+h)],GO,14,1.2,bump=.05)
        for i in range(n): a=rnd.random()*6.28; q=rnd.random()**.6; rr=r*q*1.05; zz=z+h*(1-q)**.9; t=rnd.random()*3; m=np.array([sin(a)*.5*rnd.random()+rnd.gauss(0,.2),cos(a)*.5*rnd.random()+rnd.gauss(0,.2),1.]); m/=np.linalg.norm(m); x1=np.cross(m,[0,1,.1]); x1/=np.linalg.norm(x1); lathe(So,[(0,.012),(.055,.012),(.055,-.012)],(x+rr*sin(a),y+rr*cos(a),zz+.02),GO,7,np.stack([x1,np.cross(m,x1),m],1),1,rnd.random())
    for a in(pi/4,3*pi/4,-pi/4,-3*pi/4): x,y=fl(a,2.0); heap(x,y,.2,.5,.34,60)
    def chest(at,rot,u,r,z,s):
        bx(A,at(u,r,z+.22*s),(.95*s,.55*s,.44*s),WO,rot,bev=.03); bx(A,at(u,r+.24*s,z+.68*s),(.95*s,.10*s,.5*s),WO,rot,.3,bev=.03); [bx(A,at(u+q*s,r,z+.22*s),(.07*s,.58*s,.46*s),GO,rot,bev=.01) for q in(-.36,0,.36)]; x,y,zz=at(u,r-.02,z+.40*s); heap(x,y,zz,.30*s,.20*s,34)
    def bay(k,a,at,R,rot):
        bx(A,at(0,R+.85,.42),(3.9,1.2,.84),WO if k%2 else S,rot,bev=.03,tint=.3)
        if k%3==0: [chest(at,rot,u,R+.8,.84,1.) for u in(-1.05,1.05)]
        elif k%3==1: [ (lathe(A,[(0,0),(.05,0),(.05,.02+.02*(i%5)),(0,.03+.02*(i%5))],at(-1.6+.13*i,R+.55+.12*(i%3),.84),GO,8)) for i in range(26)]; rod(A,at(0,R+.9,.84),at(0,R+.9,1.9),.03,GO,7); rod(A,at(-.55,R+.9,1.85),at(.55,R+.9,1.85),.02,GO,6); [ (lathe(A,[(0,0),(.2,.03),(.22,.06),(0,.05)],at(u,R+.9,1.2),GO,12),rod(So,at(u,R+.9,1.84),at(u,R+.9,1.25),.006,GO,4)) for u in(-.52,.52)]
        else: x,y,_=at(0,R+.85,0); heap(x,y,.84,.75,.6,110)
        prism(A,box(-1.95,1.6,1.95,1.72),lambda u,v,d:at(u,R+1.72-d,v),.05,-.05,.01,GO)
    H=hall(A,So,bay,mp=(S,RE),mv=(S,RE),pl=PL,wall=S,cols=GO)
    for a in H['pa']: p=fl(a+pi/8,H['AP']); hang(So,(*p,4.3),H['SP']+H['aw']*1.2,1.4); LMP.append((*p,4.1,105)); FI.append((*p,4.2,.17)); q=fl(a,9.3); brazier(A,*q,FI,LMP,.95,.5,100)
    for a in(0,pi/2,-pi/2,pi): x,y=fl(a,10.0); at=at_(a,x,y); chest(at,-a,0,0,0,1.25) if a else None
    LMP+=[(0,0,6.4,800),(0,0,9.2,420)]+[(*p,90) for p in H['bay']]; hang(So,(0,0,6.6),H['DZ']+4,2.6)
    run('env25',A,flat_th(),24,LMP,FI,So,spp=130,rad=(15,900,140,70),grass=(0,1))
def crys(A,x,y,z,h,r,a,t,seed=0,mat=IC):   # buz kristali
    d=np.array([sin(a)*sin(t),cos(a)*sin(t),cos(t)]); X=np.cross(d,[0,1,.1]); X/=np.linalg.norm(X); lathe(A,[(r*.8,-.3),(r,h*.15),(r*.82,h*.72),(0,h)],(x,y,z),mat,6,np.stack([X,np.cross(d,X),d],1),.8,.95,seed)
def peak(A,x,y,h,r,a,t,seed):   # karlı sivri kaya
    d=np.array([sin(a)*sin(t),cos(a)*sin(t),cos(t)]); X=np.cross(d,[0,1,.1]); X/=np.linalg.norm(X); M=np.stack([X,np.cross(d,X),d],1); k=.42+.12*sin(seed*3.); rr=lambda q:r*(1-q)**.85*(1+.16*sin(q*19+seed))
    lathe(A,[(rr(0)*1.2,-.4)]+[(rr(q),h*q) for q in(.12,.28,.44,.60)]+[(rr(.60)*.9,h*.62)],(x,y,0),S,7,M,.6,.35,seed); lathe(A,[(rr(k)*.97,h*k)]+[(rr(q)+.05,h*q) for q in np.linspace(k+.03,.94,5)]+[(0,h)],(x,y,0),MA,7,M,.6,1.,seed)
def e26():   # ERCİYES ZİRVESİ
    A,So,FI,LMP,LV=start(226); gz=ground(A,MA,17.5,.20,-.02,.22,0.,f=.35); pave(A,[1.9,2.8,3.8],(S,),.2,d=.02,jit=.02,dirt=0)
    ngon(A,1.85,-.1,.22,S); 
    for i in range(15): a=i*2.4; q=.12+.09*(i%5); x,y=fl(a,q*1.8); crys(A,x,y,.2,rnd.uniform(1.0,2.0)*(1.6 if i==0 else 1),rnd.uniform(.16,.30),a,.10+.40*q*1.6*(i>0),i)
    lathe(A,[(0,.22),(1.3,.22),(1.42,.42),(1.25,.44),(1.1,.36),(0,.36)],(0,0,0),MA,26); LMP+=[(0,-1.5,1.6,150)]
    G=[.62,-.62,1.4,-1.4,2.3,-2.3]
    for i in range(30):
        a=((i+.5)/30*2*pi+pi)%(2*pi)-pi
        if min(abs(((a-g)+pi)%(2*pi)-pi) for g in G)<.15: continue
        x,y=fl(a,rnd.uniform(14.2,15.2)); vring(A,x,y,[(2.0,-.4),(1.75,.1),(1.2,.45),(.6,.62),(.03,.68)],MA,14,.4,bump=.35,tint=1.)
        for q in range(3): h=rnd.uniform(2.4,5.6)*(1 if q==0 else .6); r=h*.17+.25; aa=a+rnd.gauss(0,1.2)+(q*2.1); t=rnd.uniform(.05,.42); ox,oy=x+.6*sin(aa)*(q>0),y+.6*cos(aa)*(q>0); peak(A,ox,oy,h,r*1.5,aa,t,i+q)
        if i%3==0: [crys(A,x*.90+rnd.gauss(0,.3),y*.90+rnd.gauss(0,.3),gz(x,y),rnd.uniform(.6,1.5),rnd.uniform(.10,.2),rnd.random()*6,rnd.uniform(.05,.5),q) for q in range(4)]
    for a,r in((1.02,11.0),(-1.0,11.2),(1.85,10.8),(-1.85,11.2),(2.85,10.6)):   # keçe çadırlar, kızak, odun
        x,y=fl(a,r); 
        if abs(a)>1.9: lathe(A,[(0,0),(.9,0),(1.0,.08),(.96,.75),(.55,1.25),(.12,1.5),(0,1.5)],(x,y,-.05),CV,18,uvs=.8); at=at_(a+pi,x,y); prism(A,arch_poly(.24,.5),lambda u,v,d:at(u,.96+d,v),.05,-.05,.01,TE)
        else: [rod(A,(x-.8*cos(a),y+.8*sin(a),.16+.27*(j//3)),(x+.8*cos(a)+.3*(j%3)*sin(a),y-.8*sin(a)+.3*(j%3)*cos(a),.16+.27*(j//3)),.14,WO,8) for j in range(6)]; crate(A,x+1.2*sin(a),y+1.2*cos(a),0,.7,a)
    for a in(0,.3,-.3,1.0,-1.0,1.85,-1.85,2.75,-2.75): x,y=fl(a,12.4); post(A,x,y,FI,LMP,1.9,110)
    for a in(.0,2.55): x,y=fl(a,13.0); rod(A,(x,y,-.2),(x,y,5.2),.06,WO,7); alem(A,(x,y,5.2),1.0); strip(So,[[(x+.08+1.6*u,y+.12*sin(u*7)*u,4.9-1.0*v-.2*u) for u in np.linspace(0,1,9)] for v in np.linspace(0,1,5)],TE,lambda i,j:(j*.15,i*.2))
    for i in range(50): x,y=fl(rnd.random()*6.28,rnd.uniform(3.2,13)); lathe(A,[(0,-.1),(.14,-.04),(.17,.03),(.08,.11),(0,.12)],(x,y,gz(x,y)),S if i%2 else MA,6,phase=rnd.random()*3,uvs=1)
    def th(x,y): r=math.hypot(x,y); s=min(1,max(0,(r-17)/40)); return -.06+gz(x,y)*(r<18)-s*14+s*5*fbm(x*.02,y*.02,4)-min(1,max(0,(r-60)/120))*30+min(1,max(0,(r-110)/200))*95*max(0,.40+fbm(x*.008,y*.008,3,5))
    run('env26',A,th,25,LMP,FI,So,rad=(16.8,900,240,120),grass=(0,1))
if __name__=='__main__': globals()['e'+sys.argv[1]]()
