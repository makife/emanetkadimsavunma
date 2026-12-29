# Yeni düşman biçimleri: ön -y, yukarı +z. Renk rgb = nefes yönü, a = 1 dış kabuk .. 0 içteki kor; uv.y'nin onlar basamağı hareket türü
# 1 kanat, 2 kuyruk/yılan dalgası, 3 bacak, 4 bez/alev savrulması, 5 dikey eksende dönüş, 6 yatay eksende dönüş, 7 çene
import bpy,numpy as np,math; from math import sin,cos,pi
bpy.ops.wm.read_factory_settings(use_empty=True); V3=lambda *a:np.array(a,float); nz=lambda v:v/max(1e-9,np.linalg.norm(v))
class M:
    def __init__(s,n): s.n=n; s.v=[];s.f=[];s.c=[];s.t=[]
    def add(s,V,F,a,mo=0,d=(0,0,1)):   # a: tek değer ya da köşe başına
        o=len(s.v); d=nz(V3(*d))*.5+.5; a=[a]*len(V) if np.isscalar(a) else a
        s.v+=[tuple(map(float,p)) for p in V]; s.f+=[[i+o for i in f] for f in F]; s.c+=[(*d,float(x)) for x in a]; s.t+=[mo]*len(V)
    def tube(s,P,R,k=6,a=.9,mo=0,d=(0,0,1),up=(0,0,1),tip=True,flat=1.,a2=None):
        P=[V3(*p) for p in P]; n=len(P); V=[];A=[];F=[]
        for i in range(n):
            t=nz(P[min(i+1,n-1)]-P[max(i-1,0)]); x=np.cross(t,V3(*up)); x=nz(x) if np.linalg.norm(x)>.05 else V3(1,0,0); y=np.cross(x,t); r=R(i/(n-1)) if callable(R) else R[i]
            V+=[P[i]+x*cos(2*pi*j/k+pi/k)*r+y*sin(2*pi*j/k+pi/k)*r*flat for j in range(k)]; A+=[(a(i/(n-1)) if callable(a) else a)]*k
        for i in range(n-1):
            for j in range(k): q=(j+1)%k; F.append([i*k+j,i*k+q,(i+1)*k+q,(i+1)*k+j])
        if tip: F+=[[j for j in range(k)][::-1],[(n-1)*k+j for j in range(k)]]
        s.add(V,F,A,mo,d)
    def blob(s,c,r,k=8,m=5,a=.9,mo=0,d=(0,0,1),jit=0,sq=1.,seed=1):
        g=np.random.default_rng(seed); c=V3(*c);r=V3(*(r if hasattr(r,'__len__') else (r,r,r))); V=[c+[0,0,-r[2]]];A=[a if np.isscalar(a) else a(-1)]
        for i in range(1,m):
            th=pi*i/m-pi/2
            for j in range(k): ph=2*pi*(j+.5*(i%2))/k; q=1+g.normal()*jit; V.append(c+V3(np.sign(cos(ph))*abs(cos(ph))**sq*cos(th)*r[0],np.sign(sin(ph))*abs(sin(ph))**sq*cos(th)*r[1],sin(th)*r[2])*q); A.append(a if np.isscalar(a) else a(sin(th)))
        V.append(c+[0,0,r[2]]); A.append(a if np.isscalar(a) else a(1)); F=[[0,1+(j+1)%k,1+j] for j in range(k)]
        for i in range(m-2):
            for j in range(k): q=(j+1)%k; o=1+i*k; F.append([o+j,o+q,o+k+q,o+k+j])
        o=1+(m-2)*k; F+=[[o+j,o+(j+1)%k,len(V)-1] for j in range(k)]; s.add(V,F,A,mo,d)
    def spike(s,p,q,w,k=4,a=.95,a0=.5,mo=0,d=(0,0,1),flat=1.): p,q=V3(*p),V3(*q); s.tube([p,p+(q-p)*.45,q],[w,w*.72,w*.03],k,lambda t:a0+(a-a0)*min(1,t*2),mo,d,flat=flat)
    def plate(s,P,n,h,a=.92,ai=.35,mo=0,d=None,bev=.82):   # kenarı pahlı levha: P 3B çokgen
        P=[V3(*p) for p in P]; n=nz(V3(*n)); c=sum(P)/len(P); k=len(P); V=[p-n*h*.5 for p in P]+[p for p in P]+[c+(p-c)*bev+n*h*.5 for p in P]; F=[list(range(k))[::-1],[2*k+j for j in range(k)]]
        for o in(0,k):
            for j in range(k): q=(j+1)%k; F.append([o+j,o+q,o+k+q,o+k+j])
        s.add(V,F,[ai]*k+[a*.75]*k+[a]*k,mo,d if d is not None else c)
    def mir(s,fn): fn(1); fn(-1)
    def eye(s,p,r,mo=0): s.blob(p,r,6,4,0.,mo)
    def bitir(s):
        me=bpy.data.meshes.new(s.n); me.from_pydata(s.v,[],s.f); ca=me.color_attributes.new('Color','BYTE_COLOR','POINT'); ca.data.foreach_set('color',np.array(s.c,np.float32).ravel()); uv=me.uv_layers.new(name='UVMap')
        for l in me.loops: p=s.v[l.vertex_index]; uv.data[l.index].uv=(p[0]*.5+p[1]*.3,1-(10*s.t[l.vertex_index]+5+max(-4,min(4,p[2]*.5+p[1]*.4))))   # glTF v'yi çevirir
        import bmesh; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bmesh.ops.triangulate(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); me.materials.append(bpy.data.materials.get('m') or bpy.data.materials.new('m')); o=bpy.data.objects.new(s.n,me); bpy.context.collection.objects.link(o); print(s.n,len(me.polygons))
