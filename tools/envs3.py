# 27-30. mekânlar: Topkapı avlusu, Otağ-ı Hümâyun, Pîrî Reis Haritahanesi, Haliç Zinciri
from envs2 import *
X3=lambda x,y,z:np.stack([np.array(x,float),np.array(y,float),np.array(z,float)],1)
def servi(So,A,x,y,h,seed=0): rod(A,(x,y,-.3),(x,y,h*.2),.13,WO,7); [blob(So,(x,y,h*q),r*h*.088,LF,seed=seed+i,rough=.22,seg=(11,8),uvs=1.5,sz=2.3) for i,(q,r) in enumerate(((.24,.86),(.38,1.0),(.53,.92),(.68,.74),(.82,.50),(.93,.26)))]
def cokgen(cx,cy,r,n=8,ph=pi/8): return [(cx+r*sin(i/n*2*pi+ph),cy+r*cos(i/n*2*pi+ph)) for i in range(n)]
def kule8(A,x,y,r,h,z=0.):   # Bâbüsselâm kulesi: sekizgen gövde, sivri külah
    lathe(A,[(r*1.10,z-.4),(r*1.10,z+.5),(r,z+.6),(r,z+h),(r+.34,z+h+.45),(r+.34,z+h+1.35),(r+.18,z+h+1.4)],(x,y,0),S,8,phase=pi/8,uvs=.4); lathe(A,[(r+.36,z+h+.42),(r+.46,z+h+.5),(r+.36,z+h+.6)],(x,y,0),MA,8,phase=pi/8); lathe(A,[(r+.42,z+h+1.36),(r*.62,z+h+3.4),(.12,z+h+6.2),(0,z+h+6.3)],(x,y,0),LE,8,phase=pi/8,uvs=.6); alem(A,(x,y,z+h+6.2),1.6)
    for i in range(8):
        a=i/8*2*pi; q=r*cos(pi/8); at=at_(a,x,y)
        for zz in(h*.45,h*.78): prism(A,arch_poly(.15,.7),lambda u,v,d,zz=zz:at(u,q+d,z+zz+v),.03,-.05,.01,BK)
        prism(A,box(-.2,.25,.2,.95),lambda u,v,d:at(u,(r+.34)*cos(pi/8)+d,z+h+.45+v),.03,-.03,.01,BK)
