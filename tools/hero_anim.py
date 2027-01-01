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
thigh=cyc([(0.000,29),(0.065,22),(0.135,7),(0.205,-11),(0.270,-24),(0.340,-24),(0.430,-4),(0.540,33),(0.650,59),(0.745,64),(0.850,53),(0.930,38)]); knee=cyc([(0.000,20),(0.065,34),(0.135,40),(0.205,28),(0.270,13),(0.340,36),(0.430,90),(0.520,119),(0.620,116),(0.740,84),(0.850,46),(0.930,23)]); foot=cyc([(0.000,-3),(0.065,2),(0.135,5),(0.205,26),(0.270,56),(0.340,66),(0.450,52),(0.640,14),(0.800,-4),(0.930,-7)])
# yürüyüş: topuktan parmağa, sakin
wth=cyc([(0,25),(.12,19),(.30,3),(.50,-17),(.60,-11),(.72,13),(.86,29),(.94,28)]); wkn=cyc([(0,5),(.12,17),(.30,8),(.48,10),(.60,40),(.72,62),(.86,30),(.95,8)]); wft=cyc([(0,-16),(.10,0),(.38,2),(.52,22),(.62,36),(.75,8),(.90,-12)])
def frames(b,x,y): x=np.array(x,float);x/=np.linalg.norm(x);y=np.array(y,float);y-=x*(y@x);y/=np.linalg.norm(y); return np.stack([x,y,np.cross(x,y)],1)
def aim(b,to,pole,restpole): # kemiği yöne çevir
    r=frames(b,tl[b]-hd[b],restpole); return frames(b,to,pole)@r.T
REST=lambda s:np.array([0,.8,-.6])
def grip_rot(up,ed): return frames(0,up,ed)@frames(0,GR['up'],GR['ed']).T
def pose_run(p):
    G={}; s1=math.sin(2*pi*p); c1=math.cos(2*pi*(p-.02)); s2=math.sin(2*pi*(p-.135)); yaw=10*c1; dn=math.cos(4*pi*(p-.135))   # dn: ağırlık alınan an
    G['hips']=RZ(yaw)@RX(5+1.5*dn)@RY(5.5*math.cos(2*pi*(p-.135))); G['spineA']=RZ(yaw*.2)@RX(7+2*dn)@RY(2.5*math.cos(2*pi*(p-.135))); G['spineB']=RZ(-yaw*.8)@RX(9+2.2*dn); G['chest']=RZ(-yaw*1.6)@RX(10+2*dn)@RY(-7*math.cos(2*pi*(p-.16))); G['neck']=RZ(-yaw*.6)@RX(6)@RY(-3*math.cos(2*pi*(p-.16))); G['head']=RZ(-yaw*.06)@RX(3-1.2*dn)
    for s,o in(('.R',0),('.L',.5)):
        q=(p+o)%1; t,k,f=thigh(q),knee(q),foot(q); sg=1 if s=='.L' else -1; inn=RY(sg*3.4)
        G['thigh'+s]=RZ(yaw*.35)@inn@RX(-t); G['shin'+s]=RY(sg*2.4)@RX(-(t-k)); G['foot'+s]=RY(sg*2)@RX(f); G['toe'+s]=RX(f-(34*max(0,math.sin(2*pi*(q-.11)))**2 if .11<q<.61 else 0))
    # kollar: dirsek geriye omuz hizasına kadar çekilir, el önde çene hizasına çıkar; dirsek öndeyken kapanır, arkadayken açılır
    C=RZ(-yaw*1.35)@RX(10); a=c1*48-11; G['clav.L']=G['chest']@RY(-4)@RZ(-10*c1); G['uarm.L']=aim('uarm.L',C@np.array([.34,-math.sin(D(a)),-math.cos(D(a))]),[0,1,.25],[0,1,.2]); e=D(a+80+12*c1); G['farm.L']=aim('farm.L',C@np.array([-.10-.10*c1,-math.sin(e),-math.cos(e)]),[0,1,.8],[0,1,.5]); G['hand.L']=G['farm.L']@RX(4)
    b=-c1*40-9; G['clav.R']=G['chest']@RY(5)@RZ(8*c1); G['uarm.R']=aim('uarm.R',C@np.array([-.44,-math.sin(D(b)),-math.cos(D(b))]),[0,1,.25],[0,1,.2]); f=D(b*.85+68); G['farm.R']=aim('farm.R',C@np.array([-.20,-math.sin(f),-math.cos(f)]),[0,1,.6],[0,1,.5]); G['hand.R']=C@grip_rot([-.30,-.46-.16*c1,.80],[-.10,-.88,-.46])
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
    b=math.sin(2*pi*p); G={}; G['hips']=RZ(-18)@RX(-1)@RY(1.2*b); G['spineA']=RZ(-16)@RX(2); G['spineB']=RZ(-15)@RX(6-.8*b); G['chest']=RZ(-12)@RX(5-1.4*b); G['neck']=RZ(-6)@RX(4); G['head']=RZ(-1)@RX(2+.8*b)
    for s,t,k,y,o in(('.L',17,22,-2,4),('.R',-5,13,-30,6)):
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
ez0=0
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
# --- yere düşme ve kalkma. Açılar dünya ekseninde: eksi geriye (sırtüstü -90), artı öne (yüzüstü 90). Yönler: x sol, y arka, z yukarı.
# Anahtar pozlar arasından kesintisiz eğri geçer; baş ve eller gövdeyi gecikmeyle izler. Yere değen nokta kaymaz, yol oradan hesaplanır (yerYol).
def yat(h,a,b,c,n,hd_,L,R,al,ar,sw,y=0,o=5,W=None):
    G={}; torso(G,h,a,b,c,n,hd_,y); legs(G,L,R,o)
    if W:   # yana yatış: kalça, bel, sırt, göğüs, boyun, baş, sol bacak, sağ bacak
        w=dict(zip(('hips','spineA','spineB','chest','neck','head','L','R'),W))
        for b_ in list(G): k=b_ if b_ in w else 'chest' if b_.startswith('clav') else b_[-1]; G[b_]=RY(w[k])@G[b_]
    return arms(G,al,ar,sw)
