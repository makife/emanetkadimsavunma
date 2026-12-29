# kullanım: python3 tools/onizle.py p [_lo] i,j,k -> shots/onizle.png (tam boy ve baş)
import sys; B,SX_,I=sys.argv[1],sys.argv[2],[int(x) for x in sys.argv[3].split(',')]; sys.argv=['x','']; src=open('/home/claude/game/tools/thumbs.py').read(); exec(src[:src.index("if 'c' in sys.argv[1]")])
bpy.ops.wm.open_mainfile(filepath=f'work/hero_{B}{SX_.strip("-")}.blend'); S,co=studio(420,760,70); S.cycles.samples=16; S.view_settings.exposure=-.45; R=[]; back=len(I)<4
for i in I:
    c=C[i]; P=set(c['parts'].split()); yuz(i,B)
    for o in bpy.data.objects:
        if o.type!='MESH': continue
        pt=o.name.split('_')[1]; o.hide_render=pt not in P
        if not o.hide_render:
            for sl in o.material_slots: k=sl.material.get('k') or sl.material.name.split('.')[0]; m=mat(k,c['tint'].get(pt+':'+k) or c['tint'].get('*:'+k)); m['k']=k; sl.material=m
    col=[shoot(S,co,(-1.5,-4.6,1.35),(0,0,.98))]+([shoot(S,co,(1.8,4.4,1.5),(0,0,.98))] if back else [])+[shoot(S,co,(-.55,-1.7,1.80),(0,0,1.72))]; R.append(np.concatenate(col,1 if back else 0))
G=np.concatenate(R,0 if back else 1).astype(float); a=G[:,:,3:]/255; cv2.imwrite('shots/onizle.png',(G[:,:,:3]*a+np.array([60,70,84])*(1-a)).astype(np.uint8))
