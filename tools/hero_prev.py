import bpy,sys,math,numpy as np
from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath='work/hero.blend'); S=bpy.context.scene
for m in bpy.data.materials:
    nt=m.node_tree; b=nt.nodes['Principled BSDF']; L=nt.links; vc=nt.nodes.new('ShaderNodeVertexColor'); vc.layer_name='Color'; n=m.name
    f={'gold':'brass','skin':None}.get(n,'h_'+n); mul=nt.nodes.new('ShaderNodeVectorMath'); mul.operation='MULTIPLY'; mul.inputs[1].default_value=(1.6,)*3; L.new(vc.outputs[0],mul.inputs[0]); mu=nt.nodes.new('ShaderNodeVectorMath'); mu.operation='MULTIPLY'; L.new(mul.outputs[0],mu.inputs[0]); mu.inputs[1].default_value=(1,1,1)
    ao=nt.nodes.new('ShaderNodeVectorMath'); ao.operation='MULTIPLY'; L.new(mu.outputs[0],ao.inputs[0]); ao.inputs[1].default_value=(1,1,1); L.new(ao.outputs[0],b.inputs['Base Color'])
    if f:
        def im(s,cs):
            i=nt.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(f'/home/claude/game/assets/{f}_{s}.jpg'); i.image.colorspace_settings.name=cs; return i
        a=im('a','sRGB'); L.new(a.outputs[0],mu.inputs[1]); r=im('m','Non-Color'); sp=nt.nodes.new('ShaderNodeSeparateColor'); L.new(r.outputs[0],sp.inputs[0]); L.new(sp.outputs[1],b.inputs['Roughness']); L.new(sp.outputs[2],b.inputs['Metallic'])
        k=im('n','Non-Color'); sk=nt.nodes.new('ShaderNodeSeparateColor'); L.new(k.outputs[0],sk.inputs[0]); cm=nt.nodes.new('ShaderNodeCombineColor'); L.new(sk.outputs[0],cm.inputs[0]); L.new(sk.outputs[1],cm.inputs[1]); cm.inputs[2].default_value=1; nm=nt.nodes.new('ShaderNodeNormalMap'); L.new(cm.outputs[0],nm.inputs[1]); L.new(nm.outputs[0],b.inputs['Normal'])
    else: b.inputs['Roughness'].default_value=.5
import os
LK=['mail base plate sash trous kaftan mhem arm should leg scab helm','dolama base sash trous etek1 scab bork','mail base sash trous etek2 arm leg scab kurk pars','mail base plate sash trous etek3 arm should leg scab sarik yaka'][int(os.environ.get('LOOK',0))].split()
TN=[{},{'body_kaftan:silk':(.35,.75,2.6),'body_trous:wool':(6,5.5,3.2)},{'body_kaftan:silk':(.75,1.6,.7),'body_trous:wool':(4.5,1.6,.55)},{'body_etek3:silk':(.25,3.2,2.0),'body_trous:wool':(5.5,.9,.5),'*:steel':(1.5,1.12,.55),'body_mail:mail':(1.5,1.15,.6)}][int(os.environ.get('LOOK',0))]
for o in bpy.data.objects:
    if o.type!='MESH': continue
    o.hide_render=o.name.split('_')[1] not in LK
    for i,s in enumerate(o.material_slots):
        t=TN.get(o.name+':'+s.material.name.split('.')[0]) or TN.get('*:'+s.material.name.split('.')[0])
        if t: m=s.material.copy(); s.material=m; [setattr(nd.inputs[1],'default_value',tuple(1.6*c for c in t)) for nd in m.node_tree.nodes if nd.type=='VECT_MATH' and abs(nd.inputs[1].default_value[0]-1.6)<.01]
w=bpy.data.worlds.new('p'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.45,.55,.75,1); w.node_tree.nodes['Background'].inputs[1].default_value=.8
for d,e,c in(((-.7,-.8,.6),5,(1,.75,.5)),((.8,.6,.5),3,(.5,.8,1))):
    l=bpy.data.lights.new('s','SUN'); l.energy=e; l.color=c; l.angle=.05; o=bpy.data.objects.new('s',l); S.collection.objects.link(o); o.rotation_euler=Vector(d).to_track_quat('Z','Y').to_euler()
S.render.engine='CYCLES'; S.cycles.samples=24; S.cycles.use_denoising=True; S.view_settings.view_transform='AgX'; c=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',c); S.collection.objects.link(co); S.camera=co
V={'f':((-1.2,-3.6,1.3),(0,0,.95),50,700,1100),'b':((1.6,3.4,1.6),(0,0,.95),50,700,1100),'h':((-.38,-1.0,1.72),(0,-.03,1.66),62,800,800),'t':((.5,-1.5,1.0),(0,0,.95),50,800,800),'k':((-.9,1.3,1.0),(0,0,.92),50,800,800)}
if len(sys.argv)>1 and sys.argv[1]!='-': V={k:V[k] for k in sys.argv[1]}
if len(sys.argv)>2: # poz
    r=bpy.data.objects['hero']; S.frame_set(int(sys.argv[2]))
for k,(p,t,f,x,y) in V.items():
    co.location=p; co.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler(); c.lens=f; c.clip_start=.01; S.render.resolution_x=x; S.render.resolution_y=y; S.render.filepath=f'/home/claude/game/shots/h{k}.png'; bpy.ops.render.render(write_still=True)