def e27():   # TOPKAPI AVLUSU
    A,So,FI,LMP,LV=start(227); gz=ground(A,LW,17.6,.05,-.06,.45,.1,f=.4); 
    pave(A,[2.7,3.7,4.7,5.8,7.0],(MA,S,MA),.0,dirt=.1,jit=.004)
    for g in(0,pi,pi/2,-pi/2):   # ağaçlı yollar
        for k in range(8):
            for q in(-1,0,1): x,y=fl(g,7.6+k*1.05); bx(A,(x+cos(g)*q*1.05,y-sin(g)*q*1.05,-.03),(1.0,1.0,.12),MA if (k+q)%2 else S,-g,bev=.03,tint=rnd.uniform(.3,.8))
    ngon(A,2.6,-.1,.18,MA); ngon(A,2.05,.18,.36,RE); ngon(A,1.55,.36,.52,MA)
    # adalet terazisi
    lathe(A,[(0,.52),(.62,.52),(.66,.64),(.42,.76),(.24,.98),(.17,1.2),(.24,1.28),(.13,1.4),(.085,2.2),(.11,2.9),(.20,2.98),(.11,3.08),(.07,3.4),(0,3.42)],(0,0,0),GO,20); alem(A,(0,0,3.36),1.0)
    for i in range(4): a=i*pi/2+pi/4; x,y=fl(a,.60); lathe(A,[(0,-.1),(.10,-.06),(.12,.02),(.05,.11),(0,.12)],(x,y,.60),GO,10)
    B=[(1.42*q,0,3.0-.14*q*q*1.0+.03*cos(q*9)) for q in np.linspace(-1,1,17)]; [rod(A,p,q,.055-.022*abs(p[0])/1.42,GO,8) for p,q in zip(B,B[1:])]
    for s,dz in((-1,.0),(1,.0)):
        e=(s*1.42,0,2.87); lathe(A,[(0,-.07),(.07,0),(0,.07)],e,GO,10); zp=1.78+dz
        for i in range(3): a=i/3*2*pi+.5; [rod(So,(e[0]+.50*sin(a)*q0,.50*cos(a)*q0,e[2]+(zp+.10-e[2])*q0),(e[0]+.50*sin(a)*q1,.50*cos(a)*q1,e[2]+(zp+.10-e[2])*q1),.014,GO,5) for q0,q1 in((0,.5),(.5,1))]
        lathe(A,[(0,zp-.10),(.26,zp-.07),(.46,zp+.03),(.54,zp+.11),(.51,zp+.12),(.42,zp+.05),(.24,zp-.03),(0,zp-.05)],(e[0],0,0),GO,26)
        if s<0: lathe(So,[(0,-.05),(.09,-.03),(.13,.05),(.08,.14),(0,.18)],(e[0],0,zp),LM,9); LMP.append((e[0],-.4,zp+.7,90))
        else: [lathe(So,[(0,-.05),(.09,-.03),(.11,.03),(.06,.09),(0,.10)],(e[0]+.17*sin(k*2.1),.17*cos(k*2.1),zp+.02),MA,8) for k in range(3)]
    LMP+=[(0,-1.7,1.7,160),(0,1.7,1.7,90)]
    # revak: mermer sütunlu, kırmızı-beyaz kemerli çevre
    G=[pi,.785,-.785,1.571,-1.571,2.356,-2.356]; N=28; Rr=14.6; ds=lambda a,g:abs(((a-g)+pi)%(2*pi)-pi)
    col_=[(i+.5)/N*2*pi-pi for i in range(N)]
    for a in col_:
        if ds(a,0)<.30: continue
        x,y=fl(a,Rr); column(A,x,y,0,2.7,.17,MA if int((a+9)*7)%3 else S); bx(A,(x,y,2.80),(.52,.52,.2),MA,-a,bev=.03)
    for i in range(N):
        a=(i+1)/N*2*pi-pi
        if ds(a,0)<.42: continue
        at=at_(a); f=lambda u,v,d:at(u,Rr-d,v); hw=Rr*sin(pi/N)
        for p in polys(box(-hw,2.9,hw,4.55).difference(Polygon(arch_curve(hw-.24,2.9,ratio=.3,extra=.3)).buffer(0))): prism(A,p,f,.18,-.18,.02,PL,lambda u,v:(u*.4,v*.4))
        for k,p in enumerate(voussoirs(hw-.24,2.9,.30,9,ratio=.3)): prism(A,p,f,.23,-.23,.02,(RE,MA)[k%2])
        prism(A,box(-hw-.05,4.5,hw+.05,4.72),f,.34,-.2,.03,MA); lathe(A,[(1.30*cos(t),1.0*sin(t)) for t in np.linspace(0,1.5,6)],(*fl(a,Rr+1.5),4.75),LE,16,uvs=.6)
        grid(A,[[at(u,r,z) for u in np.linspace(-hw*1.25,hw*1.25,5)] for r,z in((Rr-.3,4.72),(Rr+3.2,4.9))],lambda i,j:(j*.4,i*1.4),LE,[[(.4,0,.2,1)]*5]*2,flip=True)
        grid(A,[[at(u,r,z) for u in np.linspace(-hw*1.2,hw*1.2,5)] for r,z in((Rr+.15,4.45),(Rr+3.0,4.45))],lambda i,j:(j*.4,i*1.2),PL,[[(.7,0,.0,1)]*5]*2)
        g=any(ds(a,q)<.12 for q in G); f2=lambda u,v,d:at(u,Rr+2.9-d,v); w2=(Rr+2.9)*sin(pi/N)*1.02; op=arch_poly(1.0,1.7) if g else affinity.translate(arch_poly(.5,.8),0,1.1); 
        for p in polys(box(-w2,-.2,w2,4.9).difference(op if g or i%2 else Polygon())): prism(A,p,f2,0,-.5,.03,S,lambda u,v:(u*.4,v*.4),dirt=.2)
        if not g: prism(A,box(-w2+.15,.15,w2-.15,.95),f2,.05,-.02,.015,TI); 
        if i%2 and not g: prism(A,arch_poly(.5,.8),lambda u,v,d:f2(u,v+1.1,d),-.3,-.4,.01,LM if i%4==1 else TI)
        if i%3==0: hang(So,(*fl(a,Rr),3.1),3.9,.9); LMP.append((*fl(a,Rr+1.2),2.6,210)); FI.append((*fl(a,Rr),3.05,.13))
    # Bâbüsselâm: çift kuleli kapı
    for s in(-1,1): kule8(A,s*4.6,17.4,1.75,8.2)
    F=lambda u,v,d:(u,16.4-d,v)
    for p in polys(box(-3.2,-.2,3.2,7.0).difference(arch_poly(1.5,2.6))): prism(A,p,F,.0,-1.2,.05,S,lambda u,v:(u*.4,v*.4))
    for k,p in enumerate(voussoirs(1.5,2.6,.5,11)): prism(A,p,F,.14,-.6,.03,(MA,RE)[k%2])
    prism(A,arch_poly(1.5,2.6),F,-.75,-.9,.02,WO,lambda u,v:(v*.6,u*.6),tint=.3); [prism(A,affinity.translate(Point(0,0).buffer(.10),u,v),F,-.68,-.76,.01,GO) for u in(-1.1,-.4,.4,1.1) for v in(.6,1.4,2.2,3.0)]
    prism(A,box(-1.9,5.0,1.9,5.8),F,.10,-.05,.03,TI); prism(A,box(-2.1,4.9,2.1,5.9),F,.05,-.05,.03,GO); [prism(A,box(-3.2+k*.62,7.0,-2.85+k*.62,7.5),F,.05,-.8,.03,S) for k in range(11)]
    prism(A,box(-3.5,6.7,3.5,6.95),F,.2,-.9,.03,MA)
    for s in(-1,1): x=s*2.0; rod(A,(x,15.7,0),(x,15.7,5.2),.05,WO,7); alem(A,(x,15.7,5.2),.8); strip(So,[[(x+s*(.06+1.1*u),15.7+.12*sin(u*6)*u,5.0-1.6*v-.12*u) for u in np.linspace(0,1,8)] for v in np.linspace(0,1,7)],TE,lambda i,j:(j*.15,i*.2))
    for a,r,h in((.40,12.9,6.2),(-.40,12.9,6.6),(1.18,12.9,5.8),(-1.18,12.9,6.3),(1.96,12.9,6.4),(-1.96,12.9,5.7),(2.74,12.9,6.1),(-2.74,12.9,6.6)): x,y=fl(a,r); servi(So,A,x,y,h,int(a*9)); vring(A,x,y,[(.75,-.1),(.75,.22),(.56,.24),(.54,.05)],MA,18,.6)
    for a in(.62,-.62,1.0,-1.0,2.1,-2.1,2.55,-2.55): x,y=fl(a,9.6); brazier(A,x,y,FI,LMP,.8,.5,80)
    for i in range(16):   # Adalet kulesi ve saray kubbeleri arkada
        a=rnd.uniform(-2.6,2.6); r=rnd.uniform(24,40); x,y=fl(a,r); lathe(A,[(2.6,-1),(2.6,4.6),(2.9,4.8)]+[(2.7*cos(t),4.8+2.2*sin(t)) for t in np.linspace(.05,1.5,7)],(x,y,0),LE if i%2 else S,16,uvs=.5)
    kule8(A,-13,27,2.0,15); [rod(A,(-13+.0,27,0),(-13,27,.1),.1,S,5)]; chim(A,17,25,0,1.6) if False else None
    for i in range(26): a=rnd.random()*6.28; r=rnd.uniform(21,46); x,y=fl(a,r); servi(So,A,x,y,rnd.uniform(6,10),i+30)
    kul(A,70,120,-4,1.3,4)
    def th(x,y): r=math.hypot(x,y); s=min(1,max(0,(r-20)/60)); return -.08+gz(x,y)*(r<18)-s*3+2*s*fbm(x*.02,y*.02,3)+min(1,max(0,(r-150)/250))*26*max(0,.4+fbm(x*.005,y*.005,5))
    run('env27',A,th,26,LMP,FI,So,rad=(17.4,900,220,120),grass=(5200,.25))
