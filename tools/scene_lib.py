# Mekân kurucu: temizleme, köşe GI pişirme, çarpışma alanı, bitki, sektörlere ayırma ve paketleme
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from geo import *
import geo,bpy,bmesh,json,zlib,base64,time,cv2
from mathutils import Vector,Euler
from mathutils.bvhtree import BVHTree
from scipy.spatial import cKDTree
KN=['stone','tile','relief','wood','tent','canvas','carpet','dirt','lead','gold','marble','leaf','petal','plaster','lawn','lamp','sand','books','ice','bark','cobble','brick','roof','basalt','celik','asfalt','kamuflaj','beton','cuval','mozaik','vitrin','siva']; K={k:i for i,k in enumerate(KN)}; D2=math.radians
def mean(n): im=cv2.imread(f'work/doku/{n}_A.png')[::8,::8,::-1]/255.; return tuple((im**2.2).mean((0,1)))
def obj(acc,name,mats):
    me=bpy.data.meshes.new(name); me.from_pydata(acc.v,[],acc.f); uv=me.uv_layers.new(name='UVMap'); uv.data.foreach_set('uv',np.array([q for u in acc.uv for q in u],np.float32).ravel())
    ca=me.color_attributes.new('Color','BYTE_COLOR','POINT'); ca.data.foreach_set('color',np.array(acc.c,np.float32).ravel())
    for m in mats: me.materials.append(m)
    me.polygons.foreach_set('material_index',acc.m); me.polygons.foreach_set('use_smooth',[True]*len(acc.f)); o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o); return o
def mat(n,c):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=.9; b.inputs['Specular IOR Level'].default_value=.1; return m
def purge(o):
    bm=bmesh.new(); bm.from_mesh(o.data); bvh=BVHTree.FromBMesh(bm,epsilon=0); dirs=[Vector(d).normalized() for d in[(a,b,c) for a in(-1,0,1) for b in(-1,0,1) for c in(-1,0,1) if (a,b,c)!=(0,0,0)]]; dead=[]
    for f in bm.faces:
        n=f.normal; c=f.calc_center_median(); vis=False
        if n.length<.5: dead.append(f);continue
        for p in [c]+[c.lerp(v.co,.96) for v in f.verts]:
            q=p+n*.003
            if any(bvh.ray_cast(q,d,.35)[0] is None for d in[n]+[x for x in dirs if x.dot(n)>.25]): vis=True;break
        if c.z<-.25 and n.z<-.5 and math.hypot(c.x,c.y)<14: vis=False
        if not vis: dead.append(f)
    print('yüz',len(bm.faces),'atılan',len(dead)); bmesh.ops.delete(bm,geom=dead,context='FACES'); bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>4])
    for e in bm.edges:
        if len(e.link_faces)==2 and e.calc_face_angle(0)>D2(50): e.smooth=False
    bm.to_mesh(o.data); bm.free()
