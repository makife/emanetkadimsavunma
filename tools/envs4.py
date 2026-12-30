# 31. mekân: Eski Mezarlık (hazire): kavuklu şahideler, serviler, açık türbe, ay ışığı
from envs3 import *
def servi_(So,A,x,y,h,seed=0,g=(8,6)): rod(A,(x,y,-.3),(x,y,h*.2),.13,WO,6); [blob(So,(x,y,h*q),r*h*.088,LF,seed=seed+i,rough=.24,seg=g,uvs=1.5,sz=2.5) for i,(q,r) in enumerate(((.26,.90),(.46,1.0),(.66,.78),(.84,.46)))]
def sahide(A,x,y,a,h,k,z=0.,lx=0.,ly=0.,m=MA,sc=1.,uz=0):   # k: 0 kavuk, 1 fes, 2 hanım taşı, 3 horasanî, 4 kallâvi
    at=at_(a,x,y); F=lambda u,v,d:at(u*sc+lx*v,-d*sc+ly*v,z+v); t=rnd.uniform(.35,.8)
    if k==2:   # sivri dilimli tepe
        w=.27; P=[(-w*.80,-.4),(w*.80,-.4),(w,h*.80),(w*1.12,h*.84),(w*.98,h*.90),(w*.62,h*.94),(w*.40,h*1.02),(.05,h*1.12),(0,h*1.16)]; P+= [(-p,q) for p,q in P[2:-1]][::-1]
        prism(A,Polygon(P).buffer(0),F,.095,-.095,.025,m,lambda u,v:(u*.8+t,v*.8),tint=t,dirt=.5); prism(A,box(-w*.72,h*.16,w*.72,h*.76),F,.115,.06,.012,RE,lambda u,v:(u*1.5+t,v*1.1),tint=.6); lathe(A,[(0,-.02),(.10,-.015),(.12,.0),(.10,.02),(0,.035)],F(0,h*.93,.10),m,10,np.stack([np.array(at(1,0,0))-np.array(at(0,0,0)),np.array([0,0,1.]),-(np.array(at(0,1,0))-np.array(at(0,0,0)))],1),1,t); return
    w=.19; P=[(-w*.82,-.4),(w*.82,-.4),(w*1.12,h*.90),(w*1.05,h*.955),(w*.55,h*.985),(.085,h),(-.085,h),(-w*.55,h*.985),(-w*1.05,h*.955),(-w*1.12,h*.90)]
    prism(A,Polygon(P),F,.11,-.11,.028,m,lambda u,v:(u*.8+t,v*.8),tint=t,dirt=.5); uz or prism(A,box(-w*.80,h*.14,w*.80,h*.84),F,.128,.06,.012,RE,lambda u,v:(u*1.6+t,v*1.1),tint=.55)
    c=F(0,h,0); s=sc*rnd.uniform(.95,1.1); lathe(A,[(.085*s,-.04),(.075*s,.05)],c,m,12,tint=t); c=(c[0],c[1],c[2]+.04)
    T={0:[(.07,0),(.17,.02),(.235,.08),(.25,.15),(.22,.22),(.165,.255),(.15,.30),(.155,.40),(.12,.45),(0,.465)],1:[(.10,0),(.135,.01),(.14,.05),(.125,.20),(.115,.235),(0,.245)],3:[(.08,0),(.18,.02),(.20,.09),(.175,.15),(.15,.20),(.13,.38),(.07,.52),(0,.56)],4:[(.07,0),(.15,.02),(.18,.07),(.20,.13),(.17,.18),(.19,.32),(.265,.50),(.25,.60),(.14,.64),(0,.65)]}[k]
    lathe(A,[(r*s,q*s) for r,q in T],c,m,8 if uz else 14,tint=t,uvs=1.2)
    if k in(0,3,4) and not uz: b=.15 if k==0 else .09; R0=.235 if k==0 else .19; M=np.array(Euler((.16,.10,rnd.random()*3)).to_matrix()); lathe(A,[(R0*s-.03,-.055*s),(R0*s+.018,-.02*s),(R0*s+.018,.02*s),(R0*s-.03,.055*s)],(c[0],c[1],c[2]+b*s),m,14,M,tint=t)
    if k==1: rod(A,(c[0],c[1],c[2]+.24*s),(c[0]+.12*s,c[1]-.06,c[2]+.10*s),.016,m,5,tint=t)