def kanat(m,s,kok,boy,on,n=4,a=.8,tuy=False,z=.0,arka=.9):   # kanat: kemik + zar ya da tüy
    k=V3(*kok)*[s,1,1]; d=V3(s*.82*boy,on*boy,.42*boy); dr=k+d; uc=dr+V3(s*.75*boy,.35*boy,-.18*boy); m.tube([k,(k+dr)/2+[0,-.05,.06],dr],[.075*boy,.06*boy,.05*boy],5,.95,1); m.tube([dr,(dr+uc)/2+[0,-.04,.03],uc],[.05*boy,.035*boy,.01],5,.95,1)
    if tuy:
        L=[k+(dr-k)*t for t in(.15,.5,.85)]+[dr+(uc-dr)*t for t in(.15,.4,.65,.9)]
        for i,p in enumerate(L): l=boy*(.62+.10*i-.02*i*i); e=p+V3(s*(.05+.10*i)*boy,l,-.10*boy); w=.085*boy; m.plate([p+[s*-w,0,0],p+[s*w,0,.01],e*.35+p*.65+[s*w*1.25,0,0],e,e*.35+p*.65+[s*-w*1.1,0,0]],(0,.1,1),.035,a,.30,1,(0,0,1))
    else:
        U=[k+V3(s*.06,.62*boy*arka,-.10*boy)]+[k+(dr-k)*t+V3(s*.12*boy,(.78-.05*i)*boy*arka,-.16*boy) for i,t in enumerate((.55,1.05))]+[uc+V3(-s*.10*boy,.42*boy,-.10*boy),uc]; T=[k,(k+dr)/2,dr,(dr+uc)/2,uc]
        V=[];A=[];F=[]
        for i,(p,q) in enumerate(zip(T,U)): V+=[p,(p+q)/2+[0,0,.05*boy],q]; A+=[.9,.52,.72]
        for i in range(4):
            for j in(0,1): b=i*3+j; F+=[[b,b+3,b+4,b+1]]
        W=[v-V3(0,0,.022) for v in V]; m.add(V+W,F+[[x+15 for x in f][::-1] for f in F],A+A,1)
        for q in U[1:4]: m.tube([dr,(dr+q)/2+[0,0,.05],q],[.03*boy,.022*boy,.006],4,.95,1)
