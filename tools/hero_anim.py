# Koşu ve duruş döngüleri: silüet düzleminde açı eğrileri, ayak yere basacak şekilde kalça yüksekliği; GLB aktarımı
import bpy,math,pickle,json,os,numpy as np
from mathutils import Matrix,Quaternion,Vector
from scipy.interpolate import CubicSpline
SFX=('_'+os.environ['HERO_BODY'] if os.environ.get('HERO_BODY') else '')+('_lo' if os.environ.get('HERO_LO') else '')
bpy.ops.wm.open_mainfile(filepath=f'work/hero{SFX}.blend'); d=pickle.load(open(f'work/hero{SFX}.pkl','rb')); hd,tl,par,BN,GR=[d[k] for k in('hd','tl','par','BN','GR')]; ro=bpy.data.objects['hero']; S=bpy.context.scene; S.render.fps=60
D=math.radians; RX=lambda a:np.array(Matrix.Rotation(D(a),3,'X')); RY=lambda a:np.array(Matrix.Rotation(D(a),3,'Y')); RZ=lambda a:np.array(Matrix.Rotation(D(a),3,'Z'))
def cyc(keys):  # periyodik eğri 0..1
    t,v=zip(*keys); return CubicSpline(list(t)+[t[0]+1],list(v)+[v[0]],bc_type='periodic')
# koşu, sağ bacak temas=0, itiş sonu=.27: yere basma kısa (döngünün dörtte biri), itişten sonra iki ayak da havada; topuk kalçaya çekilir, diz öne sürülür
thigh=cyc([(0.000,36),(0.065,27),(0.135,9),(0.205,-13),(0.270,-28),(0.340,-27),(0.430,-2),(0.540,42),(0.650,72),(0.745,78),(0.850,63),(0.930,45)]); knee=cyc([(0.000,14),(0.065,28),(0.135,33),(0.205,24),(0.270,11),(0.340,40),(0.430,98),(0.520,126),(0.620,120),(0.740,86),(0.850,44),(0.930,16)]); foot=cyc([(0.000,-4),(0.065,2),(0.135,5),(0.205,26),(0.270,56),(0.340,66),(0.450,52),(0.640,14),(0.800,-6),(0.930,-9)])
# yürüyüş: topuktan parmağa, sakin
wth=cyc([(0,25),(.12,19),(.30,3),(.50,-17),(.60,-11),(.72,13),(.86,29),(.94,28)]); wkn=cyc([(0,5),(.12,17),(.30,8),(.48,10),(.60,40),(.72,62),(.86,30),(.95,8)]); wft=cyc([(0,-16),(.10,0),(.38,2),(.52,22),(.62,36),(.75,8),(.90,-12)])
def frames(b,x,y): x=np.array(x,float);x/=np.linalg.norm(x);y=np.array(y,float);y-=x*(y@x);y/=np.linalg.norm(y); return np.stack([x,y,np.cross(x,y)],1)
def aim(b,to,pole,restpole): # kemiği yöne çevir
    r=frames(b,tl[b]-hd[b],restpole); return frames(b,to,pole)@r.T
