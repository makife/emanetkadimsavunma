import bpy,sys,time,os,numpy as np,cv2
from mathutils import Vector
SP=int(sys.argv[1])
bpy.ops.wm.open_mainfile(filepath='work/env.blend'); S=bpy.context.scene; E=bpy.data.objects['env']
sky=np.fromfile('work/sky.f32',np.float32).reshape(512,1024,4)
im=bpy.data.images.new('sky',1024,512,float_buffer=True,is_data=True); 
# three eşlemesi: u=.5 → +x ; blender: u=.5 → -y?  yönleri açıkça yeniden örnekle
v,u=np.mgrid[0:512,0:1024]; th=((v+.5)/512-.5)*np.pi; ph=((u+.5)/1024-.5)*2*np.pi
# blender equirect: dir=(sin? ) u=(-atan2(y,-x))/2pi+.5  →  x=-cos(a)cosθ, y=-sin(a)cosθ, a=2pi(u-.5)
x=-np.cos(ph)*np.cos(th); y=-np.sin(ph)*np.cos(th); z=np.sin(th); X,Y,Z=x,z,-y
uu=(np.arctan2(Z,X)/(2*np.pi)+.5)*1024-.5; vv=(np.arcsin(np.clip(Y,-1,1))/np.pi+.5)*512-.5
px=cv2.remap(sky,uu.astype(np.float32),vv.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); im.pixels.foreach_set(px.ravel()); im.update()
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes['Background']; t=nt.nodes.new('ShaderNodeTexEnvironment'); t.image=im; nt.links.new(t.outputs[0],bg.inputs[0])
l=bpy.data.lights.new('s','SUN'); l.energy=8.5; l.color=(1,.63,.34); l.angle=.009; so=bpy.data.objects.new('s',l); S.collection.objects.link(so); so.rotation_euler=Vector((-.87,-.36,.30)).to_track_quat('Z','Y').to_euler()
p=bpy.data.lights.new('c','POINT'); p.energy=1000; p.shadow_soft_size=.6; po=bpy.data.objects.new('c',p); S.collection.objects.link(po); po.location=(0,0,4.1)
S.render.engine='CYCLES'; S.cycles.samples=SP; S.cycles.max_bounces=5; S.cycles.diffuse_bounces=5; S.cycles.sample_clamp_indirect=6
me=E.data; at=me.color_attributes.new('bk','FLOAT_COLOR','POINT'); me.color_attributes.active_color=at; bpy.context.view_layer.objects.active=E
for o in S.objects: o.select_set(o==E)
def bake(f):
    t0=time.time(); bpy.ops.object.bake(type='DIFFUSE',pass_filter=f,target='VERTEX_COLORS'); at=me.color_attributes['bk']; a=np.empty(len(me.vertices)*4,np.float32); at.data.foreach_get('color',a); print(f,time.time()-t0,flush=True); return a.reshape(-1,4)[:,:3].copy()
po.hide_render=True; a=bake({'INDIRECT'}); so.hide_render=True; b=bake({'DIRECT'})
po.hide_render=False; bg.inputs[1].default_value=0; c=bake({'DIRECT','INDIRECT'})
np.savez('work/vb.npz',a=a,b=b,c=c)