def disli(m,c,ax,r,n,w,h,mo,a=.92,del_=.62):   # dişli çark halkası
    ax=nz(V3(*ax)); x=nz(np.cross(ax,V3(.3,.2,1))); y=np.cross(ax,x); k=n*4; V=[];A=[];F=[]
    for i in range(k):
        t=2*pi*i/k; ro=r*(1.0 if i%4 in(0,1) else .84); u=x*cos(t)+y*sin(t)
        V+=[V3(*c)+u*r*del_-ax*w,V3(*c)+u*ro-ax*w,V3(*c)+u*ro+ax*w,V3(*c)+u*r*del_+ax*w]; A+=[.25,a,a,.25]
    for i in range(k):
        q=(i+1)%k
        for j in range(4): j2=(j+1)%4; F.append([i*4+j,q*4+j,q*4+j2,i*4+j2])
    m.add(V,F,A,mo)
# ---- KOR: kandil ruhu
m=M('kandil'); LT=lambda P,mo,a,k=8: m.tube([(0,0,z) for _,z in P],[r for r,_ in P],k,a,mo)
LT([(.10,1.02),(.16,.98),(.20,.86),(.42,.74),(.46,.66)],0,.92); LT([(.46,-.50),(.50,-.58),(.34,-.72),(.16,-.82),(.05,-1.08),(.01,-1.22)],0,.92)
for i in range(8): t=2*pi*(i+.5)/8; m.tube([(cos(t)*.44,sin(t)*.44,.68),(cos(t)*.60,sin(t)*.60,.10),(cos(t)*.46,sin(t)*.46,-.52)],[.035,.045,.035],4,.95)
for i in range(4): t=2*pi*i/4+pi/4; m.tube([(cos(t)*.5,sin(t)*.5,-.55),(cos(t)*.62,sin(t)*.62,-.85),(cos(t)*.58,sin(t)*.60,-1.15)],[.02,.02,.035],4,.9,4)
m.blob((0,0,.02),(.33,.33,.46),8,6,lambda z:.12+.25*max(0,z),4); m.tube([(0,0,1.0),(0,0,1.18)],[.03,.02],5,.95)
for i in range(6): t=pi*i/6-pi/2; t2=t+pi/6; m.tube([(cos(t)*.13,0,1.30+sin(t)*.13),(cos(t2)*.13,0,1.30+sin(t2)*.13)],.0 if False else [.026,.026],4,.95)
for i in range(6): t=pi*i/6+pi/2; t2=t+pi/6; m.tube([(cos(t)*.13,0,1.30+sin(t)*.13),(cos(t2)*.13,0,1.30+sin(t2)*.13)],[.026,.026],4,.95)
m.mir(lambda s:m.plate([(s*.10,-.36,.14),(s*.25,-.31,.24),(s*.26,-.30,.10),(s*.14,-.37,.04)],(0,-1,.1),.05,.0,.0,4,(0,0,1))); m.bitir()
# ---- KOR: ateş kuşu (anka yavrusu)
m=M('anka'); m.tube([(0,-.62,.18),(0,-.42,.16),(0,-.10,.02),(0,.30,-.04),(0,.55,0)],[.11,.24,.30,.22,.08],7,lambda t:.9-.35*sin(pi*t)); m.blob((0,-.72,.36),(.17,.20,.18),7,5,.9); m.spike((0,-.86,.35),(0,-1.18,.24),.075,4,.95,.8); m.mir(lambda s:m.eye((s*.12,-.82,.41),.045))
for i,x in enumerate((-.07,0,.07)): m.spike((x,-.70,.50),(x*2.5,-.45,.86+.1*(i==1)),.045,4,.55,.1,4)
m.mir(lambda s:kanat(m,s,(.20,-.18,.12),1.05,-.15,a=.72,tuy=True))
for i in range(5): x=(i-2)*.16; m.plate([(x*.4-.05,.45,.0),(x*.4+.05,.45,.0),(x*1.5+.08,1.05,-.05),(x*2.1,1.55-.12*abs(i-2),-.10),(x*1.5-.08,1.05,-.05)],(0,.1,1),.035,.55,.08,2,(0,0,1))
m.bitir()
# ---- AYAZ: buz yarasası
m=M('yarasa'); m.blob((0,-.02,0),(.30,.36,.34),6,5,.86,0,jit=.04); m.blob((0,-.42,.16),(.24,.22,.22),6,4,.92,0,jit=.03); m.mir(lambda s:(m.spike((s*.13,-.40,.30),(s*.30,-.34,.80),.10,3,.95,.4),m.eye((s*.10,-.61,.20),.055),m.spike((s*.06,-.62,.08),(s*.07,-.70,-.12),.028,3,.4,.2)))
m.mir(lambda s:kanat(m,s,(.20,-.10,.14),1.25,-.25,a=.7)); 
for i in range(5): t=i/4; m.spike((0,.05+.22*t,.30-.12*t),(0,.20+.42*t,.72-.34*t),.07,4,.95,.3)
m.spike((0,.30,-.08),(0,.92,-.20),.12,4,.95,.3,2); m.bitir()
# ---- AYAZ: buz yıldızı (dönen kar tanesi)
m=M('kar'); 
for i in range(6):
    t=2*pi*i/6; u=V3(cos(t),0,sin(t)); w=V3(-sin(t),0,cos(t)); m.tube([u*.30,u*.80,u*1.42],[.12,.10,.012],4,lambda q:.35+.6*min(1,q*2),6,u)
    for q,l in((.68,.42),(.98,.28)): m.mir(lambda s:m.spike(u*q,u*(q+l*.72)+w*s*l*.72,.062,4,.95,.45,6,u))
