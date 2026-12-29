# Gerçek mimariden işaretli uzaklık alanı (çarpışma) ve zemin yükseklik haritası
import bpy,numpy as np,base64,zlib,json,math
from mathutils import Vector
from mathutils.bvhtree import BVHTree
bpy.ops.wm.open_mainfile(filepath='work/env.blend'); q=lambda o:BVHTree.FromPolygons([v.co for v in o.data.vertices],[p.vertices for p in o.data.polygons]); E=q(bpy.data.objects['env']); T=q(bpy.data.objects['terrain'])
N=144;NY=48;S=.25;O=(-18,-1,-18); D=np.zeros((NY,N,N),np.uint8); dirs=[Vector(d).normalized() for d in((.3,.9,.2),(-.8,.35,.3),(.5,-.7,.4),(.1,.2,.97),(-.4,-.5,-.6))]
for iy in range(NY):
    for iz in range(N):
        for ix in range(N):
            x,y,z=O[0]+(ix+.5)*S,O[1]+(iy+.5)*S,O[2]+(iz+.5)*S; p=Vector((x,-z,y)); h=E.find_nearest(p,1.3); d=1.27
            if h[0] is not None:
                d=h[3]
                if d<.95:
                    v=0
                    for r in dirs:
                        k=E.ray_cast(p,r,40)
                        v+=1 if k[0] is not None and k[1].dot(r)>0 else -1
                    if v>0: d=-d
            D[iy,iz,ix]=int(round(min(1.27,max(-1.27,d))*100))+128
M=288; H=np.zeros((M,M),np.float32)
for iz in range(M):
    for ix in range(M):
        x,z=-18+(ix+.5)*.125,-18+(iz+.5)*.125; o=Vector((x,-z,1.25)); a=E.ray_cast(o,Vector((0,0,-1)),6); b=T.ray_cast(o,Vector((0,0,-1)),30); H[iz,ix]=max([h[0].z for h in(a,b) if h[0] is not None],default=-3)
h=((np.clip(H,-3,1.25)+3)*200).round().astype('<u2'); z=lambda b:base64.b64encode(zlib.compress(b,9)).decode(); json.dump({'n':N,'ny':NY,'s':S,'o':O,'sdf':z(D.tobytes()),'m':M,'h':z(h.tobytes())},open('assets/collide.json','w'))
print('iç voksel',(D<128).mean(),'zemin',H[M//2,M//2+int(8/.125)],H[M//2,M//2+int(3/.125)])
