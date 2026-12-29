# Dinamik varlıklar: usturlap halkaları, kılıç, kor-taş (düşman)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
sys.argv=['x']
from geo import *
import geo
def ring(acc,r,wd,th,n=96,cut=None,prof=None,mat=0,uvs=1.,bev=.01):
    # halka: genişlik ekseni z, kalınlık radyal
    C=2*pi*r
    if cut is None:
        P=[(-wd/2,th/2-bev),(-wd/2+bev,th/2),(-wd*.30,th/2),(-wd*.27,th/2-bev),(wd*.27,th/2-bev),(wd*.30,th/2),(wd/2-bev,th/2),(wd/2,th/2-bev),(wd/2,-th/2+bev),(wd/2-bev,-th/2),(-wd/2+bev,-th/2),(-wd/2,-th/2+bev)]
        pts=[[((r+q[1])*cos(2*pi*j/n),(r+q[1])*sin(2*pi*j/n),q[0]) for j in range(n)] for q in P+[P[0]]]
        grid(acc,pts,lambda i,j:(j/n*C*uvs,i/len(P)*(2*wd+2*th)*uvs),mat,[[(.7,1. if i in(1,6) else 0,0,1)]*n for i in range(len(P)+1)],closeu=True)
def ticks(acc,r,n,z,h,big=5,l=.05):
    for i in range(n):
        a=2*pi*i/n; L=l*(1.7 if i%big==0 else 1); w=.008*(1.5 if i%big==0 else 1)
        prism(acc,box(-w,z-L/2,w,z+L/2),lambda u,v,d:((r+d)*cos(a)-u*sin(a),(r+d)*sin(a)+u*cos(a),v),h,-.004,.003,back=False,tint=.9)
def pierced(acc,r,wd,th,n):   # yıldız ajurlu tutulum kuşağı
    C=2*pi*r;s=C/n;a=wd*.30
    st=unary_union([box(-a,-a,a,a),affinity.rotate(box(-a,-a,a,a),45)])
    for i in range(n):
        for h in(0,1):
            q=box(-s/2,-wd/2,0,wd/2) if h==0 else box(0,-wd/2,s/2,wd/2); q=q.difference(st)
            for p in polys(q):
                P=clean(p.exterior.coords); prism(acc,Polygon(P),lambda u,v,d:((r+d)*cos((i*s+u)/r),(r+d)*sin((i*s+u)/r),v),th/2,-th/2,.006,uv=lambda u,v:(u+i*s,v),tint=.7)
import bpy
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
os.environ['X']='1'
import importlib.util; 
def finish(acc,name,wn=True):
    me=bpy.data.meshes.new(name); me.from_pydata(acc.v,[],acc.f); uv=me.uv_layers.new(name='UVMap'); uv.data.foreach_set('uv',np.array([q for u in acc.uv for q in u],np.float32).ravel())
    ca=me.color_attributes.new('Color','BYTE_COLOR','POINT'); ca.data.foreach_set('color',np.array(acc.c,np.float32).ravel())
    for i in range(max(acc.m)+1): me.materials.append(bpy.data.materials.get(f'm{i}') or bpy.data.materials.new(f'm{i}'))
    me.polygons.foreach_set('material_index',acc.m); me.polygons.foreach_set('use_smooth',[wn]*len(acc.f)); o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o)
    import bmesh; bm=bmesh.new(); bm.from_mesh(me); 
    if not name.startswith('husk') or name>'husk1': bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>4]); bm.to_mesh(me); bm.free()
    if wn:
        bpy.context.view_layer.objects.active=o; m=o.modifiers.new('w','WEIGHTED_NORMAL'); m.weight=100; bpy.ops.object.modifier_apply(modifier='w')
    print(name,sum(len(p.vertices)-2 for p in me.polygons))