REST=lambda s:np.array([0,.8,-.6])
def grip_rot(up,ed): return frames(0,up,ed)@frames(0,GR['up'],GR['ed']).T
def pose_run(p):
    G={}; s1=math.sin(2*pi*p); c1=math.cos(2*pi*(p-.02)); s2=math.sin(2*pi*(p-.135)); yaw=13*c1; dn=math.cos(4*pi*(p-.135))   # dn: ağırlık alınan an
    G['hips']=RZ(yaw)@RX(9+1.5*dn)@RY(6.5*math.cos(2*pi*(p-.135))); G['spineA']=RZ(yaw*.2)@RX(11+2*dn)@RY(2.5*math.cos(2*pi*(p-.135))); G['spineB']=RZ(-yaw*.8)@RX(14+2.2*dn); G['chest']=RZ(-yaw*1.6)@RX(15+2*dn)@RY(-7*math.cos(2*pi*(p-.16))); G['neck']=RZ(-yaw*.6)@RX(9)@RY(-3*math.cos(2*pi*(p-.16))); G['head']=RZ(-yaw*.06)@RX(3-1.2*dn)
    for s,o in(('.R',0),('.L',.5)):
        q=(p+o)%1; t,k,f=thigh(q),knee(q),foot(q); sg=1 if s=='.L' else -1; inn=RY(sg*7.0)
        G['thigh'+s]=RZ(yaw*.35)@inn@RX(-t); G['shin'+s]=RY(sg*5.5)@RX(-(t-k)); G['foot'+s]=RY(sg*2)@RX(f); G['toe'+s]=RX(f-(34*max(0,math.sin(2*pi*(q-.11)))**2 if .11<q<.61 else 0))
    # kollar: dirsek geriye omuz hizasına kadar çekilir, el önde çene hizasına çıkar; dirsek öndeyken kapanır, arkadayken açılır
    C=RZ(-yaw*1.35)@RX(10); a=c1*60-8; G['clav.L']=G['chest']@RY(-4)@RZ(-10*c1); G['uarm.L']=aim('uarm.L',C@np.array([.34,-math.sin(D(a)),-math.cos(D(a))]),[0,1,.25],[0,1,.2]); e=D(a+92+20*c1); G['farm.L']=aim('farm.L',C@np.array([-.16-.12*c1,-math.sin(e),-math.cos(e)]),[0,1,.8],[0,1,.5]); G['hand.L']=G['farm.L']@RX(4)
    b=-c1*47-6; G['clav.R']=G['chest']@RY(5)@RZ(8*c1); G['uarm.R']=aim('uarm.R',C@np.array([-.44,-math.sin(D(b)),-math.cos(D(b))]),[0,1,.25],[0,1,.2]); f=D(b*.80+80); G['farm.R']=aim('farm.R',C@np.array([-.20,-math.sin(f),-math.cos(f)]),[0,1,.6],[0,1,.5]); G['hand.R']=C@grip_rot([-.34,-.34-.20*c1,.84],[-.10,-.90,-.40])
    return G,.115*max(0,math.sin(2*pi*((p%.5)-.27)/.46)) if .27<(p%.5)<.5 else 0.
def pose_walk(p):
    G={}; s1=math.sin(2*pi*p); c1=math.cos(2*pi*p); yaw=7*c1
    G['hips']=RZ(yaw)@RX(1)@RY(2.4*math.sin(2*pi*p+.5)); G['spineA']=RZ(yaw*.2)@RX(4); G['spineB']=RZ(-yaw*.5)@RX(6); G['chest']=RZ(-yaw*1.0)@RX(6)@RY(-1.2*s1); G['neck']=RZ(-yaw*.4)@RX(4); G['head']=RX(1+.8*math.sin(4*pi*p))
    for s,o in(('.R',0),('.L',.5)):
        q=(p+o)%1; t,k,f=wth(q),wkn(q),wft(q); sg=1 if s=='.L' else -1
        G['thigh'+s]=RZ(yaw*.3+sg*3)@RY(sg*4)@RX(-t); G['shin'+s]=RZ(sg*3)@RY(sg*3)@RX(-(t-k)); G['foot'+s]=RZ(sg*5)@RX(f); G['toe'+s]=RZ(sg*5)@RX(f-(24*max(0,math.sin(2*pi*(q-.28)))**2 if .28<q<.78 else 0))
    C=RZ(-yaw*.8)@RX(4); a=c1*22; G['clav.L']=G['chest']; G['uarm.L']=aim('uarm.L',C@np.array([.24,-math.sin(D(a-4)),-math.cos(D(a-4))]),[0,1,.25],[0,1,.2]); e=D(a+22+8*c1); G['farm.L']=aim('farm.L',C@np.array([.04,-math.sin(e),-math.cos(e)]),[0,1,.8],[0,1,.5]); G['hand.L']=G['farm.L']@RX(6)
    b=-c1*12; G['clav.R']=G['chest']@RY(2); G['uarm.R']=aim('uarm.R',C@np.array([-.34,-math.sin(D(b-6)),-math.cos(D(b-6))]),[0,1,.25],[0,1,.2]); f=D(b+52); G['farm.R']=aim('farm.R',C@np.array([-.16,-math.sin(f),-math.cos(f)]),[0,1,.6],[0,1,.5]); G['hand.R']=C@grip_rot([-.30,-.66,.62+.04*c1],[-.05,-.68,-.72])
    return G,0.
def legs(G,L,R,o=3):
    for s,(t,k,f) in(('.L',L),('.R',R)): sg=1 if s=='.L' else -1; G['thigh'+s]=RY(sg*o)@RX(-t); G['shin'+s]=RY(sg*o)@RX(-(t-k)); G['foot'+s]=RX(f); G['toe'+s]=RX(f+6)