for i in range(3): t=2*pi*i/3+pi/6; u=V3(cos(t),0,sin(t)); m.plate([u*.22-V3(0,.16,0),u*.50,u*.22+V3(0,.16,0)],(-sin(t),0,cos(t)),.10,.8,.2,6,u)
m.blob((0,0,0),(.27,.34,.27),6,4,.18,6); m.mir(lambda s:m.spike((0,s*.25,0),(0,s*.74,0),.14,6,.95,.3,6)); m.bitir()
# ---- ZEHİR: akrep
m=M('akrep'); seg=[(-.46,.30,.17),(-.18,.36,.22),(.12,.33,.20),(.38,.24,.16)]
for y,w,h in seg: m.blob((0,y,0),(w,.20,h),8,4,lambda z:.92 if z>-.2 else .4,0,sq=.8)
T=[(0,.52,.03),(0,.86,.12),(0,1.10,.40),(0,1.10,.76),(0,.88,1.04),(0,.56,1.10)]
for i in range(5): p,q=V3(*T[i]),V3(*T[i+1]); m.tube([p,(p+q)/2,p*.08+q*.92],[.085-.006*i,.135-.012*i,.08-.006*i],6,lambda t:.4+.5*sin(pi*t),2)
m.blob((0,.44,1.10),(.14,.18,.13),6,4,.35,2); m.spike((0,.32,1.10),(0,.02,.84),.075,5,.95,.3,2)
def kiskac(s): m.tube([(s*.24,-.55,0),(s*.62,-.72,.04),(s*.60,-1.02,.05)],[.075,.085,.07],5,.9); m.blob((s*.56,-1.18,.05),(.15,.21,.12),7,4,.88); m.spike((s*.50,-1.32,.05),(s*.36,-1.66,.05),.07,4,.95,.5); m.spike((s*.66,-1.30,.05),(s*.56,-1.68,.05),.075,4,.95,.5)
m.mir(kiskac)
def bacak(s):
    for i in range(4): y=-.30+.22*i; e=V3(s*(.70+.05*i),y+.06*(i-1.5)*2,.20); m.tube([(s*.28,y,0),e,(s*(1.0+.04*i),y+.22*(i-1.3),-.46)],[.045,.045,.012],4,.92,3)