# --- usturlap (yarıçap 2.4)
a=Acc(); ring(a,2.42,.20,.09,128); ticks(a,2.465,72,0,.012,6,.09)
for k in range(4):   # ibre çiçekleri
    an=k*pi/2; lathe(a,[(0,0),(.09,0),(.10,.03),(.06,.06),(.045,.12),(.085,.18),(.10,.24),(.05,.33),(.012,.46),(0,.5)],(2.46*cos(an),2.46*sin(an),0),0,14,np.array([[-sin(an),0,cos(an)],[cos(an),0,sin(an)],[0,1,0]]),tint=.9)
finish(a,'ring0')
a=Acc(); ring(a,2.12,.13,.06,112); ticks(a,2.15,60,0,.010,5,.05); ring(a,2.12,.05,.13,112); finish(a,'ring1')
a=Acc(); pierced(a,1.84,.36,.035,28)
for z in(-.19,.19):
    b0=len(a.v); ring(a,1.84,.045,.06,112); a.v[b0:]=[(x,y,q+z) for x,y,q in a.v[b0:]]
finish(a,'ring2')
a=Acc(); ring(a,1.50,.09,.05,96); ticks(a,1.524,48,0,.008,4,.04)
for k in range(9):    # alev biçimli yıldız ibreleri (rete)
    an=k*2*pi/9+.13*(k%3); l=.30+.09*(k%2)
    P=[(-.05,0),(.05,0),(.06,.10),(.02,.17),(.035,.24),(.0,l),(-.012,.25),(-.05,.16),(-.03,.08)]
    prism(a,Polygon(P),lambda u,v,d:((1.48-v)*cos(an)-u*sin(an),(1.48-v)*sin(an)+u*cos(an),d),.012,-.012,.005,tint=.9)
finish(a,'ring3')
a=Acc(); ring(a,1.12,.07,.04,80); ring(a,1.12,.03,.075,80); finish(a,'ring4')
# --- çatal taşıyıcı: kaide üstünden yükselen C-yay
a=Acc(); rr=2.78
def tube(acc,path,rad,seg=12,mat=0,uvs=1.):
    pts=[];n=len(path);L_=0
    for i in range(n):
        t=np.subtract(path[min(i+1,n-1)],path[max(i-1,0)]);t=t/np.linalg.norm(t); up=np.array([0,1,0.]) if abs(t[1])<.9 else np.array([1.,0,0]); s=np.cross(t,up);s/=np.linalg.norm(s);q=np.cross(s,t); r=rad(i/(n-1)); r=(r,r) if not isinstance(r,tuple) else r
        pts.append([tuple(np.array(path[i])+s*cos(2*pi*j/seg)*r[0]+q*sin(2*pi*j/seg)*r[1]) for j in range(seg)])
    grid(acc,pts,lambda i,j:(j/seg*.4*uvs,i/n*4*uvs),mat,[[(.7,0,0,1)]*seg]*n,closeu=True)
A0,A1=-pi/2-1.25,-pi/2+1.25
tube(a,[(rr*cos(A0+(A1-A0)*i/48),0,rr*sin(A0+(A1-A0)*i/48)) for i in range(49)],lambda t:(.085+.05*sin(pi*t),.06+.03*sin(pi*t)))
for s,an in((-1,A0),(1,A1)):
    c=(rr*cos(an),0,rr*sin(an)); d=-np.array([cos(an),0,sin(an)]); ax=np.stack([np.array([0,1.,0]),np.cross(d,[0,1.,0]),d],1)
    lathe(a,[(0,-.16),(.10,-.16),(.13,-.08),(.13,.02),(.08,.06),(.07,.14),(.10,.18),(.06,.24),(.03,.33),(0,.36)],c,0,16,ax,tint=.9)
