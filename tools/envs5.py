# 32-36. mekânlar: Divriği taçkapısı, çinili medrese, Mevlevî semahanesi, İshak Paşa Sarayı, Safranbolu çarşısı
from envs4 import *
from zengin import *
N3=np.array
_prism=prism
def prism(A,poly,*k,**q):   # delikli çokgen: delikler düşey kesimlerle çentiğe çevrilir
    for p in polys(poly) if hasattr(poly,'geom_type') else [poly]:
        if not getattr(p,'interiors',None): _prism(A,p,*k,**q); continue
        xs=sorted({round((h.bounds[0]+h.bounds[2])/2,3) for h in p.interiors}); x0,y0,x1,y1=p.bounds; E=[x0-1]+xs+[x1+1]; q.setdefault('tint',rnd.uniform(.3,.9))
        for a_,b_ in zip(E,E[1:]): [_prism(A,g,*k,**q) for g in polys(p.intersection(box(a_,y0-1,b_,y1+1))) if g.area>1e-3]
_rod=rod
def rod(A,p,q,r,mat,seg=8,uvs=1.,tint=.6,r2=None):   # ince çubuk ucuz boru olur
    if r>=.036: return _rod(A,p,q,r,mat,seg,uvs,tint,r2)
    p,q=np.array(p,float),np.array(q,float); d=q-p; L=np.linalg.norm(d); d/=max(L,1e-6); x=np.cross(d,[.3,.2,1.]); x/=np.linalg.norm(x); y=np.cross(d,x); n=3 if r<.013 else 4 if r<.024 else 5; w=r2 or r
    grid(A,[[tuple(c+(x*cos(t)+y*sin(t))*k) for t in np.arange(n)/n*2*pi] for c,k in((p,r),(q,w))],lambda i,j:(j/n*2*pi*r*uvs,i*L*uvs),mat,[[(tint,0,0,1)]*n]*2,closeu=True)
def gn(A,P,uv,m,cols,yon,closeu=False):   # ızgara; yüzü yon tarafına bakar
    i,j=len(P)//2,max(0,len(P[0])//3); i=min(i,len(P)-2); a,b,c=N3(P[i][j]),N3(P[i][j+1]),N3(P[i+1][j+1]); grid(A,P,uv,m,cols,closeu,np.cross(b-a,c-b)@N3(yon)<0)
def yonu(F,u,v): return N3(F(u,v,1.))-N3(F(u,v,0.))
def Y(a,x,y):   # yerel çerçeve: at(u,r,z), b(u,r,z, en,derin,yük, malzeme)
    at=at_(a,x,y); return at,lambda A,u,r,z,w,d,h,m,**k:bx(A,at(u,r,z),(w,d,h),m,-a+k.pop('rot',0),k.pop('tilt',0.),**k)
def gul(A,F,u,v,r,d,m=S,n=8,kat=3,uvs=.6,ton=.8):   # kabartma çiçek kursu: kat kat yapraklar
    nt=72 if r>.6 else 48 if r>.3 else 32 if r>.18 else 24; Q=np.linspace(.02,1,(6 if r>.5 else 4 if r>.18 else 3)*kat+1); T=np.arange(nt)/nt*2*pi
    def h(q,t): k=min(kat-1,int(q*kat)); f=q*kat-k; p=abs(cos(n*t/2+(pi/2)*(k%2)))**.6; return d*((1-.24*k)*(1-.55*(1-f)**2)*(.45+.55*p)-.30*(f>.93)) if q<.995 else -.02
    gn(A,[[F(u+r*q*(.90+.10*abs(cos(n*t/2+(pi/2)*((kat-1)%2))))*sin(t),v+r*q*(.90+.10*abs(cos(n*t/2+(pi/2)*((kat-1)%2))))*cos(t),h(q,t)) for t in T] for q in Q],lambda i,j:(u+.5*i/len(Q)*r*sin(j/nt*2*pi)*2*uvs,v+.5*i/len(Q)*r*cos(j/nt*2*pi)*2*uvs),m,[[(ton,.25*abs(cos(n*t/2)),.35*(1-abs(cos(n*t/2))),1) for t in T] for q in Q],yonu(F,u,v),True)
    lathe(A,[(r*.10,0),(r*.10,d*.5),(r*.06,d*.75),(0,d*.8)],F(u,v,d*.55),m,10,np.stack([N3(F(u+1,v,0))-N3(F(u,v,0)),np.cross(yonu(F,u,v),N3(F(u+1,v,0))-N3(F(u,v,0))),yonu(F,u,v)],1),1.,ton)
def yapr(A,F,u,v,ang,L,w,d,m=S,kiv=.25,dis=5):   # kabarık palmet yaprağı: orta damar, dişli kenar, kıvrık uç
    X=np.linspace(-1,1,9 if L>.55 else 7 if L>.4 else 5); R=np.linspace(0,1,13 if L>.55 else 9 if L>.4 else 6); c,s=cos(ang),sin(ang)
    def p(t,x): q=w*sin(pi*min(1,t*.93+.07)**.8)**.7*(1+.14*sin(t*dis*2*pi)); a=x*q; b=L*t; a+=kiv*L*t*t; h=d*(1-abs(x)**2.2)*(.35+.65*sin(pi*min(1,.12+t*.85)))*(1+.30*(abs(x)<.13))+.12*d*cos(t*dis*4*pi)*(abs(x)>.2)*(1-abs(x)); return F(u+a*c+b*s,v-a*s+b*c,h if abs(x)<.99 else -.02)
    gn(A,[[p(t,x) for x in X] for t in R],lambda i,j:(X[j]*w*.7+u,R[i]*L*.7+v),m,[[(.75,.3*(abs(x)<.2),.3*(abs(x)>.6),1) for x in X] for t in R],yonu(F,u,v))
def yildizbant(A,F,u0,v0,u1,v1,w,d,m,m2): prism(A,box(u0,v0,u1,v1),F,d,-.05,.02,m,lambda u,v:(u*w,v*w)); cerceve(A,F,u0,v0,u1,v1,.05,d+.05,-.05,m2)
def konsol_lamba(A,So,at,u,r,z,LMP,FI,e=110,k=.8):   # duvar kandili
    rod(A,at(u,r,z+.3),at(u,r-.42,z+.38),.022,LE,6); hang(So,at(u,r-.42,z),z+.38,k); LMP.append(at(u,r-.6,z)+(e,)); FI.append(at(u,r-.42,z)+(.12,))
def duvar(A,R,H,G,gw,gh,m=S,TH=.9,extra=(),**k):   # kapı boşluklu çevre duvarı
    ops=[box(g*R-gw,-1,g*R+gw,gh) if not k.get('kemer',True) else arcop(R,g,gw,gh*.62) for g in G]; k.pop('kemer',None); ringwall(A,R,TH,H,unary_union(ops+list(extra)),m,**k)
def ayri(a,G): return min(abs(((a-g)+pi)%(2*pi)-pi) for g in G)
def dag(y0,amp,f=.006,r0=40,r1=260,yon=None):
    def th(x,y):
        r=math.hypot(x,y); s=min(1,max(0,(r-r0)/(r1-r0))); q=1 if yon is None else .25+.75*max(0,cos(math.atan2(x,y)-yon)); return y0*min(1,max(0,(r-17)/20))+s*s*(3-2*s)*amp*q*max(0,.55+1.1*fbm(x*f,y*f,3))-.1
    return th

