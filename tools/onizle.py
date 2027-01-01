# pişirmeden hızlı bakış: python3 tools/onizle.py <n> [örnek] → shots/k/on_<n>.jpg (PV=1 ile üretilmiş work/env<n>_pv.blend)
import bpy,sys,math,re,numpy as np,cv2; from mathutils import Vector
n=sys.argv[1]; sp=int(sys.argv[2]) if len(sys.argv)>2 else 20; gok=int(sys.argv[3]) if len(sys.argv)>3 else int(n)-1; bpy.ops.wm.open_mainfile(filepath=f'work/env{n}_pv.blend'); S=bpy.context.scene
for m in bpy.data.materials:
    k=m.name.split('.')[0]; nt=m.node_tree; b=nt.nodes.get('Principled BSDF')
    try: im=bpy.data.images.load(f'/home/claude/game/work/doku/{k}_A.png')
    except Exception: continue
    im.alpha_mode='CHANNEL_PACKED'; t=nt.nodes.new('ShaderNodeTexImage'); t.image=im; nt.links.new(t.outputs[0],b.inputs['Base Color']); nt.links.new(t.outputs[1],b.inputs['Roughness']); b.inputs['Specular IOR Level'].default_value=.5
    N_=bpy.data.images.load(f'/home/claude/game/work/doku/{k}_N.png'); N_.colorspace_settings.name='Non-Color'; N_.alpha_mode='CHANNEL_PACKED'; u=nt.nodes.new('ShaderNodeTexImage'); u.image=N_; s=nt.nodes.new('ShaderNodeSeparateColor'); c=nt.nodes.new('ShaderNodeCombineColor'); c.inputs[2].default_value=1; q=nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(u.outputs[0],s.inputs[0]); nt.links.new(s.outputs[0],c.inputs[0]); nt.links.new(s.outputs[1],c.inputs[1]); nt.links.new(c.outputs[0],q.inputs['Color']); nt.links.new(q.outputs[0],b.inputs['Normal'])
    if k in('vitrin','lamp'): nt.links.new(t.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=3
t=open('src/sky.js').read(); E=re.findall(r'sun: new THREE.Vector3\(([^)]*)\).*?col: new THREE.Vector3\(([^)]*)\).multiplyScalar\(([\d.]+)\), exp: ([\d.]+)',t)[gok]; s=[float(q) for q in E[0].split(',')]; c=[float(q)*float(E[2]) for q in E[1].split(',')]
l=bpy.data.lights.new('s','SUN'); l.energy=max(c)*.5; l.color=[q/max(c) for q in c]; l.angle=.01; o=bpy.data.objects.new('s',l); S.collection.objects.link(o); o.rotation_euler=Vector((s[0],-s[2],s[1])).to_track_quat('Z','Y').to_euler()
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.35,.5,.8,1); w.node_tree.nodes['Background'].inputs[1].default_value=.7
import json; 
try:
    for (x,y,z,e) in json.load(open(f'work/env{n}_lmp.json')): p=bpy.data.lights.new('c','POINT'); p.energy=e; p.color=(1,.72,.42); p.shadow_soft_size=.25; q=bpy.data.objects.new('c',p); S.collection.objects.link(q); q.location=(x,y,z)
except Exception as e_: print(e_)
S.render.engine='CYCLES'; S.cycles.samples=sp; S.cycles.use_denoising=False; S.cycles.max_bounces=3; S.render.resolution_x=760; S.render.resolution_y=480; S.view_settings.view_transform='AgX'; S.view_settings.exposure=math.log2(float(E[3]))-.4; cam=bpy.data.cameras.new('k'); cam.lens_unit='FOV'; cam.angle=1.35; K=bpy.data.objects.new('k',cam); S.collection.objects.link(K); S.camera=K; R=[]
for i,(p,h) in enumerate((((0,-9.5,1.9),(0,4,2.6)),((7,6.5,1.7),(-9,-5,2.4)),((-2,2.4,1.6),(-9,9,3.2)),((3.4,-3.4,1.9),(0,0,1.5)))):
    K.location=p; K.rotation_euler=(Vector(h)-Vector(p)).to_track_quat('-Z','Y').to_euler(); S.render.filepath=f'/tmp/on_{n}_{i}.png'; bpy.ops.render.render(write_still=True); R.append(cv2.fastNlMeansDenoisingColored(cv2.imread(f'/tmp/on_{n}_{i}.png'),None,4,6,3,9))
cv2.imwrite(f'shots/k/on_{n}.jpg',np.vstack([np.hstack(R[:2]),np.hstack(R[2:])]),[1,88])
