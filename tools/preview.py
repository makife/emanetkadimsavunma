import bpy,sys,math
from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath='work/env.blend'); S=bpy.context.scene
for m in bpy.data.materials:
    nt=m.node_tree; b=nt.nodes['Principled BSDF']; g=nt.nodes.new('ShaderNodeNewGeometry'); e=nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(1,0,.6,1); mx=nt.nodes.new('ShaderNodeMixShader'); nt.links.new(g.outputs['Backfacing'],mx.inputs[0]); nt.links.new(b.outputs[0],mx.inputs[1]); nt.links.new(e.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],nt.nodes['Material Output'].inputs[0])
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.35,.5,.8,1); w.node_tree.nodes['Background'].inputs[1].default_value=.7
l=bpy.data.lights.new('s','SUN'); l.energy=5; l.color=(1,.7,.42); l.angle=.01; o=bpy.data.objects.new('s',l); S.collection.objects.link(o); o.rotation_euler=Vector((-.87,-.36,.30)).to_track_quat('Z','Y').to_euler()
S.render.engine='CYCLES'; S.cycles.samples=8; S.cycles.use_denoising=True; S.render.resolution_x=800; S.render.resolution_y=520; S.view_settings.view_transform='AgX'
c=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',c); S.collection.objects.link(co); S.camera=co
for i,(p,t,f) in enumerate([((0,-10.5,2.6),(0,4,4.6),22),((3.5,4,2),(0,12,6),22),((6,3,3),(-10,-5,3),20),((26,-34,16),(0,0,6),28)]):
    co.location=p; co.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler(); c.lens=f; c.clip_end=3000; S.render.filepath=f'/home/claude/game/shots/p{i}.png'; bpy.ops.render.render(write_still=True)
