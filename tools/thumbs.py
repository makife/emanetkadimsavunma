# Market küçük resimleri: karakter ve silah atlasları
import bpy,json,math,sys,numpy as np,cv2; from mathutils import Vector
C=json.load(open('work/chars.json')); CW,CH=204,255; LOX='_lo' if len(sys.argv)>3 else ''; WS=224;
def grid(A,w,h,n,c): # şerit -> c sütunlu atlas
    r=-(-n//c); G=np.zeros((h*r,w*c,4),np.uint8)
    for i in range(n): G[i//c*h:(i//c+1)*h,i%c*w:(i%c+1)*w]=A[:,i*w:(i+1)*w]
    return G
OUT='/tmp/th.png'
def studio(x,y,l):
    S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.samples=24; S.cycles.use_denoising=True; S.render.film_transparent=True; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.render.resolution_x=x; S.render.resolution_y=y; S.render.image_settings.color_mode='RGBA'
    w=bpy.data.worlds.new('p'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.62,.5,1); w.node_tree.nodes['Background'].inputs[1].default_value=1.35
    for d,e,c in(((-.6,-.8,.6),4.5,(1,.86,.68)),((.9,.5,.4),4,(1,.62,.3)),((-.8,.7,.3),2.5,(.4,.7,1))): q=bpy.data.lights.new('s','SUN'); q.energy=e*1.45; q.color=c; q.angle=.1; o=bpy.data.objects.new('s',q); S.collection.objects.link(o); o.rotation_euler=Vector(d).to_track_quat('Z','Y').to_euler()
    c=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',c); S.collection.objects.link(co); S.camera=co; c.lens=l; c.clip_start=.01; return S,co
def shoot(S,co,p,t): co.location=p; co.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler(); S.render.filepath=OUT; bpy.ops.render.render(write_still=True); return cv2.imread(OUT,-1)
def mat(k,t,vc=True):
    m=bpy.data.materials.new('t'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; L=nt.links; V=lambda op,a,bb: (lambda n:(setattr(n,'operation',op),[L.new(x,n.inputs[i]) if not isinstance(x,tuple) else setattr(n.inputs[i],'default_value',x) for i,x in enumerate((a,bb))],n.outputs[0])[2])(nt.nodes.new('ShaderNodeVectorMath'))
    v=nt.nodes.new('ShaderNodeVertexColor'); v.layer_name='Color'; c=V('MULTIPLY',v.outputs[0],(1.6,)*3); f={'gold':'brass','skin':None}.get(k,'h_'+k)
    if f:
        im=lambda s,cs:(lambda i:(setattr(i,'image',bpy.data.images.load(f'/home/claude/game/assets/{f}_{s}.jpg',check_existing=True)),setattr(i.image.colorspace_settings,'name',cs),i.outputs[0])[2])(nt.nodes.new('ShaderNodeTexImage')); a=im('a','sRGB'); r=nt.nodes.new('ShaderNodeSeparateColor'); L.new(im('m','Non-Color'),r.inputs[0]); L.new(r.outputs[1],b.inputs['Roughness']); L.new(r.outputs[2],b.inputs['Metallic'])
        if t and k=='silk':
            d=nt.nodes.new('ShaderNodeVectorMath'); d.operation='DOT_PRODUCT'; L.new(a,d.inputs[0]); d.inputs[1].default_value=(.45,.35,.2); g=nt.nodes.new('ShaderNodeMath'); g.operation='MULTIPLY_ADD'; L.new(d.outputs['Value'],g.inputs[0]); g.inputs[1].default_value=3.2; g.inputs[2].default_value=.55; q=V('MULTIPLY',g.outputs[0],tuple(t)); mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; L.new(r.outputs[2],mx.inputs[0]); L.new(q,mx.inputs[6]); L.new(a,mx.inputs[7]); a=mx.outputs[2]
        elif t: a=V('MULTIPLY',a,tuple(t))
        c=V('MULTIPLY',c,a)
    else: b.inputs['Roughness'].default_value=.5
    L.new(c,b.inputs['Base Color']); return m
import subprocess
_Y={}
def yuz(i,B): # oyundaki yüz yontusunun aynısı (src/faces.js) Blender ağına uygulanır
    for o in bpy.data.objects:
        if o.type!='MESH' or o.name.split('.')[0].split('_')[1] not in('base','ten','govde'): continue
        ks=[(sl.material.get('k') or sl.material.name.split('.')[0]) for sl in o.material_slots]
        if 'skin' not in ks: continue
        me=o.data; n=len(me.vertices); key=(B,o.name)
        ca=me.color_attributes['Color'] if 'Color' in me.color_attributes else me.color_attributes[0]
        if key not in _Y:
            co=np.zeros(n*3); me.vertices.foreach_get('co',co); m=len(ca.data); cl=np.zeros(m*4); ca.data.foreach_get('color',cl); cl=cl.reshape(-1,4); me.calc_loop_triangles(); T=np.zeros(len(me.loop_triangles)*3,int); me.loop_triangles.foreach_get('vertices',T); lv=np.zeros(len(me.loops),int); me.loops.foreach_get('vertex_index',lv); vc=np.zeros((n,3))
            if ca.domain=='CORNER': vc[lv]=cl[:,:3]
            else: vc=cl[:,:3].copy()
            _Y[key]=(co.reshape(-1,3).copy(),cl.copy(),vc,T,lv)
        co,cl,vc,T,lv=_Y[key]; head=o.name.startswith('head') and o.name.split('.')[0].split('_')[1]=='base'
        json.dump({'i':i,'head':head,'w':B in('f','g'),'P':np.stack([co[:,0],co[:,2],-co[:,1]],1).ravel().round(6).tolist(),'C':vc.ravel().round(5).tolist(),'I':T.tolist()},open('/tmp/yz.json','w')); subprocess.run(['node','tools/yuz.mjs'],check=True); r=json.load(open('/tmp/yz2.json')); p=np.array(r['P']).reshape(-1,3); me.vertices.foreach_set('co',np.stack([p[:,0],-p[:,2],p[:,1]],1).ravel()); c2=np.array(r['C']).reshape(-1,3); q=cl.copy(); q[:,:3]=c2[lv] if ca.domain=='CORNER' else c2; ca.data.foreach_set('color',q.ravel()); me.update()
if 'c' in sys.argv[1]:
    A=np.zeros((CH,CW*len(C),4),np.uint8)
    if len(sys.argv)>2:   # yalnız istenen gövdeler: öbürleri mevcut atlastan
        G_=cv2.imread('assets/ui_c.webp',-1)
        for i in range(len(C)): A[:,i*CW:(i+1)*CW]=G_[i//6*CH:(i//6+1)*CH,i%6*CW:(i%6+1)*CW]
    for B in(sys.argv[2].split(',') if len(sys.argv)>2 else ('','m','b','f','n','c','g','p')):
        bpy.ops.wm.open_mainfile(filepath=f'work/hero{"_"+B if B else ""}{LOX}.blend'); S,co=studio(CW*2,CH*2,86); S.view_settings.exposure=-.45; K=[m.name.split('.')[0] for m in bpy.data.materials][:9]; H={'b':1.90,'f':1.71,'c':1.90,'g':1.71}.get(B,1.80)
        for i,c in enumerate(C):
            if c['b']!=B: continue
            P=set(c['parts'].split()); yuz(i,B)
            for o in bpy.data.objects:
                if o.type!='MESH': continue
                pt=o.name.split('_')[1]; o.hide_render=pt not in P
                if not o.hide_render:
                    for sl in o.material_slots:
                        k=sl.material.get('k') or sl.material.name.split('.')[0]; m=mat(k,c['tint'].get(pt+':'+k) or c['tint'].get('*:'+k)); m['k']=k; sl.material=m
            im=shoot(S,co,(-.72,-2.0,H*.92),(.0,0,H*.875)) if B!='p' else shoot(S,co,(-.80,-2.22,H*.965),(.0,0,H*.925)); A[:,i*CW:(i+1)*CW]=cv2.resize(im,(CW,CH),interpolation=cv2.INTER_AREA)
    cv2.imwrite('assets/ui_c.webp',grid(A,CW,CH,len(C),6),[cv2.IMWRITE_WEBP_QUALITY,82]); cv2.imwrite('shots/ui_c.png',np.where(A[:,:,3:]>0,(A[:,:,:3]*(A[:,:,3:]/255.)+np.array([20,32,50])*(1-A[:,:,3:]/255.)),np.array([20,32,50])).astype(np.uint8))
if 'w' in sys.argv[1]:
    N=['K','w1','w2','w5','w3','w4','w6','w9','w7','w8','w12','w10','w14','w11','w13','w15','w18','w16','w21','w17','w22','w19','w20','w23','w25','w24','w26','w27','w28','w29','w31','w30','w32','w33','w34','w35','w36']; A=np.zeros((WS,WS*37,4),np.uint8); bpy.ops.wm.read_factory_settings(use_empty=True)
    for f in('weapons','weapons2','weapons3','weapons4','weapons5'):
        with bpy.data.libraries.load(f'work/{f}.blend') as (a,b): b.objects=[n for n in a.objects if n.startswith('w')]
        [bpy.context.collection.objects.link(o) for o in b.objects]
    bpy.ops.import_scene.gltf(filepath='work/props.glb'); O={}
    for o in bpy.data.objects:
        if o.type!='MESH': continue
        n=o.name.split('.')[0]; 
        if n.startswith('sword') or (o.parent and o.parent.name.startswith('sword')): O.setdefault('K',[]).append(o)
        elif n.startswith('w'): O.setdefault(n,[]).append(o)
    for nm,(c,me,ro) in{'blade':((.62,.64,.68),1,.22),'brass':((.85,.55,.2),1,.3),'grip':((.16,.065,.035),0,.55),'namlu':((.055,.058,.064),.85,.38),'polimer':((.060,.064,.050),0,.62)}.items():
        for m in bpy.data.materials:
            if m.name.split('.')[0]==nm or (nm=='blade' and 'blade' in m.name): m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; [m.node_tree.links.remove(l) for l in list(m.node_tree.links) if l.to_node==b and l.to_socket.name in('Base Color','Metallic','Roughness')]; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Metallic'].default_value=me; b.inputs['Roughness'].default_value=ro
    MB={m.name.split('.')[0]:m for m in bpy.data.materials}
    for o,k in zip(sorted(O['K'],key=lambda o:o.name),('blade','brass','grip')): o.data.materials.clear(); o.data.materials.append(MB[k])
    cu=bpy.data.curves.new('kord','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.013; sp=cu.splines.new('POLY'); pts=[(.0+.30*math.sin(q*13)*(1-.35*q)+.25*q,.03*q,.36+.55*q*0+.30-.30*math.cos(q*13)*(1-.35*q)) for q in np.linspace(0,1,90)]; pts=[(0,0,.30)]+pts; sp.points.add(len(pts)-1); [setattr(p,'co',(*c,1)) for p,c in zip(sp.points,pts)]; ko=bpy.data.objects.new('w12kord',cu); bpy.context.collection.objects.link(ko); ko.data.materials.append(MB['grip']); bpy.context.view_layer.update(); mk=bpy.data.meshes.new_from_object(ko.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(ko); ko=bpy.data.objects.new('w12kord',mk); bpy.context.collection.objects.link(ko); O['w12kord']=[ko]
    S,co=studio(WS*2,WS*2,70); from mathutils import Matrix
    e={'w5':['w5ball'],'w12':['w12kord'],'w14':['w14link']}
    for i,n in enumerate(N):
        L=[o for o in O[n]]+[o for x in e.get(n,[]) for o in O[x]]
        for o in bpy.data.objects: o.hide_render=o.type=='MESH' and o not in L
        R=Matrix.Rotation(math.radians(-42),4,'Y'); 
        for o in L:
            o.parent=None; b=o.name.split('.')[0]; T=Matrix.Translation((0,0,0)); o.rotation_mode='XYZ'
            if b=='w5ball': T=Matrix.Translation((.34,0,.62))@Matrix.Scale(.9,4)
            if b=='w12ball': T=Matrix.Translation((.05,0,.52))@Matrix.Scale(.5,4)
            if b=='w14link': T=Matrix.Translation((-.02,0,-.165))@Matrix.Rotation(math.radians(90),4,'Y')@Matrix.Scale(1.2,4)
            if n=='w22': T=Matrix.Rotation(math.radians(-62),4,'Z')
            o.matrix_world=(R@T)@(o.matrix_basis if n=='K' else Matrix())
        bpy.context.view_layer.update(); P=np.array([list(o.matrix_world@v.co) for o in L for v in o.data.vertices]); ax=np.array(R@Vector((0,0,1)))[:3]; t=P@ax; ln=np.ptp(t); wd=np.ptp(P@np.array(R@Vector((1,0,0)))[:3]); LG={'w3':.55,'w8':.42,'w11':.62,'w13':.55,'w21':.45,'w19':.62,'w26':.50,'w31':.52,'w33':1.0,'w34':1.0,'w35':1.0,'w36':1.0}.get(n); P=P[t>t.max()-ln*LG] if LG else P; c=(P.max(0)+P.min(0))/2; sz=max(np.ptp(P[:,0]),np.ptp(P[:,2])); d=sz*1.02/(36/70); im=shoot(S,co,(c[0]-d*.12,c[1]-d,c[2]+d*.05),tuple(c)); A[:,i*WS:(i+1)*WS]=cv2.resize(im,(WS,WS),interpolation=cv2.INTER_AREA)
    cv2.imwrite('assets/ui_w.webp',grid(A,WS,WS,37,7),[cv2.IMWRITE_WEBP_QUALITY,85]); cv2.imwrite('shots/ui_w.png',(A[:,:,:3]*(A[:,:,3:]/255.)+np.array([20,32,50])*(1-A[:,:,3:]/255.)).astype(np.uint8))

if 'e' in sys.argv[1]:
    A=np.zeros((WS,WS*25,4),np.uint8); bpy.ops.wm.open_mainfile(filepath='work/items.blend'); S,co=studio(WS*2,WS*2,70)
    for o in bpy.data.objects:
        if o.type=='MESH':
            for sl in o.material_slots: sl.material=mat(sl.material.name.split('.')[0],None)
    # pelerin resmi için kumaş
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=40,y_subdivisions=40,size=1); ko=bpy.context.object; ko.name='i1_kumas'
    for v in ko.data.vertices: u,w=v.co.x+.5,.5-v.co.y; x=(u*2-1)*(.165+.20*w); v.co=(x,.02+.03*math.sin(u*28)*w+.10*w-.10*(1-w)*(u*2-1)**2,.17-.98*w-.03*(u*2-1)**2)
    [setattr(p,'use_smooth',True) for p in ko.data.polygons]; ca=ko.data.color_attributes.new('Color','FLOAT_COLOR','POINT'); ca.data.foreach_set('color',np.tile(np.array([1.,1,1,1]),len(ko.data.vertices))); ko.data.materials.append(mat('wool',[.62,.045,.04]))
    for i in range(25):
        L=[o for o in bpy.data.objects if o.type=='MESH' and o.name.startswith(f'i{i}_')]
        for o in bpy.data.objects: o.hide_render=o.type=='MESH' and o not in L
        P=np.array([list(v.co) for o in L for v in o.data.vertices]); c=(P.max(0)+P.min(0))/2; sz=max(np.ptp(P[:,0]),np.ptp(P[:,2])); P=P[P[:,2]>P[:,2].max()-.62] if i==18 else P; c=(P.max(0)+P.min(0))/2; sz=.66 if i==18 else sz; d=sz*1.12/(36/70); back=(i<5 and i!=1) or i in(17,18); sg=1 if back else -1; im=shoot(S,co,(c[0]-d*.95,c[1]+d*.30,c[2]+d*.10),tuple(c)) if i==18 else shoot(S,co,(c[0]+d*(.30 if i not in(13,14,15,16,23,24) else .45),c[1]+sg*d,c[2]+d*(.12 if i not in(13,14,15,16,23,24) else .35)),tuple(c)); A[:,i*WS:(i+1)*WS]=cv2.resize(im,(WS,WS),interpolation=cv2.INTER_AREA)
    cv2.imwrite('assets/ui_e.webp',grid(A,WS,WS,25,7),[cv2.IMWRITE_WEBP_QUALITY,85]); cv2.imwrite('shots/ui_e.png',(A[:,:,:3]*(A[:,:,3:]/255.)+np.array([20,32,50])*(1-A[:,:,3:]/255.)).astype(np.uint8))
