# Uygulama ikonu: profilden akıncı, arkasında altın hilal ve sancak. python3 tools/ikon.py [karakter]
import sys; CI=int(sys.argv[1]) if len(sys.argv)>1 else 0; sys.argv=['x','']; src=open('/home/claude/game/tools/thumbs.py').read(); exec(src[:src.index("if 'c' in sys.argv[1]")]); import os; from math import sin,cos,pi
N=1536; SS=int(os.environ.get('SS','1')); c=C[CI]; B=c['b']
def isik(L):
    w=bpy.data.worlds.new('p'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.45,.22,.16,1); w.node_tree.nodes['Background'].inputs[1].default_value=.35
    for d,e,cl,sz in L: q=bpy.data.lights.new('s','AREA'); q.energy=e; q.color=cl; q.size=sz; o=bpy.data.objects.new('s',q); S.collection.objects.link(o); o.location=d; o.rotation_euler=(Vector((0,-.02,1.68))-Vector(d)).to_track_quat('-Z','Y').to_euler()
def kur(film=True,smp=96):
    global S; S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.samples=smp; S.cycles.use_denoising=True; S.render.film_transparent=film; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - High Contrast'; S.render.resolution_x=S.render.resolution_y=N*SS; S.render.image_settings.color_mode='RGBA'; cc=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cc); S.collection.objects.link(co); S.camera=co; cc.lens=95/1.5; return co
bpy.ops.wm.open_mainfile(filepath=f'/home/claude/game/work/hero{"_"+B if B else ""}.blend'); co=kur(); H=1.80; P=set(c['parts'].split()); yuz(CI,B)
for o in bpy.data.objects:
    if o.type!='MESH': continue
    pt=o.name.split('_')[1]; o.hide_render=pt not in P
    if not o.hide_render:
        for sl in o.material_slots: k=sl.material.get('k') or sl.material.name.split('.')[0]; m=mat(k,c['tint'].get(pt+':'+k) or c['tint'].get('*:'+k)); m['k']=k; sl.material=m
Z=1.700; D=2.02; CY=-.075
def mt(n,col,metal,rough,em=0,ec=(1,.6,.2)):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*col,1); b.inputs['Metallic'].default_value=metal; b.inputs['Roughness'].default_value=rough; b.inputs['Emission Color'].default_value=(*ec,1); b.inputs['Emission Strength'].default_value=em; return m
def ag(n,V,F,m,smooth=True): me=bpy.data.meshes.new(n); me.from_pydata([tuple(v) for v in V],[],F); [setattr(q,'use_smooth',smooth) for q in me.polygons]; me.materials.append(m); o=bpy.data.objects.new(n,me); S.collection.objects.link(o); return o
# hilal: kenarları pahlı kalın altın, uçları yüzün önüne açılır
R1,R2,of=.330,.268,.088; cy,cz=CY+.035,Z+.040; X=.42; n=160; th=np.arccos(np.clip((R1**2+of**2-R2**2)/(2*R1*of),-1,1)); A=np.linspace(th,2*pi-th,n); O=np.stack([R1*np.cos(A),R1*np.sin(A)],1); ph=np.arctan2(O[0,1],O[0,0]-of); I=np.stack([of+R2*np.cos(np.linspace(ph,2*pi-ph,n)),R2*np.sin(np.linspace(ph,2*pi-ph,n))],1); M_=(O+I)/2
V=[];F=[]
for L,x in((O,X),(M_,X-.040),(I,X)):
    for p in L: V.append((x,cy-p[0],cz+p[1]))
for k in(0,1): F+=[(k*n+j,k*n+j+1,(k+1)*n+j+1,(k+1)*n+j) for j in range(n-1)]
ag('hilal',V,F,mt('hg',(1.,.56,.14),1,.20,.35,(1,.50,.12)),False)
# sancak: gönderden arkaya savrulan, altın kenarlı al bayrak
nu,nv=110,40; PY=-.375
def f(u,v): uc=u*(1-.20*(1-abs(2*v-1))); return (.62+.05*sin(uc*10+v*1.6)*(.2+uc),PY+1.02*uc,Z+.42-.60*v-.05*uc+.045*sin(uc*8+.6)*(.15+uc))   # kırlangıç kuyruklu sancak
V=[f(i/nu,j/nv) for j in range(nv+1) for i in range(nu+1)]; F=[(j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i) for j in range(nv) for i in range(nu)]
b1,b2=mt('sn',(.20,.004,.008),0,.8),mt('sg',(1.,.50,.11),1,.35); fl=ag('sancak',V,F,b1); fl.data.materials.append(b2)
for q in fl.data.polygons:
    i,j=q.index%nu,q.index//nu
    if j in(2,3,nv-4,nv-3): q.material_index=1
bpy.ops.mesh.primitive_cylinder_add(radius=.013,depth=1.9,location=(.60,PY,Z-.45)); bpy.context.object.data.materials.append(b2)
bpy.ops.mesh.primitive_cone_add(radius1=.034,radius2=0,depth=.13,location=(.60,PY,Z+.56)); bpy.context.object.name='CylinderUc'; bpy.context.object.data.materials.append(b2)
isik([((-.7,1.5,2.7),120,(1,.66,.32),.5),((.55,.9,2.3),70,(1,.50,.20),.5),((-1.5,-1.7,1.9),10,(1,.70,.50),1.0),((.35,-1.0,2.1),46,(1,.60,.30),.5),((-.9,.3,2.6),34,(1,.75,.45),.7)])
G={'savasci':[o for o in bpy.data.objects if o.type=='MESH' and not o.hide_render and o.name not in('hilal','sancak') and 'Cylinder' not in o.name],'arka':[o for o in bpy.data.objects if o.type=='MESH' and (o.name in('hilal','sancak') or 'Cylinder' in o.name)]}; Al=G['savasci']+G['arka']
def cek(ad,L):
    for o in Al: o.hide_render=o not in L
    im=shoot(S,co,(-D,CY-.02,Z),(0,CY,Z)); cv2.imwrite(ad,im); return im
w=cek('/tmp/ik_w.png',G['savasci']); h=cek('/tmp/ik_h.png',[o for o in G['arka'] if o.name=='hilal']); b=cek('/tmp/ik_b.png',[o for o in G['arka'] if o.name!='hilal'])