def e32():   # DİVRİĞİ ULU CAMİİ
    A,So,FI,LMP,LV=start(232); ground(A,S,16.4,z=-.07,dirt=.5); pave(A,[2.9,3.9,4.9,6.0,7.2,8.4,9.7,11.1,12.5,14.2,16.2],(S,RE,S,S),.0,dirt=.3,jit=.006); bordur(A,5.95,6.2,70,(MA,BZ))
    G=[.80,-.80,1.55,-1.55,2.35,-2.35]
    # hayat ağacı: sekizgen taş kaide, altın gövde ve yapraklar, tepede çift başlı kartal yerine ay
    ngon(A,2.7,-.1,.18,S); ngon(A,2.2,.18,.38,RE); ngon(A,1.5,.38,.80,MA)
    for i in range(8):
        a=i*pi/4; at=at_(a); F=lambda u,v,d:at(u,1.5*cos(pi/8)+d,v); yapr(A,F,0,.42,0,.34,.13,.06,GO,0)
    lathe(A,[(.62,.80),(.50,.92),(.30,1.05),(.24,1.3),(.20,1.9),(.17,2.5),(.10,3.1),(0,3.3)],(0,0,0),GO,18,flute=0)
    for i in range(7):
        t=i*.9; [rod(A,(.22*sin(t+q*.5)*(1-q*.08),.22*cos(t+q*.5)*(1-q*.08),.95+q*.3),(.22*sin(t+q*.5+.5)*(1-q*.08-.08),.22*cos(t+q*.5+.5)*(1-q*.08-.08),1.25+q*.3),.045-.005*q,GO,6) for q in range(6)]
    for k,(z,n,L) in enumerate(((1.75,7,1.15),(2.25,7,1.05),(2.72,6,.85),(3.08,5,.6))):
        for i in range(n):
            a=i/n*2*pi+k*.45; at=at_(a); P=[at(0,.12+L*q,z+.62*L*sin(q*2.1)) for q in np.linspace(0,1,7)]; [rod(A,p,q,.05-.006*j,GO,6,r2=.044-.006*j) for j,(p,q) in enumerate(zip(P,P[1:]))]
            for j,(q,s) in enumerate(((.45,-1),(.62,1),(.80,-1),(.95,1),(1.,0))):
                c=at(0,.12+L*q,z+.62*L*sin(q*2.1)); G_=lambda u,v,d,c=c,at=at:tuple(N3(c)+N3(at(u,v*.35-d*.8,v*.94+d*.3))-N3(at(0,0,0))); yapr(A,G_,0,0,s*.9,.34,.10,.05,GO,.1,3); G2=lambda u,v,d,g=G_:g(-u,v,-d-.01); yapr(A,G2,0,0,-s*.9,.34,.10,.05,GO,-.1,3)
            c=at(0,.12+L*1.02,z+.62*L*sin(2.15)-.16); lathe(So,[(0,-.10),(.07,-.06),(.085,.02),(.04,.10),(0,.12)],c,LM,10)
            if i%2==0: LMP.append((c[0]*1.15,c[1]*1.15,c[2],34)); FI.append((*c,.10))
    alem(A,(0,0,3.25),1.5); LMP+=[(0,-2.3,2.0,180),(0,2.3,2.0,110)]
    # kuzey taçkapısı: iri, yüksek kabartma
    at=at_(0,0,14.9); F=lambda u,v,d:at(u,-d,v); W_=4.1; H=9.6; ac=arch_poly(1.45,2.5,base=-.3)
    for k,(w,h,dd) in enumerate(((W_,H,.55),(3.25,8.5,.28),(2.55,7.3,.0))):
        dis=box(-w,-.1,w,h) if k==0 else arch_poly(w,h-w*1.35,ratio=.6,base=-.1); ic=arch_poly((3.25,2.55,1.45)[k],(8.5,7.3,4.0)[k]-(3.25,2.55,1.45)[k]*1.35,ratio=.6,base=-.3); z=0
        sh=dis.difference(ic)
        while z<h: hh=min(rnd.uniform(.5,.65),h-z); o=rnd.uniform(-.3,.3); [prism(A,q,F,dd+rnd.gauss(0,.006),dd-.9,.03,S,dirt=max(0,1-z/2)*.4) for p in(box(-9,z,o,z+hh),box(o,z,9,z+hh)) for q in polys(sh.intersection(p))]; z+=hh
        for s in(-1,1):   # kavsara kenarında burma kaval silme
            C=[(x,v) for x,v in arch_curve((3.25,2.55,1.45)[k]+.10,(8.5,7.3,4.0)[k]-(3.25,2.55,1.45)[k]*1.35)]; C=[c for c in C if c[0]*s>=-.01]; C=(C if s>0 else C[::-1]); C=[(s*((3.25,2.55,1.45)[k]+.10),q) for q in np.linspace(.0,C[0][1],9)[:-1]]+C; [rod(A,F(*p,dd+.03),F(*q,dd+.03),.085,MA,8) for p,q in zip(C,C[1:])]
    B=lambda d0:(lambda u,v,d:F(u,v,d0+d))
    for s in(-1,1):   # dev yapraklar ve kurslar: Divriği'nin taştan taşan bitkileri
        f=B(.55); gul(A,f,s*3.68,1.35,.40,.20,S,8); gul(A,f,s*3.68,3.4,.42,.26,S,10); gul(A,f,s*3.68,5.5,.42,.24,S,8); gul(A,f,s*3.68,7.6,.40,.20,S,12)
        for v in(.55,2.3,4.4,6.5,8.45): yapr(A,f,s*3.68,v-.25,0,.62,.24,.20,S,0,4); yapr(A,f,s*3.62,v-.2,-s*.75,.48,.16,.16,S,s*.2,3); yapr(A,f,s*3.74,v-.2,s*.75,.48,.16,.16,S,-s*.2,3)
        f=B(.28); [ (gul(A,f,s*2.92,v,.27,.20,S,6,2),yapr(A,f,s*2.92,v+.25,0,.55,.20,.20,S,0,3)) for v in(.6,1.75,2.9,4.0)]
        f=B(0.); [(yapr(A,f,s*2.0,v,s*.35,.85,.30,.26,S,-s*.25,4),yapr(A,f,s*1.9,v+.1,-s*.6,.6,.20,.20,S,s*.2,3)) for v in(.3,1.35,2.4)]
    f=B(0.); gul(A,f,0,5.15,.72,.42,S,12,3); [yapr(A,f,.72*sin(t),5.15+.72*cos(t),t,.78,.28,.30,S,.12,4) for t in np.arange(-1.5,1.6,.5)]; [gul(A,f,s*1.55,4.5,.36,.28,S,8,2) for s in(-1,1)]
    f=B(.28); [gul(A,f,s*q,z_,.26,.20,S,8,2) for s in(-1,1) for q,z_ in((2.35,6.1),(1.5,7.35))]; gul(A,f,0,7.85,.34,.26,S,10)
    f=B(.55); yildizbant(A,f,-2.6,8.72,2.6,9.25,.66,.05,RE,MA); silme(A,f,-W_-.1,W_+.1,9.3,PRF,MA); [gul(A,f,u,9.0,.20,.12,MA,8,2) for u in(-2.1,-1.05,0,1.05,2.1)]
    for i in range(15): u=-W_+.28+i*(2*W_-.56)/14; prism(A,Polygon([(u-.24,9.6),(u+.24,9.6),(u+.24,9.9),(u+.13,10.1),(u,10.3),(u-.13,10.1),(u-.24,9.9)]),f,.06,-.4,.03,S)
    for s in(-1,1):   # bronz çakmalı ceviz kapı
        bxf=box(min(0,s*1.43),0,max(0,s*1.43),4.0).intersection(arch_poly(1.45,2.05,base=0)); prism(A,bxf,F,-.55,-.75,.02,WO,tint=.3); [gul(A,B(-.55),s*.72,v,.26,.05,GO,8,2) for v in(.7,1.5,2.3)]; [prism(A,box(s*.72-.6,v-.05,s*.72+.6,v+.05),F,-.51,-.6,.01,GO) for v in(.28,1.1,1.9)]
        konsol_lamba(A,So,at,s*2.95,-.35,5.1,LMP,FI,150,1.1)
    # çevre duvarı, yan kapılar, köşe kuleleri
    R=14.0; duvar(A,R,5.2,G+[0],1.75,3.4,S,extra=[box(-5.0,-1,5.0,9)],dirt=.5,course=(.5,.62))
    Wc=cyl(R)
    for g in G:
        x,y=fl(g,14.0); a2=at_(g,x,y); tackapi(A,lambda u,r,z,a2=a2:a2(u,r,z),1.5,3.1,5.9,1.05,S,RE,MA,None,FI,LMP); f=lambda u,v,d,a2=a2:a2(u,-d,v); [gul(A,f,s*1.85,4.15,.24,.14,S,8,2) for s in(-1,1)]; gul(A,f,0,3.95,.28,.20,S,10,2)
    for a in [i*pi/12 for i in range(-12,12)]:
        if ayri(a,G)<.24 or abs(a)<.42: continue
        F2=lambda u,v,d,a=a:Wc(a*R+u,v,d); nis(A,F2,0,.5,.72,1.9,RE,MA,3); gul(A,F2,0,3.95,.36,.20,S,8+2*(int(a*9)%3)); [yapr(A,F2,s*.55,3.7,s*.5,.5,.16,.12,S,-s*.2,3) for s in(-1,1)]
    for i in range(48):
        a=i/48*2*pi
        if abs(((a+pi)%(2*pi))-pi)>.36: F2=lambda u,v,d,a=a:Wc(((a+pi)%(2*pi)-pi)*R+u,v,d); silme(A,F2,-.93,.93,4.95,PRF,MA,n=4); prism(A,Polygon([(-.30,5.24),(.30,5.24),(.30,5.6),(0,5.95),(-.30,5.6)]),F2,.05,-.5,.03,S)
    for a in(.42,-.42): x,y=fl(a,16.4); vring(A,x,y,arc(-.5,8.2,1.5,1.42,9),S,20,.4); lathe(A,[(1.42,7.8),(1.7,8.1),(1.7,8.45),(1.5,8.5)],(x,y,0),MA,20); lathe(A,[(1.62,8.45),(.9,10.2),(.06,12.3),(0,12.3)],(x,y,0),S,20,uvs=.5); alem(A,(x,y,12.2),1.6)
    for s in(-1,1):   # taçkapıyı kulelere bağlayan perde duvarı
        z=0
        while z<6.9: hh=rnd.uniform(.5,.62); o=rnd.uniform(4.6,5.6); [prism(A,box(p0,z,p1,z+hh),lambda u,v,d,s=s:F(s*u,v,d-.35),rnd.gauss(0,.01),-.8,.03,S,dirt=.2) for p0,p1 in((3.6,o),(o,6.9))]; z+=hh
        f2=lambda u,v,d,s=s:F(s*u,v,d-.35); nis(A,f2,4.85,.5,.5,1.7,RE,MA,2); silme(A,F,min(s*4.1,s*6.6),max(s*4.1,s*6.6),z,[(d-.35,h) for d,h in PRF],MA)
    x,y=fl(0,24); kumbet(A,x,y,4.2,8.5,8,S,RE,S,None,pi/8,6.); 
    for a in(1.15,-1.15,1.95,-1.95,2.9,-2.9): x,y=fl(a,11.9); brazier(A,x,y,FI,LMP,1.05,.7,150); 
    for a in(1.15,-1.95,2.7,-2.75): moloz(A,a,12.9,4,.5,S,(.15,.4))
    for i in range(26): a=rnd.random()*6.28; r=rnd.uniform(22,70); x,y=fl(a,r); (servi_(So,A,x,y,rnd.uniform(6,10),i) if i%3 else bx(A,(x,y,1.2),(rnd.uniform(6,10),rnd.uniform(5,8),6),S,a,bev=.1)) if abs(x)>7 or y<0 else None
    run('env32',A,dag(-.3,70,.007,45,300),31,LMP,FI,So,rad=(16.0,900,220,120),grass=(2600,.1))

