# 7-16. mekânlar
from kit import *
import zengin; from zengin import run
def e7():   # TERSANE: rıhtım, kızakta kadırga
    A,So,FI,LMP,LV=start(77); ground(A,S,15.6,z=-.07,dirt=.8); pave(A,[3.6,4.8,6.0,7.3,8.6,9.9,11.2],(S,),.03,dirt=.5)
    for i in range(int(2*pi*12.4/.42)): a0=i/(int(2*pi*12.4/.42))*2*pi; slab(A,a0,a0+.031,11.2,14.4,.02+rnd.gauss(0,.008),WO,lambda u,v:(v*.8,u*.8),bev=.012,sub=1,thk=.12)
    for i in range(48):
        a=i/48*2*pi
        if i%4==0: x,y=fl(a,14.5); rod(A,(x,y,-3),(x,y,.75),.14,WO,8,tint=.2); lathe(A,[(0,0),(.17,0),(.17,.06),(0,.10)],(x,y,.74),LE,10)
    # kadırga
    L=3.3; hw=lambda t:.92*(1-abs(t)**2.6)**.8*(1-.12*t); sh=lambda t:1.35+.55*abs(t)**2.4+(.35 if t<-.8 else 0)*(-t-.8)*5; ky=lambda t:.42+.75*abs(t)**3.2
    n=26; m=8; P=[]
    for i in range(n+1):
        t=-1+2*i/n; row=[]
        for j in range(2*m+1): q=j/m-1; w=hw(t)*abs(q)**.55*(1 if q>0 else -1); z=ky(t)+(sh(t)-ky(t))*abs(q)**1.9; row.append((w,t*L,z))
        P.append(row)
    U=lambda i,j:(i*.26,j*.13); C=[[(.3+.5*((j*7+i//5)%3)/3,0,.3*(1-abs(j/m-1)),1) for j in range(2*m+1)] for i in range(n+1)]; grid(A,P,U,WO,C,flip=True); grid(A,[[(x*.94,y*.985,z+.035) for x,y,z in r] for r in P],U,WO,C)
    for s in(-1,1):
        E=[P[i][0 if s<0 else 2*m] for i in range(n+1)]
        for p,q in zip(E,E[1:]): rod(A,p,q,.055,WO,6,tint=.15); 
        for p,q in zip(E,E[1:]): rod(So,(p[0]*1.01,p[1],p[2]-.22),(q[0]*1.01,q[1],q[2]-.22),.022,GO,5)
        for i in range(4,23,2): x,y,z=E[i]; rod(So,(x*.6,y,z+.02),(x*.6+s*2.3,y-.25,.16),.028,WO,5); bx(So,(x*.6+s*2.5,y-.27,.10),(.55,.13,.03),WO,0,bev=.01)
    for y in np.linspace(-2.2,1.8,6): bx(A,(0,y,1.22),(1.45,.24,.07),WO,bev=.01)
    for y in(-2.3,-.8,.8,2.3):
        for s in(-1,1): rod(A,(s*1.25,y,-.05),(s*.62,y,.85),.08,WO,7)
        bx(A,(0,y,.14),(2.7,.22,.26),WO,bev=.03,tint=.2)
    rod(A,(0,.3,.6),(0,.3,6.6),.095,WO,10,r2=.05); rod(So,(-.9,-2.3,4.2),(.5,2.7,7.6),.05,WO,8,r2=.03); alem(A,(0,.3,6.6),1.4)
    Z=lambda k,w:np.array([-.9,-2.3,4.2])+(np.array([.5,2.7,7.6])-np.array([-.9,-2.3,4.2]))*k+np.array([.0,.0,-.12-.16*abs(sin(k*22))-w*.16]); strip(So,[[tuple(Z(k/40,w)+np.array([.10*cos(w*3.1+k),0,0])) for k in range(41)] for w in(0,.5,1.,1.5)],CV,lambda i,j:(j*.12,i*.12))
    for p in((0,3.0,1.8),(-.8,-1.5,1.5),(.8,-1.5,1.5),(0,-3.1,2.0)): rod(So,(0,.3,6.3),p,.010,CV,4)
    lathe(A,[(0,0),(.12,.05),(.05,.35),(.02,.9),(0,1.)],(0,L-.05,1.25),GO,10,np.array([[1,0,0],[0,.3,-.95],[0,.95,.3]]).T); hang(So,(0,-L+.1,2.75),3.1,1.3); FI.append((0,-L+.1,2.65,.20)); LMP+= [(0,-L+.1,2.6,120),(0,0,2.2,260)]
    # gözler (kemerli kayıkhaneler)
    F=lambda u,v,d:(u,12.9-d,v)
    for cx in(-4.4,0,4.4):
        for p in polys(box(cx-2.2,0,cx+2.2,4.9).difference(affinity.translate(arch_poly(1.65,2.0),cx,0))):
            for z in np.arange(0,4.9,.5):
                for q in polys(p.intersection(box(cx-2.2,z,cx,z+.5)))+polys(p.intersection(box(cx,z,cx+2.2,z+.5))): prism(A,q,F,rnd.gauss(0,.012),-.8,.03,S,dirt=max(0,1-z/2)*.7)
        for p in voussoirs(1.65,2.0,.36,8): prism(A,affinity.translate(Polygon(p),cx,0),F,.06,-.86,.03,S)
        for s in(-1,1): prism(A,box(13.6,0,19,3.6),lambda u,v,d,s=s:(cx+s*(2.0-d),u,v),0,-.35,.02,S)
        for s in(-1,1): grid(A,[[(cx+s*2.35*(1-k),y,4.8+1.5*k) for k in(0,.5,1)] for y in(12.4,15.5,19)],lambda i,j:(j*.9,i*1.6),WO,[[(.4,0,.2,1)]*3]*3,flip=s>0); grid(A,[[(cx+s*2.35*(1-k),y,4.72+1.5*k) for k in(0,.5,1)] for y in(12.4,15.5,19)],lambda i,j:(j*.9,i*1.6),WO,[[(.2,0,.4,1)]*3]*3,flip=s<0)
        prism(A,Polygon([(cx-2.2,4.9),(cx+2.2,4.9),(cx,6.25)]),F,-.1,-.5,.02,WO); alem(A,(cx,12.6,6.25),1.0)
        for i in range(5): rod(A,(cx-1.2+.5*i,14,.2+.2*(i%2)),(cx-1.2+.5*i,18,.2+.2*(i%2)),.16,WO,8)
    # vinç, tomruk, halat, çıpa, fıçı
    for a,r in((1.15,11.6),(-2.3,11.8)):
        x,y=fl(a,r); rod(A,(x,y,0),(x,y,5.2),.16,WO,10); q=(x*.72,y*.72,6.4); rod(A,(x,y,3.2),q,.09,WO,8); rod(So,q,(q[0],q[1],2.6),.014,CV,4); rod(A,(x*1.12,y*1.12,0),(x,y,3.6),.08,WO,7); crate(So,q[0],q[1],1.75,.75)
    for a,r in((.75,11),(-1.0,11.2),(1.9,11.4),(-1.8,11.0),(2.75,11.6),(-2.8,11.4)):
        x,y=fl(a,r); k=rnd.randrange(3)
        if k==0: [rod(A,(x-.9*cos(a),y+.9*sin(a),.17+.3*j//1*.0+(.29*(j//3))),(x+.9*cos(a)+(.31*(j%3))*sin(a),y-.9*sin(a)+(.31*(j%3))*cos(a),.17+.29*(j//3)),.15,WO,8) for j in range(5)]
        elif k==1: barrel(A,x,y); barrel(A,x+.75,y+.2); barrel(A,x+.3,y+.75,0,.85)
        else: crate(A,x,y,0,.8,a); crate(A,x+.1,y,.82,.55,a+.4)
        x,y=fl(a+.18,r-.3); [lathe(So,[(.30,.06+.09*j),(.40,.02+.09*j),(.40,.10+.09*j),(.30,.12+.09*j)],(x,y,0),CV,14,uvs=2) for j in range(4)]
    for a in(.42,-.42,1.45,-1.5,2.4,-2.6): x,y=fl(a,13.9); rod(A,(x,y,0),(x,y,2.4),.06,WO,7); torch(A,x,y,2.5,FI,LMP,.5)
    kul(A,-150,190,-6,1.3,4); kul(A,160,150,-6,1.0,2)
    def th(x,y): r=math.hypot(x,y); s=min(1,max(0,(r-15)/3)); f=min(1,max(0,(r-130)/160)); return -.3-6*s+f*f*(26*max(0,.55+fbm(x*.006,y*.006,4,4)))
    run('env7',A,th,6,LMP,FI,So,rad=(15.2,900,200,110),grass=(0,1))
def e8():   # HAMAM
    A,So,FI,LMP,LV=start(88); ground(A,S,15.5); pave(A,[2.9,3.8,4.7,5.7,6.8,7.9,9.0,10.2,11.4,12.5,13.6,15.2],(MA,MA,TI,MA),dirt=.05,jit=.003)
    ngon(A,2.75,-.1,.20,MA); ngon(A,2.45,.20,.46,MA); ngon(A,2.55,.46,.56,MA)
    for i in range(8): prism(A,Polygon([fl((i-.5)/8*2*pi,1.5),fl((i-.5)/8*2*pi,1.75),fl((i+.5)/8*2*pi,1.75),fl((i+.5)/8*2*pi,1.5)]),lambda u,v,d:(u,v,d),.575,.50,.004,TI,lambda u,v:(u*.5,v*.5))
    lathe(A,[(0,.56),(.55,.56),(.50,.64),(.26,.72),(.22,.95),(.30,1.02),(.72,1.16),(.90,1.34),(.94,1.46),(.88,1.47),(.80,1.36),(0,1.22)],(0,0,0),MA,28,uvs=1,tint=.9); lathe(A,[(0,1.38),(.80,1.38)],(0,0,0),LE,22,tint=0)
    for i in range(8): t=i/8*2*pi+.2; lathe(A,[(.0,-.02),(.10,0),(.12,.04),(.05,.07),(0,.08)],(.86*sin(t),.86*cos(t),1.40),GO,10)
    lathe(A,[(0,1.3),(.10,1.32),(.06,1.55),(.16,1.75),(.30,1.92),(.33,2.0),(.28,2.0),(0,1.88)],(0,0,0),GO,20); lathe(A,[(0,1.95),(.05,1.98),(.03,2.12),(0,2.2)],(0,0,0),GO,10); LMP.append((0,0,2.8,260))
    for i in range(12): t=i/12*2*pi; strip(So,[[(((.32+.45*v**.5)*sin(t+w*.03)),((.32+.45*v**.5)*cos(t+w*.03)),1.98-.58*v**1.8) for w in(-1,1)] for v in np.linspace(0,1,6)],MA,lambda i,j:(j*.03,i*.2),(1,1,0,1))
    def bay(k,a,at,R,rot):
        panel(A,at,R+1.50,-1.95,1.95,.4,2.6,TI,lambda u,v:(u*.5,v*.5),9,7); bx(A,at(0,R+.9,.36),(3.9,1.3,.12),MA,rot); bx(A,at(0,R+.35,.16),(3.9,.14,.34),MA,rot)
        for u in(-1.05,1.05):
            lathe(A,[(0,0),(.30,.0),(.26,.10),(.40,.30),(.46,.46),(.42,.47),(.36,.36),(0,.26)],at(u,R+1.05,.42),MA,18,uvs=1,tint=.9); lathe(A,[(0,.38),(.38,.38)],at(u,R+1.05,.42),LE,14,tint=0); rod(A,at(u,R+1.45,1.35),at(u,R+1.18,1.35),.035,GO,8); lathe(A,[(0,0),(.09,.02),(.03,.06),(0,.07)],at(u,R+1.2,1.38),GO,8); strip(So,[[at(u+w*.022,R+1.17,1.33-v*.5) for w in(-1,1)] for v in(0,.5,1)],MA,lambda i,j:(j*.03,i*.2),(1,1,0,1))
            pot(So,*at(u+.55,R+.72,.42),.38,GO)
        for u in(-.2,.15): bx(So,at(u,R+.75,.48+.06*(u>0)),(.42,.30,.10),(PE if k%2 else CV),rot+.2,bev=.03)
    H=hall(A,So,bay,pier='col',mp=(MA,MA),mv=(MA,RE),pl=MA,wall=MA,dome_holes=True,win=False)
    for a in H['pa']: p=fl(a+pi/8,H['AP']); hang(So,(*p,4.4),H['SP']+H['aw']*1.2,1.2); LMP.append((*p,4.2,60))
    for a in range(8): x,y=fl(a*pi/4,5.6); bx(A,(x,y,.22),(1.5,.5,.42),MA,-a*pi/4,bev=.05); 
    for i in range(22): x,y=fl(rnd.random()*6.28,rnd.uniform(3.4,11.5)); bx(So,(x,y,.05),(.11,.26,.07),WO,rnd.random()*3,bev=.02)
    LMP+=[(*p,70) for p in H['bay']]
    run('env8',A,flat_th(),7,LMP,FI,So,spp=140,rad=(15,900,140,70),grass=(0,1))
def palm(A,So,x,y,h,z=0.):
    lx,ly=rnd.uniform(-.9,.9),rnd.uniform(-.9,.9); P=[np.array([x+lx*t**2,y+ly*t**2,z-.3+(h+.3)*t]) for t in np.linspace(0,1,9)]
    for i,(p,q) in enumerate(zip(P,P[1:])): lathe(A,[(.17-.008*i,0),(.20-.008*i,np.linalg.norm(q-p)*.8),(.15-.008*i,np.linalg.norm(q-p))],p,WO,8,uvs=1,tint=.5)
    c=P[-1]
    for i in range(15):
        a=i/15*2*pi+rnd.random()*.3; el=rnd.uniform(-.1,.9); L=rnd.uniform(2.0,2.7); d=np.array([sin(a)*cos(el),cos(a)*cos(el),sin(el)]); sd=np.array([cos(a),-sin(a),0]); G=[]
        for k in range(9): t=k/8; p=c+d*L*t+np.array([0,0,-1.5*t*t*(.6+.4*cos(el))]); w=.34*sin(pi*min(1,.08+.9*t))**.7; G.append([tuple(p+sd*w*q+np.array([0,0,-.35*w*abs(q)])) for q in(-1,0,1)])
        strip(So,G,LF,lambda i,j:(j*.35,i*.30),(.7,0,0,1))
    for i in range(6): a=i; lathe(So,[(0,-.06),(.05,-.03),(.05,.03),(0,.06)],c+np.array([.2*sin(a),.2*cos(a),-.22]),PE,7,tint=.6)
def e9():   # ÇÖL VAHASI
    A,So,FI,LMP,LV=start(99); gz=ground(A,SA,17.5,.16,-.03,.33,0.,f=.30); 
    for i in range(46): x,y=fl(rnd.random()*6.28,rnd.uniform(3,13)); slab(A,0,.001,1,1.01,0) if 0 else lathe(A,[(0,-.1),(.10,-.04),(.13,.03),(.07,.09),(0,.10)],(x,y,gz(x,y)+.02),S,6,phase=rnd.random()*3,uvs=1)
    # kuyu
    pave(A,[1.35,2.0,2.7],(S,),.08,d=.03)
    for k,(z0,z1) in enumerate(((-.1,.32),(.32,.62),(.62,.92))):
        for i in range(12): o=.5*(k%2); slab(A,(i+o)/12*2*pi,(i+.97+o)/12*2*pi,.86,1.22+rnd.gauss(0,.012),z1,S,bev=.04,thk=z1-z0)
    lathe(A,[(0,.55),(.9,.55)],(0,0,0),LE,20,tint=0)
    for s in(-1,1): rod(A,(s*1.05,0,.8),(s*1.0,0,2.75),.075,WO,8); rod(A,(s*1.05,-.5,.85),(s*1.02,0,1.9),.045,WO,6)
    rod(A,(-1.25,0,2.7),(1.25,0,2.7),.085,WO,9); lathe(A,[(.04,-.10),(.17,-.09),(.13,0),(.17,.09),(.04,.10)],(0,0,2.7),WO,14,np.array([[0,0,1],[0,1,0],[1,0,0]],float).T); rod(So,(0,.14,2.7),(0,.14,1.55),.012,CV,4); lathe(A,[(0,0),(.15,0),(.20,.30),(.18,.30),(0,.05)],(0,.14,1.22),WO,12)
    for s in(-1,1): grid(A,[[(x,s*1.15*(1-k),3.25+.75*k-.35) for x in(-1.4,-.5,.5,1.4)] for k in(0,.5,1)],lambda i,j:(j*.6,i*.6),CV,None,flip=s>0); grid(A,[[(x,s*1.15*(1-k),3.22+.75*k-.35) for x in(-1.4,-.5,.5,1.4)] for k in(0,.5,1)],lambda i,j:(j*.6,i*.6),CV,None,flip=s<0)
    for a in(.6,-1.4,2.6): x,y=fl(a,1.75); pot(A,x,y,.02,1.1,(TI,GO,SA)[int(abs(a))%3])
    LMP.append((0,0,2.0,140))
    # yıkık kerpiç surlar
    R=13.8; G=[.85,-.85,1.9,-1.9,2.75,-2.75]; C=2*pi*R
    top=Polygon([(-C/2,20)]+[(-C/2+C*i/40,1.3+1.9*abs(noise(i*.43,7.7))+(1.2 if i%9<3 else 0)) for i in range(41)]+[(C/2,20)]); ops=unary_union([arcop(R,g,1.5,1.9) for g in G]+[top.buffer(0),box(-3.4,-1,3.4,9)]); ringwall(A,R,.8,4.4,ops,SA,course=(.34,.44),width=(.7,1.1),jit=.02,bev=.05)
    for g in G:
        for p in voussoirs(1.5,1.9,.30,7): prism(A,affinity.translate(Polygon(p),g*R,0),cyl(R),.05,-.85,.04,SA)
    for a,r,h in((.30,15.5,6),(.55,15.2,7.2),(-.42,15.6,6.6),(-.62,15.0,5.6),(1.35,15.8,6.8),(-1.4,15.4,7.5),(2.35,15.8,6),(-2.3,15.5,7),(1.2,10.8,5.2),(-2.05,10.6,5.0),(.2,16.6,7.8),(-.12,17.,6.4),(2.95,16.2,7),(-3.05,16.5,6.6)): x,y=fl(a,r); palm(A,So,x,y,h)
    # çadır ve denkler
    for cx,cy,s in((0,13.2,2.6),(-9.6,-5.6,1.9)):
        for k in range(4): q=[(cx-s,cy-s*.7),(cx+s,cy-s*.7),(cx+s,cy+s*.7),(cx-s,cy+s*.7)]; rod(A,(*q[k],-.1),(*q[k],1.7),.05,WO,7)
        for zz in(2.9,): rod(A,(cx-s*.5,cy,-.1),(cx-s*.5,cy,zz),.06,WO,7); rod(A,(cx+s*.5,cy,-.1),(cx+s*.5,cy,zz),.06,WO,7)
        f=lambda u,v:(cx+(u*2-1)*s*1.12,cy+(v*2-1)*s*.8,1.55+1.35*min(1,max(0,1-abs(v*2-1)))**.75*min(1,1.15-.30*abs(u*2-1)**3)+.05*sin(u*20)*abs(v*2-1)); strip(A,[[f(i/14,j/8) for i in range(15)] for j in range(9)],TE if s>2 else CV,lambda i,j:(j*.18,i*.22)); carpet(So,cx,cy-.3,s*1.5,s*1.1,0,.09); [cushion(A,cx+q*s*.5,cy+.7,.08,1.1,rnd.random()) for q in(-1,0,1)]
    for a,r in((1.55,9.5),(-1.1,10),(2.5,9.6),(-2.75,9.4),(.95,10.6)):
        x,y=fl(a,r); [bx(A,(x+rnd.gauss(0,.4),y+rnd.gauss(0,.4),.26+.5*(j//3)),(.95,.6,.52),(CV,TE,CP)[j%3],rnd.random()*3,bev=.12,uvs=.8) for j in range(4)]; pot(A,x+.9,y+.5,gz(x,y),1.2,TI if a>0 else GO)
    for a in(1.0,-1.25,2.2,-2.45): x,y=fl(a,8.8); [rod(A,(x+.3*sin(k*2.1),y+.3*cos(k*2.1),-.05),(x-.05*sin(k*2.1),y-.05*cos(k*2.1),1.2),.026,WO,6) for k in range(3)]; torch(A,x,y,1.3,FI,LMP,.45,60)
    def th(x,y):
        r=math.hypot(x,y); s=min(1,max(0,(r-17)/40)); q=x*.8+y*.6; d=abs(((q*.012+fbm(x*.008,y*.008,3)*1.3)%1)-.5)*2; return -.08+gz(x,y)*(r<18)+s*(9*(1-d)**1.6-2.5+1.2*fbm(x*.05,y*.05,2))+min(1,max(0,(r-260)/300))*26*max(0,.4+fbm(x*.004,y*.004,5))
    run('env9',A,th,8,LMP,FI,So,rad=(16.8,900,220,130),grass=(1200,.15))
def e10():  # ENDERUN KÜTÜPHANESİ
    A,So,FI,LMP,LV=start(110); ground(A,S,15.5); pave(A,[2.7,3.7,4.7,5.8,6.9,8.0,9.2,10.4,11.6,12.8,15.2],(MA,WO,WO),dirt=.05,jit=.002,w=(.8,1.1))
    ngon(A,2.6,-.1,.18,MA); ngon(A,2.0,.18,.36,WO)
    # büyük yazma: oymalı rahle üstünde açık kitap
    for s in(-1,1):
        for q in(0,1): prism(A,Polygon([(-.55,.0),(-.20,.0),(-.12,.35),(.12,.35),(.20,0),(.55,0),(.62,.75),(.5,1.25),(-.5,1.25),(-.62,.75)]),lambda u,v,d:(u,(s*(.55-.95*v)+d),.36+v*.86) if q==0 else (u,(s*(.55-.95*v)+d*1.),.36+v*.86),.04,-.04,.02,WO,lambda u,v:(v*.8,u*.8),tint=.35) if q==0 else None
    bz=lambda x:1.46+.10*sin(min(1,abs(x)/.75)*pi)*.9+.05*abs(x)
    for lay,(k,m) in enumerate(((0,PE),(1,MA),(2,MA))): grid(A,[[(x*(1.02-.02*k),y*(1.02-.03*k),bz(x)+.03*k-(.07 if lay==0 else 0)) for x in np.linspace(-.85,.85,17)] for y in np.linspace(-.58,.58,7)],lambda i,j:(.02+.08*(j/16) if m==PE else j*.12,.2+i*.1),m,[[(.95,0,0,1)]*17]*7)
    for s in(-1,1): prism(A,box(-.80,-.55,-.06,.55) if s<0 else box(.06,-.55,.80,.55),lambda u,v,d:(u,v,bz(u)+d),.05,-.06,.004,MA,tint=1.)
    for s in(-1,1): 
        for q in((.12,.74,-.46,-.44),(.12,.74,.44,.46),(.12,.14,-.46,.46),(.72,.74,-.46,.46)): prism(So,box(min(s*q[0],s*q[1]),q[2],max(s*q[0],s*q[1]),q[3]),lambda u,v,d:(u,v,bz(u)+.055+d),.003,-.003,.0005,GO)
        for i in range(8): prism(So,box(min(s*.18,s*(.45+.2*rnd.random())),.36-i*.095,max(s*.18,s*(.45+.2*rnd.random())),.375-i*.095),lambda u,v,d:(u,v,bz(u)+.054+d),.002,-.002,.0005,LE)
    LMP.append((0,0,2.5,300))
    for a in range(4): x,y=fl(a*pi/2+pi/4,1.65); lathe(A,[(0,0),(.20,0),(.16,.05),(.05,.12),(.04,1.1),(.12,1.18),(.14,1.24),(.04,1.24)],(x,y,.36),GO,14); lathe(A,[(0,0),(.05,0),(.05,.36),(0,.37)],(x,y,1.58),CV,8,tint=1); FI.append((x,y,1.94,.13)); LMP.append((x,y,2.1,50))
    def bay(k,a,at,R,rot):
        panel(A,at,R+1.25,-1.95,1.95,.1,4.1,BK,lambda u,v:(u,-v),13,13); 
        for u in(-1.95,-.65,.65,1.95): bx(A,at(u,R+1.02,2.1),(.09,.52,4.1),WO,rot,bev=.015,tint=.3)
        for z in(.12,1.1,2.1,3.1,4.08): bx(A,at(0,R+1.0,z),(4.0,.5,.07),WO,rot,bev=.012,tint=.5)
        bx(A,at(0,R+.45,.42),(3.9,.9,.10),WO,rot,bev=.02,tint=.6); bx(A,at(0,R+.10,.20),(3.9,.08,.36),WO,rot,bev=.02)
        for q in range(5): u=rnd.uniform(-1.6,1.6); [bx(So,at(u+rnd.gauss(0,.02),R+.42,.51+.07*j),(.34,.25,.065),PE,rot+rnd.gauss(0,.3),bev=.01,uv=(lambda c:(lambda p,q:(c/8+.05+.03*((p*7)%1),.4)))(rnd.randrange(8))) for j in range(rnd.randint(1,4))]
        if k%3==0: lathe(So,[(.0,0),(.14,0),(.10,.04),(.03,.09),(.02,.22)],at(.9,R+.45,.47),GO,12); lathe(So,[(.20*cos(t),.20*sin(t)) for t in np.linspace(-1.55,1.55,10)],at(.9,R+.45,.90),PE if k%2 else GO,16)
        if k%3==1: rod(A,at(-1.35,R-.35,0),at(-1.35,R+.75,3.9),.035,WO,6); rod(A,at(-.85,R-.35,0),at(-.85,R+.75,3.9),.035,WO,6); [rod(A,at(-1.35,R-.35+1.1*q,3.9*q),at(-.85,R-.35+1.1*q,3.9*q),.025,WO,5) for q in np.linspace(.08,.94,11)]
    H=hall(A,So,bay,mp=(S,MA),mv=(RE,MA),pl=PL,wall=S)
    for a in H['pa']: p=fl(a+pi/8,H['AP']); hang(So,(*p,4.3),H['SP']+H['aw']*1.2,1.4); LMP.append((*p,4.1,95)); FI.append((*p,4.2,.17))
    rod(So,(0,0,6.6),(0,0,H['DZ']+4),.02,GO,6)
    for r_,z,n in((2.3,6.1,10),(1.2,6.6,6)):
        grid(So,[[((r_+dr)*sin(j/40*2*pi),(r_+dr)*cos(j/40*2*pi),z+dz) for j in range(40)] for dr,dz in((-.03,0),(0,.05),(.03,0),(0,-.05),(-.03,0))],lambda i,j:(j*.2,i*.05),GO,None,closeu=True)
        for i in range(n): a=i/n*2*pi; hang(So,(r_*sin(a),r_*cos(a),z-.34),z,.6); rod(So,(r_*sin(a),r_*cos(a),z),(0,0,8.4),.008,GO,4)
    LMP+=[(0,0,5.6,700),(0,0,9.2,380)]
    for a in range(4): carpet(So,*fl(a*pi/2,4.8),2.2,3.2,-a*pi/2)
    for a in(.38,-.4,1.96,-1.94,pi/2,-pi/2):   # rahle ve minder
        x,y=fl(a,9.6); bx(A,(x,y,.42),(1.5,.7,.07),WO,-a,bev=.02); [bx(A,(x+cos(a)*s*.6,y-sin(a)*s*.6,.2),(.09,.6,.40),WO,-a) for s in(-1,1)]; cushion(A,x+sin(a)*.8,y+cos(a)*.8,0,1.1,-a); bx(So,(x,y,.50),(.5,.36,.06),CV,-a+.2,bev=.01); bx(So,(x+cos(a)*.45,y-sin(a)*.45,.50),(.28,.2,.09),PE,-a,bev=.01,uv=lambda p,q:(.8+.05*((p*7)%1),.4))
    LMP+=[(*p,95) for p in H['bay']]
    run('env10',A,flat_th(),9,LMP,FI,So,spp=140,rad=(15,900,140,70),grass=(0,1))
def e11():  # YEDİKULE ZİNDANI
    A,So,FI,LMP,LV=start(121); ground(A,S,15.5,z=-.06,dirt=1.); pave(A,[2.6,3.6,4.7,5.8,7.0,8.2,9.5,10.8,12.1,13.4,15],(S,),.05,jit=.014,dirt=.8)
    ngon(A,2.5,-.1,.16,S); ngon(A,1.9,.16,.34,S)
    # mühür taşı
    lathe(A,[(0,.34),(.85,.34),(.85,.50),(.70,.58),(.62,.70)],(0,0,0),S,8,uvs=.8,phase=pi/8)
    for i in range(4): a=i*pi/2; X=np.array([cos(a),-sin(a)]);Y=np.array([sin(a),cos(a)]); prism(A,Polygon([(-.44,.66),(.44,.66),(.36,2.35),(.0,2.75),(-.36,2.35)]),lambda u,v,d:(X[0]*u+Y[0]*(.44-.045*(v-.66)+d),X[1]*u+Y[1]*(.44-.045*(v-.66)+d),v),.0,-.42,.03,RE,lambda u,v:(u*.6,v*.6)); lathe(A,[(0,.0),(.26,0),(.28,.02),(.22,.04),(.18,.03),(.10,.06),(0,.07)],(Y[0]*.42,Y[1]*.42,1.65),GO,20,np.stack([[X[0],X[1],0],[0,0,1],[Y[0],Y[1],0]],1),2)
    for i in range(4):   # zincirler
        a=i*pi/2+pi/4; p=np.array([.45*sin(a),.45*cos(a),2.2]); q=np.array([2.3*sin(a),2.3*cos(a),.18]); 
        for k in range(16): t=k/15; c=p+(q-p)*t-np.array([0,0,.30*sin(pi*t)]); d=(q-p)/np.linalg.norm(q-p); lathe(So,[(.055,-.05),(.075,0),(.055,.05)],c,LE,6,np.stack([[d[1],-d[0],0],[0,0,1],d],1) if k%2 else np.stack([[0,0,1],[d[1],-d[0],0],d],1))
    LMP.append((0,0,3.0,220))
    R=13.4; W=cyl(R); G=[.62,-.62,1.57,-1.57,2.5,-2.5]; C=2*pi*R; cells=[a for a in np.arange(16)*pi/8-pi+pi/16 if min(abs(((a-g)+pi)%(2*pi)-pi) for g in G)>.24]
    ops=unary_union([arcop(R,g,1.55,2.2) for g in G]+[arcop(R,a,.95,1.5,base=.0) for a in cells]+[arcop(R,a,.35,6.2,base=5.6) for a in np.arange(12)*pi/6-pi+.1]); ringwall(A,R,1.3,9.0,ops,S,course=(.5,.62),width=(1.0,1.7),jit=.02,dirt=.9)
    for g in G:
        for p in voussoirs(1.55,2.2,.42,8): prism(A,affinity.translate(Polygon(p),g*R,0),W,.08,-1.35,.03,S)
    for a in cells:
        for p in voussoirs(.95,1.5,.28,6): prism(A,affinity.translate(Polygon(p),a*R,0),W,.06,-.5,.03,S)
        at=at_(a); prism(A,box(-1.2,-.1,1.2,3.4),lambda u,v,d:at(u,R+1.7-d,v),0,-.3,.02,S,dirt=1)
        for u in np.arange(-.8,.81,.2): rod(A,at(u,R+.35,0),at(u,R+.35,2.7),.024,LE,5)
        for z in(.5,1.5): rod(A,at(-.95,R+.35,z),at(.95,R+.35,z),.024,LE,5)
    nm=30
    for i in range(nm): u=-C/2+(i+.5)*C/nm; prism(A,Polygon([(u-.8,9),(u+.8,9),(u+.8,9.8),(u,10.4),(u-.8,9.8)]),W,-.2,-.9,.05,S)
    for i in range(46):   # döner ahşap merdiven
        a=-2.9+i*.062; z=.25+i*.17; at=at_(a)
        if min(abs(((a-g)+pi)%(2*pi)-pi) for g in G)<.13 and z<3.4: continue
        bx(A,at(0,R-.55,z),(.85,1.05,.07),WO,-a,bev=.015); 
        if i%3==0: rod(A,at(0,R-1.0,z),at(0,R-1.0,z+.95),.03,WO,5); rod(A,at(0,R-.95,z-.05),at(0,R-.02,z-.75),.045,WO,5)
    for a in(1.05,-1.05,2.05,-2.05,.25,-.25,2.95,-2.95): x,y=fl(a,R-.35); torch(A,x,y,2.55,FI,LMP,.65,230,a)
    for a,r in((.95,10.6),(-1.0,10.8),(2.0,10.5),(-2.0,10.9)):   # asılı kafesler
        x,y=fl(a,r); 
        for i in range(10): t=i/10*2*pi; rod(So,(x+.42*sin(t),y+.42*cos(t),4.2),(x+.42*sin(t),y+.42*cos(t),5.7),.016,LE,4)
        for z in(4.2,5.0,5.7): lathe(So,[(.40,-.02),(.45,-.02),(.45,.02),(.40,.02)],(x,y,z),LE,12)
        lathe(So,[(.42,0),(.2,.3),(.02,.4)],(x,y,5.7),LE,10); rod(So,(x,y,6.1),(x*1.24,y*1.24,8.6),.02,LE,4)
    for a,r in((1.1,11.4),(-1.12,11.2),(2.1,11.5),(-2.1,11.4),(3.05,11.3)): x,y=fl(a,r); barrel(A,x,y); crate(A,x+.8*cos(a),y-.8*sin(a),0,.65,a)
    for i in range(40): x,y=fl(rnd.random()*6.28,rnd.uniform(4,12.6)); lathe(So,[(0,-.03),(.06,0),(.05,.05),(0,.07)],(x,y,.0),S,5,phase=rnd.random()*3,uvs=1)
    run('env11',A,lambda x,y:-.2+min(1,max(0,(math.hypot(x,y)-24)/60))*(8*fbm(x*.01,y*.01,3)-3),10,LMP,FI,So,spp=110,rad=(15.2,900,160,80),grass=(900,.0))
def chim(A,x,y,h,r,seed,cap=True,m=SA):   # peri bacası: dilimli sivri koni, üstünde eğik bazalt blok
    n=18; k=14; P=[]
    for i in range(k+1):
        q=i/k; w=lambda t:1+.22*fbm(sin(t)*1.9+seed,cos(t)*1.9,q*1.6)+.07*sin(t*7+seed*3)*(1-q); R_=r*(1.45*(1-q)**1.25+.20+.10*(1-q))*(1+.05*sin(q*23+seed)); sx=.35*r*q*sin(seed*2.1); sy=.35*r*q*cos(seed*1.7); P.append([(x+sx+sin(j/n*2*pi)*R_*w(j/n*2*pi),y+sy+cos(j/n*2*pi)*R_*w(j/n*2*pi),-.4+(h+.4)*q) for j in range(n)])
    grid(A,P,lambda i,j:(j/n*2*pi*r*.33,i/k*h*.33),m,[[(.55+.4*(i%3==0),0,.25*(1-i/k),1)]*n for i in range(k+1)],closeu=True,flip=True)
    cx,cy=x+.35*r*sin(seed*2.1),y+.35*r*cos(seed*1.7)
    def surf(a,z):
        q=(z+.4)/(h+.4); w=1+.22*fbm(sin(a)*1.9+seed,cos(a)*1.9,q*1.6)+.07*sin(a*7+seed*3)*(1-q); return x+.35*r*q*sin(seed*2.1),y+.35*r*q*cos(seed*1.7),r*(1.45*(1-q)**1.25+.20+.10*(1-q))*(1+.05*sin(q*23+seed))*w
    if cap: bx(A,(cx,cy,h+.12*r),(.82*r,.66*r,.42*r),S,seed,.18*sin(seed*5),bev=.10*r,tint=.1); bx(A,(cx+.05*r,cy,h+.40*r),(.50*r,.44*r,.26*r),S,seed+.6,-.14,bev=.08*r,tint=.1)
    else: lathe(A,[(r*.30,h-.1),(r*.16,h+.25*r),(0,h+.4*r)],(cx,cy,0),m,9,uvs=.4)
    return surf
def e12():  # KAPADOKYA
    A,So,FI,LMP,LV=start(132); gz=ground(A,SA,17.5,.10,-.04,.33,.1,f=.4)
    pave(A,[2.2,3.1,4.0],(S,),.12,d=.0,jit=.02)
    sf=chim(A,0,0,3.9,1.5,3.3)
    for ring_,(z,n) in enumerate(((1.35,5),(1.95,5),(2.55,4))):   # güvercin yuvaları
        for i in range(n): a=i/n*2*pi+.3*ring_; X_,Y_,rr=sf(a,z+.1); rr+=.05; at=at_(a,X_,Y_); prism(A,affinity.translate(arch_poly(.11,.10),0,z),lambda u,v,d:at(u,rr+d,v),.05,-.03,.012,PL if ring_%2 else TI,lambda u,v:(u*2,v*2)); prism(A,affinity.translate(arch_poly(.075,.075,base=.02),0,z),lambda u,v,d:at(u,rr+d,v),.055,.045,.002,LE,tint=0); bx(A,at(0,rr+.06,z-.03),(.28,.16,.03),WO,-a,bev=.005)
    a=pi; at=at_(a); prism(A,arch_poly(.34,.75),lambda u,v,d:at(u,2.18-.62*v+d,v),.06,-.2,.02,WO,lambda u,v:(v*.6,u*.6),tint=.3); LMP.append((0,-2.4,1.8,120))
    for i in range(9):   # güvercinler
        t=rnd.random()*6.28; r=rnd.uniform(1.6,3.6); x,y=fl(t,r); z=rnd.choice([.02,.02,3.9]); 
        if z>1: x,y=x*.2,y*.2; z=4.75
        d=rnd.random()*6.28; q=np.array([sin(d),cos(d),0]); lathe(So,[(0,-.13),(.025,-.11),(.06,-.02),(.055,.06),(.03,.11),(0,.13)],(x,y,z+.12),MA,8,np.stack([[q[1],-q[0],0],[0,0,1],q],1)); lathe(So,[(0,-.035),(.032,0),(0,.035)],(x+q[0]*.12,y+q[1]*.12,z+.21),MA,7)
    G=[.55,-.55,1.35,-1.35,2.2,-2.2]
    i=0
    for a in np.arange(26)/26*2*pi-pi:
        if min(abs(((a-g)+pi)%(2*pi)-pi) for g in G)<.15: continue
        r=rnd.uniform(14.0,15.4); x,y=fl(a,r); R_=rnd.uniform(1.25,1.75); h=rnd.uniform(4.5,8.5); chim(A,x,y,h,R_,i*1.7,i%3!=0); i+=1
        at=at_(a+pi,x,y) if 0 else (lambda u,rr,z,a=a,x=x,y=y:(x+cos(a)*u-sin(a)*rr,y-sin(a)*u-cos(a)*rr,z))
        if i%2: 
            rr=R_*1.5; prism(A,arch_poly(.36,.9),lambda u,v,d:at(u,rr-.3*v+d,v),.12,-.4,.03,WO,lambda u,v:(v*.6,u*.6),tint=.25); [prism(A,p,lambda u,v,d:at(u,rr-.3*v+d,v),.17,-.3,.03,SA) for p in voussoirs(.36,.9,.18,5)]
        for z in(2.2,3.2): u=rnd.uniform(-.3,.3); rr=R_*(1.45*(1-(z+.4)/(h+.4))**1.25+.20+.10*(1-(z+.4)/(h+.4)))*1.03; prism(A,affinity.translate(arch_poly(.15,.2),u,z),lambda u,v,d:at(u,rr+d,v),.05,-.1,.01,LE,tint=0)
    for a,r,h in((.95,10.2,2.6),(-.98,10.6,2.2),(1.8,9.8,3.0),(-1.75,10.3,2.6),(2.75,10.4,2.0),(-2.7,10.2,2.8)): x,y=fl(a,r); chim(A,x,y,h,.75,a*3,True)
    for a in(.28,-.28,1.05,-1.1,2.0,-1.95): x,y=fl(a,11.6); [rod(A,(x+.3*sin(k*2.1),y+.3*cos(k*2.1),-.05),(x-.05*sin(k*2.1),y-.05*cos(k*2.1),1.3),.026,WO,6) for k in range(3)]; torch(A,x,y,1.4,FI,LMP,.5,70)
    for a,r in((.8,11.8),(-.8,11.9),(2.45,11.6),(-2.45,11.8)): x,y=fl(a,r); [pot(A,x+dx,y+dy,gz(x,y),s,SA if s>1 else TI) for dx,dy,s in((0,0,1.6),(.7,.2,1.1),(.2,.7,.9))]; sack(A,x-.7,y,0,1.1)
    for i in range(34): a=rnd.random()*6.28; r=rnd.uniform(22,95); x,y=fl(a,r); chim(A,x,y,rnd.uniform(6,15),rnd.uniform(1.6,3.2),i*2.3,i%2==0)
    def th(x,y): r=math.hypot(x,y); s=min(1,max(0,(r-18)/40)); m=min(1,max(0,(r-120)/260)); t=45*max(0,.35+fbm(x*.006,y*.006,3,4)); return -.1+gz(x,y)*(r<18)+s*(3.5*fbm(x*.03,y*.03,3)-1)+m*(min(t,16)*2.2)
    run('env12',A,th,11,LMP,FI,So,rad=(16.6,900,220,120),grass=(2600,.1))
def e13():  # GALATA KULESİ
    A,So,FI,LMP,LV=start(143); ground(A,S,13.3,z=-.06,dirt=.6); pave(A,[1.4,2.5,3.6,4.8,6.0,7.2,8.5,9.8,11.1,12.4,13.2],(S,S,MA),.0,jit=.006); ngon(A,1.35,-.1,.14,MA)
    # Hezarfen'in kanatları
    for s in(-1,1): rod(A,(s*.75,-.1,.1),(s*.28,-.1,2.05),.07,WO,8); rod(A,(s*.75,.8,.1),(s*.25,0,1.5),.05,WO,7)
    rod(A,(-.45,-.1,1.15),(.45,-.1,1.15),.05,WO,7); bx(A,(0,-.1,2.15),(.30,.18,.95),WO,bev=.05,tint=.4); lathe(A,[(0,0),(.13,.02),(.15,.12),(.08,.22),(0,.26)],(0,-.1,2.62),GO,14)
    for s in(-1,1):
        rt=np.array([s*.16,-.1,2.35]); W_=lambda u:rt+np.array([s*3.0*u,.25*u*u,1.15*u-.75*u*u]); 
        for k in range(8): rod(A,W_(k/8),W_((k+1)/8),.045-.003*k,WO,7)
        n=8
        for k in range(n):   # kaburgalar ve bez
            u=(k+.6)/n; p=W_(u); l=1.75*(1-.45*u)*(1 if k<6 else .8); q=p+np.array([s*(.10+.35*u),-.10,-l]); rod(A,p,q,.018,WO,5)
        F=lambda u,v:W_(u)+np.array([s*(.10+.35*u)*v,-.10*v+.10*sin(pi*v),-1.75*(1-.45*u)*v*(1-.10*abs(sin(u*pi*n)))]); strip(A,[[tuple(F(u,v)) for u in np.linspace(0,1,33)] for v in np.linspace(0,1,7)],CV,lambda i,j:(j*.09,i*.28),(.85,0,0,1))
        for k in range(14): u=k/13; p=F(u,1); f=np.array([s*.15,-.02,-.45]); sd=np.array([.06,0,0]); strip(So,[[tuple(p+f*v+sd*w*sin(pi*(.1+.85*v))) for w in(-1,1)] for v in(0,.35,.7,1)],MA,lambda i,j:(j*.1,i*.1),(.9,0,0,1))
    LMP.append((0,-1.4,2.2,260)); 
    for s in(-1,1): brazier(A,s*2.4,-1.2,FI,LMP)
    # korkuluk, sütunlu kemerler
    R=12.6; W=cyl(R); C=2*pi*R; n=24; G=[(i+.5)*2*pi/n for i in range(n)]
    ringwall(A,R,.7,1.05,Polygon(),S,width=(1.2,1.7)); [prism(A,box(-C/2+i*C/48,1.05,-C/2+(i+1)*C/48,1.2),W,.08,-.78,.03,MA) for i in range(48)]
    hf=pi/n*R; ar=.55
    for i in range(n):
        a=((i+.0)*2*pi/n+pi)%(2*pi)-pi; x,y=fl(a+pi/n,R+.35); column(A,x,y,1.2,2.5,.17,MA); u=a*R
        for p in polys(box(u-hf,3.6,u+hf,5.3).difference(affinity.translate(Polygon(arch_curve(hf-.3,3.6,ratio=.4,extra=.0)).buffer(0),u,0))): prism(A,p,W,0,-.7,.02,S)
        for p in voussoirs(hf-.3,3.6,.2,6,ratio=.4): prism(A,affinity.translate(Polygon(p),u,0),W,.04,-.74,.02,MA)
        prism(A,box(u-hf,5.3,u+hf,5.5),W,.14,-.86,.03,MA)
        if i%3==0: x,y=fl(a+pi/n,R-.25); torch(A,x,y,2.7,FI,LMP,.5,120,a+pi/n)
        if i%2==0: hang(So,(*fl(a,R+.35),3.9),4.9,1.0)
    lathe(A,[(13.6,-45),(13.4,-6),(14.0,-2.2),(14.0,-.1)],(0,0,0),S,48,uvs=.4)
    for a,r in((.4,10.6),(-.42,10.7),(1.3,10.5),(-1.35,10.6),(2.3,10.6),(-2.3,10.5)):
        x,y=fl(a,r); k=rnd.randrange(3)
        if k==0: [rod(A,(x+.35*sin(t),y+.35*cos(t),0),(x+.05*sin(t),y+.05*cos(t),1.25),.03,WO,6) for t in(0,2.1,4.2)]; rod(A,(x-.45*sin(a),y-.45*cos(a),1.15),(x+.55*sin(a),y+.55*cos(a),1.65),.06,GO,10,r2=.085)
        elif k==1: crate(A,x,y,0,.7,a); crate(A,x+.75,y+.2,0,.55,a+.5); [rod(So,(x+.1*j,y,.7),(x+.1*j+.1,y+.1,1.25),.03,CV,6) for j in range(3)]
        else: bx(A,(x,y,.75),(1.5,.8,.07),WO,-a); [rod(A,(x+cos(a)*s*.6,y-sin(a)*s*.6,0),(x+cos(a)*s*.6,y-sin(a)*s*.6,.75),.05,WO,6) for s in(-1,1)]; bx(So,(x,y,.80),(.7,.5,.015),CV,-a+.1,bev=.003); lathe(So,[(0,0),(.05,0),(.03,.06),(.02,.14)],(x+.4,y,.79),GO,8)
    # aşağıda şehir
    zc=-40
    for i in range(340):
        a=rnd.random()*6.28; r=rnd.uniform(34,230); x,y=fl(a,r)
        if y>30 and abs(x)<200 and 60<y<120: continue
        h=rnd.uniform(3,7); w=rnd.uniform(4,8); rt=rnd.random()*3; z=zc+3*fbm(x*.01,y*.01,3); bx(A,(x,y,z+h/2),(w,w*.8,h),S if i%3 else WO,rt,bev=.05); c,s=cos(rt),sin(rt)
        for q in(-1,1): grid(A,[[(x+c*u*w*.55-s*q*w*.45*(1-k),y+s*u*w*.55+c*q*w*.45*(1-k),z+h+w*.22*k) for u in(-1,1)] for k in(0,1)],lambda i,j:(j*2,i),WO,None,flip=q<0)
        if i%2==0: ang=math.atan2(-x,-y); bx(So,(x+sin(ang)*w*.52,y+cos(ang)*w*.52,z+h*.6),(.8,.8,.9),LM,-ang,bev=.02)
    kul(A,-60,150,zc,1.5,4); kul(A,70,170,zc,1.7,4); kul(A,-170,40,zc,1.1,2); kul(A,150,-90,zc,1.2,2); minar(A,30,62,zc,.9); minar(A,-90,-70,zc,1.)
    def th(x,y): r=math.hypot(x,y); w=1 if 58<y<122 and abs(x)<900 else 0; k=min(1,max(0,min(y-58,122-y)/6)) if w else 0; f=min(1,max(0,(r-260)/200)); return zc-.6+3*fbm(x*.01,y*.01,3)-9*k+f*22*max(0,.45+fbm(x*.005,y*.005,3))
    run('env13',A,th,12,LMP,FI,So,rad=(13.8,900,220,110),grass=(0,1))
def e14():  # YEREBATAN SARNICI
    A,So,FI,LMP,LV=start(154); ground(A,S,16.5,z=-.16,dirt=1.); pave(A,[1.3,2.5,3.8,5.1,6.4,7.7,9.0,10.4,11.8,13.2,15],(S,),.04,d=-.12,jit=.01,dirt=.9)
    D=4.3; H=5.2; hh=1.5; ngon(A,1.25,-.2,.14,S)
    # ağlayan sütun
    lathe(A,[(0,.14),(.72,.14),(.72,.40),(.58,.48),(.52,.60)],(0,0,0),MA,16,uvs=.8); n=20; P=[[((.46+.03*(j%2))*sin(j/n*2*pi),(.46+.03*(j%2))*cos(j/n*2*pi),z) for j in range(n)] for z in np.linspace(.6,4.4,8)]; grid(A,P,lambda i,j:(j/n*2,i*.27),RE,None,closeu=True,flip=True); lathe(A,[(.46,4.35),(.58,4.42),(.50,4.55),(.60,4.75),(.95,5.05),(.95,5.25)],(0,0,0),MA,16)
    for z in range(6):
        for i in range(7): a=i/7*2*pi+z*.45; lathe(A,[(.0,-.02),(.085,-.015),(.09,.0),(.05,.015),(.03,.03),(0,.035)],(.47*sin(a),.47*cos(a),1.0+z*.55),GO if z%2 else TI,10,np.stack([[cos(a),-sin(a),0],[0,0,1],[sin(a),cos(a),0]],1),3)
    LMP.append((0,-1.3,2.0,330)); LMP.append((0,1.3,3.0,200))
    cs=[(i*D,j*D) for i in range(-3,4) for j in range(-3,4) if (i,j)!=(0,0) and math.hypot(i*D,j*D)<14.6]
    for k,(x,y) in enumerate(cs):
        lathe(A,[(0,-.2),(.50,-.2),(.50,.18),(.42,.24),(.36,.40)],(x,y,0),S,10,uvs=.8); lathe(A,[(.33-.04*q,.42+3.86*q) for q in np.linspace(0,1,9)],(x,y,0),MA if k%3 else S,14,uvs=.6,tint=rnd.uniform(.4,.9)); lathe(A,[(.29,4.3),(.36,4.36),(.32,4.46),(.40,4.66),(.62,4.95),(.62,5.22),(0,5.22)],(x,y,0),MA,8 if k%2 else 12,uvs=1.,phase=pi/8)
    V=lambda x,y:(lambda u,v:H+hh*max(math.sqrt(max(0,1-u*u)),math.sqrt(max(0,1-v*v))))(((x/D)%1)*2-1,((y/D)%1)*2-1)
    m=8; N_=7*m; xs=[-3.5*D+i*D/m for i in range(N_+1)]; Q=[[(x,y,V(x,y)) for x in xs] for y in xs]; F=[]
    vs=[p for r in Q for p in r]; Fc=[];Uc=[]
    for i in range(N_):
        for j in range(N_):
            if math.hypot((xs[j]+xs[j+1])/2,(xs[i]+xs[i+1])/2)>15.2: continue
            if (abs(i-N_/2)<1.1 and abs(j-N_/2-2.2*m)<1.1) or (abs(i-N_/2+1.5*m)<1.1 and abs(j-N_/2+1.5*m)<1.1) or (abs(i-N_/2-1.5*m)<1.1 and abs(j-N_/2-.5*m)<1.1): continue   # ışık bacaları
            a=i*(N_+1)+j; Fc.append([a,a+N_+1,a+N_+2,a+1]); Uc.append([(xs[q[0]]*.5,xs[q[1]]*.5) for q in((j,i),(j,i+1),(j+1,i+1),(j+1,i))])
    A.add(vs,Fc,Uc,[(.6,0,.5,1)]*len(vs),S); A.add([(x,y,z+.35) for x,y,z in vs],[f[::-1] for f in Fc],[u[::-1] for u in Uc],[(.5,0,.5,1)]*len(vs),S)
    R=14.2; W=cyl(R); G=[pi/4,-pi/4,3*pi/4,-3*pi/4,pi/2,-pi/2]; ringwall(A,R,1.0,7.0,unary_union([arcop(R,g,1.6,2.1) for g in G]),S,z0=-.3,width=(.7,1.1),course=(.3,.38),dirt=.9)
    for g in G: [prism(A,affinity.translate(Polygon(p),g*R,0),W,.06,-1.05,.03,S) for p in voussoirs(1.6,2.1,.36,8)]
    for k,(x,y) in enumerate(cs):
        if k%3==0: a=math.atan2(-x,-y); torch(A,x+sin(a)*.62,y+cos(a)*.62,2.5,FI,LMP,.5,150); rod(A,(x+sin(a)*.3,y+cos(a)*.3,2.2),(x+sin(a)*.62,y+cos(a)*.62,2.4),.022,LE,5)
    # kayık ve iskele
    for bx_,by_,rt in((6.4,-2.3,.5),(-6.3,6.2,-.9)):
        c,s=cos(rt),sin(rt); Pp=[[( bx_+c*(w*.55*(1-abs(t)**2.5)**.7)-s*t*1.6,by_+s*(w*.55*(1-abs(t)**2.5)**.7)+c*t*1.6,.02+.36*abs(w)**2+.22*abs(t)**3) for w in np.linspace(-1,1,9)] for t in np.linspace(-.99,.99,13)]; grid(A,Pp,lambda i,j:(i*.25,j*.12),WO,None); grid(A,Pp,lambda i,j:(i*.25,j*.12),WO,None,flip=True); [bx(A,(bx_-s*t,by_+c*t,.28),(.95,.2,.04),WO,rt) for t in(-.7,.4)]
    run('env14',A,flat_th(-.4),13,LMP,FI,So,spp=140,rad=(15.6,900,140,70),grass=(0,1))
def e15():  # TAHT ODASI
    A,So,FI,LMP,LV=start(165); ground(A,S,15.5); pave(A,[3.1,4.1,5.1,6.2,7.3,8.4,9.6,10.8,12.0,13.2,15.2],(MA,MA,TI),dirt=.0,jit=.002)
    for r0,z0,z1 in((3.0,-.1,.16),(2.6,.16,.32),(2.2,.32,.48)): ngon(A,r0,z0,z1,MA); [prism(A,Polygon([fl((i-.5)/8*2*pi,r0-.18),fl((i-.5)/8*2*pi,r0-.04),fl((i+.5)/8*2*pi,r0-.04),fl((i+.5)/8*2*pi,r0-.18)]),lambda u,v,d:(u,v,d),z1+.012,z1-.03,.004,GO) for i in range(8)]
    # taht: dört direkli kubbeli
    bx(A,(0,.15,.72),(1.7,1.15,.48),GO,bev=.03,uvs=1); bx(A,(0,.10,1.02),(1.55,1.0,.16),TE,bev=.06,uvs=.6); bx(A,(0,.72,1.55),(1.7,.10,1.25),GO,bev=.03,uvs=1); bx(A,(0,.64,1.48),(1.45,.10,.85),TE,bev=.05,uvs=.6); lathe(A,[(0,0),(.24,.02),(.26,.05),(.16,.07),(.10,.10),(0,.11)],(0,.65,2.0),GO,18,np.array([[1,0,0],[0,0,1],[0,-1,0]],float).T,2)
    for s in(-1,1): bx(A,(s*.82,.12,1.25),(.12,1.0,.36),GO,bev=.03,uvs=1); lathe(A,[(0,0),(.10,.02),(.13,.12),(.08,.22),(0,.25)],(s*.82,-.36,1.42),GO,14)
    for sx in(-1,1):
        for sy in(-1,1): column(A,sx*1.25,sy*1.05+.1,.48,2.75,.085,GO)
    F0=[(1.45,1.25,3.23),(1.45,1.25,3.45)]; bx(A,(0,.1,3.34),(2.95,2.55,.22),GO,bev=.03,uvs=1)
    lathe(A,[(1.25,3.45),(1.25,3.6)]+[(1.25*cos(t),3.6+1.05*sin(t)) for t in np.linspace(.08,1.5,9)],(0,.1,0),GO,24,flute=0); alem(A,(0,.1,4.62),1.5); lathe(A,[(1.2,3.45),(.9,3.9),(.4,4.2),(0,4.3)],(0,.1,0),TE,20)
    for i in range(40): t=i/40*2*pi; x,y=1.42*max(-1,min(1,1.25*sin(t))),1.22*max(-1,min(1,1.25*cos(t)))+.1; lathe(So,[(0,-.16),(.018,-.12),(.025,-.05),(.008,0)],(x,y,3.22),GO,6)
    hang(So,(0,.0,2.75),3.4,.9); LMP+=[(0,-1.6,2.6,520),(0,0,2.8,120)]
    for s in(-1,1):
        brazier(A,s*2.0,-1.5,FI,LMP,1.1,.6,150); P=[[(s*(1.30+.08*sin(w*9)+.30*(1-v)**2*0),1.1-.35*w,.5+2.7*v) for w in np.linspace(0,1,9)] for v in np.linspace(0,1,9)]; strip(So,P,TE,lambda i,j:(j*.1,i*.17))
    def bay(k,a,at,R,rot):
        panel(A,at,R+1.50,-1.95,1.95,.55,2.2,TI,lambda u,v:(u*.5,v*.5),9,6); prism(A,box(-1.95,2.2,1.95,2.32),lambda u,v,d:at(u,R+1.52-d,v),.03,-.1,.01,GO)
        bx(A,at(0,R+.75,.28),(3.95,1.4,.56),WO,rot,bev=.03,tint=.3); bx(A,at(0,R+.75,.62),(3.85,1.3,.16),TE,rot,bev=.06,uvs=.5); [bx(A,at(u,R+1.28,1.0),(1.15,.26,.62),(TE,PE)[(k+i)%2],rot,tilt=0,bev=.09,uvs=.5,uv=None if (k+i)%2==0 else (lambda p,q:(.79+.06*((p*3)%1),.3+.2*((q*2)%1)))) for i,u in enumerate((-1.25,0,1.25))]
        if k%2: lathe(So,[(0,0),(.34,0),(.36,.03),(.10,.05)],at(0,R+.35,.70),GO,18); [pot(So,*at(u,R+.35,.73),.34,GO if u else TI) for u in(-.15,.0,.17)]
        for s in(-1,1): strip(So,[[at(s*(1.88-.28*(1-abs(v-.42)/.6 if v>.42 else 1-(.42-v)/.42*.6)*0-.55*w*(.35+.65*abs(v-.42)/.58)),R+.12+.05*sin(w*14),.05+4.0*v) for w in np.linspace(0,1,8)] for v in np.linspace(0,1,10)],TE if k%2 else PE,(lambda i,j:(j*.12,i*.22)) if k%2 else (lambda i,j:(.14+.09*(j/7),.2+.06*i)))
    H=hall(A,So,bay,pier='col',mp=(MA,GO),mv=(GO,MA),pl=PL,wall=MA)
    for a in H['pa']: p=fl(a+pi/8,H['AP']); hang(So,(*p,4.3),H['SP']+H['aw']*1.2,1.7); LMP.append((*p,4.1,110)); FI.append((*p,4.2,.19)); q=fl(a,9.3); brazier(A,*q,FI,LMP,1.0,.55,110)
    LMP+=[(0,0,6.6,800),(0,0,9.4,420)]; rod(So,(0,.1,7.3),(0,.1,H['DZ']+4),.02,GO,6)
    for r_,z,n in((2.5,6.9,12),(1.3,7.3,6)):
        grid(So,[[((r_+dr)*sin(j/40*2*pi),(r_+dr)*cos(j/40*2*pi),z+dz) for j in range(40)] for dr,dz in((-.04,0),(0,.07),(.04,0),(0,-.07),(-.04,0))],lambda i,j:(j*.2,i*.05),GO,None,closeu=True)
        for i in range(n): a=i/n*2*pi; hang(So,(r_*sin(a),r_*cos(a),z-.36),z,.65); rod(So,(r_*sin(a),r_*cos(a),z),(0,0,9),.009,GO,4)
    for k in range(3): carpet(So,0,-4.7-3.0*k,2.3,2.95,0)
    for a in(pi/2,-pi/2,.0): carpet(So,*fl(a,5.0),2.2,3.0,-a); carpet(So,*fl(a,10.2),2.3,3.1,-a)
    LMP+=[(*p,80) for p in H['bay']]
    run('env15',A,flat_th(),14,LMP,FI,So,spp=140,rad=(15,900,140,70),grass=(0,1))
def e16():  # YAYLA: Ulu Çınar
    A,So,FI,LMP,LV=start(176); gz=ground(A,LW,17.5,.14,-.03,.66,.05,f=.35)
    pave(A,[1.9,2.7],(S,),.25,d=.02,jit=.03)
    # gövde
    n=44; Z=np.linspace(-.3,4.6,26); P=[]
    for z in Z: q=(z+.3)/4.9; r=1.05*(1.0-.42*q)+.75*max(0,1-q*4.2)**2; P.append([((r*(1+.13*sin(j/n*2*pi*5+q*2)*(1-.5*q)+.10*fbm(sin(j/n*6.28)*2,cos(j/n*6.28)*2,z*.5)))*sin(j/n*2*pi)+.12*q,(r*(1+.13*sin(j/n*2*pi*5+q*2)*(1-.5*q)+.10*fbm(sin(j/n*6.28)*2,cos(j/n*6.28)*2,z*.5)))*cos(j/n*2*pi),z) for j in range(n)])
    grid(A,P,lambda i,j:(j/n*4,i*.127),19,[[(.6,0,.35*(j%4==0),1) for j in range(n)]]*len(Z),closeu=True,flip=True)
    c=np.array([.12,0,4.4]); T=[]
    for i in range(8):
        a=i/8*2*pi+.2; d=np.array([sin(a),cos(a),.55+.45*(i%2)]); d/=np.linalg.norm(d); e=c+d*rnd.uniform(3.0,3.8); m=c+d*1.7+np.array([0,0,.2]); rod(A,c-[0,0,.3],m,.34,19,9,r2=.22); rod(A,m,e,.22,19,8,r2=.09); T.append(e)
        for _ in range(2): f=e+np.array([rnd.gauss(0,1.),rnd.gauss(0,1.),rnd.uniform(.3,1.2)]); rod(A,m+(e-m)*.5,f,.09,19,6,r2=.03); T.append(f)
    T.append(c+[0,0,3.6]); T.append(c+[.8,.8,3.0]); T.append(c+[-.9,-.6,3.1])
    for i,e in enumerate(T):
        r=rnd.uniform(1.15,1.6); blob(So,e,r,LF,seed=i,rough=.42,seg=(12,8),uvs=1.5,sz=.72)
        for _ in range(95): v=np.array([rnd.gauss(0,1) for _ in range(3)]);v/=np.linalg.norm(v); LV.append((*(e+v*r*np.array([1,1,.72])*rnd.uniform(.9,1.08)),*v,rnd.uniform(1.3,2.3)))
    for i in range(26): a=rnd.random()*6.28; z=rnd.uniform(1.6,3.2); r=.92; p=np.array([r*sin(a),r*cos(a),z]); k=rnd.randrange(8); strip(So,[[tuple(p+np.array([cos(a)*w*.035+sin(a)*.04*v,-sin(a)*w*.035+cos(a)*.04*v,-.45*v])) for w in(-1,1)] for v in(0,.5,1)],PE,lambda i,j,k=k:(k/8+.03+.05*j,.3+.1*i),(.9,0,0,1))   # dilek bezleri
    LMP.append((0,-1.6,1.6,120))
    for i in range(5): t=i/5*6.28+.4; x,y=fl(t,3.3); bx(A,(x,y,.34),(1.5,.42,.10),WO,-t,bev=.03); [bx(A,(x+cos(t)*s*.5,y-sin(t)*s*.5,.14),(.14,.34,.32),WO,-t) for s in(-1,1)]
    def house(x,y,a,w,d,h,st=1.1):   # ahşap serander
        at=at_(a+pi,x,y)
        for u in(-w/2+.3,w/2-.3):
            for v in(-d/2+.3,d/2-.3): rod(A,at(u,v,-.2),at(u,v,st),.13,WO,8); lathe(A,[(0,0),(.28,0),(.28,.05),(0,.06)],at(u,v,st-.08),S,10)
        bx(A,at(0,0,st+.08),(w+.9,d+.9,.14),WO,-a,bev=.02)
        for k in range(int(h/.24)): 
            z=st+.27+k*.24
            for s in(-1,1): rod(A,at(-w/2-.12,s*d/2,z),at(w/2+.12,s*d/2,z),.125,WO,7,tint=rnd.uniform(.2,.8)); rod(A,at(s*w/2,-d/2-.12,z+.12),at(s*w/2,d/2+.12,z+.12),.125,WO,7,tint=rnd.uniform(.2,.8))
        T_=st+.2+h
        for s in(-1,1): 
            f=lambda u,k:at((w/2+.75)*u,s*(d/2+.85)*(1-k),T_-.25+(d*.36+.3)*k); grid(A,[[f(u,k) for u in np.linspace(-1,1,9)] for k in(0,.33,.66,1)],lambda i,j:(j*.6,i*.6),WO,[[(rnd.uniform(.2,.9),0,.2,1) for _ in range(9)] for _ in range(4)],flip=s>0); grid(A,[[tuple(np.array(f(u,k))-[0,0,.08]) for u in np.linspace(-1,1,9)] for k in(0,.33,.66,1)],lambda i,j:(j*.6,i*.6),WO,[[(.2,0,.4,1)]*9]*4,flip=s<0)
            prism(A,Polygon([(-d/2,T_-.2),(d/2,T_-.2),(0,T_+d*.36)]),lambda u,v,dd:at(s*(w/2-.05+dd),u,v),.05,-.05,.01,WO)
        prism(A,box(-.42,st+.15,.42,st+1.75),lambda u,v,dd:at(u,d/2+.14+dd,v),.03,-.03,.01,WO,lambda u,v:(v*.6,u*.6),tint=.1); [prism(A,box(u-.28,st+.85,u+.28,st+1.4),lambda q,v,dd:at(q,d/2+.14+dd,v),.03,-.02,.01,LM) for u in(-w*.32,w*.32)]; [bx(A,at(0,d/2+.75+.28*k,st-.12-.26*k),(1.1,.3,.08),WO,-a) for k in range(4)]; LMP.append((*at(0,d/2+1.2,0)[:2],st+1.3,60))
    house(0,14.6,0,4.6,3.4,2.1); house(-10.4,9.6,-.82,3.4,2.8,1.8); house(11.0,-8.6,2.23,3.6,2.8,1.8); house(-11.6,-9.4,-2.26,3.2,2.6,1.7)
    G=[.62,-1.4,1.3,2.9,-2.85,-.45]
    for i in range(72):   # çit
        a=i/72*2*pi-pi
        if min(abs(((a-g)+pi)%(2*pi)-pi) for g in G+[0,-.82,2.23,-2.26])<.15: continue
        x,y=fl(a,13.4); x2,y2=fl(a+2*pi/72,13.4); rod(A,(x,y,-.2),(x+rnd.gauss(0,.04),y,1.05),.06,WO,6); [rod(A,(x,y,z),(x2,y2,z+rnd.gauss(0,.04)),.04,WO,5) for z in(.45,.85)]
    for a,r,s in((.95,10.8,1.1),(-1.15,11.0,1.),(1.85,10.9,1.2),(-1.9,10.6,1.0)): x,y=fl(a,r); lathe(A,[(0,-.05),(1.0*s,-.05),(1.15*s,.5*s),(.95*s,1.2*s),(.4*s,1.75*s),(.06,1.95*s)],(x,y,0),SA,14,uvs=1.3); rod(A,(x,y,1.6*s),(x,y,2.3*s),.04,WO,5)
    for a,r in((.8,11.6),(2.5,11.2),(-2.5,11.4),(-.75,11.8)):   # kovanlar
        x,y=fl(a,r); [lathe(A,[(0,-.42),(.23,-.42),(.23,.42),(0,.42)],(x+.55*j*cos(a),y-.55*j*sin(a),.62),WO,12,fr_(a),1,rnd.random()) for j in range(3)]; bx(A,(x+.55*cos(a),y-.55*sin(a),.36),(1.9,.7,.07),WO,-a); [rod(A,(x+.55*cos(a)+s*cos(a)*.8,y-.55*sin(a)-s*sin(a)*.8,-.1),(x+.55*cos(a)+s*cos(a)*.8,y-.55*sin(a)-s*sin(a)*.8,.36),.06,WO,6) for s in(-1,1)]
    def pine(x,y,z,h):
        rod(A,(x,y,z-.5),(x,y,z+h*.3),.05*h**.7,19,6)
        for k_ in range(9):
            q=k_/9; r=(h*.22*(1-q)**.85+.12)*rnd.uniform(.9,1.1); zc=z+h*(.14+.83*q); n=18; ph=rnd.random()*3; Pp=[[(x+sin(ph+j/n*2*pi)*r*s*(1+.2*(j%2)),y+cos(ph+j/n*2*pi)*r*s*(1+.2*(j%2)),zc+dz*h-.03*h*(j%2)*(s>.5)) for j in range(n)] for s,dz in((.02,.14),(.5,.06),(1.,-.02),(.45,.0))]; grid(A,Pp,lambda i,j:(j/n*4*r*.6,i*.45),LF,[[(rnd.uniform(.2,.8),0,.2,1)]*n]*4,closeu=True)
    def th(x,y): r=math.hypot(x,y); s=min(1,max(0,(r-18)/45)); m=min(1,max(0,(r-80)/330)); return -.08+gz(x,y)*(r<18)+s*(4*fbm(x*.018,y*.018,3)-1)+m*m*(3-2*m)*(95*max(0,.45+fbm(x*.0045,y*.0045,3,5)))
    for i in range(60): a=rnd.random()*6.28; r=rnd.uniform(19,75); x,y=fl(a,r); pine(x,y,th(x,y),rnd.uniform(7,13))
    for i in range(500):   # çayır çiçekleri
        x,y=fl(rnd.random()*6.28,rnd.uniform(3.2,13)); k=rnd.choice((1,2,4,3)); h=rnd.uniform(.14,.26); z=gz(x,y); a=rnd.random()*3; strip(So,[[(x+w*.006,y,z+h*v) for w in(-1,1)] for v in(0,1)],PE,lambda i,j:(.93,.3)); So.add([(x+.035*sin(a+q*1.2566),y+.035*cos(a+q*1.2566),z+h+.012*(q%2)) for q in range(5)],[[0,1,2,3,4]],[[(k/8+.06,.3)]*5],[(1,0,0,1)]*5,PE)
    run('env16',A,th,15,LMP,FI,So,LV,rad=(16.8,900,220,120),grass=(9000,-.2))
if __name__=='__main__': globals()['e'+sys.argv[1]]()