def mezar(A,So,x,y,a,k,h,tip,z=0.,FI=None,LMP=None):   # başucu, ayakucu ve çevresi
    at=at_(a,x,y); lx,ly=rnd.gauss(0,.05),rnd.gauss(0,.05); sahide(A,*at(0,1.0,0)[:2],a,h,k,z,lx,ly)
    if tip!=3: sahide(A,*at(0,-1.02,0)[:2],a+pi,h*.60,2,z,rnd.gauss(0,.06),rnd.gauss(0,.05),sc=.72)
    if tip==0:
        for s in(-1,1): bx(A,at(s*.46,0,z+.08),(.14,1.86,.34),MA,-a,rnd.gauss(0,.02),bev=.03,tint=.45)
        for s in(-1,1): bx(A,at(0,s*.88,z+.07),(.80,.13,.32),MA,-a,bev=.03,tint=.45)
        lathe(A,[(0,.24),(.30,.20),(.40,.08)],at(0,0,z),DI,10,tint=.4)
    if tip==1:   # lahit
        bx(A,at(0,0,z+.10),(1.12,2.0,.30),MA,-a,bev=.04,tint=.5); bx(A,at(0,0,z+.44),(.80,1.66,.42),RE,-a,bev=.02,uvs=.9); bx(A,at(0,0,z+.70),(.94,1.80,.12),MA,-a,bev=.04,tint=.6); 
    if tip==2: lathe(A,[(.52,-.05),(.44,.10),(.25,.22),(0,.25)],at(0,.15,z),LW,12,fr_(a)@np.diag([1,1,1.]) if 0 else None,tint=.5); lathe(A,[(.50,-.05),(.42,.09),(.25,.19),(0,.22)],at(0,-.42,z),LW,12,tint=.5)
    if FI is not None: p=at(.30,.62,z); lathe(So,[(0,0),(.05,0),(.05,.13),(.02,.14),(0,.14)],p,LM,8); FI.append((p[0],p[1],z+.15,.15)); LMP.append((p[0],p[1]-.1,z+.45,34))
def karga(A,p,a):
    x,y,z=p; M=X3((cos(a),-sin(a),0),np.cross((sin(a)*.94,cos(a)*.94,.34),(cos(a),-sin(a),0)),(sin(a)*.94,cos(a)*.94,.34)); lathe(A,[(0,-.24),(.035,-.22),(.04,-.12),(.085,-.03),(.09,.05),(.06,.12),(.062,.16),(.05,.21),(.015,.235),(.006,.30),(0,.31)],(x,y,z+.13),LE,9,M,1,.0); [rod(A,(x+s*.03,y,z+.08),(x+s*.03,y,z-.01),.008,LE,4) for s in(-1,1)]
def kuru(A,p,d,L,r,n,T):   # kurumuş ağaç dalı
    p=np.array(p,float); d=np.array(d,float); d/=np.linalg.norm(d); q=p+d*L*.5+np.array([rnd.gauss(0,.06),rnd.gauss(0,.06),0])*L; e=q+(d+np.array([rnd.gauss(0,.22),rnd.gauss(0,.22),rnd.gauss(0,.08)]))*L*.5; rod(A,p,q,r,WO,8 if r>.1 else 4,r2=r*.8,tint=.1); rod(A,q,e,r*.8,WO,8 if r>.1 else 4,r2=r*.55,tint=.1); T.append(e)
    if n: [kuru(A,e if i else q,d*.75+np.array([sin(b),cos(b),rnd.uniform(-.05,.5)])*.85,L*rnd.uniform(.6,.8),r*.52,n-1,T) for i,b in enumerate(rnd.random()*6.28+k*2.1 for k in range(3))]