m.mir(bacak); m.mir(lambda s:m.eye((s*.09,-.62,.12),.05)); m.bitir()
# ---- ZEHİR: evren yılanı
m=M('yilan'); P=[(0,-.86+.17*i,.34*math.exp(-(i/2.4)**2)-.05+.05*sin(i*.9)) for i in range(15)]; m.tube(P,lambda t:.20*(1-t)**.55*(.75+.5*sin(min(1,t*3.2)*pi/2))+.01,7,lambda t:.88,2)
for i in range(1,13): p=V3(*P[i]); w=.20*(1-i/14)**.55; m.plate([p+[-w*.7,-.07,w*.85],p+[w*.7,-.07,w*.85],p+[0,.14,w*1.25+.05]],(0,-.2,1),.05,.7,.15,2,(0,0,1))
m.blob((0,-1.02,.32),(.24,.30,.15),8,4,.92,0,sq=.9); m.plate([(-.20,-.96,.20),(.20,-.96,.20),(.10,-1.34,.18),(-.10,-1.34,.18)],(0,0,-1),.06,.8,.1,7,(0,0,1)); m.mir(lambda s:(m.eye((s*.17,-1.12,.40),.055),m.spike((s*.08,-1.26,.26),(s*.09,-1.28,.04),.03,3,.3,.1),m.plate([(s*.16,-.84,.30),(s*.52,-.62,.46),(s*.62,-.52,.16),(s*.48,-.56,-.10),(s*.14,-.72,.06)],(0,-1,.25),.05,.75,.12,0,(0,0,1)),m.spike((s*.10,-.92,.44),(s*.22,-.60,.74),.05,4,.95,.5)))
m.bitir()
# ---- GÖLGE: cin maskesi
m=M('cin'); k=10; V=[];A=[];F=[]   # içbükey maske kabuğu
for i in range(7):
    z=.78-1.52*i/6; w=.56*math.sqrt(max(.0,1-((z-.10)/.92)**2))+.03
    for j in range(k): t=-1.25+2.5*j/(k-1); V.append((sin(t)*w*1.02,-.42*cos(t)-.12*math.exp(-((t/.25)**2))*(1 if -.35<z<.35 else 0),z)); A.append(.9)
for i in range(6):
    for j in range(k-1):
        if i in(1,2) and j in(2,6): continue
        if i==4 and j in(3,4,5): continue
        F.append([i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j])