def finish(A,name,th,sun,suncol,sky,lamps,spp=96,rad=(14.2,900,220,130),grass=(6000,.10),ivy=(),target=(0,0,3),soft=None,leaves=(),inner=14):
    t0=time.time(); os.makedirs('work',exist_ok=True); E=obj(A,'env',[mat(k,mean(k)) for k in KN]); purge(E); bpy.context.view_layer.objects.active=E; E.select_set(True); m=E.modifiers.new('w','WEIGHTED_NORMAL'); m.weight=100; m.keep_sharp=True; bpy.ops.object.modifier_apply(modifier='w')
    bvh_=lambda o:BVHTree.FromPolygons([v.co for v in o.data.vertices],[p.vertices for p in o.data.polygons]); EB=bvh_(E)
    if soft is not None and soft.v:   # çarpışmasız ince ayrıntılar (çiçek, kumaş, asılı kandil): zemin haritasına girmez
        So=obj(soft,'soft',[E.data.materials[i] for i in range(len(KN))]); 
        for o in bpy.data.objects:o.select_set(o in(E,So))
        bpy.context.view_layer.objects.active=E; bpy.ops.object.join()
    T_=Acc(); r0,r1,na,nr=rad; R=[r0*(r1/r0)**(i/(nr-1)) for i in range(nr)]; pts=[[(r*sin(j*2*pi/na),r*cos(j*2*pi/na),th(r*sin(j*2*pi/na),r*cos(j*2*pi/na))) for j in range(na)] for r in R]; grid(T_,pts,lambda i,j:(0,0),0,closeu=True); To=obj(T_,'terrain',[mat('rock',(.30,.25,.20))])
    if To.data.polygons[0].normal.z<0: To.data.flip_normals()
    me=E.data; S=bpy.context.scene; print('üçgen',sum(len(p.vertices)-2 for p in me.polygons),'yaprak',len(leaves),flush=True)
    if os.environ.get('PV'): bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(f'work/{name}_pv.blend')); return
    # --- GI
    px=np.fromfile(f'work/sky{sky}.f32',np.float32).reshape(512,1024,4); v,u=np.mgrid[0:512,0:1024]; t_=((v+.5)/512-.5)*pi; ph=((u+.5)/1024-.5)*2*pi; x=-np.cos(ph)*np.cos(t_);y=-np.sin(ph)*np.cos(t_);z=np.sin(t_); uu=(np.arctan2(-y,x)/(2*pi)+.5)*1024-.5; vv=(np.arcsin(np.clip(z,-1,1))/pi+.5)*512-.5
    im=bpy.data.images.new('sky',1024,512,float_buffer=True,is_data=True); im.pixels.foreach_set(cv2.remap(px,uu.astype(np.float32),vv.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP).ravel()); im.update()
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes['Background']; t=nt.nodes.new('ShaderNodeTexEnvironment'); t.image=im; nt.links.new(t.outputs[0],bg.inputs[0])
    sv=Vector((sun[0],-sun[2],sun[1])); l=bpy.data.lights.new('s','SUN'); l.energy=max(suncol); l.color=[c/max(suncol) for c in suncol]; l.angle=.009; so=bpy.data.objects.new('s',l); S.collection.objects.link(so); so.rotation_euler=sv.to_track_quat('Z','Y').to_euler(); LO=[]
    for (lx,ly,lz,e) in lamps: p=bpy.data.lights.new('c','POINT'); p.energy=e; p.shadow_soft_size=.25; o=bpy.data.objects.new('c',p); S.collection.objects.link(o); o.location=(lx,ly,lz); LO.append(o)
    S.render.engine='CYCLES'; S.cycles.samples=spp; S.cycles.max_bounces=4; S.cycles.diffuse_bounces=4; S.cycles.sample_clamp_indirect=6; at=me.color_attributes.new('bk','FLOAT_COLOR','POINT'); me.color_attributes.active_color=at; bpy.context.view_layer.objects.active=E
    for o in S.objects: o.select_set(o==E)
    nv=len(me.vertices)
    def bake(f): bpy.ops.object.bake(type='DIFFUSE',pass_filter=f,target='VERTEX_COLORS'); a=np.empty(nv*4,np.float32); me.color_attributes['bk'].data.foreach_get('color',a); return a.reshape(-1,4)[:,:3].copy()
    for o in LO:o.hide_render=True
    a=bake({'INDIRECT'}); so.hide_render=True; b=bake({'DIRECT'}); A_=(a+b)*pi
    for o in LO:o.hide_render=False
    bg.inputs[1].default_value=0; B_=bake({'DIRECT','INDIRECT'}).mean(-1)*pi; print('pişirme',round(time.time()-t0),'sn',flush=True)
    co=np.empty(nv*3,np.float32); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); no=np.empty(nv*3,np.float32); me.vertices.foreach_get('normal',no); no=no.reshape(-1,3); cl=np.empty(nv*4,np.float32); me.color_attributes['Color'].data.foreach_get('color',cl); fi=np.where(cl.reshape(-1,4)[:,1]<.5)[0]; T=cKDTree(co[fi]); A2=A_.copy();B2=B_.copy()
    KD=T.query(co[fi],k=min(48,len(fi)),distance_upper_bound=1.1)[1]
    for i,nb in zip(fi,KD):
        q=fi[nb[nb<len(fi)]]; q=q[(no[q]@no[i])>.8]
        if len(q)>4:
            m=np.median(A_[q],0)
            if A_[i].max()<.45*m.max(): A2[i]=m*.9; B2[i]=max(B_[i],np.median(B_[q])*.9)
    ma,mb=float(np.percentile(A2,99.8)),float(max(1e-6,np.percentile(B2,99.3))); k=me.attributes.new('_lma','FLOAT_VECTOR','POINT'); k.data.foreach_set('vector',np.sqrt(np.clip(A2/ma,0,1)).astype(np.float32).ravel()); k=me.attributes.new('_lmb','FLOAT','POINT'); k.data.foreach_set('value',np.sqrt(np.clip(B2/mb,0,1)).astype(np.float32)); me.color_attributes.remove(me.color_attributes['bk']); me.color_attributes.active_color=me.color_attributes['Color']
    # --- bitki + çarpışma
    TB=bvh_(To); gr=[]; r_=random.Random(9)
    for i in range(grass[0]):
        ph=r_.uniform(-pi,pi); r=r_.choice([r_.uniform(9,14),r_.uniform(14,24),r_.uniform(14,19)]); x,y=r*sin(ph),r*cos(ph)
        if fbm(x*.6,y*.6,8)<grass[1]: continue
        a_,b_=(o.ray_cast(Vector((x,y,1.2)),Vector((0,0,-1)),9)[0] for o in(EB,TB)); zc=max([h.z for h in(a_,b_) if h is not None],default=None)
        if zc is None or zc>.25 or zc<-3: continue
        gr.append([x,zc,-y,r_.uniform(.5,1.2)*(1 if r>14 else .6)])
    iv=[]
    for (x,y,z,nx,ny,nz,s) in leaves: iv.append([x,z,-y,nx,nz,-ny,s])
    for (ph0,zt,rr,ln) in ivy:
        for _ in range(4):
            ph=ph0+r_.gauss(0,.03); g=0; z=zt
            for i in range(int(ln/.05)):
                z-=.05; g=g*.95+r_.gauss(0,.12); ph+=g*.004
                for _ in range(2):
                    p2=ph+r_.gauss(0,.009); o=Vector((rr*sin(p2),rr*cos(p2),z+r_.gauss(0,.1))); h=EB.ray_cast(o,Vector((sin(p2),cos(p2),0)),8)
                    if h[0] is not None: n=h[1] if h[1].dot(o-h[0])>0 else -h[1]; iv.append([h[0].x,h[0].z,-h[0].y,n.x,n.z,-n.y,r_.uniform(.6,1.25)])
    pl=np.array(iv,'<f4').tobytes()+np.array(gr,'<f4').tobytes()
    N=144;NY=48;s=.25;O=(-18,-1,-18); D=np.zeros((NY,N,N),np.uint8); dirs=[Vector(d).normalized() for d in((.3,.9,.2),(-.8,.35,.3),(.5,-.7,.4),(.1,.2,.97),(-.4,-.5,-.6))]
    for iy in range(NY):
        for iz in range(N):
            for ix in range(N):
                p=Vector((O[0]+(ix+.5)*s,-(O[2]+(iz+.5)*s),O[1]+(iy+.5)*s)); h=EB.find_nearest(p,1.3); d=1.27
                if h[0] is not None:
                    d=h[3]
                    if d<.95:
                        vt=0
                        for r in dirs: k=EB.ray_cast(p,r,40); vt+=1 if k[0] is not None and k[1].dot(r)>0 else -1
                        if vt>1: d=-d
                D[iy,iz,ix]=int(round(min(1.27,max(-1.27,d))*100))+128
    M=288;H=np.full((M,M),-3.,np.float32)
    for iz in range(M):
        for ix in range(M):
            o=Vector((-18+(ix+.5)*.125,18-(iz+.5)*.125,1.25)); hs=[x.ray_cast(o,Vector((0,0,-1)),30)[0] for x in(EB,TB)]; H[iz,ix]=max([h.z for h in hs if h is not None],default=-3)
    hh=((np.clip(H,-3,1.25)+3)*200).round().astype('<u2'); zz=lambda b:base64.b64encode(zlib.compress(b,9)).decode(); json.dump({'n':N,'ny':NY,'s':s,'o':O,'sdf':zz(D.tobytes()),'m':M,'h':zz(hh.tobytes())},open(f'work/{name}_col.json','w'))
    # --- sektörlere ayır ve aktar
    n=len(me.polygons); c=np.empty(n*3,np.float32); me.polygons.foreach_get('center',c); c=c.reshape(-1,3); mi=np.empty(n,np.int32); me.polygons.foreach_get('material_index',mi); r=np.hypot(c[:,0],c[:,1]); sc=(np.floor((np.arctan2(c[:,0],c[:,1])/(2*pi)+.5/6)*6)%6).astype(int); sc[(r<9.5)]=6; key=mi*8+sc; used=sorted(set(key)); nm=[f'{KN[k//8]}_{k%8}' for k in used]; me.materials.clear()
    for x in nm: me.materials.append(bpy.data.materials.new(x))
    me.polygons.foreach_set('material_index',np.searchsorted(used,key).astype(np.int32)); me.update()
    for o in list(S.objects): 
        if o.type=='LIGHT': bpy.data.objects.remove(o)
        else: o.select_set(o==E)
    bpy.context.view_layer.objects.active=E; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.separate(type='MATERIAL'); bpy.ops.object.mode_set(mode='OBJECT')
    for o in bpy.data.objects:
        if o.name!='terrain': o.name=o.data.name=o.material_slots[o.data.polygons[0].material_index].name
    bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(f'work/{name}.blend'))
    bpy.ops.export_scene.gltf(filepath=f'work/{name}.glb',export_format='GLB',export_yup=True,export_vertex_color='NAME',export_vertex_color_name='Color',export_materials='PLACEHOLDER',export_attributes=True)
    json.dump({'a':ma,'b':1.35,'ivy':len(iv),'grass':len(gr),'plants':base64.b64encode(pl).decode()},open(f'work/{name}_meta.json','w')); print(name,'üçgen',sum(len(p.vertices)-2 for o in bpy.data.objects if o.type=='MESH' for p in o.data.polygons),'çim',len(gr),'süre',round(time.time()-t0))
