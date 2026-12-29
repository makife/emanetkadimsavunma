# HERO_BODY gövdesindeki tüm karakterleri yan yana, ön ve arkadan çiz
import bpy,sys,math,os,json; from mathutils import Vector
B=os.environ['HERO_BODY']; SX='_'+B+('_lo' if os.environ.get('HERO_LO') else ''); bpy.ops.wm.open_mainfile(filepath=f'work/hero{SX}.blend'); S=bpy.context.scene
import re; LK=eval(re.search(r"LK2=(\{.*?\})\.get",open('tools/hero.py').read()).group(1))[B]
TN=json.load(open('work/tints2.json')).get(B,[{}]*9) if os.path.exists('work/tints2.json') else [{}]*9
for m in bpy.data.materials:
    nt=m.node_tree; b=nt.nodes['Principled BSDF']; L=nt.links; vc=nt.nodes.new('ShaderNodeVertexColor'); vc.layer_name='Color'; n=m.name; f={'gold':'brass','skin':None}.get(n,'h_'+n); mul=nt.nodes.new('ShaderNodeVectorMath'); mul.operation='MULTIPLY'; mul.inputs[1].default_value=(1.6,)*3; L.new(vc.outputs[0],mul.inputs[0]); mu=nt.nodes.new('ShaderNodeVectorMath'); mu.operation='MULTIPLY'; L.new(mul.outputs[0],mu.inputs[0]); mu.inputs[1].default_value=(1,1,1); L.new(mu.outputs[0],b.inputs['Base Color'])
    if f:
        i=nt.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(f'/home/claude/game/assets/{f}_a.jpg'); L.new(i.outputs[0],mu.inputs[1]); r=nt.nodes.new('ShaderNodeTexImage'); r.image=bpy.data.images.load(f'/home/claude/game/assets/{f}_m.jpg'); r.image.colorspace_settings.name='Non-Color'; sp=nt.nodes.new('ShaderNodeSeparateColor'); L.new(r.outputs[0],sp.inputs[0]); L.new(sp.outputs[1],b.inputs['Roughness']); L.new(sp.outputs[2],b.inputs['Metallic'])
    else: b.inputs['Roughness'].default_value=.5
w=bpy.data.worlds.new('p'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.45,.55,.75,1); w.node_tree.nodes['Background'].inputs[1].default_value=.8
for d,e,c in(((-.7,-.8,.6),5,(1,.75,.5)),((.8,.6,.5),3,(.5,.8,1))): l=bpy.data.lights.new('s','SUN'); l.energy=e; l.color=c; l.angle=.05; o=bpy.data.objects.new('s',l); S.collection.objects.link(o); o.rotation_euler=Vector(d).to_track_quat('Z','Y').to_euler()
S.render.engine='CYCLES'; S.cycles.samples=12; S.cycles.use_denoising=True; S.view_settings.view_transform='AgX'; c=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',c); S.collection.objects.link(co); S.camera=co; c.clip_start=.01
import numpy as np,cv2; out=[]; pick=[int(x) for x in sys.argv[1]] if len(sys.argv)>1 else range(len(LK)); views=[((-1.3,-3.7,1.3),(0,0,.97),50,430,720),((1.6,3.5,1.6),(0,0,.97),50,430,720),((-.42,-1.05,1.78),(0,-.03,1.72),50,430,720)]
for li in pick:
    P=set(LK[li].split()); row=[]
    for o in bpy.data.objects:
        if o.type=='MESH': o.hide_render=o.name.split('_')[1] not in P
        if o.type=='MESH' and not o.hide_render:
            for sl in o.material_slots:
                k=sl.material.name.split('.')[0]; t=TN[li].get(o.name.split('_')[1]+':'+k) or TN[li].get('*:'+k)
                if 1:
                    b0=bpy.data.materials[k]; m=b0
                    if t: 
                        m=b0.copy(); 
                        for nd in m.node_tree.nodes:
                            if nd.type=='VECT_MATH' and abs(nd.inputs[1].default_value[0]-1.6)<.01: nd.inputs[1].default_value=tuple(1.6*x*(3 if k=='silk' else 1) for x in t)
                    sl.material=m
    for p,t,f,x,y in views: co.location=p; co.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler(); c.lens=f; S.render.resolution_x=x; S.render.resolution_y=y; S.render.filepath='/tmp/hp.png'; bpy.ops.render.render(write_still=True); row.append(cv2.imread('/tmp/hp.png'))
    out.append(np.hstack(row))
n=2 if len(out)>1 else 1; out+= [np.zeros_like(out[0])]*(len(out)%n); cv2.imwrite(f'/home/claude/game/shots/hp_{B}.jpg',np.vstack([np.hstack(out[i:i+n]) for i in range(0,len(out),n)]))