def torso(G,h,a,b,c,n,hd_,y=0): G['hips']=RZ(y*.4)@RX(h); G['spineA']=RZ(y*.6)@RX(a); G['spineB']=RZ(y*.8)@RX(b); G['chest']=RZ(y)@RX(c); G['neck']=RZ(y*.4)@RX(n); G['head']=RX(hd_); G['clav.L']=G['chest']; G['clav.R']=G['chest']@RY(6)
def pose_air(p):   # sıçrayış
    b=math.sin(2*pi*p); G={}; torso(G,8,14,16,14,4,-4,16); legs(G,(-34,34+4*b,52),(84+2*b,96,14)); C=RZ(16)
    return arms(G,([.42,-.72,-.12],[.10,-.86,.46]),([-.86,.38,-.18],[-.80,.10,.42+.04*b]),([-.62,.28,.74],[-.55,-.80,-.20])),None
def pose_fall(p):   # süzülüş: kollar açık, bacaklar yeri arar
    b=math.sin(2*pi*p); G={}; torso(G,4,8,14,16,10,10,-8); legs(G,(62+3*b,78,4),(4-3*b,58,34),7); return arms(G,([.90,.10,.20+.06*b],[.70,-.30,.52]),([-.92,.06,.12+.06*b],[-.72,-.34,.40]),([-.80,-.18,.58],[-.35,-.85,-.35])),None
def pose_tuck(p):   # takla: dizler göğse, çene içeri
    G={}; torso(G,30,52,70,82,96,108); legs(G,(128,132,30),(118,128,34),5); return arms(G,([.36,-.92,-.20],[-.30,-.60,-.70]),([-.52,-.80,-.10],[-.30,-.80,-.42]),([-.70,-.50,.45],[-.45,-.20,-.85])),None
def pose_land(p):   # iniş: derin çömelme, sol el yere uzanır, kılıç yanda açık
    G={}; torso(G,26,36,44,46,22,2,-10); legs(G,(96,112,0),(58,118,34),12); return arms(G,([.42,-.52,-.74],[.10,-.42,-.90]),([-.86,.34,-.10],[-.88,.10,.10]),([-.88,.34,.30],[-.30,-.85,-.35])),0.
def pose_idle(p):
    b=math.sin(2*pi*p); G={}; G['hips']=RZ(-22)@RX(-5)@RY(1.2*b); G['spineA']=RZ(-20)@RX(1); G['spineB']=RZ(-15)@RX(6-.8*b); G['chest']=RZ(-12)@RX(5-1.4*b); G['neck']=RZ(-6)@RX(4); G['head']=RZ(-1)@RX(2+.8*b)
    for s,t,k,y,o in(('.L',26,34,2,5),('.R',-8,20,-38,9)):
        sg=1 if s=='.L' else -1; G['thigh'+s]=RZ(y)@RY(-sg*o)@RX(-(t+.7*b)); G['shin'+s]=RZ(y)@RY(-sg*o*.6)@RX(-(t-k)); G['foot'+s]=RZ(y); G['toe'+s]=RZ(y)
    C=RZ(-12); G['clav.L']=G['chest']@RY(-1-b); G['uarm.L']=aim('uarm.L',C@np.array([.50,-.10,-.84]),[0,1,.2],[0,1,.2]); G['farm.L']=aim('farm.L',C@np.array([-.05,-.72,-.62+.03*b]),[0,1,.8],[0,1,.5]); G['hand.L']=G['farm.L']@RX(8)
    G['clav.R']=G['chest']@RY(2+b); G['uarm.R']=aim('uarm.R',C@np.array([-.44,-.22,-.86]),[0,1,.2],[0,1,.2]); G['farm.R']=aim('farm.R',C@np.array([.10,-.93,.02+.03*b]),[0,1,.9],[0,1,.5]); G['hand.R']=grip_rot([.26,-.50,.84+.02*b],[.10,-.85,-.52]); return G,0.
def lerpG(A,B,k):
    o={}
    for b in set(A)|set(B):
        if b in A and b in B: o[b]=np.array(Matrix(A[b]).to_quaternion().slerp(Matrix(B[b]).to_quaternion(),k).to_matrix())
        else: o[b]=(A.get(b) if b in A else B[b])
    return o
def base(hy,lean,tL,kL,tR,kR,yR=-30,o=8):
    G={'hips':RZ(hy)@RX(lean*.35),'spineA':RZ(hy*.8)@RX(lean*.7),'spineB':RZ(hy*.5)@RX(lean),'chest':RZ(hy*.35)@RX(lean),'neck':RX(lean*.4),'head':RX(0)}
    for s,t,k,y in(('.L',tL,kL,4),('.R',tR,kR,yR)): sg=1 if s=='.L' else -1; G['thigh'+s]=RZ(y)@RY(-sg*o)@RX(-t); G['shin'+s]=RZ(y)@RY(-sg*o*.5)@RX(-(t-k)); G['foot'+s]=RZ(y); G['toe'+s]=RZ(y)
    G['clav.L']=G['chest']; G['clav.R']=G['chest']; return G