def e33():   # ÇİNİLİ MEDRESE
    A,So,FI,LMP,LV=start(233); ground(A,MA,15.5); pave(A,[2.9,3.8,4.7,5.7,6.9,8.0,9.2,10.4,11.6,12.8,15.2],(MA,MA,BZ,MA),dirt=.05,jit=.003)
    for i in range(16): slab(A,i*pi/8+.03,(i+1)*pi/8-.03,4.75,5.62,.035,MZ,lambda u,v:(u*.5,v*.5),bev=.008,sub=3,thk=.1)
    # yıldız havuzu: sekiz köşeli yıldız mermer çanak, firuze su, ortada lacivert küre
    st=lambda r:unary_union([affinity.rotate(box(-r,-r,r,r),q,origin=(0,0)) for q in(0,45)]); I=lambda u,v,d:(u,v,d)
    prism(A,st(2.05),I,.16,-.2,.04,MA); prism(A,st(1.85).difference(st(1.50)),I,.62,-.1,.05,MA); prism(A,st(1.55),I,.22,0,.01,MZ,lambda u,v:(u*.5,v*.5))
    for q in range(16):
        b=(q+.5)*pi/8
    P=[(x*.995,y*.995) for x,y in st(1.50).exterior.coords]; prism(A,Polygon(P),I,.50,.44,.002,IC,lambda u,v:(u*.35,v*.35),tint=.9)
    lathe(A,[(.55,.3),(.42,.55),(.20,.75),(.16,1.15),(.30,1.28),(.95,1.45),(1.02,1.58),(.92,1.58),(.25,1.44),(0,1.42)],(0,0,0),MA,24,uvs=.7); lathe(A,[(0,1.42),(.16,1.42),(.12,1.6),(.10,1.85),(.20,1.92),(0,1.95)],(0,0,0),GO,16)
    c=N3([0,0,2.38]); lathe(A,[(.46*cos(t),.46*sin(t)) for t in np.linspace(-1.5,1.5,15)],tuple(c),MZ,28,uvs=.75,tint=.8)
    for k in range(4):
        M=np.array(Euler((pi/2 if k<3 else 0,0,k*pi/3)).to_matrix()); lathe(A,[(.49,-.03),(.53,-.03),(.53,.03),(.49,.03)],tuple(c),GO,36,M)
    alem(A,(0,0,2.86),1.1)
    for i in range(8): a=i*pi/4; at=at_(a); [rod(So,at(0,1.0-.42*q*0+(.25*q),1.55-1.05*q*q),at(0,1.0+.25*(q+.2),1.55-1.05*(q+.2)**2),.016,IC,5) for q in np.arange(0,.99,.2)]
    LMP+=[(0,-2.2,2.4,260),(0,2.2,2.4,150)]
    def bay(k,a,at,R,rot):   # talebe hücresi: çini ayna, rahle, kitaplık
        F=lambda u,v,d:at(u,R+1.72-d,v); prism(A,box(-2.05,-.1,2.05,2.35),F,.03,-.05,.005,MZ,lambda u,v:(u*.5,v*.5)); silme(A,F,-2.05,2.05,2.36,PRF,MA); prism(A,box(-2.05,2.75,2.05,3.25),F,.03,-.05,.01,RE,lambda u,v:(u*.66,v*.66))
        bx(A,at(0,R+.95,.20),(3.9,1.4,.4),MA,rot,bev=.03); carpet(So,*at(0,R+.95,0)[:2],1.3,2.6,rot+pi/2,.42)
        if k%3==0: [cushion(So,*at(u,R+1.45,.42),.9,rot,TE) for u in(-1.3,-.5,.5,1.3)]; rahle(at,0,R+.8,.42,rot)
        elif k%3==1:
            bx(A,at(0,R+1.45,1.25),(3.0,.35,1.7),WO,rot,bev=.02,tint=.3); [[bx(A,at(-1.35+j*.24,R+1.36,.80+i*.55),(.20,.24,.40),BK,rot,bev=.01,uvs=1.) for j in range(12)] for i in range(3)]
        else: bx(A,at(0,R+1.3,.75),(1.5,.55,.65),WO,rot,bev=.03); lathe(A,[(0,0),(.25,0),(.1,.06),(.05,.3),(.05,.5),(0,.52)],at(-.4,R+1.3,1.08),GO,14); lathe(A,[(.26*cos(t),.26*sin(t)) for t in np.linspace(-1.5,1.5,9)],at(-.4,R+1.3,1.78),TI,16); [bx(A,at(.35,R+1.3,1.12+.07*j),(.42,.30,.065),BK,rot+j*.2,bev=.01) for j in range(4)]
    def rahle(at,u,r,z,rot):
        for s in(-1,1): x=N3(at(u,r,z)); bx(A,(x[0],x[1],z+.28),(.55,.05,.72),WO,rot,s*.5,bev=.01,tint=.3)
        for s in(-1,1): p=at(u+s*.14,r,z+.60); bx(A,p,(.27,.38,.035),CV,rot,bev=.008,uvs=1.5)
    H=hall(A,So,bay,mp=(MA,BZ),mv=(MA,BZ),pl=MZ,wall=S,cols=GO)
    salon(A,So,FI,LMP,MA,MZ,(BZ,MA),True,lam=MZ)
    for a in H['pa']: p=fl(a+pi/8,H['AP']); hang(So,(*p,4.2),H['SP']+H['aw']*1.2,1.5); LMP.append((*p,4.0,110)); FI.append((*p,4.1,.17)); q=fl(a,9.35); brazier(A,*q,FI,LMP,.95,.5,95)
    for a in(pi/2,-pi/2,pi,0): x,y=fl(a,10.1); at=at_(a,x,y); rahle(at,0,0,0,-a) if a!=pi else None
    LMP+=[(0,0,6.2,820),(0,0,9.2,520)]+[(*p,105) for p in H['bay']]
    run('env33',A,flat_th(),32,LMP,FI,So,spp=130,rad=(15,900,140,70),grass=(0,1))