# ---- ortak parçalar
def cyl(R): return lambda u,v,d:((R-d)*sin(u/R),(R-d)*cos(u/R),v)
def slab(A,a0,a1,ra,rb,d=0.,mat=0,uv=None,bev=.02,sub=2,thk=.3,**k):
    P=[(a0+(a1-a0)*i/sub,ra) for i in range(sub+1)]+[(a1-(a1-a0)*i/sub,rb) for i in range(sub+1)]; rm=(ra+rb)/2; prism(A,Polygon([(p*rm,r) for p,r in P]),lambda u,v,dd:(v*sin(u/rm),v*cos(u/rm),dd),d,d-thk,bev,mat,uv,back=False,**k)
def bx(A,c,s,mat,rot=0.,tilt=0.,bev=.02,uv=None,**k):  # merkez, boyut (x,y,z)
    M=np.array(Euler((tilt,0,rot)).to_matrix()); sc=k.pop('uvs',1.); o=rnd.random()*5
    L=s[0]>=s[1]; f=lambda u,v,d:tuple(np.array(c)+M@np.array([u,v,d])); prism(A,box(-s[0]/2,-s[1]/2,s[0]/2,s[1]/2),f,s[2]/2,-s[2]/2,bev,mat,uv or ((lambda a,b:(a*sc+o,b*sc)) if L else (lambda a,b:(b*sc+o,a*sc))),**k)