GEC={'head':.030,'neck':.016,'chest':.006,'uarm.L':.014,'uarm.R':.014,'farm.L':.030,'farm.R':.026,'hand.L':.042,'hand.R':.036,'foot.L':.014,'foot.R':.014,'toe.L':.02,'toe.R':.02}
def akis(K):   # K: (an, poz, yerden yükseklik)
    T=[k[0] for k in K]; B=list(K[0][1]); Q={b:[] for b in B}
    for _,G,_f in K:
        for b in B:
            q=np.array(Matrix(G[b]).to_quaternion()); 
            if Q[b] and Q[b][-1]@q<0: q=-q
            Q[b].append(q)
    def her(V,p):   # Catmull-Rom, aralığa göre ağırlıklı teğet
        i=min(max(0,int(np.searchsorted(T,p,'right'))-1),len(T)-2); h=T[i+1]-T[i]; u=min(1,max(0,(p-T[i])/h))
        def tg(j):
            if j==0 or j==len(T)-1: return V[j]*0
            a=(V[j]-V[j-1])/(T[j]-T[j-1]); b=(V[j+1]-V[j])/(T[j+1]-T[j]); wa=T[j+1]-T[j]; wb=T[j]-T[j-1]; return (a*wa+b*wb)/(wa+wb)*.86
        m0,m1=tg(i)*h,tg(i+1)*h; u2=u*u;u3=u2*u; return V[i]*(2*u3-3*u2+1)+m0*(u3-2*u2+u)+V[i+1]*(3*u2-2*u3)+m1*(u3-u2)
    F=[np.array([k[2]]) for k in K]; alt=-.10 if min(k[2] for k in K)<0 else 0.
    def f(p):
        G={}
        for b in B:
            g=GEC.get(b,0.)*min(1,(1-p)/.12)*min(1,p/.05); q=her(Q[b],p-g); q/=np.linalg.norm(q); G[b]=np.array(Quaternion(q).to_matrix())
        return G,max(alt,float(her(F,p)[0]))
    f.K=K; return f