n0=len(V); m.add(V+[(x*.90,y*.84+.03,z*.94) for x,y,z in V],F+[[q+n0 for q in f][::-1] for f in F]+[[j,j+1,n0+j+1,n0+j] for j in range(k-1)]+[[60+j,60+j+1,n0+60+j+1,n0+60+j] for j in range(k-1)]+[[i*k,(i+1)*k,n0+(i+1)*k,n0+i*k] for i in range(6)]+[[i*k+k-1,(i+1)*k+k-1,n0+(i+1)*k+k-1,n0+i*k+k-1] for i in range(6)],A+[.05]*n0)
m.blob((0,-.10,.10),(.34,.18,.50),7,4,.0,4)
m.mir(lambda s:(m.tube([(s*.30,-.18,.66),(s*.56,-.10,.92),(s*.70,.02,1.22),(s*.58,.02,1.52)],[.13,.10,.065,.01],5,.95),m.tube([(s*.10,-.44,.46),(s*.28,-.42,.56),(s*.46,-.30,.50)],[.05,.06,.03],4,.95)))
for i in range(7): t=-1.3+2.6*i/6; x=sin(t)*.42; m.plate([(x-.09,-.30*cos(t)+.12,-.55),(x+.09,-.30*cos(t)+.12,-.55),(x*1.15+.07,.10,-1.10),(x*1.3,.30,-1.62-.12*(i%2)),(x*1.15-.07,.10,-1.10)],(sin(t),-cos(t),0),.03,.6,.25,4,(0,0,1))
m.bitir()
# ---- GÖLGE: kuzgun
m=M('kuzgun'); m.tube([(0,-.52,.12),(0,-.30,.12),(0,.05,0),(0,.42,-.04),(0,.62,0)],[.13,.25,.30,.20,.07],7,.92); m.blob((0,-.64,.26),(.18,.21,.18),7,5,.94); m.spike((0,-.78,.27),(0,-1.22,.12),.10,4,.98,.9); m.mir(lambda s:(m.eye((s*.125,-.74,.33),.05),kanat(m,s,(.20,-.12,.10),1.2,-.18,a=.9,tuy=True),m.tube([(s*.10,.12,-.22),(s*.12,.18,-.44)],[.035,.02],4,.9),m.spike((s*.12,.18,-.44),(s*.14,.02,-.60),.03,3)))
for i in range(5): x=(i-2)*.10; m.plate([(x-.05,.5,0),(x+.05,.5,0),(x*2.4+.07,1.18,-.06),(x*2.4-.07,1.18,-.06)],(0,.1,1),.035,.9,.3,2,(0,0,1))
m.bitir()
# ---- DEMİR: Cezerî çarkı (iç içe dişliler)
m=M('cark'); disli(m,(0,0,0),(0,0,1),1.18,12,.075,0,5); disli(m,(0,0,0),(1,0,0),.92,10,.085,0,6,del_=.68); m.blob((0,0,0),(.42,.42,.42),8,6,lambda z:.95 if abs(z)<.35 else .7)
for i in range(6): t=2*pi*i/6; u=V3(cos(t),sin(t),0); m.tube([u*.40,u*.80],[.05,.05],4,.85,5); m.blob(u*.60,(.07,.07,.07),5,4,.95,5)
m.blob((0,-.36,.05),(.19,.14,.19),8,5,.0); m.tube([(0,-.36,.05),(0,-.50,.05)],[.25,.25],10,.95,tip=False); m.mir(lambda s:m.spike((0,0,s*.36),(0,0,s*.80),.13,6)); m.bitir()
# ---- DEMİR: koçbaşı
m=M('koc'); m.tube([(0,-.66,-.12),(0,-.42,.04),(0,-.05,.16),(0,.32,.14)],[.23,.33,.40,.34],8,.92); m.blob((0,-.72,-.14),(.24,.17,.20),7,4,.9); m.tube([(0,.30,.14),(0,.72,.12),(0,1.02,.10)],[.34,.36,.30],8,lambda t:.4 if .2<t<.8 else .95)
def boynuz(s): m.tube([(s*(.26+.40*min(1,t*1.6)+.10*t),.02+.42*sin(t*5.4+.3)*(1-.35*t)+.05,.34+.10-.42*(1-cos(t*5.4))*(1-.30*t)) for t in np.linspace(0,1,12)],lambda t:.17*(1-t)**.7+.02,6,lambda t:.95 if int(t*11)%2 else .55)
m.mir(boynuz); m.mir(lambda s:(m.eye((s*.27,-.36,.16),.065),m.plate([(s*.30,.34,.44),(s*.42,.34,-.14),(s*.42,.98,-.12),(s*.30,.98,.40)],(s,0,.2),.06,.95,.4,0,(s,0,0))))
for i in range(5): t=pi*(i/4); m.spike((cos(t)*.36,.66,.12+sin(t)*.36),(cos(t)*.62,.72,.12+sin(t)*.66),.06,4)
m.bitir()
# ---- DEV: Tepegöz
m=M('tepegoz'); g=np.random.default_rng(5); K=[]
for i in range(26):   # kaya kafa: iç içe plakalar, göz çevresi açık
    z=1-2*(i+.5)/26; t=i*2.39996; d=V3(cos(t)*math.sqrt(1-z*z),sin(t)*math.sqrt(1-z*z),z)
    if d@nz(V3(0,-1,.18))>.72: continue
    x=nz(np.cross(d,V3(.3,.2,1)));y=np.cross(d,x); r=1.02+g.uniform(0,.12); m.plate([d*r+(x*cos(2*pi*j/6+i)+y*sin(2*pi*j/6+i))*g.uniform(.38,.46) for j in range(6)],d,.24,.95,.10,0,d)