def arms(G,L,R,sw):
    for s,(u,f) in(('.L',L),('.R',R)): G['uarm'+s]=aim('uarm'+s,u,[0,1,-.2],[0,1,.2]); G['farm'+s]=aim('farm'+s,f,[0,1,.3],[0,1,.5])
    G['hand.L']=G['farm.L']@RX(6); G['hand.R']=grip_rot(*sw); return G
ez=lambda a,b,x:(lambda t:t*t*(3-2*t))(min(1,max(0,(x-a)/(b-a))))
def pose_sky(p):    # kılıcı göğe kaldır
    A=arms(base(-14,24,30,52,-4,34),([.45,-.35,-.82],[-.1,-.8,-.3]),([-.42,-.25,-.85],[.05,-.75,-.55]),([.1,-.60,-.78],[-.1,-.7,.6])); B=arms(base(-6,-13,10,14,-10,10),([.80,.25,-.45],[.55,-.30,-.70]),([-.22,-.10,.97],[-.04,-.10,1.]),([.0,-.05,1.],[.1,-1.,.0]))
    return lerpG(lerpG(pose_idle(0)[0],A,ez(0,.22,p)),B,ez(.24,.46,p)),0.
def pose_push(p):   # sol avuç ileri: ayaz
    A=arms(base(38,8,14,40,8,40),([.55,.45,-.55],[-.5,-.35,.30]),([-.62,.30,-.60],[-.35,.05,-.85]),([-.3,.75,-.55],[-.3,.2,-.9])); B=arms(base(-30,17,46,52,-22,10),([.16,-.98,.10],[.02,-1.,.08]),([-.70,.55,-.25],[-.55,.55,-.45]),([-.35,.85,.25],[-.3,.1,-.9])); G=lerpG(lerpG(pose_idle(0)[0],A,ez(0,.28,p)),B,ez(.32,.46,p)); 
    k=ez(.32,.46,p); G['hand.L']=lerpG({'h':G['hand.L']},{'h':RX(-62)@G['farm.L']},k)['h']; return G,0.
def pose_slam(p):   # diz üstü yere saplama: şok
    A=arms(base(0,-16,40,70,10,62,-10),([.55,.1,.85],[-.55,-.05,.85]),([-.45,.1,.9],[.35,-.05,.95]),([.05,.55,.82],[.0,-.85,.5])); B=arms(base(-6,42,78,104,2,96,-14),([.35,-.60,-.72],[-.55,-.55,-.62]),([-.20,-.72,-.66],[.12,-.72,-.68]),([.05,-.62,-.78],[.0,-.78,.62])); return lerpG(lerpG(pose_idle(0)[0],A,ez(0,.30,p)),B,ez(.34,.46,p)),0.
pi=math.pi
def solve(G):
    M={}; P={}
    for b in BN:
        if b.startswith('sk'): continue
        g=G.get(b,M.get(par[b],np.eye(3))); M[b]=g; P[b]=hd[b].copy() if par[b] is None else P[par[b]]+M[par[b]]@(hd[b]-hd[par[b]])
    return M,P
def sole(M,P):
    z=9
    for s in('.L','.R'):
        for off in([0,.075,-hd['foot'+s][2]],[0,-.10,-hd['foot'+s][2]]): z=min(z,(P['foot'+s]+M['foot'+s]@np.array(off))[2])
        z=min(z,(P['toe'+s]+M['toe'+s]@np.array([0,-.09,-hd['toe'+s][2]]))[2])
    return z