def e31():
    A,So,FI,LMP,LV=start(231); gz=ground(A,LW,17.6,.10,-.05,.42,.85,f=.35); G=[.70,-.70,1.45,-1.45,2.25,-2.25]
    pave(A,[2.75,3.7,4.7,5.5],(S,),.10,d=.0,jit=.012,dirt=.6)
    for g in G+[pi]:   # taş patikalar
        for k in range(9):
            r=5.9+k*.92; [bx(A,(*fl(g+q*.42/r,r+rnd.gauss(0,.08)),-.03),(rnd.uniform(.66,.86),rnd.uniform(.62,.82),.11),S,-g+rnd.gauss(0,.12),rnd.gauss(0,.02),bev=.04,tint=rnd.uniform(.2,.6),dirt=.4) for q in(-1,1) if rnd.random()>.12]
    # açık türbe: sekiz sütun, kemerler, kurşun kubbe; içinde kandilli sanduka
    ngon(A,2.7,-.1,.16,S); ngon(A,2.35,.16,.32,MA)
    for i in range(8):
        a=(i+.5)*pi/4; x,y=fl(a,2.0); column(A,x,y,.32,2.75,.115,MA)
        aa=(i+1)*pi/4; hw=2.0*sin(pi/8); ap=2.0*cos(pi/8); X=np.array([cos(aa),-sin(aa)]); Y=np.array([sin(aa),cos(aa)]); f=lambda u,v,d:(X[0]*u+Y[0]*(ap+d),X[1]*u+Y[1]*(ap+d),v)
        prism(A,box(-hw,3.05,hw,4.15).difference(Polygon(arch_curve(hw-.14,3.05)).buffer(0)),f,.15,-.15,.02,MA,lambda u,v:(u*.4,v*.4)); [prism(A,p,f,.18,-.18,.015,(RE,MA)[k%2]) for k,p in enumerate(voussoirs(hw-.14,3.05,.15,5))]; prism(A,box(-hw-.10,4.15,hw+.10,4.33),f,.28,-.2,.03,MA)
        rod(A,(*fl(a,2.0),3.02),(*fl(a+pi/4,2.0),3.02),.02,GO,5)
    lathe(A,[(2.12,4.33),(2.05,4.45),(1.95,4.62)]+[(1.95*cos(t),4.62+1.55*sin(t)) for t in np.linspace(.08,1.5,9)],(0,0,0),LE,24,uvs=.6); alem(A,(0,0,6.15),1.5); lathe(A,[(1.92*cos(t),4.55+1.45*sin(t)) for t in np.linspace(1.5,.02,8)],(0,0,0),PL,20,uvs=.4)
    bx(A,(0,0,.44),(1.25,2.3,.24),MA,0,bev=.04); bx(A,(0,0,.86),(.86,1.9,.62),RE,0,bev=.03,uvs=.8); bx(A,(0,0,1.21),(1.02,2.06,.12),MA,0,bev=.04)
    grid(So,[[(x,y,1.275-.0*abs(x)) if abs(x)<.52 else (x*1.0,y,1.275-(abs(x)-.52)*3.) for x in(-.70,-.62,-.52,-.2,.2,.52,.62,.70)] for y in np.linspace(-.7,.7,7)],lambda i,j:(j*.16,i*.2),TE,[[(.7,0,0,1)]*8]*7)
    lathe(A,[(0,1.28),(.20,1.28),(.22,1.33),(.08,1.40),(.05,1.52),(.18,1.60),(.21,1.64)],(0,0,0),GO,14); lathe(So,[(.17,1.64),(.215,1.76),(.20,1.98),(.13,2.12),(.05,2.17)],(0,0,0),LM,10); [rod(A,(.215*sin(i*pi/4),.215*cos(i*pi/4),1.62),(.15*sin(i*pi/4),.15*cos(i*pi/4),2.12),.012,GO,4) for i in range(8)]; lathe(A,[(.17,2.11),(.19,2.14),(.10,2.24),(.03,2.32),(0,2.33)],(0,0,0),GO,12)
    FI.append((0,0,1.70,.5)); LMP+=[(0,0,2.75,330),(0,-2.9,1.5,150),(0,2.9,1.5,70)]
    for i in range(8): x,y=fl((i+.5)*pi/4,1.62); hang(So,(x,y,2.75),3.25,.55)
    # mezarlar: hepsi aynı yöne bakar, yollar ve başlangıç açıklığı boş kalır
    yol=lambda a,r:min(abs(((a-g)+pi)%(2*pi)-pi)*r for g in G+[pi])
    n=0; a0=.16; ca,sa=cos(a0),sin(a0)
    for i in range(-6,7):
        for j in range(-5,6):
            u=i*1.9+(j%2)*.9+rnd.gauss(0,.14); v=j*2.75+rnd.gauss(0,.18); x,y=u*ca+v*sa,-u*sa+v*ca; r=math.hypot(x,y); a=math.atan2(x,y)
            if r<6.9 or r>12.5 or yol(a,r)<1.55 or y<-6 and abs(x)<3.2: continue
            if min(math.hypot(*(np.array(fl(a,r+q))*0+np.array([x+sa*q,y+ca*q]))) for q in(-1.1,1.1))<6.2: continue
            if max(math.hypot(x+sa*q,y+ca*q) for q in(-1.1,1.1))>13.1 or rnd.random()<.04: continue
            mezar(A,So,x,y,a0+rnd.gauss(0,.05),rnd.choice([0,0,1,2,2,3,4]),rnd.uniform(1.15,1.62),(0,1,0,2,0,2)[n%6],gz(x,y),*((FI,LMP) if n%3==0 else ())); n+=1
    print('mezar',n)
    for q in range(30):   # çıplak toprak yamaları: çimen halı gibi durmasın
        a=q*2.4+rnd.gauss(0,.2); r=5.9+6.6*((q*.618)%1); x0,y0=fl(a,r); w=rnd.uniform(.7,1.7); rr=lambda j:w*(1+.55*fbm(sin(j/18*2*pi)*1.3+q*3,cos(j/18*2*pi)*1.3,2)); grid(A,[[(x0+sin(j/18*2*pi)*rr(j)*k,y0+cos(j/18*2*pi)*rr(j)*k,gz(x0+sin(j/18*2*pi)*rr(j)*k,y0+cos(j/18*2*pi)*rr(j)*k)+z) for j in range(18)] for k,z in((.02,.030),(.4,.028),(.75,.018),(1.0,-.03))],lambda i,j:((x0+sin(j/18*2*pi)*rr(j%18)*(.02,.4,.75,1)[i])*.6,(y0+cos(j/18*2*pi)*rr(j%18)*(.02,.4,.75,1)[i])*.6),DI,[[(.5,0,.2,1)]*18]*4,closeu=True)
    for a,r in((.32,6.6),(-.34,6.7),(1.08,6.5),(-1.06,6.4),(1.86,6.6),(-1.88,6.5)): x,y=fl(a,r); sahide(A,x,y,a0,rnd.uniform(1.25,1.55),rnd.choice([0,4,3]),gz(x,y),rnd.gauss(0,.07),rnd.gauss(0,.06),sc=1.12)
    # çevre duvarı: demir parmaklıklı hazire pencereleri, kapı ayakları
    R=13.75; W=cyl(R); wn=[a for a in((i+.5)/24*2*pi-pi for i in range(24)) if min(abs(((a-g)+pi)%(2*pi)-pi) for g in G)*R>2.9]; ops=unary_union([box(g*R-1.55,-1,g*R+1.55,9) for g in G]+[affinity.translate(arch_poly(.62,1.35,base=.75),a*R,0) for a in wn]); ringwall(A,R,.65,2.35,ops,S,course=(.28,.40),width=(.5,1.0),jit=.02,bev=.03,dirt=.8)
    for i in range(72):
        u=((i+.5)/72*2*pi-pi)*R
        if min(abs(u-g*R) for g in G)>1.9: prism(A,box(u-.60,2.35,u+.60,2.52),W,.10,-.75,.04,MA,tint=.4)
    for a in wn:
        for q in(-.42,-.14,.14,.42): p=W(a*R+q,.75,-.32); rod(A,p,(p[0],p[1],1.98),.022,LE,5)
        for z in(1.05,1.45): p=W(a*R-.62,z,-.32); q=W(a*R+.62,z,-.32); rod(A,p,q,.020,LE,5)
        for p in voussoirs(.62,1.35,.17,5): prism(A,affinity.translate(Polygon(p),a*R,0),W,.05,-.70,.02,MA)
    for g in G:
        for s in(-1,1): p=W(g*R+s*1.75,0,-.32); bx(A,(p[0],p[1],1.35),(.62,.75,2.9),S,-g,bev=.05,tint=.4,dirt=.4); bx(A,(p[0],p[1],2.86),(.78,.92,.16),MA,-g,bev=.04); lathe(A,[(.16,0),(.10,.08),(.22,.24),(.23,.38),(.12,.54),(.03,.66),(0,.67)],(p[0],p[1],2.93),MA,14)
        x,y=fl(g+.21,11.9); post(A,x,y,FI,LMP,1.9,105)
    for a in(.0,pi-.34,pi+.34): x,y=fl(a,12.7 if a==0 else 11.6); post(A,x,y,FI,LMP,1.9,100)
    # serviler ve kuru ağaç
    for i in range(24):
        a=(i+.5)/24*2*pi+rnd.gauss(0,.05); r=rnd.uniform(15.2,17.2)
        if min(abs(((a-g)+pi)%(2*pi)-pi) for g in G)*r<1.9: r+=6
        x,y=fl(a,r); servi_(So,A,x,y,rnd.uniform(7.5,12.5),i,(10,7))
    for a,r in((.36,12.2),(-1.02,12.3),(1.84,12.2),(-1.86,12.3),(2.72,12.4),(-2.72,12.4)): x,y=fl(a,r); servi(So,A,x,y,rnd.uniform(6.5,9),int(r*50+a*9))
    T=[]; x,y=fl(-.36,11.4); kuru(A,(x,y,-.3),(.12,-.1,1),2.6,.27,4,T); [karga(A,tuple(T[k]+np.array([0,0,.02])),rnd.random()*6) for k in range(2,len(T),23)]
    karga(A,(*fl(.4,2.05),4.36),2.8); karga(A,(*W((1.45+.17)*R,0,-.3)[:2],2.54),.5)
    # sekizgen büyük türbe, arkada cami ve tepeye yayılan mezarlık
    tower(A,0,19.6,3.5,5.4,-.4,S,LE,n=8); lathe(A,[(3.5,4.4),(3.75,4.5),(3.75,4.75),(3.5,4.8)],(0,19.6,0),MA,8)
    for i in range(8):
        a=pi+i*pi/4+pi/8; at=at_(a,0,19.6); q=3.5*cos(pi/8)
        if cos(a)>.5: continue
        w=.55 if abs(((a-pi)+pi)%(2*pi)-pi)<.5 else .48; prism(A,arch_poly(w,2.0,base=.9),lambda u,v,d:at(u,q+d,v),.06,-.05,.02,LM,lambda u,v:(u*.6,v*.6),tint=.35); [prism(A,p,lambda u,v,d:at(u,q+d,v),.14,-.05,.02,(RE,MA)[k%2]) for k,p in enumerate(voussoirs(w,2.0,.2,7))]; LMP.append(at(0,q+.8,1.7)+(60,))
    def yer(x,y): r=math.hypot(x,y); s=min(1,max(0,(r-18)/45)); return -.08+gz(x,y)*(r<18)+s*(4.5*fbm(x*.018,y*.018,3)+3.2*(y>0)*min(1,y/60))
    m=0
    for i in range(400):
        a=rnd.random()*6.28; r=rnd.uniform(15.6,38); x,y=fl(a,r)
        if min(abs(((a-g)+pi)%(2*pi)-pi) for g in G)*r<1.4 or math.hypot(x,y-19.6)<4.6 or abs(x)<2 and y<0: continue
        sahide(A,x,y,a0+rnd.gauss(0,.12),rnd.uniform(1.3,2.0),rnd.choice([0,1,2,3,4]),yer(x,y),rnd.gauss(0,.09),rnd.gauss(0,.08),MA if m%4 else S,uz=1); m+=1
        if m>86: break
    for i in range(30):
        a=rnd.random()*6.28; r=rnd.uniform(24,62); x,y=fl(a,r)
        if math.hypot(x,y-19.6)>6: servi_(So,A,x,y,rnd.uniform(8,14),i+90,(7,5)); 
    kul(A,-62,120,2,1.25,4); kul(A,120,150,0,1.,2); city(A,r0=170,r1=240,n=70)
    def th(x,y): r=math.hypot(x,y); return yer(x,y)+min(1,max(0,(r-150)/200))*22*max(0,.45+fbm(x*.006,y*.006,3))
    run('env31',A,th,30,LMP,FI,So,rad=(16.9,900,220,120),grass=(9000,-.12))
if __name__=='__main__': globals()['e'+sys.argv[1]]()