def e34():   # MEVLEVÎ SEMAHANESİ
    A,So,FI,LMP,LV=start(234); ground(A,WO,15.5,uvs=.5,dirt=.1)
    for k,(r0,r1) in enumerate(((2.3,3.4),(3.4,4.5),(4.5,5.6),(5.6,6.7))):   # ışınsal sema parkesi
        n=int(2*pi*(r0+r1)/2/.34); [slab(A,i/n*2*pi,(i+1)/n*2*pi,r0,r1,.02+rnd.gauss(0,.0015),WO,lambda u,v,o=rnd.random()*9:(u*.9+o,v*.5),bev=.004,sub=1,thk=.1,tint=rnd.uniform(.15,1)) for i in range(n)]
    for r,w,m in((6.75,.16,GO),(6.95,.22,MA),(4.5,.05,BZ),(2.25,.12,GO)): bordur(A,r-w/2,r+w/2,80,(m,),.030)
    for i in range(18): slab(A,i/18*2*pi,(i+1)/18*2*pi,7.1,15.,.01,CP if i%2 else CP,lambda u,v:(u*.35,v*.30),bev=.004,sub=4,thk=.08)
    # Mesnevî kürsüsü: sedef kakma rahle, açık kitap, başucunda sikke ve ney
    ngon(A,2.05,-.1,.14,WO); ngon(A,1.65,.14,.30,RE); ngon(A,1.25,.30,.42,GO)
    for s in(-1,1):
        M=np.array(Euler((0,s*.55,0)).to_matrix()); f=lambda u,v,d,M=M:tuple(N3([0,0,1.25])+M@N3([d,u,v])); prism(A,box(-.55,-.95,.55,.78).difference(Polygon([(-.25,-1),(.25,-1),(0,-.55)])),f,.05,-.05,.015,WO,tint=.25); [gul(A,(lambda u,v,d,M=M,q=q:tuple(N3([0,0,1.25])+M@N3([q*(.05+d),u,v]))),0,.02,.30,.05,GO,8,2) for q in(-1,1)]
    for s in(-1,1):   # kabarık sayfalar
        gn(A,[[(s*(.02+.62*q),y,1.98+.16*sin(pi*min(1,q*1.05))**.7-.10*q+.35*q*.6) for q in np.linspace(0,1,9)] for y in np.linspace(-.48,.48,7)],lambda i,j:(j*.10,i*.14),CV,[[(.95,0,0,1)]*9]*7,(0,0,1)); bx(A,(s*.33,0,2.03),(.66,1.02,.03),TE,0,0,bev=.01) if 0 else None
        gn(A,[[(s*(.02+.64*q),y,1.94+.10*q) for q in np.linspace(0,1,4)] for y in(-.51,.51)],lambda i,j:(j*.2,i*.8),TE,[[(.6,0,0,1)]*4]*2,(0,0,-1))
        for i in range(9): bx(A,(s*(.12+.05*0+.25),-.36+i*.09,2.165+.0*i),(.40,.014,.006),BZ,0,bev=.001)
    LMP+=[(0,-1.8,2.6,330),(0,1.8,2.6,190)]
    for i in range(8):   # çevrede şamdanlar
        a=(i+.5)*pi/4; x,y=fl(a,1.75); lathe(A,[(0,0),(.17,0),(.15,.05),(.05,.12),(.035,.6),(.07,.66),(.03,.72),(.03,1.0),(.09,1.05),(.10,1.10),(0,1.08)],(x,y,.14),GO,14); lathe(So,[(0,0),(.035,0),(.032,.22),(0,.23)],(x,y,1.22),MA,8); FI.append((x,y,1.47,.11)); LMP.append((x*1.05,y*1.05,1.75,26))
    # iki katlı ahşap mahfil: sütunlar, kafesler, boyalı tavan kuşağı
    G=GT8; R1=10.0; n=24
    def th_(a): return at_(a)
    for i in range(n):
        a=(i+.5)/n*2*pi; x,y=fl(a,R1)
        for z0,h in((0,2.75),(3.15,2.35)): lathe(A,[(.17,0),(.17,.16),(.12,.24),(.105,.34)]+[(.10-.008*q,.34+(h-.95)*q) for q in(.33,.66,1)]+[(.13,h-.58),(.10,h-.52),(.16,h-.34),(.20,h-.12),(.20,h)],(x,y,z0),WO,16,uvs=.8,tint=.35); [lathe(A,[(.12,q-.025),(.145,q),(.12,q+.025)],(x,y,z0),GO,16) for q in(.34,h-.56)]
        a2=(i+1)/n*2*pi; hw=R1*sin(pi/n); ap=R1*cos(pi/n); at=at_(a2); f=lambda u,v,d:at(u,ap-d,v)
        for z0,z1 in((2.55,3.0),(5.3,5.7)): prism(A,box(-hw,z0-.5,hw,z1).difference(Polygon(arch_curve(hw-.14,z0-.45,ratio=.1)).buffer(0)),f,.07,-.07,.015,WO,lambda u,v:(v*.9,u*.9),tint=.5); prism(A,box(-hw,z1,hw,z1+.16),f,.14,-.14,.02,GO)
        prism(A,box(-hw+.16,3.02+.06,hw-.16,3.95),f,.02,-.02,.01,RE,lambda u,v:(u*.66,v*.66)); prism(A,box(-hw+.1,3.95,hw-.1,4.05),f,.07,-.07,.02,WO); gul(A,f,0,2.78,.15,.06,GO,8,2)
        for q in range(5): rod(A,f(-hw+.3+q*(2*hw-.6)/4,3.1,.05),f(-hw+.3+q*(2*hw-.6)/4,3.95,.05),.018,GO,5)
        if i%2==0: hang(So,at(0,ap+.9,2.15),2.95,.9); LMP.append(at(0,ap+.9,1.9)+(70,)); FI.append(at(0,ap+.9,2.1)+(.11,))
    # mahfil döşemesi ve tavan
    for r0,r1,z,m,up in((R1-.12,13.6,2.98,WO,-1),(R1-.12,13.6,3.1,WO,1)): gn(A,[[(*fl(j/96*2*pi,r),z) for j in range(96)] for r in np.linspace(r0,r1,6)],lambda i,j:(j/96*40,i*.35),m,[[(.5,0,.1,1)]*96]*6,(0,0,up),True)
    gn(A,[[(*fl(j/96*2*pi,r),5.85+z) for j in range(96)] for r,z in((R1-.2,.02),(11,.05),(12.4,.05),(13.7,0))],lambda i,j:(j/96*40,i*.6),WO,[[(.6,0,.1,1)]*96]*4,(0,0,-1),True)
    for i in range(48):   # tavan kirişleri
        a=i/48*2*pi; at=at_(a); rod(A,at(0,R1,5.80),at(0,13.6,5.80),.06,WO,4,tint=.2); rod(A,at(0,R1,2.94),at(0,13.6,2.94),.06,WO,4,tint=.2)
    # kubbe: kalem işi dilimler, altın çıtalar
    DR=R1-.1; z0=5.9; ngd=64; PR_=[(DR,z0),(DR,z0+1.5)]+[(DR*cos(t),z0+1.5+5.2*sin(t)) for t in np.linspace(.05,1.5,13)]; L=[0]; [L.append(L[-1]+math.dist(p,q)) for p,q in zip(PR_,PR_[1:])]; gn(A,[[(*fl(j/ngd*2*pi,r),z) for j in range(ngd)] for r,z in PR_],lambda i,j:(j/ngd*24,L[i]*.33),PL,[[(.75,0,.0,1)]*ngd]*len(PR_),(0,-1,-.1) if 0 else (-sin(ngd//3/ngd*2*pi),-cos(ngd//3/ngd*2*pi),0),True)
    for i in range(16):
        a=i*pi/8; P=[(*fl(a,r-.05),z-.02) for r,z in PR_[1:]]; [rod(A,p,q,.05,GO,5) for p,q in zip(P,P[1:])]
        a+=pi/16; at=at_(a); f=lambda u,v,d:at(u,DR*cos(pi/40)-d,v); prism(A,arch_poly(.52,.5,base=0),lambda u,v,d:f(u,v+z0+.25,d),.03,-.05,.01,VI,lambda u,v:(u*.5+.25,v*.5+.02),tint=.7); [prism(A,affinity.translate(Polygon(p),0,z0+.25),f,.09,-.05,.015,GO) for p in voussoirs(.52,.5,.10,5)]; gul(A,f,.98,z0+.75,.26,.07,GO,8,2)
    lathe(A,[(DR-.02,z0-.05),(DR-.16,z0),(DR-.22,z0+.1),(DR-.1,z0+.18)][::-1],(0,0,0),GO,64) ; lathe(A,[(DR-.02,z0+1.42),(DR-.14,z0+1.5),(DR-.02,z0+1.6)][::-1],(0,0,0),GO,64)
    gul(A,lambda u,v,d:(u,v,z0+6.62-d),0,0,1.5,.16,GO,16,4)
    avize(A,So,FI,LMP,5.3,z0+6.6,(3.0,1.8),(20,12))
    # dış duvar: alçı, çini etek, pencere, hat levhası
    R=13.6; duvar(A,R,5.9,G,1.7,3.0,S,1.0,dirt=.1); W=cyl(R)
    for g in G: [prism(A,affinity.translate(Polygon(p),g*R,0),W,.14,-1.1,.03,(MA,BZ)[k%2]) for k,p in enumerate(voussoirs(1.7,1.86,.34,9))]; x,y=fl(g,16.3); at=at_(g,x,y); prism(A,box(-2.4,-.2,2.4,5),lambda u,v,d:at(u,-d,v),0,-.3,.02,PL); [prism(A,box(14.3-R,-.2,17-R,4.2),lambda u,v,d,s=s:at_(g)(s*(2.0-d),R+u,v),0,-.3,.02,S) for s in(-1,1)]
    for i in range(32):
        a=(i+.5)*pi/16; 
        if ayri(a,G)<.16: continue
        f=lambda u,v,d,a=a:W(a*R+u,v,d); prism(A,box(-1.2,-.05,1.2,1.35),f,.05,-.05,.01,TI,lambda u,v:(u*.5,v*.5)); silme(A,f,-1.25,1.25,1.36,PRF[:6]+[(0,.22)],WO)
        if i%2: prism(A,arch_poly(.55,1.1,base=0),lambda u,v,d:f(u,v+1.75,d),.04,-.05,.01,VI,lambda u,v:(u*.45+.25,v*.30+.52)); [prism(A,affinity.translate(Polygon(p),0,1.75),f,.12,-.05,.02,WO) for p in voussoirs(.55,1.1,.13,5)]; LMP.append(W(a*R,2.4,1.0)+(40,))
        else: lathe(A,[(0,.05),(.44,.05),(.50,.09),(.56,.06),(.56,-.04)],f(0,2.15,.03),GO,32,fr_(a)@np.diag([1,1,1.]),1.); lathe(A,[(0,.075),(.43,.075)],f(0,2.15,.03),BZ,32,fr_(a)); gul(A,lambda u,v,d:f(u,v,d+.10),0,2.15,.34,.03,GO,5,2)
    # mutrıp: kudümler, neyler, postlar
    for i in range(12):
        a=(i+.5)*pi/6
        if ayri(a,G)<.22: continue
        x,y=fl(a,8.5); at,b=Y(a,x,y); blob(So,at(0,0,.07),.42,CV,sz=.14,rough=.10,seg=(14,6),seed=i); 
        if i%3==0: [lathe(A,[(0,0),(.10,.02),(.20,.16),(.24,.34),(.235,.36),(0,.37)],at(s*.30,.75,.02),GO if s>0 else LE,16) for s in(-1,1)]; [rod(A,at(-.1+s*.3,.55,.42),at(.05+s*.3,.85,.45),.014,WO,5) for s in(-1,1)]
        elif i%3==1: [rod(A,at(q*.10,.9,.05),at(q*.14,1.15,.85),.018,WO,6) for q in(-1,0,1)]; b(A,0,1.1,.12,.6,.3,.2,WO)
        else: lathe(A,[(.15,0),(.14,.16),(.125,.30),(.10,.335),(0,.345)],at(0,.75,.03),CV,18,uvs=1.5)
    LMP+=[(0,0,8.6,600)]
    run('env34',A,flat_th(),33,LMP,FI,So,spp=130,rad=(15,900,140,70),grass=(0,1))

def e35():   # İSHAK PAŞA SARAYI
    A,So,FI,LMP,LV=start(235); ground(A,S,16.0,z=-.07,dirt=.5); pave(A,[2.8,3.9,5.1,6.3,7.6,8.9,10.3,11.8,13.4,15.8],(S,S,TU if 0 else S),.0,dirt=.35,jit=.008,w=(.9,1.5)); bordur(A,6.2,6.42,60,(BZ,MA))
    G=[.62,-.62,1.35,-1.35,2.3,-2.3]
    # süt çeşmesi: dört yüzlü kabartmalı taş çeşme
    ngon(A,2.6,-.1,.16,S); ngon(A,2.15,.16,.32,S)
    for i in range(4):
        a=i*pi/2; at=at_(a); f=lambda u,v,d:at(u,.95+d,v); g=lambda u,v,d:at(u,.95+d,v)
        prism(A,box(-.95,.3,.95,2.75),f,0,-.5,.03,S,lambda u,v:(u*.5,v*.5)); nis(A,f,0,.75,.55,1.0,RE,MA,3); [lathe(A,[(0,0),(.13,0),(.11,.10),(.075,.18),(.075,1.75),(.12,1.85),(.14,1.95),(0,1.95)],at(s*.95,.95,.34),MA,14) if s>0 else None for s in(-1,1)]; gul(A,f,0,2.35,.24,.12,S,8,2); [yapr(A,f,s*.36,2.18,s*.8,.34,.12,.10,S,-s*.2,3) for s in(-1,1)]
        lathe(A,[(0,-.02),(.06,0),(.05,.10),(.035,.22),(0,.22)],f(0,1.15,.0),GO,10,np.stack([N3(at(1,0,0))-N3(at(0,0,0)),N3([0,0,-1.]),N3(at(0,1,0))-N3(at(0,0,0))],1)); [rod(So,at(0,1.17+.16*q,1.15-.52*q*q),at(0,1.17+.16*(q+.25),1.15-.52*(q+.25)**2),.02,MA,6) for q in(0,.25,.5,.75)]
        prism(A,box(-.62,.30,.62,.66).difference(box(-.50,.5,.50,.8)),lambda u,v,d:at(u,1.55+d,v),.10,-.62,.03,MA); prism(A,box(-.52,0,.52,.5),lambda u,v,d:at(u,.98+v,d),.56,.54,.002,MA)
        mukarnas(A,f,-.98,.98,2.72,2,.2,.14,.10,MA); 
    bx(A,(0,0,1.55),(1.72,1.72,2.5),S,0,bev=.02,uvs=.5); bx(A,(0,0,2.9),(1.95,1.95,.34),MA,0,bev=.03)
    lathe(A,[(1.62,3.05),(1.66,3.15),(1.2,3.6),(.7,4.1),(.16,4.6),(0,4.65)],(0,0,0),LE,8,phase=pi/8,uvs=.6); alem(A,(0,0,4.55),1.4); LMP+=[(0,-2.2,2.1,170),(0,2.2,2.1,100)]
    for i in range(4): a=i*pi/2+pi/4; x,y=fl(a,1.75); hang(So,(x*.86,y*.86,2.45),3.0,.8); FI.append((x*.86,y*.86,2.42,.11)); LMP.append((x*1.1,y*1.1,2.3,60))
    # kuzey: harem taçkapısı, hayat ağacı panoları, aslan konsollar
    at=at_(0,0,14.3); F=lambda u,v,d:at(u,-d,v); B=lambda d0:(lambda u,v,d:F(u,v,d0+d)); W_=3.6; H=8.2
    sh=box(-W_,-.1,W_,H).difference(arch_poly(1.9,3.1,base=-.3)); z=0; k=0
    while z<H: hh=min(.52,H-z); o=rnd.uniform(-.3,.3); [prism(A,q,F,.5,-.8,.03,(S,S,BZ)[k%3],dirt=.2) for p in(box(-9,z,o,z+hh),box(o,z,9,z+hh)) for q in polys(sh.intersection(p))]; z+=hh; k+=1
    f=B(.5)
    for s in(-1,1):
        yildizbant(A,f,s*2.75-.42,.6,s*2.75+.42,5.4,.66,.05,RE,MA); [rod(A,f(s*w,.0,.08),f(s*w,7.1,.08),.11,MA,10) for w in(2.12,3.4)]; [lathe(A,[(.11,-.05),(.16,0),(.11,.05)],f(s*w,q,.08),MA,12) for w in(2.12,3.4) for q in(.3,1.8,3.4,5.0,6.6)]
        f2=B(.55); gul(A,f2,s*2.75,1.2,.30,.16,S,8,2); rod(A,f2(s*2.75,1.5,.02),f2(s*2.75,4.6,.02),.045,S,6); [yapr(A,f2,s*2.75,1.55+q*.46,t*.95,.46,.13,.12,S,-t*.25,3) for q in range(6) for t in(-1,1)]; yapr(A,f2,s*2.75,4.4,0,.6,.2,.14,S,0,4); gul(A,f,s*2.75,6.25,.42,.20,S,12,3)
        konsol_lamba(A,So,at,s*2.15,-.75,3.6,LMP,FI,140,1.1)
    mukarnas(A,f,-1.9,1.9,5.1,4,.30,.22,.10,MA); gul(A,f,0,4.85,.0001,.0,S,6,2) if 0 else None; prism(A,box(-1.75,6.15,1.75,6.95),f,.08,-.05,.02,RE,lambda u,v:(u*.66,v*.66)); cerceve(A,f,-1.75,6.15,1.75,6.95,.07,.13,-.05,MA); silme(A,f,-W_-.1,W_+.1,7.5,PRF,MA); [gul(A,f,u,7.28,.15,.10,MA,6,2) for u in np.linspace(-3,3,9)]
    for i in range(13): u=-W_+.28+i*(2*W_-.56)/12; prism(A,Polygon([(u-.22,7.8),(u+.22,7.8),(u+.22,8.2),(u,8.55),(u-.22,8.2)]),f,.05,-.4,.03,S)
    for s in(-1,1): prism(A,box(min(0,s*1.88),0,max(0,s*1.88),5).intersection(arch_poly(1.9,3.1,base=0)),F,-.35,-.55,.02,WO,tint=.3); [gul(A,B(-.35),s*.95,v,.32,.06,GO,8,2) for v in(.9,2.0,3.1)]
    # duvarlar: iki renk taş, kemerli pencereler, silmeler; sağda uçuruma açılan seyir balkonu
    R=13.9; Wc=cyl(R); wn=[a for a in[(i+.5)*pi/14 for i in range(-14,14)] if ayri(a,G)>.20 and abs(a)>.36]; up=[affinity.translate(arch_poly(.52,1.0,base=0),a*R,3.55) for a in wn]; duvar(A,R,6.2,G,1.7,3.3,S,.9,extra=[box(-3.45,-1,3.45,9)]+up,dirt=.4)
    for a in wn:
        f=lambda u,v,d,a=a:Wc(a*R+u,v,d); nis(A,f,0,.45,.70,1.35,RE,MA,2); [prism(A,affinity.translate(Polygon(p),0,3.55),f,.12,-.8,.02,(BZ,MA)[k%2]) for k,p in enumerate(voussoirs(.52,1.0,.20,7))]; [rod(A,f(q,3.55,-.3),f(q,5.0,-.3),.025,LE,5) for q in(-.26,0,.26)]; [rod(A,f(-.5,q,-.3),f(.5,q,-.3),.02,LE,5) for q in(3.95,4.4)]; silme(A,f,-.75,.75,3.22,PRF[:6]+[(0,.22)],MA); gul(A,f,0,5.45,.20,.10,S,8,2)
    for i in range(52):
        a=(i+.5)/52*2*pi-pi
        if abs(a)<.30: continue
        f=lambda u,v,d,a=a:Wc(a*R+u,v,d); silme(A,f,-.86,.86,5.85,PRF,MA,n=3); silme(A,f,-.86,.86,2.95,PRF[:6]+[(0,.22)],BZ,n=3) if ayri(a,G)>.19 else None; 
        if i%2: prism(A,box(-.42,6.14,.42,6.85),f,.0,-.5,.04,S)
    for g in G: x,y=fl(g,13.9); a2=at_(g,x,y); tackapi(A,a2,1.5,3.1,6.6,1.0,S,RE,BZ,None,FI,LMP); f=lambda u,v,d,a2=a2:a2(u,-d,v); [(gul(A,f,s*1.85,4.9,.26,.14,S,8,2),yapr(A,f,s*1.85,3.7,0,.9,.22,.14,S,0,5)) for s in(-1,1)]
    # cami: kubbe ve iki renkli minare, kümbet
    x,y=fl(-.55,21.5); tower(A,x,y,4.1,7.5,0,S,S,n=12); [nis(A,(lambda u,v,d,a=a:tuple(N3([x,y,0])+N3([cos(a),-sin(a),0])*-u+N3([sin(a),cos(a),0])*(4.0+d)+N3([0,0,v]))),0,4.0,.6,1.6,RE,MA,2) for a in np.arange(0,6.28,pi/4)]
    x,y=fl(-.30,20.5); z=0
    for k in range(20): lathe(A,[(1.02,z),(1.0,z+.8)],(x,y,0),(S,BZ)[k%2],20,uvs=.5); z+=.8
    lathe(A,[(1.0,15.2),(1.55,15.9),(1.55,16.6),(1.45,16.6),(1.45,15.95),(.8,15.95),(.75,19.5),(.95,19.6),(.9,19.8),(.05,23)],(x,y,0),S,20); alem(A,(x,y,22.9),2.)
    x,y=fl(.62,20.5); kumbet(A,x,y,2.6,4.8,8,S,RE,S,None,0,3.4)
    for a in(1.0,-1.0,1.85,-1.85,2.75,-2.75): x,y=fl(a,11.9); brazier(A,x,y,FI,LMP,1.0,.7,140)
    for a in(1.0,-1.85,2.9): x,y=fl(a,12.7); testi(A,x,y,5,1.)
    moloz(A,1.75,12.8,4,.5,(S,BZ),(.12,.35)); moloz(A,-2.9,12.8,4,.5,(S,BZ),(.12,.35))
    d0=dag(-6,95,.0055,60,320)
    def th(x,y):   # saray yalçın tepede: altı uçurum, ovanın ötesinde tek başına karlı ulu dağ
        r=math.hypot(x,y); q=min(1,max(0,(r-16.5)/26)); q=q*q*(3-2*q); m=math.hypot(x-210,y-330); return -.15-26*q+1.8*q*fbm(x*.07,y*.07,3)*4+(150*max(0,1-m/300)**1.5*(1+.22*fbm(x*.016,y*.016,5)) if m<300 else 0)+max(0,min(1,(r-120)/200))*22*max(0,.5+fbm(x*.008,y*.008,3))
    run('env35',A,th,34,LMP,FI,So,rad=(15.6,900,240,130),grass=(1800,.15))

def e36():   # SAFRANBOLU ÇARŞISI
    A,So,FI,LMP,LV=start(236); ground(A,DI,17.5,z=-.10,dirt=.6); G=[.58,-.58,1.35,-1.35,2.25,-2.25]
    pave(A,[2.6,3.6,4.7,5.8,7.0,8.2,9.5,10.8,12.2,13.6,15.2],(S,KO,KO,S,KO,KO),.0,dirt=.4,jit=.008)
    # güneş saati: mermer kaide üstünde pirinç kadran ve mil
    ngon(A,2.4,-.1,.18,S); ngon(A,1.9,.18,.34,S); lathe(A,[(0,.34),(.70,.34),(.74,.46),(.48,.56),(.38,.75),(.36,1.45),(.50,1.58),(.95,1.72),(1.02,1.84),(0,1.84)],(0,0,0),MA,12,uvs=.7)
    for i in range(6): a=i*pi/3; f=lambda u,v,d,a=a:at_(a)(u,.37+d,v); yapr(A,f,0,.72,0,.7,.14,.07,MA,0,4)
    lathe(A,[(0,1.84),(1.0,1.84),(1.0,1.92),(.94,1.95),(.90,1.92),(0,1.92)],(0,0,0),GO,40); M0=lambda u,v,d:(u,v,1.92+d); gul(A,M0,0,0,.40,.05,GO,16,3)
    for i in range(24): a=i*pi/12; at=at_(a); bx(A,at(0,.72,1.935),(.022 if i%2 else .045,.26 if i%2 else .34,.025),BZ,-a,bev=.004)
    P=[(0,-.62,1.93),(0,.55,1.93),(0,.55,3.05)]; prism(A,Polygon([(-.62,0),(.55,0),(.62,1.15),(.50,1.05),(-.1,.45)]),lambda u,v,d:(d,u*.8,1.93+v*.62),.03,-.035,.01,GO); [lathe(A,[(.13,-.03),(.16,0),(.13,.03)],(0,.22,2.16),GO,20,np.array(Euler((0,pi/2,0)).to_matrix()))]; lathe(A,[(0,-.08),(.07,0),(0,.10)],(0,.49,2.64),GO,10); LMP+=[(0,-2.,2.4,90),(0,2,2.4,60)]
    def ev(a,r,w,d,kat,k,z0=0.,dukkan=True,uzak=False):   # cumbalı konak: taş zemin kat, hımış üst kat, kafesli pencereler, geniş saçak
        x,y=fl(a,r); at,b=Y(a,x,y); F=lambda u,v,e:at(u,-e,z0+v); h0=2.55; hk=2.45; sv=SV
        prism(A,box(-w/2,-.3,w/2,h0).difference(unary_union([box(-w/2+.45+q*(w-.9)/2,-.5 if q==0 else .0,-w/2+.45+(q+1)*(w-.9)/2-.35,2.0) for q in(0,1)]) if dukkan and not uzak else Polygon()),F,0,-d,.04,S,dirt=.4)
        if dukkan and not uzak:
            for q in(0,1):
                u0=-w/2+.45+q*(w-.9)/2; u1=u0+(w-.9)/2-.35; um=(u0+u1)/2; prism(A,box(u0,-.1,u1,2.05),F,-.85,-1.0,.01,VI,lambda u,v,k=(k+q)%3:((u-u0)/(u1-u0)*.49+.5*(k%2)+.005,v/2.05*.49+.5*(int(k<2))),tint=.7); tezgah(A,So,lambda u,r,z,um=um:at(um+u,r-.15,z0+z),u1-u0-.1,.7,k+q,k); [b(A,u_,0,z0+1.0,.12,.2,2.1,WO,tint=.2) for u_ in(u0,u1)]; b(A,um,-.02,z0+2.1,u1-u0+.3,.22,.18,WO,tint=.2); tente(A,So,lambda u,r,z,um=um:at(um+u,r-.02,z0+z),u1-u0+.25,1.15,2.45,CV if (k+q)%3 else TE,.45,False); LMP.append(at(um,-.7,z0+1.7)+(70,))
        cum=0.
        for kk in range(kat):
            z=h0+kk*(hk+.12); cum+=.45; f=lambda u,v,e,z=z,c=cum:F(u,z+v,e+c); prism(A,box(-w/2-.12,-.14,w/2+.12,.04),f,.06,-d-cum,.02,WO,tint=.25); prism(A,box(-w/2,.04,w/2,hk),f,0,-d-cum+.2,.015,sv,lambda u,v:(u*.33,v*.33),tint=.9)
            if not uzak: [rod(A,at(u,.0,z0+z-.75),at(u,-cum+.06,z0+z-.16),.055,WO,5,tint=.2) for u in np.linspace(-w/2+.15,w/2-.15,4)] if kk==0 else None
            n=max(2,int(w/1.15)); 
            for v in(.10,.80,hk-.28): prism(A,box(-w/2,v-.055,w/2,v+.055),f,.045,-.04,.01,WO,lambda u,v:(v*.9,u*.9),tint=.25)
            for i in range(n+1): u=-w/2+i*w/n; prism(A,box(u-.07,.0,u+.07,hk),f,.05,-.04,.01,WO,tint=.25)
            for i in range(n):
                u=-w/2+(i+.5)*w/n; prism(A,box(u-.30,.86,u+.30,2.02),f,.02,-.04,.01,VI if (i+kk+k)%3 else LE,lambda a_,b_,u=u:((a_-u+.30)/.6*.12+.06,(b_-.86)/1.16*.07+.91),tint=.5); cerceve(A,f,u-.30,.86,u+.30,2.02,.06,.07,-.03,WO); prism(A,box(u-.018,.86,u+.018,2.02),f,.05,-.02,.004,WO)
                if not uzak: [prism(A,box(u-.30,v_-.014,u+.30,v_+.014),f,.055,-.02,.004,WO) for v_ in(1.10,1.28,1.46,1.70)]; [rod(A,f(u-.05+.05*q if 0 else u+q,.10,.05),f(u+q*.1,.80,.05),.03,WO,4,tint=.25) for q in(-.38,.38)]
        zt=h0+kat*(hk+.12); o=.75; g=lambda u,rr,z:at(u,rr,z0+z); e0,e1=-w/2-o,w/2+o; r0,r1=-cum-o,d+o; rz=zt+min(2.0,w*.28); rm=(r0+r1)/2; hw=max(.1,(e1-e0)/2-(r1-r0)/2)
        prism(A,box(e0,r0,e1,r1),lambda u,v,dd:g(u,v,zt+dd),.06,-.06,.02,WO,lambda u,v:(u*.5,v*.5),tint=.35)
        for P_,yn in(([g(e0,r0,zt+.06),g(e1,r0,zt+.06),g(hw,rm,rz),g(-hw,rm,rz)],(0,0,1)),([g(e0,r1,zt+.06),g(e1,r1,zt+.06),g(hw,rm,rz),g(-hw,rm,rz)],(0,0,1)),([g(e0,r0,zt+.06),g(e0,r1,zt+.06),g(-hw,rm,rz),g(-hw,rm,rz)],(0,0,1)),([g(e1,r0,zt+.06),g(e1,r1,zt+.06),g(hw,rm,rz),g(hw,rm,rz)],(0,0,1))):
            a0,b0,c0,d0_=map(N3,P_); nu=9; nv=5; L0=np.linalg.norm(b0-a0); Lv=np.linalg.norm((c0+d0_)/2-(a0+b0)/2); gn(A,[[tuple((a0+(b0-a0)*i/(nu-1))*(1-j/(nv-1))+(d0_+(c0-d0_)*i/(nu-1))*j/(nv-1)+N3([0,0,-.05*sin(pi*i/(nu-1))])) for i in range(nu)] for j in range(nv)],lambda j,i,L0=L0,Lv=Lv:(i/(nu-1)*L0*.5,j/(nv-1)*Lv*.5),KI,[[(.6,0,.1,1)]*nu]*nv,yn)
        rod(A,g(-hw,rm,rz+.03),g(hw,rm,rz+.03),.13,KI,7); b(A,w*.22,d*.55,z0+rz+.1,.55,.55,1.5,TU); b(A,w*.22,d*.55,z0+rz+.9,.75,.75,.14,S)
        if uzak: LMP.append(at(0,-cum-.9,z0+h0+1.2)+(40,))
    k=0
    for a,w,kt in((0,5.0,2),(.96,4.0,1),(-.96,4.2,2),(1.80,4.6,2),(-1.80,4.3,1),(2.72,4.4,2),(-2.72,4.5,1)): ev(a,13.3,w,4.2,kt,k); k+=1
    for i,(a,r) in enumerate(((.30,21),(-.33,22),(.58,27),(-.60,28),(1.15,23),(-1.2,24),(1.55,27),(-1.6,28),(2.05,24),(-2.1,25),(2.55,24),(-2.5,25),(3.1,24),(.1,31),(-.15,38),(.45,37),(-.9,35),(.95,36),(1.8,37),(-1.85,37),(2.8,35),(-2.8,36))): ev(a,r,rnd.uniform(4.5,6.5),5,rnd.choice([1,2,2]),i+9,max(0,(r-20)*.28)*(1 if abs(a)<2.4 else .4),True,True)
    # taş duvar ve kapı kemerleri evlerin arasında
    R=14.3; ops=[box(a*R-2.6,-1,a*R+2.6,9) for a in(0,.96,-.96,1.80,-1.80,2.72,-2.72)]; duvar(A,R,2.9,G,1.5,3.0,S,.6,extra=ops,dirt=.6,course=(.25,.36),width=(.4,.9),jit=.025)
    for g in G:
        x,y=fl(g,14.1); at=at_(g,x,y); F=lambda u,v,e:at(u,-e,v); [prism(A,Polygon(p),F,.18,-.8,.03,S) for p in voussoirs(1.5,1.9,.38,9)]; silme(A,F,-2.2,2.2,3.35,PRF,S); [prism(A,box(s*1.85-.33,-.1,s*1.85+.33,3.4),F,.10,-.7,.04,S,dirt=.5) for s in(-1,1)]; 
        for s in(-1,1): konsol_lamba(A,So,at,s*1.85,-.1,2.3,LMP,FI,85,.8)
    # asma çardağı, sebze küfeleri, saksılar, bakırcı tezgâhı
    for a in(.28,-.28,1.15,-1.60,2.02,-2.0,2.48,-2.5):
        x,y=fl(a,11.3); at=at_(a,x,y); lale_saksi(A,So,x,y) if 0 else None; [ (lathe(A,[(0,0),(.17,0),(.22,.30),(.25,.34),(.20,.34),(0,.30)],at(u,0,0),KI,14),blob(So,at(u,0,.55),.26,PE,seed=u*7+a,uv=(lambda i,j,c=int(abs(a*7+u*5))%6:(c/8+.06,.5)))) for u in(-.45,.15)]
    for a in(.74,-.74,2.0,-1.15): x,y=fl(a,12.0); [sack(A,x+rnd.gauss(0,.3),y+rnd.gauss(0,.3),0,rnd.uniform(.9,1.3)) for _ in range(3)]; crate(A,x+.7,y-.3,0,.5,a)
    for s in(-1,1):   # çınar
        a=s*1.58; x,y=fl(a,12.2) if s>0 else fl(-2.25+.42,12.3); rod(A,(x,y,-.2),(x+.1,y,3.4),.30,BA,12,r2=.22); [rod(A,(x+.1,y,3.0),(x+1.5*sin(q),y+1.5*cos(q),5.1),.13,BA,7,r2=.06) for q in(0,1.6,3.1,4.7)]; [blob(So,(x+1.5*sin(q)*w,y+1.5*cos(q)*w,5.3+.7*(w<.5)),1.25,LF,seed=q+s,rough=.3,seg=(12,8),uvs=1.5) for q,w in((0,1),(1.3,1),(2.6,1),(3.9,1),(5.2,1),(0,.1))]
    def th(x,y): r=math.hypot(x,y); a=math.atan2(x,y); s=min(1,max(0,(r-20)/120)); return -.15+max(0,(min(r,45)-20))*.28*(1 if abs(a)<2.4 else .4)*.95+s*s*34*max(0,.5+.9*fbm(x*.01,y*.01,3))
    run('env36',A,th,35,LMP,FI,So,rad=(16.4,900,220,120),grass=(2600,.15))
if __name__=='__main__': globals()['e'+sys.argv[1]]()
