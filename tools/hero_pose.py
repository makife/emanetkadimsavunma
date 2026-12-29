import sys; sys.argv=['x','-','0']; s=open('tools/hero_prev.py').read().replace("work/hero.blend","work/hero_anim.blend"); i=s.index("V={'f'"); s=s[:i]
exec(s)
ro=bpy.data.objects['hero']
for o in bpy.data.objects:
    if o.type=='MESH': mo=o.modifiers.new('a','ARMATURE'); mo.object=ro
S.cycles.samples=10; S.render.resolution_x=420; S.render.resolution_y=560; c.lens=50; c.clip_start=.01; k=0
for tr,fs in(('run',(3,)),('idle',(0,)),('sky',(30,)),('push',(30,)),('slam',(30,))):
    for t in ro.animation_data.nla_tracks: t.mute=t.name!=tr
    for f in fs:
        for cam in(((-4.2,-.1,1.0),) if tr in('run','idle') else ((-3.2,-2.6,1.2),)):
            S.frame_set(f); co.location=cam; co.rotation_euler=(Vector((0,-.05,.95))-Vector(cam)).to_track_quat('-Z','Y').to_euler(); S.render.filepath=f'/home/claude/game/shots/r{k}.png'; k+=1; bpy.ops.render.render(write_still=True)
for t in ro.animation_data.nla_tracks: t.mute=t.name!='run'
S.frame_set(0); co.location=(-.6,-4.2,1.2); co.rotation_euler=(Vector((0,0,1))-co.location).to_track_quat('-Z','Y').to_euler(); S.render.filepath='/home/claude/game/shots/r5.png'; bpy.ops.render.render(write_still=True)