m.blob((0,0,0),(.88,.88,.88),10,7,.30); e=nz(V3(0,-1,.18)); m.blob(e*.72,(.46,.42,.46),12,8,.0); x=V3(1,0,0); y=np.cross(e,x)
for i in range(10): t=2*pi*i/10; u=x*cos(t)+y*sin(t); m.plate([e*.93+u*.40+np.cross(e,u)*.15,e*.93+u*.40-np.cross(e,u)*.15,e*.90+u*.72-np.cross(e,u)*.24,e*.90+u*.72+np.cross(e,u)*.24],e+u*.3,.20,.95,.2,0,e)
m.blob(e*1.12,(.10,.05,.24),8,6,.98); m.tube([e*1.02+(x*cos(2*pi*i/12)+y*sin(2*pi*i/12))*.29 for i in range(13)],[.03]*13,4,.7,tip=False)
m.plate([(-.62,-.98,.52),(.62,-.98,.52),(.50,-.80,.86),(-.50,-.80,.86)],(0,-.8,.5),.26,.97,.4,0,(0,-.5,1))
m.mir(lambda s:(m.tube([(s*.62,-.10,.76),(s*1.02,-.10,1.05),(s*1.30,-.22,1.45),(s*1.20,-.45,1.86)],[.24,.20,.13,.015],7,lambda t:.95 if int(t*9)%3 else .6),m.blob((s*1.05,-.02,.0),(.16,.24,.34),6,4,.9)))
m.plate([(-.52,-.72,-.62),(.52,-.72,-.62),(.40,-.98,-.98),(-.40,-.98,-.98)],(0,-.7,-.5),.34,.95,.05,7,(0,-.4,-1))
for i in range(6): xx=-.40+.16*i; m.spike((xx,-.88,-.66),(xx,-.98,-.42 if i%2 else -.48),.065,4,.97,.8,7)
m.bitir()
# ---- DEV: Evren (ejder)
m=M('ejder'); P=[(0,-.95,.62),(0,-.62,.70),(0,-.30,.42),(0,.05,.05),(0,.50,-.05),(0,.95,.05),(0,1.35,-.02),(0,1.75,.10),(0,2.10,.0)]; m.tube(P,[.20,.25,.33,.50,.48,.34,.22,.13,.03],9,lambda t:.90,2 if False else 0)
for i in range(1,8):
    p=V3(*P[i]); r=[.20,.25,.33,.50,.48,.34,.22,.13][i]; m.plate([p+[-r*.9,-.16,r*.55],p+[0,-.22,r*1.12],p+[r*.9,-.16,r*.55],p+[r*.7,.20,r*.72],p+[0,.30,r*1.18],p+[-r*.7,.20,r*.72]],(0,0,1),.12,.95,.10,0,(0,0,1)); m.spike(p+[0,0,r*1.0],p+[0,.26,r*1.0+.42],.10,4,.97,.5)