def cadir(A,So,x,y,a,r,h,mt=TE,st=GO,z=0.,dir_=True,n=16):   # dilimli kubbeli otağ
    W=[(r,0),(r*1.0,h*.42),(r*1.10,h*.44),(r*1.06,h*.40)]; op=.34*2/r if dir_ else 0
    P=lambda q,zz,j:(x+sin(a+pi+op/2+(2*pi-op)*j/n/2)*q,y+cos(a+pi+op/2+(2*pi-op)*j/n/2)*q,z+zz); nn=2*n
    for f in(False,True): grid(So,[[P(r*(1+.012*(j%2)),h*.42*i/4,j) for j in range(nn+1)] for i in range(5)],lambda i,j:(j*.22,i*.24),mt,[[(.8,0,.1,1)]*(nn+1)]*5,flip=f)
    T=[(1.08,.40),(1.02,.46),(.80,.60),(.52,.76),(.24,.92),(.03,1.0)]
    for f in(False,True): grid(So,[[(x+sin(j/nn*2*pi)*r*q*(1+.02*(j%2)*(q>.1)),y+cos(j/nn*2*pi)*r*q*(1+.02*(j%2)*(q>.1)),z+h*zz-.05*h*(1-abs(((j/2)%1)*2-1))*(.2<q<.9)) for j in range(nn)] for q,zz in T],lambda i,j:(j*.22,i*.5),mt,[[(.8,0,.1,1)]*nn]*len(T),closeu=True,flip=f)
    for j in range(nn): t0,t1=j/nn*2*pi,(j+1)/nn*2*pi; [grid(So,[[(x+sin(t)*r*1.09,y+cos(t)*r*1.09,z+h*.41-dz) for t,dz in((t0,d0),((t0+t1)/2,d1),(t1,d0))] for d0,d1 in((0,0),(.16,.34))],lambda i,j:(j*.1,i*.2),st,None,flip=f) for f in(False,True)]
    for j in range(0,nn,2): t=j/nn*2*pi; rod(So,(x+sin(t)*r*1.08,y+cos(t)*r*1.08,z+h*.41),(x+sin(t)*r*1.55,y+cos(t)*r*1.55,z+.02),.012,CV,4)
    alem(A,(x,y,z+h*.98),.55+r*.18)
def davul(A,So,c,r,l,ax_,nail=16):   # iki yüzü gergin deri
    M=X3(np.cross(ax_,[0,0,1.]) if abs(ax_[2])<.9 else (1,0,0),np.cross(ax_,np.cross(ax_,[0,0,1.])) if abs(ax_[2])<.9 else (0,ax_[2],0),ax_); lathe(A,[(r*.97,-l),(r*1.05,-l*.6),(r*1.08,0),(r*1.05,l*.6),(r*.97,l)],c,WO,28,M,.8,.3); [lathe(A,[(r*.98,s*l-.05),(r*1.06,s*l-.04),(r*1.06,s*l+.04),(r*.98,s*l+.05)],c,GO,28,M) for s in(-1,1)]; [lathe(A,[(0,s*(l+.03)),(r*.98,s*l)][::s],c,CV,28,M,.4,1.) for s in(-1,1)]; return M
