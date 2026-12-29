# Silahlar: yatağan, gürz (şeşper), teber, zülfikar. +z uç, +x keskin yön (kılıç ile aynı çerçeve)
from geo import *
import geo,bpy,sys,os
src=open('tools/props.py').read(); i=src.index('def tube('); exec(src[i:src.index('A0,A1=')])
OUT=[]; BL,BR,GR=0,1,2
def blade(a,Ln,spine,width,NL=48,thk0=.017,tipk=.80,ful=1.,t0=0.,t1=1.,tipe=1.7):
    sec=[];col=[]
    for i in range(NL+1):
        t=t0+(t1-t0)*i/NL; wd=width(t); tip=max(0,(t-tipk)/(1-tipk)); wd*=max(.03,1-tip**tipe); th=thk0*(1-.45*t)*max(.12,1-tip**2.5); c=np.array(spine(t)); c2=np.array(spine(min(1,t+.01)))-np.array(spine(max(0,t-.01))); T=c2/np.linalg.norm(c2); X=np.array([T[2],0,-T[0]])
        S_=[(0,.55),(.05,1),(.14,1),(.17,.55),(.30,.42),(.43,.55),(.46,1),(.62,.92),(.82,.45),(1,.02)]; R=[(x,y) for x,y in S_]+[(x,-y) for x,y in S_[::-1]]; sec.append([tuple(c+X*((x-.42)*wd)+np.array([0,1,0])*y*th) for x,y in R])
        f=[0,0,.2*ful,ful,ful,ful,.2*ful,0,0,0]; e=[0,0,0,0,0,0,0,.35,.8,1]; col.append([(q,g,t,1) for q,g in zip(e,f)]+[(q,g,t,1) for q,g in zip(e[::-1],f[::-1])])
    grid(a,sec,lambda i,j:((t0+(t1-t0)*i/NL)*Ln,j/20.),BL,col,closeu=True)
def grip(a,z0,z1,r=.030,rib=110,bend=0.): tube(a,[(bend*((z0-z)/(z0-z1))**2.4,0,z) for z in np.linspace(z0,z1,41)],lambda t:((r+.005*sin(pi*t))*(1+.06*sin(t*rib)),(r*.82+.004*sin(pi*t))*(1+.06*sin(t*rib))),12,GR,3)
def ring(a,z,r,h=.022,x=0.): lathe(a,[(0,-h),(r*.85,-h),(r,-h*.5),(r*1.06,0),(r,h*.5),(r*.85,h),(0,h)],(x,0,z),BR,18,tint=.9)
def done(a,name):
    me=bpy.data.meshes.new(name); me.from_pydata(a.v,[],a.f); uv=me.uv_layers.new(name='UVMap'); uv.data.foreach_set('uv',np.array([q for u in a.uv for q in u],np.float32).ravel()); ca=me.color_attributes.new('Color','FLOAT_COLOR','POINT'); ca.data.foreach_set('color',np.array(a.c,np.float32).ravel())
    for m in('blade','brass','grip'): me.materials.append(bpy.data.materials.get(m) or bpy.data.materials.new(m))
    me.polygons.foreach_set('material_index',a.m); me.polygons.foreach_set('use_smooth',[True]*len(a.f)); o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o)
    import bmesh; bm=bmesh.new(); bm.from_mesh(me); 
    for e in bm.edges:
        if len(e.link_faces)==2 and e.calc_face_angle(0)>math.radians(48): e.smooth=False
    bm.to_mesh(me); bm.free(); print(name,sum(len(f)-2 for f in a.f))
