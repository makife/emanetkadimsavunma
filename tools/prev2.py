import bpy,sys,math,numpy as np,cv2
from mathutils import Vector
n=sys.argv[1]; sk=0; bpy.ops.wm.open_mainfile(filepath=f'work/{n}'+('_pv' if len(sys.argv)>2 else '')+'.blend'); S=bpy.context.scene
for m in bpy.data.materials:
    k=m.name.split('_')[0]; f={'gold':'brass','rock':'dirt'}.get(k,k); 
    try: im=bpy.data.images.load(f'/home/claude/game/assets/{f}_a.jpg')
    except: continue
    m.use_nodes=True; nt=m.node_tree; b=nt.nodes.get('Principled BSDF'); i=nt.nodes.new('ShaderNodeTexImage'); i.image=im; nt.links.new(i.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.4 if k in('gold','lead') else .8; b.inputs['Metallic'].default_value=.9 if k=='gold' else 0
w=bpy.data.worlds.new('p'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.4,.5,.7,1); w.node_tree.nodes['Background'].inputs[1].default_value=.7
l=bpy.data.lights.new('s','SUN'); l.energy=4; o=bpy.data.objects.new('s',l); S.collection.objects.link(o); d={'env2':(.80,-.54,.40),'env3':(-.5,-.6,.62),'env4':(-.62,-.42,.66),'env5':(-.5,-.36,.78),'env6':(.72,.42,.34)}.get(n,(.55,-.5,.6)); o.rotation_euler=Vector(d).to_track_quat('Z','Y').to_euler()
INT=n in('env5','env8','env10','env14','env15','env18','env25')
if INT or n in('env11','env13'):
    import json
    for x,y,z,s in json.load(open(f'work/{n}_fires.json'))[:10]+[[0,5.6,0,.9],[0,2.6,-1,.5]]+([[4,3.5,4,.7],[-4,3.5,4,.7],[4,3.5,-4,.7],[-4,3.5,-4,.7]] if n in('env8','env14') else []):
        p=bpy.data.lights.new('p','POINT'); p.energy=420*s; p.color=(1,.62,.3); p.shadow_soft_size=.15; o=bpy.data.objects.new('p',p); S.collection.objects.link(o); o.location=(x,-z,y)
S.render.engine='CYCLES'; S.cycles.samples=10; S.cycles.use_denoising=True; S.render.resolution_x=720; S.render.resolution_y=420; c=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',c); S.collection.objects.link(co); S.camera=co; c.clip_end=3000
for i,(p,t,f) in enumerate([((2.2,-10.2,2.4),(0,4,2.4),20),((9,-3,3.2),(-6,5,1.6),20),((14,-26,15),(0,2,1),28)] if not INT else [((0,-9.6,2.2),(0,0,2.6),17),((-3.5,-3.5,2.0),(3,8,2.4),17),((1.0,-3.2,1.9),(0,0,.8),30)]):
    co.location=p; co.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler(); c.lens=f; S.render.filepath=f'/home/claude/game/shots/{n}_{i}.png'; bpy.ops.render.render(write_still=True)