def rod(A,p,q,r,mat,seg=8,uvs=1.,tint=.6,r2=None):
    p,q=np.array(p,float),np.array(q,float); d=q-p; L=np.linalg.norm(d); d/=L; x=np.cross(d,[.3,.2,1.]);x/=np.linalg.norm(x); R=np.stack([x,np.cross(d,x),d],1); r2=r if r2 is None else r2; lathe(A,[(0,0),(r*.9,0),(r,.02*min(1,L))]+[(r+(r2-r)*i/3,.02*min(1,L)+(L-.04*min(1,L))*i/3) for i in(1,2,3)]+[(r2*.9,L),(0,L)],p,mat,seg,R,uvs,tint)
def alem(A,p,s=1.,mat=K['gold']):   # hilalli tepelik
    lathe(A,[(0,-.02*s),(.05*s,0),(.03*s,.05*s),(.09*s,.13*s),(.03*s,.21*s),(.055*s,.27*s),(.022*s,.32*s),(.018*s,.40*s),(0,.41*s)],p,mat,12,tint=.9); c=np.array(p)+[0,0,.52*s]; n=16
    P=[];
    for i in range(n+1):
        t=D2(-118+236*i/n)-pi/2; w=.050*s*max(.04,cos((i/n-.5)*pi)**.8); R=.125*s; P.append([tuple(c+np.array([cos(t)*(R+a*w),b*.016*s*max(.15,w/(.05*s)),sin(t)*(R+a*w)])) for a,b in((1,0),(0,1),(-1,0),(0,-1))])
    grid(A,P,lambda i,j:(i*.05,j*.05),mat,[[(.9,0,0,1)]*4]*(n+1),closeu=True)