bpy.ops.wm.read_factory_settings(use_empty=True)
# 1 yatağan: ters kavisli kısa namlu, kulaklı kabza, balçaksız
a=Acc(); L=1.34; blade(a,L,lambda t:(-.105*sin(pi*t*1.04)+.10*t**2.6,0,t*L),lambda t:.105+.050*math.exp(-((t-.72)/.20)**2),thk0=.018,tipk=.86,tipe=1.9)
for s in(-1,1): prism(a,Polygon([(-.050,-.03),(.055,-.03),(.052,.10),(.02,.26),(-.02,.16),(-.044,.12)]),lambda u,v,d,s=s:(u,s*(d+.005),v),.016,0,.005,BR,tint=.9)
ring(a,-.05,.040); grip(a,-.07,-.30,.031,70)
for s in(-1,1): lathe(a,[(0,-.016),(.040,-.014),(.062,-.004),(.066,.004),(.050,.016),(0,.020)],(s*.034+.004,0,-.345),GR,16,np.stack([[0,0,1.],[0,1.,0],[-1.,0,0]],1) if 0 else np.stack([np.array([.5*s,0,.86]),np.array([0,1.,0]),np.cross([.5*s,0,.86],[0,1.,0])],1),2,.9)
tube(a,[(x,0,-.315-.02*abs(x)/.06) for x in np.linspace(-.075,.083,9)],lambda t:(.024,.020),10,BR,2); done(a,'w1')
# 2 gürz: altı dilimli şeşper
a=Acc(); rod_=lambda z0,z1,r,mat: lathe(a,[(0,z0),(r,z0)]+[(r,z0+(z1-z0)*i/6) for i in range(1,6)]+[(r,z1),(0,z1)],(0,0,0),mat,14,uvs=1.,tint=.7)
rod_(.02,1.00,.026,BL); grip(a,.0,-.40,.032,150)
for z in(.02,-.42,.34,.66,.95): ring(a,z,.042,.024)
lathe(a,[(0,-.03),(.03,-.028),(.045,-.01),(.035,.012),(0,.03)],(0,0,-.47),BR,14)
lathe(a,[(0,.98),(.055,1.0),(.075,1.06),(.080,1.20),(.075,1.34),(.055,1.40),(0,1.42)],(0,0,0),BL,18,tint=.3)
for i in range(7):   # dilimler
    t=i/7*2*pi; u_=np.array([cos(t),sin(t),0]); w_=np.array([-sin(t),cos(t),0]); pf=[(.05,1.00),(.115,1.03),(.185,1.13),(.215,1.21),(.185,1.27),(.125,1.37),(.05,1.40)]
    P=[[tuple(u_*r+w_*s*(.017*(1-(r-.05)/.17*.75))+np.array([0,0,z])) for r,z in pf] for s in(-1,1)]
    for k,fl in((0,False),(1,True)): 
        c=tuple(u_*.05+np.array([0,0,1.2])+w_*(-1 if k==0 else 1)*.017); grid(a,[P[k],[c]*7],lambda i_,j:(j*.1,i_*.1),BL,[[(min(1,(r-.05)/.12),0,.5,1) for r,z in pf],[(0,1,.5,1)]*7],flip=not fl)
    grid(a,[P[0],P[1]],lambda i_,j:(j*.1,i_*.05),BL,[[(1,0,.5,1)]*7]*2,flip=False)
lathe(a,[(0,1.40),(.045,1.41),(.055,1.44),(.030,1.48),(.036,1.52),(.018,1.57),(0,1.64)],(0,0,0),BR,16,tint=.9); done(a,'w2')
# 3 teber: hilal ağızlı uzun balta
a=Acc(); rod_(-.95,1.92,.024,GR)
for z in(-.97,-.55,.0,.55,1.05,1.30,1.72): ring(a,z,.036,.020)
lathe(a,[(0,-.10),(.012,-.09),(.034,-.03),(.030,0),(0,.0)],(0,0,-.98),BL,12)
n=26; A0,A1=-1.18,1.18; C=np.array([.02,1.52]); out=[];inn=[]
for i in range(n+1):
    q=-1+2*i/n; an=q*1.22; o=C+np.array([.44*cos(an)**.9 if abs(an)<1.5 else 0,.50*sin(an)*1.04]); o=C+np.array([.40*cos(an)+.02,.50*sin(an)]); k=C+np.array([.03+.21*abs(q)**2.2*1.0+.02*(1-abs(q)),.085*np.sign(q)*min(1,abs(q)*1.6)+.31*max(0,abs(q)-.35)**1.1*np.sign(q)]); out.append(o); inn.append(o+(k-o)*min(1,1.0*(1-abs(q)**7)))