_ID=pose_idle(0)[0]
# ortak duruşlar
_DIZ=lambda c=0,hd_=-6,kl=([-.30,-.45,-.84],[-.10,-.80,-.58]),sw=([-.15,-.55,.82],[-.1,-.8,-.55]),y=-8: yat(8+c*.4,16+c,22+c,24+c,10+c*.5,hd_,(88,92,0),(2,96,62),([.42,-.62,-.66],[-.05,-.72,-.68]),kl,sw,y,8)   # tek diz üstünde
_SAPLA=([-.34,-.72,-.60],[.12,-.90,-.42]),([.0,-.06,-1.],[-.2,-1.,.05])   # kılıç ucu yerde
_KALK=yat(8,18,22,22,8,-2,(56,62,2),(-10,36,34),([.50,-.30,-.80],[.05,-.72,-.68]),([-.72,-.10,-.68],[-.66,-.55,-.50]),([-.75,-.45,.48],[-.2,-.9,-.4]),-12,7)
_SAV=yat(3,8,12,10,4,0,(24,30,0),(-8,20,16),([.52,-.20,-.82],[.02,-.74,-.60]),([-.80,.10,-.58],[-.82,-.22,-.52]),([-.72,-.15,-.68],[-.1,-.9,.4]),-16,7)   # kalkarken kılıcı yana savurur
# 1) sendeler, tek dize düşer, kılıca dayanır, başını kaldırıp kalkar
pose_diz=akis([(0,_ID,0.),(.07,yat(-4,-12,-20,-24,-10,16,(10,16,0),(-14,18,20),([.62,-.66,-.30],[.35,-.90,-.05]),([-.74,-.46,-.35],[-.60,-.74,.15]),([-.55,-.25,.80],[-.3,-.9,-.2]),14),0.),(.18,yat(6,4,2,6,10,24,(46,58,2),(-18,44,40),([.72,-.34,-.50],[.45,-.80,-.20]),([-.72,-.46,-.48],[-.35,-.85,-.30]),([-.40,-.50,.60],[-.2,-.8,-.5]),4),0.),(.31,yat(18,34,44,48,38,44,(90,98,2),(4,98,62),([.44,-.52,-.74],[-.10,-.62,-.78]),*_SAPLA,-4,8),0.),(.40,yat(16,30,40,44,42,52,(88,94,0),(2,96,62),([.42,-.56,-.72],[-.08,-.66,-.74]),*_SAPLA,-4,8),0.),(.56,yat(14,27,36,39,30,32,(88,93,0),(2,96,62),([.42,-.58,-.70],[-.06,-.68,-.72]),*_SAPLA,-6,8),0.),(.68,yat(10,18,25,27,8,-10,(86,90,0),(0,94,62),([.42,-.60,-.68],[-.05,-.70,-.70]),*_SAPLA,-8,8),0.),(.83,_KALK,0.),(.92,_SAV,0.),(1,_ID,0.)])
# 2) geriye sendeler, kalçası, sonra sırtı yere gelir, bacaklar hızla kalkıp iner; dirseği üstünde doğrulmuş kalır
_GR=yat(-82,-72,-60,-48,-32,-8,(128,98,-4),(99,16,-62),([.62,.66,-.42],[.50,-.66,-.55]),([-.84,.30,-.30],[-.72,-.62,-.28]),([-.75,-.60,.28],[-.3,-.4,.85]),8,8)
pose_geri=akis([(0,_ID,0.),(.10,yat(-8,-18,-28,-32,-12,18,(20,18,-6),(-16,20,22),([.50,-.84,-.05],[.25,-.92,.28]),([-.62,-.72,-.10],[-.45,-.86,.22]),([-.5,.1,.86],[-.3,-.9,.1]),12),0.),(.27,yat(-20,-26,-26,-22,0,20,(52,50,-12),(-4,44,26),([.66,-.66,.20],[.40,-.85,.34]),([-.80,-.48,.10],[-.66,-.68,.30]),([-.7,.15,.70],[-.3,-.8,.5]),6),0.),(.45,yat(-34,-28,-18,-10,8,14,(86,92,-10),(70,78,-6),([.72,.10,-.60],[.48,.30,-.82]),([-.84,-.30,.10],[-.74,-.60,.20]),([-.8,.0,.6],[-.3,-.7,.6]),4),0.),(.58,yat(-70,-64,-54,-44,-26,-2,(112,76,-40),(98,62,-46),([.76,.50,-.40],[.72,.40,-.56]),([-.88,.10,.20],[-.80,-.40,.40]),([-.85,.2,.45],[-.3,-.5,.8]),5),0.),(.69,yat(-94,-90,-84,-76,-54,-26,(142,74,-62),(130,58,-70),([.84,.36,-.20],[.86,-.10,-.45]),([-.88,.36,.06],[-.86,-.05,.30]),([-.8,.5,.3],[-.3,.0,.9]),6),0.),(.84,yat(-85,-77,-68,-58,-42,-20,(128,90,-10),(104,26,-60),([.70,.56,-.42],[.60,-.50,-.60]),([-.86,.32,-.18],[-.78,-.46,-.10]),([-.78,-.40,.28],[-.3,-.4,.85]),7,8),0.),(1,_GR,0.)])
pose_geri_k=akis([(0,_GR,0.),(.16,yat(-58,-40,-22,-10,-2,-4,(122,104,0),(92,30,-40),([.40,.80,-.46],[.24,.40,-.88]),([-.74,-.50,-.10],[-.52,-.84,.10]),([-.60,-.60,.50],[-.3,-.5,.8]),16,9),0.),(.32,yat(-26,-4,12,20,12,-4,(112,112,2),(66,74,10),([.46,.66,-.60],[.30,.34,-.90]),([-.62,-.72,-.10],[-.40,-.90,.14]),([-.35,-.80,.50],[-.2,-.5,.85]),14,11),0.),(.46,yat(10,24,32,34,16,-6,(98,110,2),(8,112,64),([.52,.10,-.84],[.30,-.30,-.90]),([-.70,-.50,-.50],[-.40,-.88,-.20]),([-.50,-.80,.30],[-.2,-.5,.85]),4,11),0.),(.62,_DIZ(-2,-8,([-.78,.16,-.60],[-.80,-.20,-.56]),([-.86,-.30,-.42],[-.2,-.9,.3]),-14),0.),(.80,_KALK,0.),(.91,_SAV,0.),(1,_ID,0.)])
# kip: bacakları toplar, kalçadan fırlayıp ayağa sıçrar
pose_kip=akis([(0,_GR,0.),(.22,yat(-128,-112,-98,-84,-72,-44,(196,92,70),(190,84,66),([.56,.46,.60],[.30,.74,.60]),([-.60,.46,.60],[-.40,.74,.54]),([-.6,.6,.5],[-.3,-.3,.9]),0,5),0.),(.34,yat(-122,-112,-104,-92,-78,-50,(168,54,0),(164,50,0),([.56,.50,.56],[.34,.80,.48]),([-.60,.50,.56],[-.44,.80,.40]),([-.6,.7,.3],[-.3,-.3,.9]),0,5),.02),(.47,yat(-72,-82,-84,-76,-54,-26,(62,42,-20),(56,40,-20),([.80,.10,.56],[.66,-.40,.60]),([-.84,.10,.50],[-.72,-.40,.52]),([-.8,.1,.6],[-.3,-.5,.8]),0,5),.20),(.60,yat(-18,-20,-18,-8,2,6,(52,80,8),(36,74,16),([.86,-.36,.10],[.60,-.76,.10]),([-.90,-.20,.10],[-.80,-.50,.10]),([-.9,-.1,.4],[-.3,-.8,.5]),4,8),.10),(.72,yat(26,36,42,42,18,-4,(96,118,4),(58,112,36),([.52,-.56,-.64],[.10,-.60,-.79]),([-.88,.30,-.30],[-.90,.0,-.20]),([-.90,.20,.10],[-.3,-.9,.1]),-8,11),0.),(.86,_KALK,0.),(.94,_SAV,0.),(1,_ID,0.)])
# 3) ağır darbe: ikiye katlanıp savrulur, sırtının üstünden geri takla atar, el yerde kayarak durur
d360=lambda v:v-360
pose_takla=akis([(0,_ID,0.),(.055,yat(4,24,40,48,40,34,(42,26,-6),(26,22,0),([.40,-.90,.05],[.18,-.96,.20]),([-.46,-.86,.10],[-.28,-.92,.24]),([-.3,-.7,.6],[-.2,-.6,.8]),8),.05),(.15,yat(-44,-26,-10,4,18,26,(64,44,-34),(50,38,-28),([.54,-.80,.26],[.30,-.84,.44]),([-.62,-.72,.30],[-.44,-.74,.50]),([-.5,-.4,.75],[-.3,-.5,.8]),5),.26),(.25,yat(-104,-90,-74,-58,-34,-10,(112,70,-44),(100,62,-44),([.84,-.10,.45],[.70,.10,.70]),([-.88,-.10,.42],[-.78,.10,.62]),([-.8,.4,.5],[-.3,-.1,.95]),5),.02),(.33,yat(-158,-140,-120,-100,-76,-52,(232,114,-88),(222,108,-84),([.80,.54,.10],[.74,.64,-.10]),([-.86,.48,.10],[-.80,.58,.0]),([-.9,.4,.1],[-.3,-.1,.95]),3),0.),(.41,yat(-224,-206,-188,-170,-150,-134,(298,124,-144),(286,118,-138),([.66,.52,-.54],[.50,.44,-.75]),([-.82,.50,-.24],[-.84,.50,-.10]),([-.9,.4,.1],[-.3,.2,.9]),0),0.),(.49,yat(-290,-276,-264,-256,-250,-250,(360,128,-260),(338,122,-282),([.56,.06,-.82],[.34,-.30,-.89]),([-.88,.40,-.22],[-.90,.38,.0]),([-.92,.35,.15],[-.3,-.4,.85]),-4,9),0.),(.58,yat(d360(34),d360(46),d360(52),d360(54),d360(34),d360(10),(360+104,122,d360(4)),(360+8,112,d360(58)),([.44,-.50,-.74],[.06,-.34,-.94]),([-.86,.44,.10],[-.84,.36,.38]),([-.80,.50,.32],[-.3,-.2,.9]),-10,13),0.),(.70,yat(d360(32),d360(42),d360(46),d360(48),d360(18),d360(-10),(360+100,118,d360(2)),(360+6,110,d360(60)),([.44,-.46,-.77],[.08,-.30,-.95]),([-.86,.46,.06],[-.84,.38,.36]),([-.82,.50,.26],[-.3,-.2,.9]),-12,13),0.),(.83,_KALK,0.),(.92,_SAV,0.),(1,_ID,0.)])
# 4) arkadan darbe: beli kırılır, öne sendeler, diz, el, göğüs sırasıyla yere gelir
_ON=yat(84,80,72,62,42,16,(-58,64,100),(-80,12,97),([.80,-.50,-.26],[-.10,-.96,-.20]),([-.88,-.40,-.22],[-.36,-.92,-.10]),([-.62,-.76,.10],[-.2,-.1,.97]),8,10)
pose_on=akis([(0,_ID,0.),(.10,yat(10,0,-12,-18,-26,-34,(8,18,8),(-20,18,30),([.70,.60,-.10],[.60,.50,.50]),([-.74,.58,.0],[-.66,.44,.55]),([-.6,.3,.75],[-.3,-.8,.5]),-10),0.),(.27,yat(28,30,30,26,6,-14,(54,48,0),(-34,26,52),([.68,-.34,.30],[.34,-.90,.20]),([-.76,-.30,.24],[-.52,-.82,.16]),([-.6,-.5,.6],[-.2,-.7,.7]),0),0.),(.43,yat(40,50,54,52,30,2,(22,84,40),(-8,82,56),([.50,-.84,-.10],[.16,-.92,-.34]),([-.62,-.76,-.06],[-.34,-.90,-.22]),([-.55,-.75,.35],[-.2,-.4,.9]),4),0.),(.56,yat(64,70,74,72,52,18,(-28,58,60),(-34,54,60),([.52,-.78,-.36],[.10,-.66,-.74]),([-.66,-.68,-.32],[-.34,-.80,-.48]),([-.60,-.78,.15],[-.2,-.2,.95]),3,7),0.),(.68,yat(85,87,86,80,62,40,(-74,42,94),(-80,36,92),([.72,-.54,-.42],[-.06,-.93,-.34]),([-.82,-.46,-.30],[-.40,-.88,-.24]),([-.65,-.75,.05],[-.2,-.05,.97]),4,8),-.05),(.82,yat(84,83,78,70,54,34,(-68,40,98),(-81,18,96),([.70,-.50,-.52],[-.10,-.90,-.42]),([-.82,-.42,-.38],[-.38,-.90,-.22]),([-.63,-.76,.06],[-.2,-.05,.97]),6,9),-.08),(1,_ON,-.08)])
pose_on_k=akis([(0,_ON,-.08),(.17,yat(72,64,50,38,14,-6,(-36,88,70),(-62,24,66),([.50,-.46,-.72],[.10,-.16,-.98]),([-.62,-.44,-.64],[-.22,-.40,-.89]),([-.55,-.82,.06],[-.2,-.1,.97]),8,10),0.),(.32,yat(56,54,48,42,20,-2,(70,122,22),(-38,58,60),([.46,-.48,-.74],[.10,-.20,-.97]),([-.62,-.46,-.62],[-.24,-.50,-.82]),([-.50,-.84,.10],[-.2,-.1,.97]),4,12),0.),(.47,yat(26,36,42,44,26,8,(94,106,2),(-2,98,62),([.46,-.54,-.70],[.0,-.66,-.75]),*_SAPLA,-2,10),0.),(.64,yat(12,20,27,29,10,-10,(88,92,0),(2,96,62),([.42,-.60,-.68],[-.05,-.70,-.70]),*_SAPLA,-8,8),0.),(.81,_KALK,0.),(.91,_SAV,0.),(1,_ID,0.)])
# 5) arkadan ağır darbe: omuz üstünden öne yuvarlanır, hızını kaybetmeden tek dize oturur
d3=lambda v:v+360
pose_yuvar=akis([(0,_ID,0.),(.055,yat(14,0,-14,-22,-30,-36,(4,22,20),(-26,24,36),([.66,.66,.0],[.55,.55,.55]),([-.70,.64,.05],[-.62,.50,.60]),([-.6,.4,.7],[-.3,-.8,.5]),-10),.03),(.15,yat(52,56,58,58,44,24,(-10,34,50),(-38,26,62),([.50,-.82,.20],[.26,-.92,-.10]),([-.60,-.76,.16],[-.40,-.88,-.06]),([-.6,-.6,.5],[-.2,-.4,.9]),8),.20),(.25,yat(104,118,128,134,142,150,(-52,66,86),(-74,54,98),([.56,-.50,-.66],[.10,-.20,-.97]),([-.70,-.56,-.42],[-.50,-.80,-.20]),([-.80,-.55,.20],[-.2,.0,.97]),14),.02),(.34,yat(168,190,206,214,232,246,(-104,112,172),(-124,102,184),([.66,-.10,-.74],[.10,.50,-.86]),([-.86,-.10,-.46],[-.84,.20,-.40]),([-.92,.2,.1],[-.2,.1,.97]),16),0.),(.43,yat(238,258,270,276,290,300,(-152,124,236),(-170,116,248),([.84,.20,-.40],[.56,-.20,-.74]),([-.90,.10,-.36],[-.86,-.30,-.30]),([-.9,-.3,.2],[-.2,.1,.97]),10),0.),(.51,yat(310,326,336,342,348,352,(-214,126,305),(-256,118,330),([.60,-.60,-.50],[.10,-.86,-.50]),([-.84,-.34,-.36],[-.72,-.66,-.14]),([-.8,-.5,.3],[-.2,-.3,.9]),0,8),0.),(.60,yat(d3(26),d3(38),d3(44),d3(46),d3(26),d3(2),(-360+98,118,d3(2)),(-360+6,110,d3(60)),([.46,-.50,-.73],[.06,-.34,-.94]),([-.88,.24,-.30],[-.90,.20,.10]),([-.86,.34,.30],[-.3,-.2,.9]),-10,12),0.),(.71,yat(d3(14),d3(24),d3(30),d3(32),d3(10),d3(-12),(-360+92,98,d3(0)),(-360+2,100,d3(62)),([.44,-.56,-.70],[.0,-.60,-.80]),([-.84,.30,-.40],[-.88,.20,-.10]),([-.86,.40,.20],[-.3,-.3,.9]),-14,10),0.),(.83,_KALK,0.),(.92,_SAV,0.),(1,_ID,0.)])
# 6) yandan darbe: bükülür, bacağı boşalır, kalçası üstüne yana devrilir, dirseğine dayanıp doğrulur
_YN=yat(-4,2,6,6,4,-4,(58,66,0),(74,78,0),([.72,-.24,-.66],[.30,-.90,-.32]),([-.30,-.86,.10],[.20,-.92,.02]),([.10,-.78,.60],[-.2,-.5,.8]),-10,4,W=(76,64,50,36,20,6,82,58))
pose_yan=akis([(0,_ID,0.),(.10,yat(2,2,4,4,2,2,(18,26,2),(-6,16,16),([.80,-.30,-.20],[.62,-.66,.36]),([-.30,-.90,-.10],[.20,-.92,.20]),([-.2,-.2,.95],[-.3,-.9,.1]),16,5,W=(6,-8,-22,-34,-30,-26,4,8)),0.),(.28,yat(4,8,10,10,6,4,(44,70,10),(2,28,18),([.90,-.20,.16],[.78,-.44,.40]),([-.56,-.70,.34],[-.20,-.84,.44]),([-.5,-.1,.85],[-.3,-.9,.1]),8,6,W=(20,16,8,0,-6,-8,16,26)),0.),(.44,yat(2,6,10,12,10,8,(66,98,6),(40,50,2),([.90,-.24,-.34],[.76,-.40,-.50]),([-.46,-.66,.58],[-.10,-.70,.70]),([-.4,.0,.9],[-.2,-.8,.6]),0,5,W=(50,44,34,24,12,4,54,44)),0.),(.57,yat(-4,2,8,10,8,6,(66,82,0),(64,54,-10),([.94,-.26,-.22],[.74,-.60,-.28]),([-.20,-.70,.68],[.20,-.60,.78]),([-.2,.2,.96],[-.2,-.8,.5]),-4,4,W=(80,80,74,64,46,26,86,70)),0.),(.68,yat(-6,0,6,8,6,2,(60,70,0),(76,60,-6),([.90,-.30,-.32],[.60,-.74,-.28]),([-.16,-.76,.62],[.26,-.70,.66]),([-.1,-.1,.98],[-.2,-.8,.5]),-8,4,W=(86,86,80,70,52,30,88,66)),0.),(.83,yat(-4,2,6,7,4,-2,(58,66,0),(74,74,0),([.78,-.26,-.58],[.36,-.88,-.30]),([-.26,-.86,.24],[.22,-.92,.16]),([.05,-.6,.78],[-.2,-.6,.7]),-10,4,W=(78,68,55,41,24,9,83,60)),0.),(1,_YN,0.)])
pose_yan_k=akis([(0,_YN,0.),(.17,yat(4,12,18,20,10,-4,(50,84,10),(88,92,0),([.60,-.20,-.78],[.36,-.16,-.92]),([-.56,-.76,-.10],[-.20,-.95,.05]),([-.20,-.85,.45],[-.2,-.5,.8]),-4,6,W=(54,42,30,20,10,3,66,26)),0.),(.32,yat(18,28,34,36,18,-2,(14,104,58),(92,104,2),([.54,-.20,-.82],[.34,-.24,-.91]),([-.66,-.66,-.30],[-.36,-.92,-.10]),([-.40,-.82,.40],[-.2,-.5,.8]),8,10,W=(20,16,12,8,4,1,18,2)),0.),(.47,yat(12,20,26,28,12,-8,(4,98,62),(90,96,0),([.46,-.56,-.68],[.0,-.70,-.71]),([-.84,.06,-.50],[-.84,-.26,-.46]),([-.86,-.35,-.30],[-.2,-.9,.3]),12,9,W=(2,2,2,1,0,0,0,0)),0.),(.62,yat(8,16,21,22,6,-10,(2,96,62),(86,90,0),([.44,-.58,-.68],[-.05,-.70,-.70]),([-.86,.10,-.48],[-.86,-.22,-.44]),([-.88,-.30,-.30],[-.2,-.9,.3]),12,8),0.),(.80,yat(8,16,20,20,8,-2,(-8,34,34),(52,58,2),([.50,-.30,-.80],[.05,-.72,-.68]),([-.76,-.06,-.64],[-.70,-.50,-.50]),([-.75,-.45,.48],[-.2,-.9,-.4]),4,7),0.),(.91,_SAV,0.),(1,_ID,0.)])
DUS={'diz':(pose_diz,102),'geri':(pose_geri,60),'geri_k':(pose_geri_k,78),'kip':(pose_kip,60),'takla':(pose_takla,108),'on':(pose_on,58),'on_k':(pose_on_k,76),'yuvar':(pose_yuvar,104),'yan':(pose_yan,58),'yan_k':(pose_yan_k,76)}
NOK=[(f'{b}{s}',q,pd) for s in('.L','.R') for b,q,pd in(('foot',(0,.075,None),0.),('foot',(0,-.10,None),0.),('toe',(0,-.09,None),0.),('foot',(0,.06,-.03),.03),('shin',(0,-.07,0),.03),('shin',(0,.07,0),.05),('farm',(0,0,.045),.08),('farm',(0,0,-.045),.08),('hand',(0,0,-.05),.05),('hand',(0,0,.05),.05))]+[('hips',q,.075) for q in((0,.135,-.02),(.10,.10,-.04),(-.10,.10,-.04),(0,-.13,0),(.165,0,-.02),(-.165,0,-.02))]+[('chest',q,.075) for q in((.09,.135,.06),(-.09,.135,.06),(0,-.15,.02),(.19,0,.08),(-.19,0,.08))]+[('spineB',(0,.12,0),.07),('spineB',(0,-.13,0),.07),('neck',(0,.06,0),.03),('head',(0,.115,.12),.03),('head',(.03,-.13,.05),.03),('head',(.09,0,.1),.03)]
def noktalar(M,P): return np.array([P[b]+M[b]@np.array([q[0],q[1],-hd[b][2] if q[2] is None else q[2]])+[0,0,pd] for b,q,pd in NOK])   # pd: kumaş ve kas payı
def yerYol(fn,n):   # en alttaki nokta yere oturur; değdiği sürece kaymaz, gövde onun üstünden yol alır
    F=[fn(i/n) for i in range(n+1)]; MP=[solve(G) for G,_ in F]; N=[noktalar(*m) for m in MP]; low=np.array([a[:,2].min() for a in N]); ls=gaussian_filter1d(low,1.6,mode='nearest'); dz=-np.minimum(ls,low+.012)+[f for _,f in F]; V=np.zeros((n+1,2)); v=np.zeros(2)
    for i in range(n):
        z=np.maximum(N[i][:,2]-low[i],N[i+1][:,2]-low[i+1]); w=np.exp(-(z/.018)**2); 
        if w.sum()>1e-3 and F[i][1]<.03: v=-((N[i+1]-N[i])[:,:2]*w[:,None]).sum(0)/w.sum()
        V[i+1]=v
    V=gaussian_filter1d(V,1.8,axis=0,mode='nearest'); V[0]=0; Y=np.cumsum(V,0); m=np.abs(Y).max(); return F,dz,Y*min(1,3./max(m,.01))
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
HIZ={}
def smooth_run(n,low,pose_run=None,amp=.024):   # kalça tek bir yumuşak yay çizer (adım başına bir iniş çıkış), ayaklar iki kemikli IK ile yere basar
    F=[pose_run(f/n) for f in range(n)]; MP=[solve(G) for G,_ in F]; dz=np.array([-low[i]+F[i][1] for i in range(n)]); p=np.arange(n)/n; c=np.fft.rfft(dz)/n
    a=2*np.abs(c[2]); ph=np.angle(c[2]); dx=-(.026 if amp>.03 else .016)*np.cos(2*pi*(p-(.135 if amp>.03 else .30))); hz=dz.mean()+.012+min(amp,a)*np.cos(4*pi*p+ph); out=[]; T={}
    for s in('.L','.R'):
        A=np.array([MP[i][1]['foot'+s]+[0,0,dz[i]] for i in range(n)]); T[s]=np.stack([gaussian_filter1d(A[:,k],1.1,mode='wrap') for k in range(3)],1)
        if amp>.03:   # yere basan parmak kökü sabit hızla geriye gider: ayak kaymaz
            o=0 if s=='.R' else .5; B=np.array([MP[i][1]['toe'+s]+[0,0,dz[i]] for i in range(n)]); q=(np.arange(n)/n+o)%1; at=lambda x:int(round((x-o)*n))%n; Q0,Q1=.02,.265; y0,y1=B[at(Q0)][1],B[at(Q1)][1]; zg=np.sort(B[(q>.03)&(q<.24)][:,2])[:6].mean(); D0=T[s]-B; HIZ[s]=(y1-y0)/((Q1-Q0)*n)*60
            for i in range(n):
                qq=q[i] if q[i]<.6 else q[i]-1; w=float(np.clip((qq+.03)/.05,0,1)*np.clip((.315-qq)/.05,0,1)); w=w*w*(3-2*w)
                if w>0: b=np.array([B[i][0],y0+(y1-y0)*(qq-Q0)/(Q1-Q0),zg]); T[s][i]=T[s][i]*(1-w)+(b+D0[i])*w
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
for name,fn,n in(('run',pose_run,40),('walk',pose_walk,64),('fall',pose_fall,60),('tuck',pose_tuck,12),('land',pose_land,12),('idle',pose_idle,144),('air',pose_air,60),('sky',pose_sky,72),('push',pose_push,72),('slam',pose_slam,72),*[(k,*v) for k,v in DUS.items()]):
    act=bpy.data.actions.new(name); ro.animation_data.action=act; low=[];last={}; feet=[]
    tek=name in DUS; YY=yerYol(fn,n) if tek else None
    if tek: meta.setdefault('yol',{})[name]=[[round(float(-y),3),round(float(x),3)] for x,y in YY[2][::2]]; print(name,'yol ileri',np.round(-YY[2][-1][1],2),'yan',np.round(YY[2][-1][0],2),'yükseklik',np.round([YY[1].min(),YY[1].max()],2))
    else: low=[sole(*solve(fn(f/n)[0])) for f in range(n+1)]
    low=np.array(low); SR=smooth_run(n,low,fn,.036 if name=='run' else .014) if name in('run','walk') else None
    for f in range(n+1):
        G,fl=fn(f/n) if SR is None else SR[f%n]; M,P=solve(G); dx_=0. if tek else fl[1] if SR is not None else 0.; dz=YY[1][f] if tek else (fl[0] if SR is not None else -low[f%n]+fl) if fl is not None else 0.; feet.append((P['foot.R'][1],(P['foot.R'][2]+dz)))
        for b in M:
            pb=ro.pose.bones[b]; R0=np.array(pb.bone.matrix_local.to_3x3()); pg=M[par[b]] if par[b] else np.eye(3); q=Matrix(R0.T@pg.T@M[b]@R0).to_quaternion()
            if b in last and last[b].dot(q)<0: q=-q
            last[b]=q; pb.rotation_quaternion=q; pb.keyframe_insert('rotation_quaternion',frame=f)
            if b=='hips': pb.location=Matrix(R0.T)@Vector((dx_,0,dz)); pb.keyframe_insert('location',frame=f)
    if name in('run','walk'):
        y=np.array([a for a,_ in feet[:n]]); v=[(y[(i+1)%n]-y[i])*60 for i in range(2,9)]; meta[name+'Speed']=float(np.mean(list(HIZ.values()))) if name=='run' else float(np.mean(v)); print(name,'hız',meta[name+'Speed'],np.round(v,2))
    tr=ro.animation_data.nla_tracks.new(); tr.name=name; tr.strips.new(name,0,act); tr.mute=False; ro.animation_data.action=None
m=json.load(open(f'work/hero{SFX}_meta.json')); m|=meta; json.dump(m,open(f'work/hero{SFX}_meta.json','w'))
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(f'work/hero{SFX}_anim.blend'))
for o in bpy.data.objects:
    if o.type=='MESH': 
        mo=o.modifiers.new('a','ARMATURE'); mo.object=ro; o.parent=ro
bpy.ops.export_scene.gltf(filepath=f'work/hero{SFX}.glb',export_format='GLB',export_yup=True,export_vertex_color='NAME',export_vertex_color_name='Color',export_materials='EXPORT',export_animations=True,export_animation_mode='NLA_TRACKS',export_optimize_animation_size=True,export_force_sampling=True,export_def_bones=False)