lathe(a,[(0,-3.1),(.62,-3.1),(.62,-3.04),(.50,-2.99),(.30,-2.93),(.2,-2.84),(.17,-2.76),(.24,-2.70),(.24,-2.62),(.12,-2.60),(0,-2.6)],(0,0,0),0,24,tint=.8)
finish(a,'cradle')
# --- kılıç: yelmanlı kavisli namlu; +z yönünde, sırt -x
a=Acc(); NL=56; Ln=1.72; sec=[]; col=[]
def spine(t): return (-.19*t**2.1, 0., t*Ln)
for i in range(NL+1):
    t=i/NL; wd=.135*(1-.14*t); 
    y=max(0,(t-.66)/.10); wd+= .034*min(1,y)*(1 if t<.80 else 1)           # yelman genişlemesi
    tip=max(0,(t-.80)/.20); wd*=max(.03,(1-tip**1.7)); thk=.017*(1-.45*t)*max(.12,1-tip**2.5)
    c=np.array(spine(t)); c2=np.array(spine(min(1,t+.01)))-np.array(spine(max(0,t-.01))); T=c2/np.linalg.norm(c2); X=np.array([T[2],0,-T[0]])  # keskin yön +x
    # kesit (x: 0 sırt → 1 ağız , y yarı kalınlık)
    S_=[(0,.55),(.05,1),(.14,1),(.17,.55),(.30,.42),(.43,.55),(.46,1),(.62,.92),(.82,.45),(1,.02)]
    ring_=[(x_,y_) for x_,y_ in S_]+[(x_,-y_) for x_,y_ in S_[::-1]]
    o=.42; sec.append([tuple(c+X*((x_-o)*wd)+np.array([0,1,0])*y_*thk) for x_,y_ in ring_])
    ful=[0,0,.2,1,1,1,.2,0,0,0]; ed=[0,0,0,0,0,0,0,.35,.8,1]; col.append([(e,f,t,1) for e,f in zip(ed,ful)]+[(e,f,t,1) for e,f in zip(ed[::-1],ful[::-1])])
grid(a,sec,lambda i,j:(i/NL*Ln,j/20.),0,col,closeu=True)
# balçak (pirinç)
tube(a,[(x,0,-.035+.06*(x/.22)**2) for x in np.linspace(-.225,.225,21)],lambda t:(.024-.010*sin(pi*t)**.5+.014*math.exp(-((t-.5)/.12)**2),.024-.006*sin(pi*t)+.012*math.exp(-((t-.5)/.12)**2)),12,1,2)
for s in(-1,1): lathe(a,[(0,-.034),(.02,-.03),(.036,-.012),(.036,.012),(.02,.03),(0,.034)],(s*.228,0,.025),1,14,tint=.9)
for s in(-1,1): prism(a,Polygon([(-.040,-.02),(.040,-.02),(.034,.11),(0,.20),(-.034,.11)]),lambda u,v,d,s=s:(u,s*(d+.006),v),.016,0,.005,1,tint=.9)
gx=lambda t:.075*t**2.4
tube(a,[(gx(t),0,-.05-.27*t) for t in np.linspace(0,1,41)],lambda t:((.030+.005*sin(pi*t))*(1+.06*sin(t*110)),(.024+.004*sin(pi*t))*(1+.06*sin(t*110))),12,2,3)
tube(a,[(gx(1)+x,0,-.32-.03*(1-(x/.05-.3)**2)) for x in np.linspace(-.032,.085,11)],lambda t:(.030*math.sqrt(max(.02,1-(2*t-1)**4)),.025*math.sqrt(max(.02,1-(2*t-1)**4))),14,1,2)
lathe(a,[(0,-.012),(.022,-.012),(.028,-.004),(.028,.004),(.022,.012),(0,.012)],(0,0,-.052),1,16,tint=.9)
finish(a,'sword')
# --- kor-taş: küresel Voronoi parçaları
from scipy.spatial import SphericalVoronoi
def husk(name,n,seed,sub):
    r=np.random.default_rng(seed); k=np.arange(n)+.5; p=np.stack([np.cos(pi*(1+5**.5)*k)*np.sin(np.arccos(1-2*k/n)),np.sin(pi*(1+5**.5)*k)*np.sin(np.arccos(1-2*k/n)),1-2*k/n],1)+r.normal(size=(n,3))*.16; p/=np.linalg.norm(p,axis=1)[:,None]
    sv=SphericalVoronoi(p); sv.sort_vertices_of_regions(); a=Acc()
    for i,reg in enumerate(sv.regions):
        q=sv.vertices[reg]; c=q.mean(0); c/=np.linalg.norm(c); q=c+(q-c)*.90
        if np.cross(q[1]-q[0],q[2]-q[0])@c<0: q=q[::-1]
        h=1.10+.55*r.random()**2.2+(0.35 if i%5==0 else 0); m=len(q); jit=1+r.normal(size=m)*.05
        o=[tuple(v*.98*j) for v,j in zip(q,jit)]; mid=[tuple((v*.52+c*.48)*(1.0+(h-1)*.55)*(1+.05*r.normal())) for v in q]; inn=[tuple(v*.60) for v in (c+(q-c)*.8)]
        ap=tuple(c*h+r.normal(size=3)*.06); V=inn+o+mid+[ap,tuple(c*.52)]; cc=(c*.5+.5); C=[(*cc,.0)]*m+[(*cc,.55)]*m+[(*cc,.85)]*m+[(*cc,1.),(*cc,0.)]
        F=[];
        for j in range(m):
            k_=(j+1)%m; F+=[[j,k_,m+k_,m+j]]
            if sub: F+=[[m+j,m+k_,2*m+k_],[m+j,2*m+k_,2*m+j],[2*m+j,2*m+k_,3*m]]
            else: F+=[[m+j,m+k_,3*m]]
            F+=[[k_,j,3*m+1]]
        U=[[(V[x][0]*.5+V[x][1]*.3+i,V[x][2]*.5+V[x][1]*.4) for x in f] for f in F]; a.add(V,F,U,C,0)
    finish(a,name,False)