# ---- 1.5 parçaları
def fl(x,y): return (sin(x)*y,cos(x)*y)
def ringwall(A,R,TH,H,ops,mat=0,z0=0.,course=(.42,.52),width=(.85,1.45),d=0.,jit=.012,dirt=.6,bev=.03):   # ops: u düzleminde (yay uzunluğu) çokgen birleşimi
    W=cyl(R); C=2*pi*R; z=z0
    while z<H-.05:
        h=rnd.uniform(*course); h=H-z if H-z-h<.25 else h; u=-C/2
        while u<C/2-.02:
            u1=min(C/2,u+rnd.uniform(*width)); u1=C/2 if C/2-u1<.4 else u1; m=(u+u1)/2
            for p in polys(Polygon([(u,z),(m,z),(u1,z),(u1,z+h),(m,z+h),(u,z+h)]).difference(ops)):
                if p.area>.015: prism(A,chip(p),W,d+rnd.gauss(0,jit),-TH,bev,mat,dirt=max(0,1-z/1.8)*dirt)
            u=u1
        z+=h
def arcop(R,ph,w,spring,base=-.1,extra=0.): return affinity.translate(arch_poly(w,spring,extra=extra,base=base) if not extra else unary_union([Polygon(arch_curve(w,spring,extra=extra)).buffer(0),box(-w-extra,base,w+extra,spring+.001)]),ph*R,0)
def blob(A,c,r,mat,uvs=1.2,rough=.22,seg=(14,9),sz=.85,seed=0.,col=None,uv=None):   # yaprak topağı
    P=[]
    for i in range(seg[1]+1):
        t=-pi/2+pi*i/seg[1]; row=[]
        for j in range(seg[0]): a=2*pi*j/seg[0]; n=np.array([cos(t)*sin(a),cos(t)*cos(a),sin(t)]); q=r*(1+rough*fbm(*(n*1.9+seed+np.array(c)*.7),3)*2); row.append(tuple(np.array(c)+n*q*np.array([1,1,sz])))
        P.append(row)
    grid(A,P,uv or (lambda i,j:(j/seg[0]*2*pi*r*uvs*.5,i/seg[1]*pi*r*uvs*.5)),mat,[[(rnd.uniform(.3,.9),0,.15*(1-i/seg[1]),1)]*seg[0] for i in range(seg[1]+1)],closeu=True)