rows=[]
for y,b,e in((.002,0,1),(.010,.20,.8),(.013,.45,0),(.015,1,0)): rows.append([(b,y,e)])
P=[];Cc=[]
for (b,y,e) in((1,-.015,0),(.45,-.013,0),(.18,-.009,.7),(0,0,1),(.18,.009,.7),(.45,.013,0),(1,.015,0)): P.append([(out[i][0]+(inn[i][0]-out[i][0])*b,y*(1-abs(-1+2*i/n)**6),out[i][1]+(inn[i][1]-out[i][1])*b) for i in range(n+1)]); Cc.append([(e,1. if b in(.45,) else 0,i/n,1) for i in range(n+1)])
grid(a,P,lambda i,j:(j/n*1.2,i*.12),BL,Cc,flip=True); grid(a,[P[-1],P[0]],lambda i,j:(j*.05,i*.05),BL,None,flip=True)
prism(a,Polygon([(-.05,1.40),(.10,1.42),(.10,1.62),(-.05,1.64)]),lambda u,v,d:(u,d,v),.030,-.030,.008,BR,tint=.9)
blade(a,.26,lambda t:(-.03-.24*t,0,1.52-.02*t*t),lambda t:.075*(1-.6*t),14,.016,.5,0.) if 0 else lathe(a,[(.0,.26),(.012,.20),(.030,.04),(.034,.0),(0,0)][::-1],(-.03,0,1.52),BL,8,np.stack([[0,1.,0],[0,0,1.],[-1.,0,0]],1),1,.9)
lathe(a,[(0,1.90),(.034,1.92),(.026,1.98),(.045,2.06),(.030,2.20),(0,2.40)],(0,0,0),BL,4,tint=.9); done(a,'w3')
# 4 zülfikar: çatal uçlu namlu
a=Acc(); L=1.78; sp=lambda t:(-.15*t**2.0,0,t*L); W_=lambda t:.150*(1-.06*t)
blade(a,L,sp,W_,36,.018,.9995,t0=0.,t1=.70)
for s in(-1,1): blade(a,L,lambda t,s=s:(sp(t)[0]+s*(.036+.16*max(0,(t-.70)/.30)**1.5)-(.0),0,t*L-(.05 if s<0 else 0)*max(0,(t-.70)/.30)),lambda t:.080,18,.016,.72,.4,t0=.69,t1=1.,tipe=1.4)
tube(a,[(x,0,-.035+.10*(abs(x)/.24)**2.2) for x in np.linspace(-.24,.24,25)],lambda t:(.022-.010*sin(pi*t)**.5+.016*math.exp(-((t-.5)/.12)**2),.024-.006*sin(pi*t)+.014*math.exp(-((t-.5)/.12)**2)),12,BR,2)
for s in(-1,1): lathe(a,[(0,-.05),(.022,-.04),(.042,-.012),(.036,.016),(.05,.03),(.02,.06),(0,.09)],(s*.245,0,.075),BR,14,tint=.9); prism(a,Polygon([(-.045,-.02),(.045,-.02),(.05,.10),(.022,.15),(0,.27),(-.022,.15),(-.05,.10)]),lambda u,v,d,s=s:(u,s*(d+.007),v),.018,0,.005,BR,tint=.9)
grip(a,-.05,-.32,.030,110,.05); ring(a,-.052,.030,.014); lathe(a,[(0,-.05),(.03,-.045),(.048,-.015),(.040,.02),(.022,.04),(0,.045)],(.055,0,-.355),BR,18); done(a,'w4')
# 5 dikenli zincirli topuz: sap, bakla ve gülle ayrı ağlar; zincir oyunda fizikle sallanır
a=Acc(); rod_(-.40,.80,.030,GR)
for z in(-.42,-.02,.30,.62,.78): ring(a,z,.044,.024)
lathe(a,[(0,-.03),(.035,-.025),(.050,0),(.035,.025),(0,.03)],(0,0,-.47),BR,14); lathe(a,[(0,.78),(.040,.79),(.044,.86),(.030,.90),(0,.91)],(0,0,0),BL,14,tint=.8)
tor_=lambda a,c,R,r,ax,sx=1.: grid(a,[[tuple(np.array(c)+ax[0]*(R+r*cos(v))*cos(u)*sx+ax[1]*(R+r*cos(v))*sin(u)+ax[2]*r*sin(v)) for u in np.linspace(0,2*pi,15)[:-1]] for v in np.linspace(0,2*pi,7)],lambda i,j:(j*.05,i*.03),BL,[[(.6,0,.5,1)]*14]*7,closeu=True)
tor_(a,(0,0,.935),.034,.011,(np.array([1.,0,0]),np.array([0,0,1.]),np.array([0,1.,0]))); done(a,'w5')
a=Acc(); tor_(a,(0,0,0),.052,.014,(np.array([.62,0,0]),np.array([0,0,1.]),np.array([0,1.,0]))); done(a,'w5link')
a=Acc(); lathe(a,[(.165*sin(t),-.165*cos(t)) for t in np.linspace(.0,pi,13)],(0,0,0),BL,20,tint=.25)
g=(1+5**.5)/2; ds=[np.array(d,float) for d in[(0,s,t*g) for s in(-1,1) for t in(-1,1)]+[(s,t*g,0) for s in(-1,1) for t in(-1,1)]+[(t*g,0,s) for s in(-1,1) for t in(-1,1)]]+[np.array(d,float) for d in[(x,y,z) for x in(-1,1) for y in(-1,1) for z in(-1,1)]]
for d in ds:
    d/=np.linalg.norm(d); x=np.cross(d,[.3,.5,.8]);x/=np.linalg.norm(x); M_=np.stack([x,np.cross(d,x),d],1); lathe(a,[(0,.150),(.056,.152),(.052,.170),(.036,.185),(.020,.240),(0,.315)],(0,0,0),BL,8,M_,1,1.); lathe(a,[(.058,.150),(.064,.162),(.056,.172),(.045,.174)],(0,0,0),BR,10,M_,1,.9)