husk('husk0',22,4,True); husk('husk1',12,4,False)
def fib(n,seed,j=.12):
    r=np.random.default_rng(seed); k=np.arange(n)+.5; p=np.stack([np.cos(pi*(1+5**.5)*k)*np.sin(np.arccos(1-2*k/n)),np.sin(pi*(1+5**.5)*k)*np.sin(np.arccos(1-2*k/n)),1-2*k/n],1)+r.normal(size=(n,3))*j; return p/np.linalg.norm(p,axis=1)[:,None],r
def fr(d): x=np.cross(d,[.3,.2,1.]);x/=np.linalg.norm(x);return x,np.cross(d,x)
def solid(a,c,rings,tip,base=True):   # rings: [(noktalar, a)], tip: (nokta, a)
    m=len(rings[0][0]); V=[tuple(p) for R,_ in rings for p in R]+[tuple(tip[0])]; cc=tuple(c*.5+.5); C=[(*cc,h) for _,h in rings for _ in range(m)]+[(*cc,tip[1])]; F=[]
    for i in range(len(rings)-1):
        for j in range(m): k=(j+1)%m; F.append([i*m+j,i*m+k,(i+1)*m+k,(i+1)*m+j])
    o=(len(rings)-1)*m
    for j in range(m): F.append([o+j,o+(j+1)%m,len(V)-1])
    a.add(V,F,[[(V[x][0]*.5+V[x][1]*.3,V[x][2]*.5+V[x][1]*.4) for x in f] for f in F],C,0)
# ayaz: uzun buz kristalleri
a=Acc(); P,r=fib(24,8)
for i,d in enumerate(P):
    x,y=fr(d); L=r.uniform(1.05,1.35) if i%3 else r.uniform(1.5,1.95); w=r.uniform(.13,.21); m=5; ph=r.random()*6; R=lambda q,s:[d*q+(x*cos(ph+2*pi*j/m)+y*sin(ph+2*pi*j/m))*w*s for j in range(m)]
    solid(a,d,[(R(.42,.7),0.),(R(.72,1.1),.55),(R(L*.80,.85),.85)],(d*L+x*w*.4,1.))