for pb in ro.pose.bones: pb.rotation_mode='QUATERNION'
from scipy.ndimage import gaussian_filter1d
def smooth_run(n,low,pose_run=None,amp=.024):   # kalça tek bir yumuşak yay çizer (adım başına bir iniş çıkış), ayaklar iki kemikli IK ile yere basar
    F=[pose_run(f/n) for f in range(n)]; MP=[solve(G) for G,_ in F]; dz=np.array([-low[i]+F[i][1] for i in range(n)]); p=np.arange(n)/n; c=np.fft.rfft(dz)/n
    a=2*np.abs(c[2]); ph=np.angle(c[2]); dx=-(.026 if amp>.03 else .016)*np.cos(2*pi*(p-(.135 if amp>.03 else .30))); hz=dz.mean()+.012+min(amp,a)*np.cos(4*pi*p+ph); out=[]; T={}
    for s in('.L','.R'):
        A=np.array([MP[i][1]['foot'+s]+[0,0,dz[i]] for i in range(n)]); T[s]=np.stack([gaussian_filter1d(A[:,k],1.1,mode='wrap') for k in range(3)],1)
    def turn(a,b):
        a=a/np.linalg.norm(a);b=b/np.linalg.norm(b); v=np.cross(a,b); w=1+a@b; K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]); return np.eye(3)+K+K@K/w
    for i in range(n):
        G=F[i][0]; M,P=MP[i]
        for s in('.L','.R'):
            H=P['thigh'+s]+[dx[i],0,hz[i]]; K0=P['shin'+s]+[0,0,dz[i]]; A0=P['foot'+s]+[0,0,dz[i]]; H0=P['thigh'+s]+[0,0,dz[i]]; t=T[s][i].copy(); l1=np.linalg.norm(K0-H0); l2=np.linalg.norm(A0-K0); D_=t-H; d=np.linalg.norm(D_)
            if d>(l1+l2)*.992: D_*=(l1+l2)*.992/d; d=(l1+l2)*.992
            u=D_/d; pl=K0-H0; pl=pl-u*(pl@u)
            if np.linalg.norm(pl)<.03: pl=np.array([0,-1.,0])-u*(-u[1])
            pl/=np.linalg.norm(pl); ca=np.clip((l1*l1+d*d-l2*l2)/(2*l1*d),-1,1); K1=H+u*l1*ca+pl*l1*math.sqrt(1-ca*ca); A1=H+u*d
            G['thigh'+s]=turn(K0-H0,K1-H)@M['thigh'+s]; G['shin'+s]=turn(A0-K0,A1-K1)@M['shin'+s]; G['foot'+s]=M['foot'+s]; G['toe'+s]=M['toe'+s]
        out.append((G,(hz[i],dx[i])))
    print('kalça yayı',np.round([hz.min(),hz.max()],3),'eski',np.round([dz.min(),dz.max()],3)); return out
ro.animation_data_create(); meta={}
for name,fn,n in(('run',pose_run,40),('walk',pose_walk,64),('fall',pose_fall,60),('tuck',pose_tuck,12),('land',pose_land,12),('idle',pose_idle,144),('air',pose_air,60),('sky',pose_sky,72),('push',pose_push,72),('slam',pose_slam,72)):
    act=bpy.data.actions.new(name); ro.animation_data.action=act; low=[];last={}; feet=[]
    for f in range(n+1):
        G,fl=fn(f/n); M,P=solve(G); low.append(sole(M,P)); 
    low=np.array(low); SR=smooth_run(n,low,fn,.036 if name=='run' else .014) if name in('run','walk') else None
    for f in range(n+1):
        G,fl=fn(f/n) if SR is None else SR[f%n]; M,P=solve(G); dx_=fl[1] if SR is not None else 0.; dz=(fl[0] if SR is not None else -low[f%n]+fl) if fl is not None else 0.; feet.append((P['foot.R'][1],(P['foot.R'][2]+dz)))
        for b in M:
            pb=ro.pose.bones[b]; R0=np.array(pb.bone.matrix_local.to_3x3()); pg=M[par[b]] if par[b] else np.eye(3); q=Matrix(R0.T@pg.T@M[b]@R0).to_quaternion()
            if b in last and last[b].dot(q)<0: q=-q
            last[b]=q; pb.rotation_quaternion=q; pb.keyframe_insert('rotation_quaternion',frame=f)
            if b=='hips': pb.location=Matrix(R0.T)@Vector((dx_,0,dz)); pb.keyframe_insert('location',frame=f)
    if name in('run','walk'):
        y=np.array([a for a,_ in feet[:n]]); v=[(y[(i+1)%n]-y[i])*60 for i in range(2,9)]; meta[name+'Speed']=float(np.mean(v)); print('ayak hızı',v)
    tr=ro.animation_data.nla_tracks.new(); tr.name=name; tr.strips.new(name,0,act); tr.mute=False; ro.animation_data.action=None
m=json.load(open(f'work/hero{SFX}_meta.json')); m|=meta; json.dump(m,open(f'work/hero{SFX}_meta.json','w'))
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(f'work/hero{SFX}_anim.blend'))
for o in bpy.data.objects:
    if o.type=='MESH': 
        mo=o.modifiers.new('a','ARMATURE'); mo.object=ro; o.parent=ro
bpy.ops.export_scene.gltf(filepath=f'work/hero{SFX}.glb',export_format='GLB',export_yup=True,export_vertex_color='NAME',export_vertex_color_name='Color',export_materials='EXPORT',export_animations=True,export_animation_mode='NLA_TRACKS',export_optimize_animation_size=True,export_force_sampling=True,export_def_bones=False)