for z in(-.055,.055): lathe(a,[(.158,z-.012),(.170,z-.010),(.170,z+.010),(.158,z+.012)],(0,0,0),BR,24,tint=.9) if 0 else None
done(a,'w5ball')
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('work/weapons.blend'))
bpy.ops.export_scene.gltf(filepath='work/weapons.glb',export_format='GLB',export_yup=True,export_vertex_color='NAME',export_vertex_color_name='Color',export_materials='EXPORT')
# önizleme
S=bpy.context.scene
for m,(c,me,ro) in{'blade':((.6,.6,.62),1,.25),'brass':((.8,.52,.2),1,.3),'grip':((.14,.06,.035),0,.6)}.items(): b=bpy.data.materials[m]; b.use_nodes=True; b=b.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1);b.inputs['Metallic'].default_value=me;b.inputs['Roughness'].default_value=ro
for i,o in enumerate([o for o in bpy.data.objects if o.type=='MESH']): o.location=(i*.6-1.5,0,0); o.rotation_euler=(0,0,.5)
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.5,.6,.75,1); l=bpy.data.lights.new('s','SUN');l.energy=4;q=bpy.data.objects.new('s',l);S.collection.objects.link(q);q.rotation_euler=(.9,.2,-.6)
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co;co.location=(0,-5,.7);co.rotation_euler=(pi/2,0,0);c.lens=42;S.render.engine='CYCLES';S.cycles.samples=16;S.cycles.use_denoising=True;S.render.resolution_x=900;S.render.resolution_y=900;S.render.filepath='/home/claude/game/shots/w.png';bpy.ops.render.render(write_still=True)