finish(a,'husk2',False)
# zehir: şişkin kabarcıklar ve dikenler
a=Acc(); P,r=fib(18,5,.08)
for i,d in enumerate(P):
    x,y=fr(d); w=r.uniform(.25,.36); m=7; R=lambda q,s:[d*q+(x*cos(2*pi*j/m)+y*sin(2*pi*j/m))*w*s for j in range(m)]
    solid(a,d,[(R(.50,.55),0.),(R(.68,1.),.35),(R(.84,1.02),.62),(R(1.0,.66),.8)]+([(R(1.05,.22),.7)] if i%3==0 else []),(d*(1.45 if i%3==0 else 1.10),1.))
finish(a,'husk3',False)
# gölge: iç içe orak bıçaklı çark
a=Acc()
for k,(ax,n,ro) in enumerate((((0,0,1),7,1.5),((1,0,.2),6,1.25),((.1,1,0),6,1.25))):
    ax=np.array(ax,float);ax/=np.linalg.norm(ax);x,y=fr(ax)
    for i in range(n):
        t=2*pi*i/n; rad=lambda q,dt:(x*cos(t+dt)+y*sin(t+dt))*q; cur=[(.50,0.,.10,.10),(.78,.12,.13,.07),(1.05,.34,.10,.045)]; d=rad(1,.2); R=[([rad(q,dt)+tv for tv in (rad(1,dt+pi/2)*w,ax*h,rad(1,dt-pi/2)*w,-ax*h)],aa) for (q,dt,w,h),aa in zip(cur,(0.,.45,.8))]
        solid(a,d/np.linalg.norm(d),R,(rad(ro,.78),1.))
finish(a,'husk4',False)
# demir: perçinli zırh plakaları ve dikenler
a=Acc(); g=(1+5**.5)/2; D12=np.array([(0,s,t*g) for s in(1,-1) for t in(1,-1)]+[(s,t*g,0) for s in(1,-1) for t in(1,-1)]+[(t*g,0,s) for s in(1,-1) for t in(1,-1)],float); D12/=np.linalg.norm(D12,axis=1)[:,None]
for d in D12:
    nb=[e for e in D12 if .3<e@d<.9]; x,y=fr(d); nb.sort(key=lambda e:math.atan2(e@y,e@x)); cs=[]
    for i in range(5): v=d+nb[i]+nb[(i+1)%5]; cs.append(v/np.linalg.norm(v))
    R=lambda s,q:[(d*(d@c)+(c-d*(d@c))*s)*q for c in cs]
    solid(a,d,[(R(.78,.62),0.),(R(.90,.98),.5),(R(.88,1.08),.78),(R(.60,1.13),.80),(R(.30,1.12),.7),(R(.20,1.22),.9)],(d*1.62,1.))
finish(a,'husk5',False)
# dev: kırık taç ve kalın kabuk
husk('husk6',30,21,True); o=bpy.data.objects['husk6']; me=o.data; a=Acc(); P,r=fib(13,3,.05)
for i,d in enumerate(P):
    if d[2]<-.35: continue
    x,y=fr(d); w=.17; m=6; bend=np.array([0,0,1.])*.55; R=lambda q,s:[d*q+bend*(q-.9)**2*.9+(x*cos(2*pi*j/m)+y*sin(2*pi*j/m))*w*s for j in range(m)]
    solid(a,d,[(R(.70,1.1),.1),(R(1.12,1.),.7),(R(1.5,.62),.9)],(d*2.0+bend*1.1,1.))
finish(a,'husk6b',False); h=bpy.data.objects['husk6b']
for q in bpy.context.selected_objects: q.select_set(False)
h.select_set(True); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.join()
bpy.ops.export_scene.gltf(filepath='work/props.glb',export_format='GLB',export_yup=True,export_vertex_color='NAME',export_vertex_color_name='Color',export_materials='PLACEHOLDER')