def cypress(A,x,y,h,r,z=0.,lv=None):
    rod(A,(x,y,z-.3),(x,y,z+h*.2),r*.16,3,7); P=[]; n=14; m=16
    for i in range(m+1):
        q=i/m; R_=r*(sin(pi*min(1,q*1.02+.02)**.62)**.8)*(1-.25*q)+.01; P.append([(x+sin(j/n*2*pi+q*3)*R_*(1+.30*fbm(j*.9+x,i*.7,y,2)),y+cos(j/n*2*pi+q*3)*R_*(1+.30*fbm(j*.9+x,i*.7,y,2)),z+h*(.10+.90*q)) for j in range(n)])
    grid(A,P,lambda i,j:(j/n*3*r,i/m*h*.55),KN.index('leaf'),[[(rnd.uniform(.2,.75),0,.35*(1-i/m),1)]*n for i in range(m+1)],closeu=True)
    if lv is not None:
        for _ in range(int(90*h*r)):
            i=rnd.random()*m*.97;j=rnd.randrange(n);k=int(i);p=np.array(P[k][j])*(1-i%1)+np.array(P[k+1][j])*(i%1); nn=np.array([p[0]-x,p[1]-y,.35*r]);nn/=np.linalg.norm(nn); lv.append((*(p+nn*.03),*nn,rnd.uniform(1.2,2.2)))
def column(A,x,y,z,h,r,mat,cap=None):
    lathe(A,[(0,0),(r*1.7,0),(r*1.7,.10),(r*1.35,.16),(r*1.25,.24),(r,.30)]+[(r*(1-.06*i/5),.30+(h-.75)*i/5) for i in range(1,6)]+[(r*1.10,h-.44),(r*1.0,h-.40),(r*1.15,h-.28),(r*1.6,h-.12),(r*1.75,h-.06),(r*1.75,h),(0,h)],(x,y,z),mat,16,uvs=.7,tint=.75)
    for zz in(.28,h-.43): lathe(A,[(r*1.02,-.03),(r*1.18,-.015),(r*1.18,.015),(r*1.02,.03)],(x,y,z+zz),K['gold'],16)
def strip(A,P,mat,uv,col=(.7,0,0,1)):   # iki yüzlü şerit/kumaş
    C_=[[col]*len(P[0])]*len(P); grid(A,P,uv,mat,C_); grid(A,P,uv,mat,C_,flip=True)
def hang(A,p,z1,s=1.,fires=None,kind='lamp'):   # zincirli mozaik kandil
    x,y,z=p; rod(A,(x,y,z+.24*s),(x,y,z1),.008,K['gold'],4); lathe(A,[(.03*s,-.20*s),(.10*s,-.16*s),(.17*s,-.05*s),(.18*s,.03*s),(.13*s,.13*s),(.06*s,.18*s)],p,K[kind],14,uvs=1,tint=.7); lathe(A,[(0,-.30*s),(.02*s,-.27*s),(.015*s,-.23*s),(.05*s,-.20*s),(.035*s,-.185*s)],p,K['gold'],10); lathe(A,[(.075*s,.165*s),(.08*s,.18*s),(.04*s,.22*s),(.015*s,.27*s),(0,.28*s)],p,K['gold'],10)
def pot(A,x,y,z,s,mat,uvs=1.5): lathe(A,[(0,0),(.09*s,0),(.12*s,.02*s),(.24*s,.18*s),(.25*s,.28*s),(.17*s,.42*s),(.09*s,.50*s),(.10*s,.58*s),(.13*s,.60*s),(.10*s,.60*s),(.06*s,.5*s)],(x,y,z),mat,14,uvs=uvs,tint=rnd.uniform(.5,.95))
def pal(k): return lambda i,j,n=1:(k/8+.02+.08*((j*.37)%1),.15+.6*((i*.3)%1))