def e28():   # OTAĞ-I HÜMÂYUN
    A,So,FI,LMP,LV=start(228); gz=ground(A,LW,17.8,.14,-.04,.4,.35,f=.35); 
    ngon(A,2.7,-.1,.20,WO); ngon(A,2.1,.20,.36,WO); carpet(So,0,-4.4,2.2,3.6,0,.04); 
    # zafer kösü: gövdesi bakır, üç ayak üstünde
    lathe(A,[(0,.70),(.5,.74),(1.02,1.05),(1.30,1.55),(1.38,2.10),(1.34,2.18)],(0,0,0),GO,32,uvs=.6,tint=.5); lathe(So,[(1.36,2.20),(1.0,2.225),(0,2.25)][::-1],(0,0,0),CV,32,uvs=.5,tint=1.) ; lathe(A,[(1.34,2.02),(1.47,2.06),(1.47,2.22),(1.36,2.26),(1.32,2.20)],(0,0,0),GO,32)
    for i in range(16):
        t=i/16*2*pi; [rod(So,(1.45*sin(t),1.45*cos(t),2.08),(1.16*sin(t+q*.196),1.16*cos(t+q*.196),1.22),.018,CV,5) for q in(-1,1)]; lathe(A,[(.05,-.03),(.05,.02),(0,.05)],(1.47*sin(t),1.47*cos(t),2.14),LE,8,np.eye(3))
    lathe(A,[(1.10,1.16),(1.19,1.18),(1.21,1.26),(1.12,1.28)],(0,0,0),TE,32); 
    for i in range(3): t=i/3*2*pi+pi/3; rod(A,(.55*sin(t),.55*cos(t),.95),(1.35*sin(t),1.35*cos(t),.30),.10,WO,8); lathe(A,[(0,-.08),(.14,-.04),(.15,.06),(0,.12)],(1.36*sin(t),1.36*cos(t),.36),GO,10)
    for s in(-1,1): rod(A,(s*.25,-.5,2.27),(s*.9,.35,2.36),.035,WO,7); lathe(A,[(0,-.10),(.10,-.05),(.11,.05),(0,.10)],(s*.22,-.54,2.36),TE,10)
    LMP+=[(0,-1.9,1.8,220),(0,1.9,1.8,120)]
    G=[.62,-.62,1.4,-1.4,2.2,-2.2]
    # sultan otağı: üç kubbeli, önünde saçak
    cadir(A,So,0,17.6,pi,3.9,7.2,TE,GO); cadir(A,So,-5.2,18.6,pi+.25,2.6,5.2,TE,GO); cadir(A,So,5.2,18.6,pi-.25,2.6,5.2,TE,GO)
    strip(So,[[(u*2.5,11.3+2.6*v,3.3+.35*v-.22*sin(pi*(u+1)/2)-.05*sin(u*9)) for u in np.linspace(-1,1,13)] for v in np.linspace(0,1,6)],TE,lambda i,j:(j*.3,i*.3)); 
    for s in(-1,1): rod(A,(s*2.45,11.35,-.1),(s*2.45,11.35,3.4),.06,GO,8); alem(A,(s*2.45,11.35,3.4),.6); rod(A,(s*2.45,13.9,-.1),(s*2.45,13.9,3.7),.05,WO,7)
    for j in range(12): u0,u1=-2.5+j*5/12,-2.5+(j+1)*5/12; zf=lambda u:3.3-.22*sin(pi*(u/2.5+1)/2); [grid(So,[[(u0,11.29,zf(u0)-d0),((u0+u1)/2,11.29,zf((u0+u1)/2)-d1),(u1,11.29,zf(u1)-d0)] for d0,d1 in((0,0),(.18,.40))],lambda i,j:(j*.1,i*.2),GO,None,flip=f) for f in(False,True)]
    carpet(So,0,10.2,2.4,4.6,0,.05); [cushion(So,s*1.2,12.4,.02,1.1,.2*s) for s in(-1,1)]
    K=[1.02,-1.02,1.80,-1.80,2.62,-2.62,pi]
    for i,a in enumerate(K): x,y=fl(a,15.6); cadir(A,So,x,y,a+pi,2.3+.2*(i%3),4.3+.4*(i%2),(CV,CP,TE)[i%3],(TE,GO,GO)[i%3])
    for i in range(46): a=rnd.random()*6.28; r=rnd.uniform(23,70); x,y=fl(a,r); (cadir(A,So,x,y,a+pi,rnd.uniform(1.8,2.8),rnd.uniform(3.2,4.8),(CV,CP,TE,CV)[i%4],(TE,GO)[i%2],-.6,False,6) if r>25 or abs(a)>.6 else None)
    # tuğlar, sancaklar, silah çatkıları, kazanlar, ateşler
    for i in range(6): s=-1 if i%2 else 1; x,y=s*(3.3+.55*(i//2)),12.6-.5*(i//2); rod(A,(x,y,-.1),(x,y,3.4+.3*(i//2)),.04,WO,7); z=3.4+.3*(i//2); alem(A,(x,y,z),.7); lathe(So,[(.03,z),(.13,z-.12),(.16,z-.7),(.09,z-1.15),(0,z-1.2)],(x,y,0),(WO,TE,CV)[i//2],12,uvs=2)
    for a,r,m in((.31,13.4,LE),(-.31,13.4,LE)): pass
    for a in(1.40+.32,-1.40-.32,2.2+.21,-2.2-.21,.62+.2,-.62-.2):
        x,y=fl(a,12.4); [rod(A,(x+.42*sin(k*1.26),y+.42*cos(k*1.26),0),(x-.10*sin(k*1.26),y-.10*cos(k*1.26),2.0),.022,WO,6) for k in range(5)]; [lathe(A,[(.03,0),(.05,.08),(0,.28)],(x-.10*sin(k*1.26),y-.10*cos(k*1.26),1.98),LE,6) for k in range(5)]
        M=X3((cos(a),-sin(a),0),(0,0,1),(-sin(a),-cos(a),0)); p=fl(a,11.95); lathe(A,[(.42,-.03),(.40,.01),(.2,.06),(0,.10)],(*p,.46),(TE,GO)[int(a*3)%2],22,M); lathe(A,[(0,.16),(.08,.12),(.13,.06)],(*p,.46),GO,14,M)
    for a in(1.0,-1.0,2.55): x,y=fl(a,10.9); [rod(A,(x+.7*sin(k*2.1),y+.7*cos(k*2.1),0),(x,y,1.9),.03,WO,6) for k in range(3)]; rod(So,(x,y,1.85),(x,y,1.0),.012,LE,4); lathe(A,[(0,.40),(.28,.44),(.42,.66),(.38,.95),(.44,1.0),(.36,1.0),(0,.9)],(x,y,0),LE,18); FI.append((x,y,.18,.55)); LMP.append((x,y,.9,170)); [rod(A,(x+.35*sin(k),y+.35*cos(k),.06),(x-.25*sin(k),y-.25*cos(k),.14),.05,WO,6) for k in range(5)]
    for a,r in((.40,10.6),(-.42,10.8),(1.75,10.8),(-1.8,10.9),(2.9,11.2),(-2.5,11.0)): x,y=fl(a,r); M=davul(A,So,(x,y,.46),.42,.34,np.array([cos(a),-sin(a),.0])) if int(a*7)%2 else sack(A,x,y,0,1.2); crate(A,x+.95*cos(a),y-.95*sin(a),0,.65,a)
    for a in(.28,-.28,1.2,-1.2,2.0,-2.0,2.85,-2.85): x,y=fl(a,12.9); post(A,x,y,FI,LMP,2.2,100)
    def th(x,y): r=math.hypot(x,y); s=min(1,max(0,(r-18)/60)); return -.08+gz(x,y)*(r<18)+s*(2.4*fbm(x*.02,y*.02,3)-.6)+min(1,max(0,(r-120)/220))*52*max(0,.42+fbm(x*.006,y*.006,5))
    run('env28',A,th,27,LMP,FI,So,rad=(17.2,900,220,120),grass=(4600,.22))
def gemi(A,So,x,y,z,s,rot):   # maket kalyon
    c,ss=cos(rot),sin(rot); f=lambda u,v,w:(x+(u*c-v*ss)*s,y+(u*ss+v*c)*s,z+w*s); P=[[f(t*1.0,q*.24*(1-abs(t)**3)**.6,.30*q*q+.16*abs(t)**2.5+(.12 if t<-.55 else 0)) for q in np.linspace(-1,1,9)] for t in np.linspace(-.98,.98,13)]
    [grid(A,P,lambda i,j:(i*.1,j*.06),WO,None,flip=k) for k in(False,True)]
    for t,h in((-.55,1.0),(.0,1.35),(.52,1.1)):
        rod(A,f(t,0,.1),f(t,0,h+.2),.018*s,WO,6)
        for z0,z1,w in((.38,.80,.42),(.84,1.12,.30)):
            if z1<h+.1: strip(So,[[f(t+.10*sin(pi*v),(u-.5)*2*w*(1-.2*v),z0+(z1-z0)*v) for u in np.linspace(0,1,6)] for v in np.linspace(0,1,5)],CV,lambda i,j:(j*.1,i*.1))
def e29():   # PÎRÎ REİS HARİTAHANESİ
    A,So,FI,LMP,LV=start(229); ground(A,MA,15.5); pave(A,[2.7,3.7,4.7,5.8,6.9,8.0,9.2,10.4,11.6,12.8,15.2],(MA,TI,MA,S),dirt=.05,jit=.003)
    ngon(A,2.6,-.1,.2,MA); ngon(A,2.05,.2,.36,WO)
    # dünya küresi: ahşap ayak, pirinç meridyen, kabartma kıtalar
    lathe(A,[(0,.36),(.9,.36),(.95,.48),(.40,.62),(.22,.9),(.30,1.0),(0,1.02)],(0,0,0),WO,20,tint=.3); C=np.array([0,0,2.12]); R=.98
    grid(A,[[tuple(C+R*np.array([cos(la)*sin(lo),cos(la)*cos(lo),sin(la)])) for lo in np.linspace(0,2*pi,49)[:-1]] for la in np.linspace(-pi/2+.02,pi/2-.02,25)],lambda i,j:(j*.09,i*.09),TI,[[(.35,0,.1,1)]*48]*25,closeu=True,flip=True)
    def kara(la,lo): return fbm(cos(la)*sin(lo)*1.7+3.1,cos(la)*cos(lo)*1.7+sin(la)*1.9,3,4)
    n=96; m=48; V=[];F=[];U=[]
    for i in range(m+1):
        for j in range(n): la=-pi/2+.05+(pi-.1)*i/m; lo=j/n*2*pi; k=kara(la,lo); V.append(tuple(C+(R+min(.045,max(-.03,(k-.06)*.5)))*np.array([cos(la)*sin(lo),cos(la)*cos(lo),sin(la)])))
    for i in range(m):
        for j in range(n):
            la=-pi/2+.05+(pi-.1)*(i+.5)/m; lo=(j+.5)/n*2*pi
            if kara(la,lo)>.06: F.append([i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j][::-1]); U.append([(j*.05,i*.05),((j+1)*.05,i*.05),((j+1)*.05,(i+1)*.05),(j*.05,(i+1)*.05)][::-1])
    A.add(V,F,U,[(1,0,0,1)]*len(V),GO)
    for r,ax_ in((1.16,(cos(.41),0,sin(.41))),(1.26,(0,0,1.))):
        z=np.array(ax_,float) if ax_[2]==1 else np.array([0,1.,0]); x=np.array([1.,0,0]); y=np.cross(z,x); lathe(A,[(r,-.04),(r+.09,-.04),(r+.09,.04),(r,.04),(r,-.04)],C,GO,56,X3(x,y,z))
    for i in range(4): a=i*pi/2+pi/4; x,y=fl(a,1.30); rod(A,(x*.55,y*.55,.55),(x,y,2.08),.055,WO,8); lathe(A,[(0,-.08),(.09,0),(0,.09)],(x,y,2.12),GO,10)
    t=.41; rod(A,tuple(C-np.array([sin(t),0,cos(t)])*1.2),tuple(C+np.array([sin(t),0,cos(t)])*1.24),.035,GO,8); LMP+=[(0,-1.9,2.3,320),(0,1.9,2.2,170)]
    def harita(at,rr,w,h,z0,seed):   # duvarda asılı harita: parşömen, altın kıyılar, pusula gülü
        grid(So,[[at(u,rr-.05-.02*sin(u*4+v*3),z0+v) for u in np.linspace(-w,w,9)] for v in np.linspace(0,h,7)],lambda i,j:(j*.15,i*.15),CV,[[(.9,0,.05,1)]*9]*7)
        for v in(0,h): rod(A,at(-w-.12,rr-.06,z0+v),at(w+.12,rr-.06,z0+v),.045,WO,8); [lathe(A,[(0,-.07),(.07,0),(0,.07)],at(s*(w+.14),rr-.06,z0+v),GO,8) for s in(-1,1)]
        for k in range(4):
            cx,cy=rnd.uniform(-w*.65,w*.65),rnd.uniform(h*.2,h*.8); q=[(cx+(.18+.20*(.5+fbm(sin(b)*1.6+seed+k*3,cos(b)*1.6)))*w*.62*sin(b),cy+(.18+.20*(.5+fbm(sin(b)*1.6+seed+k*3,cos(b)*1.6)))*h*.62*cos(b)) for b in np.linspace(0,2*pi,25)[:-1]]
            pg=Polygon(q).buffer(0).intersection(box(-w+.08,.08,w-.08,h-.08)); [prism(A,p,lambda u,v,d:at(u,rr-.075-d,z0+v),.012,-.004,.004,(LE,RE,TI,LE)[k],tint=.8) for p in polys(pg)]
        g=[(.17*(1 if i%2==0 else .28)*sin(i*pi/8),.17*(1 if i%2==0 else .28)*cos(i*pi/8)) for i in range(16)]; prism(A,affinity.translate(Polygon(g),w*.72,h*.24),lambda u,v,d:at(u,rr-.09-d,z0+v),.012,-.004,.003,GO)
        for b in range(8): e=(w*.72+.9*sin(b*pi/4),h*.24+.9*cos(b*pi/4)); 
    def tomar(at,u,r,z,l,rot): p,q=at(u-l/2,r,z),at(u+l/2,r,z); rod(So,p,q,.05,CV,8); [lathe(A,[(0,-.03),(.06,0),(0,.03)],e,GO,7) for e in(p,q)]
    def bay(k,a,at,R,rot):
        if k%3==0: harita(at,R+1.72,1.75,2.1,1.35,k); bx(A,at(0,R+.85,.42),(3.6,1.0,.84),WO,rot,bev=.03,tint=.3); [tomar(at,-1.3+.5*i,R+.75+.12*(i%2),.90,.7,rot) for i in range(5)]
        elif k%3==1:
            bx(A,at(0,R+1.2,1.5),(3.8,.7,3.0),WO,rot,bev=.03,tint=.25)
            for i in range(7):
                for j in range(4): u,z=-1.62+.54*i,.45+.66*j; prism(A,box(-.23,-.27,.23,.27),lambda uu,v,d:at(u+uu,R+.84-d,z+v),.012,-.03,.01,BK); [rod(So,at(u+dx,R+.62,z+dz),at(u+dx,R+1.1,z+dz),.062,(CV,CV,CP)[(i+j)%3],7) for dx,dz in((-.12,-.17),(.04,-.18),(.13,-.10),(-.05,-.05)) if rnd.random()<.85]
            bx(A,at(0,R+1.2,3.06),(4.0,.85,.12),GO,rot,bev=.02)
        else: bx(A,at(0,R+.95,.5),(3.4,1.1,1.0),WO,rot,bev=.03,tint=.3); gemi(A,So,*at(0,R+.95,1.18),1.25,rot); LMP.append((*at(0,R+.1,2.4)[:2],2.4,60))
    H=hall(A,So,bay,mp=(MA,),mv=(TI,MA),pl=PL,wall=S,cols=GO)
    for a in H['pa']: p=fl(a+pi/8,H['AP']); hang(So,(*p,4.3),H['SP']+H['aw']*1.2,1.4); LMP.append((*p,4.1,95)); FI.append((*p,4.2,.17))
    for a in(0,pi/2,-pi/2):   # çizim masaları (başlangıç tarafı boş, kamera orada durur)
        x,y=fl(a,10.2); at=at_(a,x,y); bx(A,(x,y,.86),(2.4,1.2,.09),WO,-a,bev=.02,tint=.3); [bx(A,at(sx*1.0,sy*.45,.42),(.12,.12,.84),WO,-a,bev=.02) for sx in(-1,1) for sy in(-1,1)]
        grid(So,[[at(u,v,.915) for u in np.linspace(-.9,.9,6)] for v in(-.42,0,.42)],lambda i,j:(j*.15,i*.15),CV,[[(.9,0,0,1)]*6]*3); tomar(at,.3,.48,.96,1.0,0); lathe(A,[(0,.90),(.12,.90),(.08,1.0),(.05,1.15),(.09,1.2),(0,1.2)],(*at(-.95,.3,0)[:2],0),GO,12); FI.append((*at(-.95,.3,0)[:2],1.22,.14)); LMP.append((*at(-.95,.1,0)[:2],1.6,60))
        [rod(A,at(.55+.0,-.1,.94),at(.55+s*.10,-.42,.94),.012,GO,5) for s in(-1,1)]; prism(A,Polygon([(-.5,-.40),(-.1,-.34),(-.32,-.1)]),lambda u,v,d:at(u,v,.925+d),.012,0,.003,RE,tint=.7); cushion(A,*at(0,-1.0,0)[:2],.0,1.1,-a)
    LMP+=[(0,0,6.4,760),(0,0,9.2,420)]+[(*p,85) for p in H['bay']]; hang(So,(0,0,6.8),H['DZ']+4,2.4)
    for i in range(10): t=i/10*2*pi; 
    run('env29',A,flat_th(),28,LMP,FI,So,spp=130,rad=(15,900,140,70),grass=(0,1))
def bakla(A,p,d,r,w,k,mat=LE,n=10,m=5):   # zincir baklası
    d=np.array(d,float); d/=np.linalg.norm(d); x=np.cross(d,[0,0,1.]); x/=np.linalg.norm(x); y=np.cross(d,x); s,o=(x,y) if k%2 else (y,x); P=[]
    for j in range(m):
        b=j/m*2*pi; P.append([tuple(np.array(p)+(d*cos(t)*1.55+s*sin(t))*r+((d*cos(t)+s*sin(t))*cos(b)+o*sin(b))*w) for t in np.linspace(0,2*pi,n+1)])
    P.append(P[0]); fl_=np.dot(np.cross(d,s),o)>0; grid(A,P,lambda i,j:(j*.12,i*.05),mat,[[(.5,0,.1,1)]*(n+1)]*(m+1),flip=bool(fl_))
def kadirga(A,So,x,y,z,s,rot,yan=False,FI=None,LMP=None):
    c,ss=cos(rot),sin(rot); f=lambda u,v,w:(x+(u*c-v*ss)*s,y+(u*ss+v*c)*s,z+w*s)
    for q in(-1,1): P=[[f(t*9,q*v*1.7*(1-abs(t)**3.2)**.6,-.9+v**2*(1.9+1.5*max(0,abs(t)-.55)**1.5*2)) for v in np.linspace(0,1,6)] for t in np.linspace(-.995,.995,21)]; grid(A,P,lambda i,j:(i*.4,j*.25),WO,None,flip=q>0); grid(A,P,lambda i,j:(i*.4,j*.25),WO,None,flip=q<0)
    grid(A,[[f(t*8.4,v*1.55*(1-abs(t)**3.2)**.6,.75) for v in(-1,0,1)] for t in np.linspace(-.98,.98,15)],lambda i,j:(i*.4,j*.8),WO,None,flip=False); bx(A,f(-7.2,0,1.7),(2.4*s,2.0*s,1.5*s),WO,rot,bev=.05,tint=.3); rod(A,f(9,0,1.6),f(12.5,0,2.4),.13*s,WO,7,r2=.05)
    for t,h in((1.5,9.5),(-3.6,7.)):
        rod(A,f(t,0,.6),f(t,0,h),.15*s,WO,8,r2=.08*s); rod(A,f(t-3.2,0,h*.42),f(t+2.6,0,h*1.10),.07*s,WO,6); strip(So,[[f(t-3.2+5.8*u*(1-v*.0)-(0),.5*sin(pi*u)*(1-v)*.9,h*(.42+.68*u)-v*(h*.30*(.2+u*1.1))) for u in np.linspace(0,1,8)] for v in np.linspace(0,1,6)],CV if t>0 else TE,lambda i,j:(j*.4,i*.4)); strip(So,[[f(t-1.5*u,.15*sin(u*5)*u,h+.55-.4*v-.12*u) for u in np.linspace(0,1,6)] for v in(0,.5,1)],TE,lambda i,j:(j*.2,i*.2))
    for q in(-1,1): [rod(So,f(-4.5+i*.95,q*1.5,1.0),f(-5.1+i*.95,q*4.4,-.7),.05*s,WO,5) for i in range(11)]
    if FI is not None: p=f(-8.2,0,3.0); lathe(So,[(0,-.22*s),(.16*s,-.1*s),(.18*s,.12*s),(0,.28*s)],p,LM,8); 
def e30():   # HALİÇ ZİNCİRİ
    A,So,FI,LMP,LV=start(230); ground(A,S,15.0,z=-.07,dirt=.8); pave(A,[2.6,3.7,4.9,6.2,7.5,8.9,10.3,11.7,13.1,14.8],(S,),.01,dirt=.5); vring(A,0,0,arc(-6,0,15.7,14.9,4),S,64); ngon(A,2.5,-.1,.22,S); ngon(A,2.0,.22,.36,WO)
    # bocurgat: zincir sarılı dev çıkrık
    lathe(A,[(0,.36),(1.15,.36),(1.2,.5),(.72,.66),(.66,.9)],(0,0,0),WO,20,tint=.3); lathe(A,[(.62,.7),(.60,2.1),(.92,2.2),(.92,2.42),(.5,2.5)],(0,0,0),WO,20,tint=.4); [lathe(A,[(.60,z),(.70,z+.03),(.70,z+.11),(.60,z+.14)],(0,0,0),LE,20) for z in(.72,2.02)]; lathe(A,[(.93,2.24),(1.0,2.27),(1.0,2.36),(.93,2.39)],(0,0,0),GO,20)
    for i in range(44): t=i*.52; z=.98+i*.0225; bakla(A,(.78*sin(t),.78*cos(t),z),(cos(t),-sin(t),.05),.125,.042,i)
    for i in range(4): t=i*pi/4+.2; rod(A,(2.2*sin(t),2.2*cos(t),2.30),(-2.2*sin(t),-2.2*cos(t),2.30),.065,WO,8); [lathe(A,[(0,-.09),(.09,-.05),(.09,.05),(0,.09)],(s*2.2*sin(t),s*2.2*cos(t),2.30),GO,8) for s in(-1,1)]
    lathe(A,[(.5,2.5),(.42,2.7),(.20,2.85),(0,2.88)],(0,0,0),LE,16); lathe(So,[(0,2.86),(.20,2.92),(.24,3.15),(.12,3.35),(0,3.4)],(0,0,0),LM,10); FI.append((0,0,3.05,.5)); LMP+=[(0,0,3.6,420),(0,-1.9,1.5,170)]
    G=[1.12,-1.12,1.9,-1.9,2.65,-2.65]; parapet(A,13.9,G+[pi/2,-pi/2],S,1.0,1.5)
    # iki yana denize uzanan zincir ve dubalar
    for s in(-1,1):
        a=s*pi/2; bx(A,(s*13.2,0,.6),(1.4,2.2,1.4),S,0,bev=.06); [bx(A,(s*13.2,q*.75,1.6),(1.0,.4,1.0),S,0,bev=.05) for q in(-1,1)]
        def yol(u): return np.array([s*(.9+u),.22*sin(u*.8)*min(1,u/3)*(u<13),.20+1.1*max(0,1-u/1.3)**2 if u<10.6 else .20+1.55*min(1,(u-10.6)/1.3) if u<13.6 else max(-1.5,1.75-(u-13.6)*1.1)+.18*sin(u*.9)*(u>17)])
        u=0.; k=0
        while u<62: q0=yol(u); q1=yol(u+.12); bakla(So if u<14 else A,tuple(q0),q1-q0,.21 if u<14 else .30,.062 if u<14 else .09,k,LE); u+=(.21 if u<14 else .30)*2.35; k+=1
        for q in(20,29,38,47,56): lathe(A,[(0,-.55),(.6,-.45),(.75,0),(.6,.45),(0,.55)],(s*(1+q),0,-1.5),WO,12,X3((0,1,0),(0,0,1),(1,0,0)),1.,.3); [lathe(A,[(.70,k-.05),(.78,k),(.70,k+.05)],(s*(1+q),0,-1.5),LE,12,X3((0,1,0),(0,0,1),(1,0,0))) for k in(-.25,.25)]
    # arkada iki burçlu deniz kapısı
    for s in(-1,1): tower(A,s*4.4,17.6,1.9,7.4,-1.0,S,LE)
    F=lambda u,v,d:(u,16.7-d,v); [prism(A,p,F,0,-1.5,.05,S,lambda u,v:(u*.4,v*.4)) for p in polys(box(-3.,-2,3.,5.4).difference(arch_poly(1.4,2.2)))]; [prism(A,p,F,.15,-.6,.03,(RE,MA)[k%2]) for k,p in enumerate(voussoirs(1.4,2.2,.45,9))]; [prism(A,box(-3+k*.66,5.4,-2.62+k*.66,5.95),F,.05,-.9,.03,S) for k in range(10)]; prism(A,arch_poly(1.4,2.2),F,-.7,-.85,.02,WO,lambda u,v:(v*.6,u*.6),tint=.3)
    for a in(.42,-.42,1.42,-1.42,2.25,-2.25,3.0): x,y=fl(a,12.9); post(A,x,y,FI,LMP,2.3,130)
    for a in(.75,-.72,2.45,-2.42,pi-.35): x,y=fl(a,11.5); barrel(A,x,y); barrel(A,x+.75,y+.2); crate(A,x-.9,y,0,.75,a); [lathe(So,[(.32,.06+.09*j),(.42,.02+.09*j),(.42,.10+.09*j),(.32,.12+.09*j)],(x,y+1.05,0),CV,14,uvs=2) for j in range(3)]
    for a in(.98,-.98): x,y=fl(a,11.2); at=at_(a+pi,x,y); M=X3((cos(a),-sin(a),0),np.cross((sin(a)*.99,cos(a)*.99,.14),(cos(a),-sin(a),0)),(sin(a)*.99,cos(a)*.99,.14)); lathe(A,[(0,-1.2),(.13,-1.15),(.30,-1.0),(.32,-.3),(.28,.4),(.24,1.1),(.30,1.2),(.30,1.35),(.17,1.36),(.15,1.0),(0,1.0)],(x,y,.85),LE,18,M); [lathe(A,[(0,-.06),(.40,-.06),(.44,0),(.40,.06),(0,.06)],(x+cos(a)*s*.42,y-sin(a)*s*.42,.44),WO,16,X3((0,0,1),(sin(a),cos(a),0),(cos(a),-sin(a),0))) for s in(-1,1)]; [lathe(A,[(.15*cos(t),.15*sin(t)) for t in np.linspace(-1.5,1.5,7)],at(1.3+.31*(q%2),.9+.31*(q//2),.14),LE,10) for q in range(4)]
    kadirga(A,So,-30,34,-1.7,1.05,.5,False,FI); kadirga(A,So,34,46,-1.7,1.1,2.5,False,FI); kadirga(A,So,20,-38,-1.7,1.0,.2,False,FI); kadirga(A,So,-46,-18,-1.7,1.1,1.2,False,FI); boat(A,17.5,9,.5,1.5,-1.75); boat(A,-17.8,-8,-.4,1.4,-1.75)
    for x,y,h in((64,3,13),(-64,-2,13)): tower(A,x,y,4.2,h,-2,S,LE,n=20)
    kul(A,-120,170,-3,1.3,4); kul(A,70,190,-3,1.1,2); kul(A,150,-60,-4,1.,2); city(A,r0=190,r1=260,n=80)
    run('env30',A,seabed(15.4),29,LMP,FI,So,rad=(15.4,900,200,110),grass=(0,1))
if __name__=='__main__': globals()['e'+sys.argv[1]]()