m.blob((0,-1.18,.66),(.30,.34,.22),8,5,.93,sq=.85); m.tube([(0,-1.30,.70),(0,-1.62,.62),(0,-1.86,.58)],[.24,.19,.12],7,.93,flat=.62); m.plate([(-.20,-1.16,.44),(.20,-1.16,.44),(.12,-1.80,.36),(-.12,-1.80,.36)],(0,0,-1),.10,.9,.0,7,(0,0,1)); m.blob((0,-1.45,.50),(.13,.30,.07),6,4,.0)
m.mir(lambda s:(m.eye((s*.23,-1.34,.80),.075),[m.spike((s*.13,-1.42-.14*i,.54),(s*.14,-1.44-.14*i,.36),.035,3,.98,.8) for i in range(3)],m.tube([(s*.16,-1.05,.84),(s*.30,-.72,1.10),(s*.34,-.36,1.42)],[.085,.07,.01],5,.97),m.spike((s*.26,-1.10,.62),(s*.62,-.78,.70),.08,4),kanat(m,s,(.34,.02,.34),1.75,-.12,a=.75),m.tube([(s*.34,.15,-.30),(s*.56,.05,-.62),(s*.46,-.22,-.86)],[.16,.13,.08],6,.93,3)))
m.mir(lambda s:[m.spike((s*(.36+.10*j),-.24,-.86),(s*(.34+.13*j),-.52,-1.00),.045,4,.98,.9,3) for j in range(3)]); m.plate([(0,2.0,.0),(-.26,2.32,.02),(0,2.66,.05),(.26,2.32,.02)],(0,0,1),.08,.95,.4,0,(0,0,1)); m.bitir()
# ---- DEV: taş pehlivan (yumruklu dev)
m=M('pehlivan'); g=np.random.default_rng(9)
def kaya(c,r,a=.94,mo=0,sd=1): m.blob(c,r,7,5,a,mo,V3(*c),jit=.07,sq=.85,seed=sd)
kaya((0,0,.28),(.72,.50,.56),sd=2); kaya((0,.03,-.34),(.46,.38,.34),sd=3); m.blob((0,-.20,.24),(.44,.40,.40),8,5,.0); m.blob((0,0,-.05),(.50,.40,.22),8,4,.05)
for i in range(6): t=2*pi*i/6; m.plate([(cos(t+q)*.30,-.55,.26+sin(t+q)*.30) for q in(-.42,.42)]+[(cos(t+q)*.56,-.44,.26+sin(t+q)*.50) for q in(.40,-.40)],(cos(t)*.5,-1,sin(t)*.5),.16,.95,.1,0,(cos(t),-1,sin(t)))
kaya((0,-.20,.98),(.27,.28,.27),sd=4); m.mir(lambda s:(m.plate([(s*.05,-.47,1.03),(s*.19,-.43,1.08),(s*.19,-.43,1.00),(s*.06,-.48,.98)],(0,-1,0),.05,.0,.0),kaya((s*.80,0,.62),(.36,.36,.34),sd=5),kaya((s*1.16,-.12,.14),(.23,.24,.32),sd=6),m.blob((s*1.14,-.10,-.10),(.18,.18,.12),7,4,.05),kaya((s*1.20,-.36,-.42),(.36,.40,.36),sd=7),m.spike((s*.86,.05,.92),(s*1.10,.12,1.36),.13,5),m.spike((s*.62,.20,.84),(s*.70,.34,1.24),.11,5)))
for i in range(4): m.plate([(-.44+.29*i-.13,-.02,-.62),(-.44+.29*i+.13,-.02,-.62),(-.44+.29*i+.08,.06,-1.02-.12*(i%2)),(-.44+.29*i-.08,.06,-1.02)],(0,-1,.1),.12,.9,.3,4,(0,0,1))
m.bitir()
bpy.ops.export_scene.gltf(filepath='/home/claude/game/work/foes.glb',export_format='GLB',export_yup=True,export_vertex_color='NAME',export_vertex_color_name='Color',export_materials='PLACEHOLDER')
