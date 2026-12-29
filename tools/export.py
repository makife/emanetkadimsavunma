import bpy,math,numpy as np
bpy.ops.wm.open_mainfile(filepath='work/env.blend')
E=bpy.data.objects['env'];me=E.data; names=['stone','tile','relief']; NS=6
# sektör × malzeme: görüş konisi budaması için ayrı ağlar
for i in range(NS*3+3): me.materials.append(me.materials[0]) if 0 else None

d=np.load('work/vb.npz'); A=(d['a']+d['b'])*np.pi; B=d['c'].mean(-1)*np.pi
# komşu bloğa gömülü kalan ön yüz köşeleri: aynı yöne bakan komşulardan onar
from scipy.spatial import cKDTree
nv=len(me.vertices); co=np.empty(nv*3,np.float32); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); no=np.empty(nv*3,np.float32); me.vertices.foreach_get('normal',no); no=no.reshape(-1,3); cl=np.empty(nv*4,np.float32); me.color_attributes['Color'].data.foreach_get('color',cl); front=cl.reshape(-1,4)[:,1]<.5
fi=np.where(front)[0]; T=cKDTree(co[fi]); fix=0; A2=A.copy();B2=B.copy()
for i,nb in zip(fi,T.query_ball_point(co[fi],1.25)):
    q=fi[nb]; q=q[(no[q]@no[i])>.8]
    if len(q)<5: continue
    m=np.median(A[q],0)
    if A[i].max()<.45*m.max(): A2[i]=m*.9; B2[i]=max(B[i],np.median(B[q])*.9); fix+=1
A,B=A2,B2; print('Onarılan',fix,'/',len(fi)); print('A',np.percentile(A.max(-1),[5,50,90,99.8]),'B',np.percentile(B,[5,50,90,99.8]))
ma,mb=float(np.percentile(A,99.8)),float(np.percentile(B,99.5)); k=me.attributes.new('_lma','FLOAT_VECTOR','POINT'); k.data.foreach_set('vector',np.sqrt(np.clip(A/ma,0,1)).astype(np.float32).ravel()); k=me.attributes.new('_lmb','FLOAT','POINT'); k.data.foreach_set('value',np.sqrt(np.clip(B/mb,0,1)).astype(np.float32))
import json; p=np.load('work/plants.npz'); open('assets/plants.bin','wb').write(p['ivy'].astype('<f4').tobytes()+p['grass'].astype('<f4').tobytes()); json.dump({'a':ma,'b':1.35,'ivy':len(p['ivy']),'grass':len(p['grass'])},open('assets/meta.json','w'))
n=len(me.polygons); c=np.empty(n*3,np.float32); me.polygons.foreach_get('center',c); c=c.reshape(-1,3); m=np.empty(n,np.int32); me.polygons.foreach_get('material_index',m)
r=np.hypot(c[:,0],c[:,1]); s=(np.floor((np.arctan2(c[:,0],c[:,1])/(2*math.pi)+.5/NS)*NS)%NS).astype(int); s[(r<9.5)&(c[:,2]<2)]=NS; s[(c[:,2]>10.6)]=NS+1
key=m*(NS+2)+s; me.materials.clear()
import itertools
used=sorted(set(key)); 
for k in used: me.materials.append(bpy.data.materials.new(f'{names[k//(NS+2)]}_{k%(NS+2)}'))
me.polygons.foreach_set('material_index',np.searchsorted(used,key).astype(np.int32)); me.update()
bpy.context.view_layer.objects.active=E; E.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.separate(type='MATERIAL'); bpy.ops.object.mode_set(mode='OBJECT')
for o in bpy.data.objects:
    if o.name!='terrain': o.name=o.data.name=o.data.materials[0].name if len(o.data.materials)==1 else o.material_slots[o.data.polygons[0].material_index].name
print(len(bpy.data.objects),'nesne')
bpy.ops.export_scene.gltf(filepath='work/env.glb',export_format='GLB',export_yup=True,export_vertex_color='NAME',export_vertex_color_name='Color',export_materials='PLACEHOLDER',export_attributes=True)
