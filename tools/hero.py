# Osmanlı savaşçısı: MakeHuman CC0 gövde + elde modellenmiş zırh, kaftan, miğfer; iskelet ve koşu/duruş animasyonları
import sys,os,json,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, bpy, bmesh, re
from mathutils import Vector,Matrix,Quaternion
from mathutils.bvhtree import BVHTree
from scipy.ndimage import gaussian_filter
from scipy.spatial import cKDTree
M='work/mh/'; rng=np.random.default_rng(11); pi=math.pi; ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
bpy.ops.wm.read_factory_settings(use_empty=True)
HR=os.environ.get('HERO_BODY',''); HB={'n':'m','c':'b','g':'f','p':'m','t':'m'}.get(HR,HR); SX=('_'+HR if HR else '')+('_lo' if os.environ.get('HERO_LO') else '')
LK2={'t':['ceket15 fiseklik dolak kabalak trous base ciplakel','kamust kampan dizlik yelek palaska kask base eldiven','kamust kampan dizlik yelek2 palaska bere base eldiven','dalust dalbas tup base eldiven','tulum gkusak canyelek pilkask maske base eldiven'],'p':['gomlek cubbe horasan etek24 base trous sash samur scab','mail cubbe dilimli etek22 etek23 serit murkemer base trous scab','gomlek cubbe kallavi samur salkim etek22 etek23 murkemer base trous','gomlek cubbe selimi kupe samur etek24 murkemer base trous scab','gomlek cubbe mucevveze kakum salkim etek25 etek23 murkemer base trous','mail plate cenksarik etek24 arm should leg murkemer base trous'],'m':['gomlek cepken base trous sash fes scab','cubbe gomlek etek4 base trous sash kavuk','dolama etek5 base trous sash barata scab','gomlek etek6 base trous sash takke sadak arm','mail kapson etek7 base trous sash capraz bilek','gomlek cubbe etek8 base trous sash sarik celenk'],'b':['ten deri post bilek etek9 base trous','mail plate bigbel tolga etek10 base trous sash arm should leg'],'f':['gomlek gogus basort etek11 base trous sash','gomlek avyelek avbork etek12 base trous bilek sadak'],'n':['gomlek delibork parspost kanat etek13 base trous sash bilek','gomlek cepken efefes silahlik capraz etek14 base trous','gomlek sikke etek15 base trous sash','cubbe gomlek kulah aksakal yildiz etek16 base trous sash','dolama apolet sarik etek17 base trous sash scab'],'c':['ten deri kukulete zincir bilek etek18 base trous','ten deri onluk alinbag etek19 base trous bilek','govde kemer base trous bilek'],'g':['gomlek cepken penez silahlik etek20 base trous scab','gomlek cubbe hotoz gerdan etek21 base trous sash']}.get(HR); ALLP=set(' '.join(LK2).split()) if LK2 else None
SKIN,MAIL,SILK,LEATHER,STEEL,GOLD,WOOL,FUR,PARS,KAMO=range(10); MN=['skin','mail','silk','leather','steel','gold','wool','fur','pars','kamo']
# ---- gövde + biçim hedefleri
V=[];F={};cur=None
for l in open(M+'base.obj'):
    if l.startswith('v '): V.append([float(x) for x in l.split()[1:4]])
    elif l[0]=='g': cur=l.split()[1]
    elif l[0]=='f': F.setdefault(cur,[]).append([int(p.split('/')[0])-1 for p in l.split()[1:]])
V=np.array(V); T=np.load(M+'targets.npz')
def tgt(n,w):
    V[T[f'targets/{n}.index']]+=T[f'targets/{n}.vector']*1e-3*w
MT={'b':[('macrodetails/caucasian-male-young',.55),('macrodetails/caucasian-male-old',.45),('macrodetails/universal-male-young-maxmuscle-maxweight',.62),('macrodetails/universal-male-young-maxmuscle-averageweight',.38),('nose/nose-hump-incr',.3),('head/head-square',.8),('eyebrows/eyebrows-trans-down',.8),('eyebrows/eyebrows-angle-down',.5),('chin/chin-width-incr',.6),('cheek/l-cheek-bones-incr',.4),('cheek/r-cheek-bones-incr',.4),('neck/neck-scale-horiz-incr',.8)],'f':[('macrodetails/caucasian-female-young',1.),('macrodetails/universal-female-young-averagemuscle-averageweight',.55),('macrodetails/universal-female-young-maxmuscle-averageweight',.45),('cheek/l-cheek-bones-incr',.35),('cheek/r-cheek-bones-incr',.35)]}.get(HB)
for n,w in MT or [('macrodetails/caucasian-male-young',.72),('macrodetails/caucasian-male-old',.28),('macrodetails/universal-male-young-maxmuscle-averageweight',.70),('macrodetails/universal-male-old-averagemuscle-averageweight',.15),('nose/nose-hump-incr',.55),('head/head-square',.35),('eyebrows/eyebrows-trans-down',.55),('eyebrows/eyebrows-angle-down',.35),('chin/chin-width-incr',.35),('cheek/l-cheek-bones-incr',.5),('cheek/r-cheek-bones-incr',.5),('neck/neck-scale-horiz-incr',.4)]: tgt(n,w)
body=sorted({i for f in F['body'] for i in f}); V=np.stack([V[:,0],-V[:,2],V[:,1]],1)*.1
zmin=V[body][:,2].min(); V[:,2]-=zmin; k={'b':1.90,'f':1.71}.get(HB,1.80)/V[body][:,2].max(); V*=k; print('boy',V[body][:,2].max())
# ---- iskelet
sk=json.load(open(M+'rigs_default.mhskel')); wt=json.load(open(M+'rigs_default_weights.mhw'))['weights']
J=lambda n:V[sk['joints'][n]].mean(0); H=lambda b:J(sk['bones'][b]['head']); Tl=lambda b:J(sk['bones'][b]['tail'])
def simp(b):
    s=b[-2:] if b[-2:] in('.L','.R') else ''; n=b[:-2] if s else b
    if n in('root','pelvis','spine05'): return 'hips'
    if n in('spine04','spine03'): return 'spineA'
    if n in('spine02','breast'): return 'spineB'
    if n=='spine01': return 'chest'
    if n.startswith('neck'): return 'neck'
    if n in('clavicle','shoulder01'): return 'clav'+s
    for a,c in(('upperarm','uarm'),('lowerarm','farm'),('upperleg','thigh'),('lowerleg','shin')):
        if n.startswith(a): return c+s
    if n=='foot': return 'foot'+s
    if n.startswith('toe'): return 'toe'+s
    if n=='wrist' or n.startswith(('finger','metacarpal')): return 'hand'+s
    return 'head'
BN=['hips','spineA','spineB','chest','neck','head']+[b+s for s in('.L','.R') for b in('clav','uarm','farm','hand','thigh','shin','foot','toe')]+[f'sk{c}_{j}' for c in range(12) for j in range(4)]+[f'p{f}{j}{s}' for s in('.L','.R') for f in(1,2,3,4,5) for j in(1,2,3)]; BI={b:i for i,b in enumerate(BN)}
par={'hips':None,'spineA':'hips','spineB':'spineA','chest':'spineB','neck':'chest','head':'neck'}
for s in('.L','.R'): par|={'clav'+s:'chest','uarm'+s:'clav'+s,'farm'+s:'uarm'+s,'hand'+s:'farm'+s,'thigh'+s:'hips','shin'+s:'thigh'+s,'foot'+s:'shin'+s,'toe'+s:'foot'+s}
for c in range(12):
    for j in range(4): par[f'sk{c}_{j}']='hips' if j==0 else f'sk{c}_{j-1}'
for s in('.L','.R'):
    for f in(1,2,3,4,5): par|={f'p{f}{j}{s}':(f'p{f}{j-1}{s}' if j>1 else 'hand'+s) for j in(1,2,3)}
W=np.zeros((len(V),len(BN)))
for b,l in wt.items():
    c=BI[simp(b)]
    for i,w in l: W[i,c]+=w
W/=np.maximum(W.sum(1,keepdims=True),1e-9)
hd={'hips':H('root'),'spineA':H('spine04'),'spineB':H('spine02'),'chest':H('spine01'),'neck':H('neck01'),'head':H('head')}
for s in('.L','.R'): hd|={'clav'+s:H('clavicle'+s),'uarm'+s:H('upperarm01'+s),'farm'+s:H('lowerarm01'+s),'hand'+s:H('wrist'+s),'thigh'+s:H('upperleg01'+s),'shin'+s:H('lowerleg01'+s),'foot'+s:H('foot'+s),'toe'+s:H('toe2-1'+s) if 'toe2-1'+s in sk['bones'] else H('toe1-1'+s)}
tl={'hips':hd['spineA'],'spineA':hd['spineB'],'spineB':hd['chest'],'chest':hd['neck'],'neck':hd['head'],'head':hd['head']+[0,0,.2]}
for s in('.L','.R'): tl|={'clav'+s:hd['uarm'+s],'uarm'+s:hd['farm'+s],'farm'+s:hd['hand'+s],'hand'+s:H('finger3-1'+s),'thigh'+s:hd['shin'+s],'shin'+s:hd['foot'+s],'foot'+s:hd['toe'+s],'toe'+s:hd['toe'+s]+[0,-.07,0]}
# ---- yumruk: sağ el kabzayı kavrar
def Rax(ax,a): return np.array(Matrix.Rotation(a,3,Vector(ax)))
GR={}; OP={}; PL={}; PW=[]   # OP: parmağın yumruktan açık ele dönüşü, PL: el çerçevesi (parmak yönü, avuç), PW: parmak ağırlıkları
for s in('.R','.L'):
    w0=hd['hand'+s]; a=H('finger3-1'+s)-w0; a/=np.linalg.norm(a); c=H('finger5-1'+s)-H('finger2-1'+s); c/=np.linalg.norm(c); p=np.cross(a,c); p/=np.linalg.norm(p); 
    if (Tl('finger1-3'+s)-w0)@p<0: p=-p
    ang={2:(58,82,42),3:(62,84,44),4:(66,84,44),5:(70,82,42)} if s=='.R' else {2:(38,48,26),3:(44,54,30),4:(50,58,32),5:(54,58,32)}
    PL[s]=(a,p); ac={1:(4,8,8),2:(5,9,6),3:(6,10,7),4:(7,11,7),5:(8,12,8)}
    X={}  # kemik → (R,t) genel dönüşüm
    for f in(2,3,4,5,1):
        R=np.eye(3);t=np.zeros(3);Ro=np.eye(3)
        if f==1:   # kabza ekseni parmaklardan bulunur; başparmak kabzanın çevresinden dolanıp orta ve işaret parmağının üstüne kapanır
            R_,t_=X['finger3-1'+s]; mid=R_@((H('finger3-1'+s)+Tl('finger3-1'+s))/2)+t_; o=mid*.5+(w0+a*.055+p*.012)*.5+p*.012; up=-c-a*.10; up/=np.linalg.norm(up); ed=a-up*(a@up); ed/=np.linalg.norm(ed); G_={'o':o,'up':up,'ed':ed}; GR=G_ if s=='.R' else GR; GRL=G_ if s=='.L' else None
            pn=p-up*(p@up)-ed*(p@ed); pn/=np.linalg.norm(pn); J0=H('finger1-1'+s); ln=[np.linalg.norm(Tl(f'finger1-{j}{s}')-H(f'finger1-{j}{s}')) *(.90,.84,.80)[j-1] for j in(1,2,3)]; kat=-.008 if s=='.R' else -.002; r0=max(.030,np.hypot((J0-o)@ed,(J0-o)@pn)); fi=math.atan2((J0-o)@ed,(J0-o)@pn); h0=(J0-o)@up; HD=[]; Q_=J0
            for j,(rr,hh) in enumerate(((.044+kat,.030),(.040+kat,.024),(.030+kat,.017))):   # silindir üstünde ilerle: (yarıçap, yükseklik)
                best=None
                for q in np.linspace(-.2,2.4,261):
                    c_=o+pn*rr*math.cos(fi+q)+ed*rr*math.sin(fi+q)+up*(h0+(hh-h0)*min(1,(j+1)/2.2)); e_=abs(np.linalg.norm(c_-Q_)-ln[j])-.0004*q
                    if best is None or e_<best[0]: best=(e_,q,c_)
                d_=best[2]-Q_; d_/=np.linalg.norm(d_); HD.append(d_); Q_=Q_+d_*ln[j]; fi=math.atan2((Q_-o)@ed,(Q_-o)@pn)
        for j in(1,2,3):
            b=f'finger{f}-{j}{s}'; h=H(b); d=Tl(b)-h; d/=np.linalg.norm(d)
            if f==1: ax=np.cross(d,p*.75+c*.65); an=(22,34,40)[j-1] if s=='.R' else (12,18,20)[j-1]
            else: ax=np.cross(d,p); an=ang[f][j-1]
            ax/=np.linalg.norm(ax); r=Rax(ax,math.radians(an)); R2=R@r
            if f==1: k_=np.array(Vector(R@d).rotation_difference(Vector(HD[j-1])).to_matrix()); R2=k_@R; sk_=(.90,.84,.80)[j-1]
            else: sk_=1.
            bas=(R@h+t) if j==1 or f>1 else uc; t=bas-R2@h*1.; R=R2; uc=bas+sk_*(R@(Tl(b)-h)); X[b]=(R*sk_,bas-sk_*(R@h)); Ro=Ro@Rax(ax,math.radians(ac[f][j-1])); q_=f'p{f}{j}{s}'; OP[q_]=Ro@R.T; hd[q_]=bas; tl[q_]=uc
    acc=np.zeros_like(V);ws=np.zeros(len(V))
    for b,(R,t) in X.items():
        for i,w in wt.get(b,[]): acc[i]+=w*(R@V[i]+t); ws[i]+=w
    for b in X:
        for i,w in wt.get(b,[]):
            if w>.01: PW.append((s,int(i),'p'+b[6]+b[8]+s,float(w)))
    m=ws>0; ws=np.minimum(ws,1); V2=V.copy(); V2[m]=acc[m]+(1-ws[m])[:,None]*V[m]; 
    V=V2
from scipy.spatial import cKDTree as _KD
PWI={}
for s,i,q_,w in PW: PWI.setdefault((s,i),[]).append((BI[q_],w))
def parmak(P,Wm):   # el köşelerini parmak kemiklerine dağıtır: en yakın gövde köşesinin parmak ağırlıkları
    for s in('.L','.R'):
        k=np.where(Wm[:,BI['hand'+s]]>.02)[0]
        if not len(k): continue
        al=[i for i in range(len(V)) if W0_[i,BI['hand'+s]]>.5]; d,n=_KD(V[al]).query(P[k])
        for i,dd,m in zip(k,d,n):
            L_=PWI.get((s,al[m])) if dd<.02 else None
            if L_:
                h=Wm[i,BI['hand'+s]]
                for c,w in L_: Wm[i,c]+=h*w; Wm[i,BI['hand'+s]]-=h*w
    return np.maximum(Wm,0)
# ---- yardımcılar: ağ biriktirici
class Msh:
    def __init__(s,name): s.n=name; s.v=[];s.f=[];s.uv=[];s.c=[];s.w=[];s.m=[]
    def add(s,v,f,uv,c,w,mat):
        o=len(s.v); s.v+=[tuple(x) for x in v]; s.c+=[tuple(x) for x in c]; s.w+=list(w); s.f+=[[i+o for i in q] for q in f]; s.uv+=uv; s.m+=[mat]*len(f)
PARTS={}
class Grp:   # etkin parçaya yazar
    def __init__(s,n): s.n=n; s.cur=n
    def add(s,*a): PARTS.setdefault(s.cur,Msh(s.cur)).add(*a)
def part(n):
    global LO
    BODY.cur='body_'+n; HEAD.cur='head_'+n; LO=LO0 and n not in BASLIK
BODY=Grp('body'); HEAD=Grp('head')   # HEAD: birinci şahıs kamerada gizlenir
wv=lambda **k:(lambda a:(a.__setitem__(slice(None),0),[a.__setitem__(BI[b.replace('_','.')],x) for b,x in k.items()],a)[2])(np.zeros(len(BN)))
def one(b):
    a=np.zeros(len(BN)); a[BI[b]]=1; return a
def grid(M_,P,uv,mat,col=(1,1,1),w=None,closeu=False,closev=False,flip=False):
    P=np.asarray(P); nv,nu=P.shape[:2]; f=[];u=[]
    for i in range(nv if closev else nv-1):
        for j in range(nu if closeu else nu-1):
            a,b=(i+1),(j+1); q=[i*nu+j,i*nu+b%nu,(a%nv)*nu+b%nu,(a%nv)*nu+j]; z=[uv(i,j),uv(i,b),uv(a,b),uv(a,j)]
            if flip:q=q[::-1];z=z[::-1]
            f.append(q);u.append(z)
    c=[(col(i,j) if callable(col) else col) for i in range(nv) for j in range(nu)]; ww=[(w(i,j) if callable(w) else w) for i in range(nv) for j in range(nu)]
    M_.add(P.reshape(-1,3),f,u,c,ww,mat)
def plate(M_,fn,nu,nv,th,mat,w,uvs=(5,5),bev=.3,col=(1,1,1),dome=0.,mask=None,rim=None):
    # fn(s,t)->(p,n) eğri levha; kenar pahlı ve kalın. rim: altın kenar şeridi
    def surf(s0,s1,t0,t1,nu,nv,th,off,mat,bev):
        us=np.concatenate([[0,0],np.linspace(0,1,nu),[1,1]]);vs=np.concatenate([[0,0],np.linspace(0,1,nv),[1,1]])
        P=[]
        for i,t in enumerate(vs):
            r=[]
            for j,s in enumerate(us):
                e=min(i,len(vs)-1-i,j,len(us)-1-j); S_=s0+(s1-s0)*s;T_=t0+(t1-t0)*t; ins=.0
                if e>=2 or 1:
                    si=min(max(s,.5/nu*bev),1-.5/nu*bev) if e>=2 else s; ti=min(max(t,.5/nv*bev),1-.5/nv*bev) if e>=2 else t; S_=s0+(s1-s0)*si;T_=t0+(t1-t0)*ti
                p,n=fn(S_,T_); h=off+(-th*.6 if e==0 else th*.55 if e==1 else th)+ (dome*(1-(2*s-1)**2)*(1-(2*t-1)**2) if e>=1 else 0); r.append(p+n*h)
            P.append(r)
        P=np.array(P); L=[0]
        du=np.linalg.norm(np.diff(P[len(vs)//2],axis=0),axis=1);dv=np.linalg.norm(np.diff(P[:,len(us)//2],axis=0),axis=1); U=np.concatenate([[0],np.cumsum(du)]);Vv=np.concatenate([[0],np.cumsum(dv)])
        a,b=P[len(vs)//2,len(us)//2],P[len(vs)//2,len(us)//2+1]; c=P[len(vs)//2+1,len(us)//2]; fl=np.cross(b-a,c-a)@fn((s0+s1)/2,(t0+t1)/2)[1]<0
        grid(M_,P,lambda i,j:(U[j]*uvs[0],Vv[i]*uvs[1]),mat,col,w,flip=fl)
    surf(0,1,0,1,nu,nv,th,0,mat,bev)
    if rim:
        a,b=rim
        for r in((0,1,0,b),(0,1,1-b,1)): surf(*r,nu,1,th*1.6,0,GOLD,.6)
        for r in((0,a,0,1),(1-a,1,0,1)): surf(*r,1,nv,th*1.6,0,GOLD,.6)
LO0=LO=bool(os.environ.get('HERO_LO')); BASLIK={'bork','kurk','sarik','fes','kavuk','barata','takke','celenk','tolga','basort','avbork','delibork','efefes','sikke','kulah','yildiz','alinbag','penez','hotoz','horasan','dilimli','kallavi','selimi','kupe','mucevveze','cenksarik','gerdan','murkemer','kemer','gomlek','kask','bere','kabalak','dalbas','pilkask'}   # telefonda da tam çözünürlükte kalan parçalar
def lathe(M_,prof,o,ax,mat,w,seg=24,uvs=5,col=(1,1,1),sx=1.,sy=1.,flute=None,ref=(0,1,0)):
    if len(prof)==3 and prof[0][0]<.001 and prof[2][0]<.001 and prof[1][0]>.004:   # inci/boncuk: gerçek yuvarlak
        (_,a0),(r0,a1),(_,a2)=prof; prof=[(max(.0002,r0*math.sin(q)),a1-(a1-a0)*math.cos(q) if q<pi/2 else a1-(a2-a1)*math.cos(q)) for q in np.linspace(0,pi,7)]; seg=max(seg,10)
    if LO: seg=max(8,int(seg*.7)) if seg<40 else int(seg*.5); flute=None if seg<14 else flute
    ax=np.array(ax,float);ax/=np.linalg.norm(ax); x=np.cross(ref,ax); 
    if np.linalg.norm(x)<.1:x=np.cross((1,0,0),ax)
    x/=np.linalg.norm(x);y=np.cross(ax,x); L=[0]
    for a,b in zip(prof,prof[1:]):L.append(L[-1]+math.dist(a,b))
    P=[[np.array(o)+ax*h+(x*math.cos(t)*sx+y*math.sin(t)*sy)*(r*(1+(flute(i/(len(prof)-1),t) if flute else 0))) for t in [2*pi*j/seg for j in range(seg)]] for i,(r,h) in enumerate(prof)]; rm=max(p[0] for p in prof)
    grid(M_,P,lambda i,j:(2*pi*rm*j/seg*uvs,L[i]*uvs),mat,col,w,closeu=True)
def loft(M_,path,rad,mat,w,seg=16,uvs=4,col=(1,1,1),cap=False,ref=(0,-1,0),shape=None):
    if LO: seg=max(3,int(seg*.6))
    path=np.array(path,float);n=len(path);P=[];L=[0]
    for a,b in zip(path,path[1:]):L.append(L[-1]+np.linalg.norm(b-a))
    for i in range(n):
        t=path[min(i+1,n-1)]-path[max(i-1,0)];t/=np.linalg.norm(t); x=np.cross(ref,t);x/=np.linalg.norm(x);y=np.cross(t,x); r=rad(i/(n-1)); r=(r,r) if np.isscalar(r) else r
        P.append([path[i]+x*math.cos(a)*r[0]*(shape(i/(n-1),a) if shape else 1)+y*math.sin(a)*r[1]*(shape(i/(n-1),a) if shape else 1) for a in[2*pi*j/seg for j in range(seg)]])
    rm=max(np.ravel([rad(i/(n-1)) for i in range(n)])); grid(M_,P,lambda i,j:(j/seg*2*pi*rm*uvs,L[i]*uvs),mat,col,(lambda i,j:w(i/(n-1))) if callable(w) else w,closeu=True)
# ---- giysiyi yardımcı "tayt" ağından türet
TF=F['helper-tights']; dom=lambda i:BN[int(W[i].argmax())]
def garment(sel,sub,offs,smooth,inner=.010):
    fs=[f for f in TF if all(sel(i) for i in f)]; ids=sorted({i for f in fs for i in f}); mp={i:j for j,i in enumerate(ids)}
    me=bpy.data.meshes.new('g'); me.from_pydata([tuple(V[i]) for i in ids],[],[[mp[i] for i in f] for f in fs]); o=bpy.data.objects.new('g',me); bpy.context.collection.objects.link(o)
    for b in BN[:22]: o.vertex_groups.new(name=b)
    for j,i in enumerate(ids):
        for c in np.nonzero(W[i,:22]>.004)[0]: o.vertex_groups[int(c)].add([j],float(W[i,c]),'REPLACE')
    bpy.context.view_layer.objects.active=o; o.select_set(True)
    if sub: m=o.modifiers.new('s','SUBSURF'); m.levels=sub; m.render_levels=sub; bpy.ops.object.modifier_apply(modifier='s')
    me=o.data; n=len(me.vertices); P=np.empty(n*3); me.vertices.foreach_get('co',P);P=P.reshape(-1,3); Wg=np.zeros((n,len(BN)))
    for v in me.vertices:
        for g in v.groups: Wg[v.index,g.group]=g.weight
    Wg/=np.maximum(Wg.sum(1,keepdims=True),1e-9); fs=[list(p.vertices) for p in me.polygons]
    nb=[set() for _ in range(n)]; ec={}
    for f in fs:
        for a,b in zip(f,f[1:]+f[:1]): nb[a].add(b);nb[b].add(a); k_=(min(a,b),max(a,b)); ec[k_]=ec.get(k_,0)+1
    bd=[e for e,c in ec.items() if c==1]; bv={i for e in bd for i in e}
    for v in bv: nb[v]={x for x in nb[v] if x in bv}
    def lap(A,it):
        for _ in range(it): A=np.array([A[i]*.45+.55*A[list(nb[i])].mean(0) if nb[i] else A[i] for i in range(n)])
        return A
    def nrm(P):
        N=np.zeros_like(P)
        for f in fs:
            c=np.cross(P[f[2]]-P[f[0]],P[f[-1]]-P[f[1]]); N[f]+=c
        return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-12)
    P=lap(P,smooth); N=nrm(P); P=P+N*offs(P,Wg,N)[:,None]; P=lap(P,1); N=nrm(P)
    bpy.data.objects.remove(o); return P,fs,Wg,N,bd,inner
def kenaryum(g,it=14):
    P,fs,Wg,N,bd,inn=g; P=P.copy(); nb={}
    for a,b in bd: nb.setdefault(a,set()).add(b); nb.setdefault(b,set()).add(a)
    ic={}
    for f in fs:
        for a,b in zip(f,f[1:]+f[:1]): ic.setdefault(a,set()).add(b); ic.setdefault(b,set()).add(a)
    h1={b for a in nb for b in ic[a]}-set(nb)
    for _ in range(it):
        Q=P.copy()
        for a,k in nb.items():
            if len(k)==2: Q[a]=P[a]*.4+.6*P[list(k)].mean(0)
        P=Q
    for _ in range(3):
        Q=P.copy()
        for a in h1: Q[a]=P[a]*.5+.5*P[list(ic[a])].mean(0)
        P=Q
    return P,fs,Wg,N,bd,inn
def addg(M_,g,uv,mat,col=(1,1,1)):
    P,fs,Wg,N,bd,inn=g; U=[];
    for f in fs:
        wm=Wg[f].mean(0); q=[uv(P[i],wm) for i in f]; 
        for k_ in range(1,len(q)):   # silindirik dikişi aç
            per=q[k_][2]; d=q[k_][0]-q[0][0]; q[k_]=(q[k_][0]-round(d/per)*per,q[k_][1],per)
        U.append([(a[0],a[1]) for a in q])
    cc=[col(P[i],Wg[i]) if callable(col) else col for i in range(len(P))]; M_.add(P,fs,U,cc,Wg,mat)
    # kenar kalınlığı
    ids=sorted({i for e in bd for i in e}); mp={i:j for j,i in enumerate(ids)}; n=len(ids); E=[P[i] for i in ids]; I=[P[i]-N[i]*inn for i in ids]; F2=[];U2=[]
    dirs={}
    for f in fs:
        for a,b in zip(f,f[1:]+f[:1]): dirs[(a,b)]=1
    for a,b in bd:
        if (a,b) not in dirs: a,b=b,a
        L_=np.linalg.norm(P[a]-P[b]); F2.append([mp[b],mp[a],n+mp[a],n+mp[b]]); U2.append([(0,0),(L_*8,0),(L_*8,.1),(0,.1)])
    M_.add(E+I,F2,U2,[cc[i] for i in ids]+[tuple(np.array(cc[i])*.35) for i in ids],[Wg[i] for i in ids]*2,mat)
def limb(b0,b1):  # uzuv silindirik koordinatı
    a=hd[b0];d=tl[b1]-a;L_=np.linalg.norm(d);d=d/L_;x=np.cross(d,[0,1,0]);x/=np.linalg.norm(x);y=np.cross(d,x); return a,d,x,y,L_
def luv(b0,b1,r,s):
    a,d,x,y,L_=limb(b0,b1); R=round(2*pi*r*s); return lambda P,w:(math.atan2((P-a)@y,(P-a)@x)/(2*pi)*R,((P-a)@d)*s,R)
def tuv(r,s):
    R=round(2*pi*r*s); return lambda P,w:(math.atan2(P[0],-(P[1]-cyT))/(2*pi)*R,P[2]*s,R)
cyT=hd['spineA'][1]*.6+hd['chest'][1]*.4; zW=hd['spineA'][2]+.015; zC=hd['chest'][2]
print({k:np.round(v,3).tolist() for k,v in hd.items() if not k.endswith('.L') and not k.startswith('sk')})
armt=lambda i,b0,b1:((V[i]-limb(b0,b1)[0])@limb(b0,b1)[1])/limb(b0,b1)[4]
def isshirt(i):
    b=dom(i); s=b[-2:]
    if b in('spineA','spineB','chest') or b.startswith(('clav','uarm')): return True
    if b=='hips': return V[i][2]>zW-.10
    if b=='neck': return V[i][2]<hd['neck'][2]+.062
    if b.startswith('farm'): return armt(i,b,b)<.34
    return False
nz=lambda P,f,s:np.array([noise3(*(p*f+s)) for p in P])
from geo import noise as noise3
def oshirt(P,Wg,N):
    o=.013+.004*nz(P,9,1); 
    for s in('.L','.R'):
        a,d,x,y,L_=limb('uarm'+s,'uarm'+s); t=(P-a)@d/L_; w=Wg[:,BI['uarm'+s]]+Wg[:,BI['farm'+s]]; o+=w*(.004+.006*np.sin(t*26+2*nz(P,14,3))*ss(.45,1.,t)+.012*ss(1.2,1.33,t))
    z=P[:,2]; o+=.007*np.sin(z*95+3*nz(P,7,5))*np.exp(-((z-zW-.03)/.05)**2); return o
SH=garment(isshirt,1,oshirt,3); muv_t=tuv(.16,12.5); mua={s:luv('uarm'+s,'uarm'+s,.055,12.5) for s in('.L','.R')}
def shuv(P,w):
    for s in('.L','.R'):
        if w[BI['uarm'+s]]+w[BI['farm'+s]]>.55: return mua[s](P,w)
    return muv_t(P,w)
def wearc(P,w): v=.82+.18*noise3(*(P*6)); return (v,v,v)
part('mail'); addg(BODY,SH,shuv,MAIL,wearc); part('base')
def isleg(i):
    b=dom(i)
    if b=='hips' or b.startswith('thigh'): return V[i][2]<zW-.02
    if b.startswith('shin'): return armt(i,b,b)<.50
    return False
def oleg(P,Wg,N):
    o=np.full(len(P),.016)
    for s in('.L','.R'):
        a,d,x,y,L_=limb('thigh'+s,'thigh'+s); t=(P-a)@d/L_; w=ss(.02,.4,Wg[:,BI['thigh'+s]]+Wg[:,BI['shin'+s]]); th=np.arctan2((P-a)@y,(P-a)@x)
        bag=.009*ss(.05,.55,t)*(1-ss(1.10,1.40,t)); fold=np.sin(th*7+t*5+2.5*nz(P,5,2))*.5+np.sin(t*34+th*2+3*nz(P,8,9))*.55*ss(.7,1.1,t)+np.sin(th*13-t*9)*.2
        o+=w*(bag+fold*.0075*ss(.1,.6,t)*(1-.6*ss(1.25,1.42,t)))
    return o
LG=garment(isleg,1 if LO else 2,oleg,3); lu={s:luv('thigh'+s,'thigh'+s,.10,4) for s in('.L','.R')}
def isboot(i):
    b=dom(i)
    if b.startswith(('foot','toe')): return True
    return b.startswith('shin') and armt(i,b,b)>.36
def oboot(P,Wg,N):
    o=np.full(len(P),.011)
    for s in('.L','.R'):
        a,d,x,y,L_=limb('shin'+s,'shin'+s); t=(P-a)@d/L_; w=Wg[:,BI['shin'+s]]; o+=w*(.006*ss(.55,.38,t)+.005*np.sin(t*60+2*nz(P,16,1))*np.exp(-((t-.88)/.09)**2))
    return o
BT=garment(isboot,1,oboot,7)
P=BT[0]
for s in('.L','.R'):  # kalkık burun, düz taban
    m=(P[:,0]>0)==(s=='.L'); ty=P[m][:,1].min(); q=ss(ty+.075,ty,P[:,1])*m; P[:,2]+=.022*q; P[:,1]-=.020*q; P[:,0]+=(hd['toe'+s][0]-P[:,0])*.55*q
P[:,2]=np.maximum(P[:,2],.012+.022*0); bu={s:luv('shin'+s,'shin'+s,.055,4) for s in('.L','.R')}
addg(BODY,BT,lambda p,w:(bu['.L' if p[0]>0 else '.R'](p,w) if w[BI['shin.L']]+w[BI['shin.R']]>.5 else (p[0]*4,p[1]*4,1e9)),LEATHER,lambda p,w:(1.25,.62,.46) if p[2]>.03 else (.3,.25,.22))
for s in('.L','.R'):  # taban
    m=[i for i in range(len(P)) if ((P[i,0]>0)==(s=='.L')) and P[i,2]<.055]; Q=P[m]; ys=np.linspace(Q[:,1].min()-.004,Q[:,1].max()+.004,15); top=[]
    for y in ys:
        d_=np.exp(-((Q[:,1]-y)/.014)**2); lo=min(Q[np.abs(Q[:,1]-y)<.022][:,0],default=0);hi=max(Q[np.abs(Q[:,1]-y)<.022][:,0],default=0); up=.020*ss(ys[0]+.075,ys[0],y); heel=.006*ss(ys[-1]-.07,ys[-1]-.05,y); top.append((lo-.003,hi+.003,y,up,heel))
    G_=[[(l,y,u-.0),(h,y,u-.0),(h,y,u+.018),(l,y,u+.018)] for l,h,y,u,he in top]; grid(BODY,G_,lambda i,j:(j*.1,i*.1),LEATHER,(.22,.17,.14),lambda i,j:(one('toe'+s) if i<4 else one('foot'+s)),closeu=True)
# ---- eller (deri eldiven) ve yüz
bf=F['body']
def bodypart(M_,sel,mat,col,uv,off=0.):
    fs=[f for f in bf if all(sel(i) for i in f)]; ids=sorted({i for f in fs for i in f}); mp={i:j for j,i in enumerate(ids)}; N=np.zeros_like(V)
    for f in fs: N[f]+=np.cross(V[f[2]]-V[f[0]],V[f[-1]]-V[f[1]])
    N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-12); M_.add([V[i]+N[i]*off for i in ids],[[mp[i] for i in f] for f in fs],[[uv(V[i]) for i in f] for f in fs],[col(V[i],N[i]) for i in ids],[W[i] for i in ids],mat)
for s in('.L','.R'):
    a,d,x,y,L_=limb('hand'+s,'hand'+s); bodypart(BODY,lambda i:W[i,BI['hand'+s]]+W[i,BI['farm'+s]]>.98 and armt(i,'farm'+s,'farm'+s)>.86,LEATHER,lambda p,n:(1.0,.72,.55),lambda p:(((p-a)@x)*9,((p-a)@d)*9),.002)
hz=hd['head'][2]; eyeL=np.mean([V[i] for i in range(14598,14670)],0); eyeR=np.mean([V[i] for i in range(14670,14742)],0); zE=eyeL[2]; yF=min(V[i][1] for i in body if V[i][2]>hz); print('göz',eyeL,'yüz y',yF,'kafa',hz)
mouth=J('oris05____head') if 'oris05____head' in sk['joints'] else None; print('ağız',mouth)
lipz=mouth[2] if mouth is not None else zE-.075
def skin(p,n):
    c=np.array([.50,.295,.190])*(1+.03*noise3(*(p*40))); return tuple(c)
def subdiv(sel,weld=1):   # baş ve boyun ağını Catmull-Clark ile böl
    fs=[f for f in bf if all(sel(i) for i in f)]; ids=sorted({i for f in fs for i in f}); mp={i:j for j,i in enumerate(ids)}; me=bpy.data.meshes.new('h'); me.from_pydata([tuple(V[i]) for i in ids],[],[[mp[i] for i in f] for f in fs]); o=bpy.data.objects.new('h',me); bpy.context.collection.objects.link(o)
    for b in BN[:22]: o.vertex_groups.new(name=b)
    for j,i in enumerate(ids):
        for c in np.nonzero(W[i,:22]>.004)[0]: o.vertex_groups[int(c)].add([j],float(W[i,c]),'REPLACE')
    bpy.context.view_layer.objects.active=o; o.select_set(True); m=o.modifiers.new('s','SUBSURF'); m.levels=m.render_levels=1; bpy.ops.object.modifier_apply(modifier='s'); me=o.data; n=len(me.vertices); P=np.empty(n*3); me.vertices.foreach_get('co',P); P=P.reshape(-1,3); Wg=np.zeros((n,len(BN)))
    for v in me.vertices:
        for g in v.groups: Wg[v.index,g.group]=g.weight
    Wg/=np.maximum(Wg.sum(1,keepdims=True),1e-9); F_=[list(q.vertices) for q in me.polygons]; bpy.data.objects.remove(o); return P,F_,Wg
_hp,_hf,_hw=subdiv(lambda i:(V[i][2]>hd['neck'][2]-.035 and W[i,BI['head']]+W[i,BI['neck']]>.25) or (V[i][2]>hd['neck'][2]-.085 and math.hypot(V[i][0],V[i][1]-hd['neck'][1])<.125+.02*(HB=='b') and W[i,BI['head']]+W[i,BI['neck']]+W[i,BI['chest']]+W[i,BI['spineB']]>.55)); HEAD.add(list(_hp),_hf,[[(0.,0.)]*len(f) for f in _hf],[skin(q,None) for q in _hp],list(_hw),SKIN)
for e in(eyeL,eyeR):
    r=.0122; prof=[(r*math.sin(a),-r*math.cos(a)) for a in np.linspace(0,pi,13)]
    ec=(0.,0.,1.)
    c=np.array([e[0],e[1],e[2]]); lathe(HEAD,prof,c,(0,-1,.02),SKIN,one('head'),24,col=ec)
# kıl tutamları: bıyık, sakal, kaş
hs=[f for f in bf if all(V[i][2]>hz-.06 and W[i,BI['head']]>.5 for i in f)]; hb=BVHTree.FromPolygons([tuple(v) for v in V],hs)
NH=(lambda n:int(n*.26)) if LO0 else (lambda n:n); NB=0 if HB=='f' else 2 if HB=='b' else 1
def hair(x,z,d,l,wd,col,curl=0.):
    wd*=2.3 if LO else 1
    h=hb.ray_cast(Vector((x,yF-.1,z)),Vector((0,1,0)),.3)
    if h[0] is None: return
    p=np.array(h[0]);n=np.array(h[1]); n=n if n[1]<0 else -n; d=np.array(d,float);d/=np.linalg.norm(d); pts=[p-n*.002,p+n*.004+d*l*.35,p+n*(.004+curl)+d*l*.72+np.array([0,0,-l*.05]),p+n*(.002+curl)+d*l+np.array([0,0,-l*.12])]
    loft(HEAD,pts,lambda t:wd*(1-t**2*.92),SKIN,one('head'),4,col=col,ref=(1,.3,.2))
dk=lambda:tuple(np.array([.050,.033,.024])*rng.uniform(.35,1.15))
NF=NH; NH=lambda n:0   # kürk ve kıl artık oyunda kabuk olarak büyütülür
# ---- gövde yüzeyi tablosu R(θ,z): zırh levhaları buna oturur
sp=SH[0]; sb=BVHTree.FromPolygons([tuple(p) for p in sp],[f for f in SH[1] if all(SH[2][i,[BI[b] for b in('hips','spineA','spineB','chest','clav.L','clav.R')]].sum()>.5 for i in f)])
nT,nZ=96,64; z0,z1=zW-.10,zC+.135; RT=np.zeros((nZ,nT))
for i in range(nZ):
    for j in range(nT):
        t=j/nT*2*pi; d=Vector((math.sin(t),-math.cos(t),0)); h=sb.ray_cast(Vector((0,cyT,z0+(z1-z0)*i/(nZ-1)))+d*.6,-d,.6); RT[i,j]=.6-h[3] if h[0] else 0
for i in range(nZ): 
    m=RT[i]<=.02
    if m.any() and not m.all(): RT[i,m]=np.interp(np.nonzero(m)[0],np.nonzero(~m)[0],RT[i,~m],period=nT)
RT=np.stack([gaussian_filter(RT[:,j],2.0,mode='nearest') for j in range(nT)],1); RT=np.stack([gaussian_filter(RT[i],2.2,mode='wrap') for i in range(nZ)])
def TR(t,z):
    a=(t/(2*pi)%1)*nT; b=np.clip((z-z0)/(z1-z0),0,1)*(nZ-1); j=int(a);i=min(int(b),nZ-2); f,g=a-j,b-i; return (RT[i,j%nT]*(1-f)+RT[i,(j+1)%nT]*f)*(1-g)+(RT[i+1,j%nT]*(1-f)+RT[i+1,(j+1)%nT]*f)*g
def tor(t,z,off=0.):
    q=lambda t,z:np.array([math.sin(t)*(TR(t,z)),cyT-math.cos(t)*(TR(t,z)),z]); p=q(t,z); n=np.cross(q(t+.05,z)-q(t-.05,z),q(t,z+.012)-q(t,z-.012)); n/=np.linalg.norm(n); n=n if n@np.array([math.sin(t),-math.cos(t),0])>0 else -n; return p+n*off,n
def tw(t,z):  # gövde ağırlığı
    a=np.zeros(len(BN)); zs=[hd['hips'][2],(hd['spineA'][2]+hd['spineB'][2])/2,(hd['spineB'][2]+hd['chest'][2])/2,hd['chest'][2]+.05]; n=['hips','spineA','spineB','chest']
    if z<=zs[0]: a[BI['hips']]=1; return a
    for i in range(3):
        if z<=zs[i+1]: f=(z-zs[i])/(zs[i+1]-zs[i]); a[BI[n[i]]]=1-f; a[BI[n[i+1]]]=f; return a
    a[BI['chest']]=1; return a
D2=math.radians
part('plate')
# krug: ön ve arka disk
zD=zW+(zC-zW)*.62
for t,r,z in((0,.142,zD-.004),(pi,.142,zD+.03)):
    p,n=tor(t,z); d=max((tor(t+a/.2*1.,z+b)[0]-p)@n for a in(-.09,0,.09) for b in(-.08,0,.08)); o=p+n*(max(0,d)+.014); wd=tw(t,z)
    prof=[(r*.985,-.016),(r*1.0,-.004),(r*.985,.003),(r*.95,.004),(r*.93,.0015),(r*.90,.004)]+[(r*q,.004+.024*(1-q*q)) for q in(.82,.72,.6,.5,.42,.36)]+[(r*.33,.031),(r*.30,.034),(r*.27,.031),(r*.2,.036),(r*.1,.041),(0.0004,.043)]
    lathe(BODY,prof,o,n,STEEL,wd,72,7,flute=lambda q,a:(.012*math.cos(a*24+q*7) if .3<q<.66 else 0),ref=(1,0,0))
    lathe(BODY,[(r*1.012,-.014),(r*1.03,-.002),(r*1.018,.007),(r*.975,.0075),(r*.965,.002)],o,n,GOLD,wd,72,8,ref=(1,0,0)); lathe(BODY,[(r*.355,.026),(r*.36,.032),(r*.33,.0365),(r*.295,.036),(r*.29,.030)],o,n,GOLD,wd,40,8,ref=(1,0,0))
    for i in range(16):
        a=i*pi/8; x=np.cross((1,0,0),n);x/=np.linalg.norm(x);y=np.cross(n,x); lathe(BODY,[(.0062,0),(.0058,.0028),(.0035,.0048),(.0002,.0055)],o+(x*math.cos(a)+y*math.sin(a))*r*.862+n*.0045,n,GOLD,wd,8)
def tplate(t0,t1,za,zb,off=.012,th=.0022,nu=7,nv=5,mat=STEEL,rim=(.05,.09),cut=None,**k):
    def fn(s,t):
        th_=t0+(t1-t0)*s; z=za+(zb-za)*t
        if cut: th_,z=cut(s,t,th_,z)
        return tor(th_,z,off)
    c=((t0+t1)/2,(za+zb)/2); plate(BODY,fn,nu,nv,th,mat,lambda i,j:tw(0,c[1]),(6,6),rim=rim,**k)
for s in(-1,1):
    tplate(*sorted((s*D2(47),s*D2(84))),zD-.085,zD+.055,.010,rim=(.05,.05)); tplate(*sorted((s*D2(99),s*D2(136))),zD-.085,zD+.075,.010,rim=(.05,.05))
    for b in(1,-1): # omuz ve üst göğüs levhaları
        tplate(*sorted((s*D2(9 if b>0 else 171),s*D2(44 if b>0 else 136))),zD+(.148 if b>0 else .182),zC+(.118 if b>0 else .125),.014,.0024,6,5,rim=(.06,.09))
        for q in(20,34): p,n=tor(s*D2(q if b>0 else 180-q),zD+(.143 if b>0 else .176),.017); lathe(BODY,[(.010,-.004),(.010,.001),(.007,.004),(.0002,.006)],p,n,GOLD,tw(0,zD+.15),12)
for i in range(4): # bel lameleri
    zb=zW+.030+i*.030
    for t0,t1 in((-46,-1),(1,46),(134,179),(181,226)): 
        if zb+.04<zD-.10: tplate(D2(t0),D2(t1),zb,zb+.037,.012+.002*(i%2),.0018,8,2,rim=None)
part('sash')
# kuşak ve kemer
for k_,(za,zb,o,sd) in enumerate([(-.052,.030,.013,0),(-.046,.020,.020,2),(-.030,.026,.026,5)]):
    n=80;P=[]
    for i in range(9):
        q=i/8; r=[]
        for j in range(n):
            t=j/n*2*pi; z=zW+za+(zb-za)*q+.006*math.sin(t*2+sd); f=.0045*math.sin(q*22+math.sin(t*3+sd)*2.2+t*2)+.003*math.sin(q*41+t*5+sd); p,nn=tor(t,z,o+f+.010*math.sin(pi*q)); r.append(p)
        P.append(r)
    grid(BODY,P,lambda i,j:(j/n*3.6,i*.045),SILK,(.55,.95,.62) if k_!=1 else (.9,.9,.75),one('hips') if 0 else tw(0,zW-.02),closeu=True)
def ring_t(z,w_,o,mat,col=(1,1,1),h=.003,n=96):
    P=[[tor(j/n*2*pi,z+a*w_,o+b*h)[0] for j in range(n)] for a,b in((-.5,-2),(-.5,.6),(-.42,1),(.42,1),(.5,.6),(.5,-2))]; grid(BODY,P,lambda i,j:(j/n*4,i*.08),mat,col,tw(0,zW-.02),closeu=True)
ring_t(zW-.018,.036,.040,LEATHER,(.75,.6,.5))
for i in range(20):
    t=i/20*2*pi; 
    if i==0: continue
    p,n=tor(t,zW-.018,.043); lathe(BODY,[(.0125,-.002),(.0125,.0015),(.010,.0035),(.007,.0028),(.004,.006),(.0002,.007)],p,n,GOLD,tw(0,zW-.02),12)
for x in(-.033,.033):
    p,n=tor(x/.13,zW-.018,.044); lathe(BODY,[(.031,-.003),(.032,.003),(.028,.006),(.024,.0045),(.021,.007),(.012,.012),(.0002,.014)],p,n,GOLD,tw(0,zW-.02),28,flute=lambda q,a:.04*math.cos(a*8)*(q>.4))
part('base')
# ---- etekler
cS=np.array([0,cyT+.004,0]); _q=LG[0]; r0x=TR(pi/2,zW-.06)+.022; r0y=(TR(0,zW-.06)+TR(pi,zW-.06))/2+.024; _m=_q[(_q[:,2]>zW-.36)]; (lambda *a:0)('etek pay',max(np.hypot(_m[:,0]/(r0x+.135*((zW-.035-_m[:,2])/(zW-.035-hd['shin.L'][2]+.09)).clip(0,1)**1.15),(_m[:,1]-cyT)/(r0y+.165*((zW-.035-_m[:,2])/(zW-.035-hd['shin.L'][2]+.09)).clip(0,1)**1.15))))
_zt,_zb=zW-.035,hd['shin.L'][2]-.09
for i_ in range(len(_q)):   # şalvarı eteğin içinde tut
    p=_q[i_]
    if p[2]>_zb+.03: v_=min(1,max(0,(_zt-p[2])/(_zt-_zb))); X_=(r0x+.150*v_**.8-.020-.012*v_); Y_=(r0y+.175*v_**.8-.020-.012*v_); q_=math.hypot(p[0]/X_,(p[1]-cS[1])/Y_); f_=1/q_ if q_>1 else 1.; _q[i_,0]*=f_; _q[i_,1]=cS[1]+(p[1]-cS[1])*f_
pass
zK=hd['shin.L'][2]; Zt=zW-.045
PAN=[(D2(7),D2(94)),(D2(88),D2(177)),(D2(183),D2(272)),(D2(266),D2(353))]   # yan, arka, arka, yan: yırtmaçlı dört parça
def Lz(t): q=(1-math.cos(t))/2; return (zK+.045)+(-.185)*float(ss(.12,.80,q))    # önde diz üstü, arkada uzun
def RB(t,z): return TR(t,max(z,zW-.085))
def kdok(t,z,R,o=0.):   # kumaş kuşağın altından bele bitişik çıkar, kalçanın dolgunluğuna 26 cm boyunca yumuşakça açılır: raf gibi çıkıntı olmaz
    s=min(1.,max(0.,(Zt-z)/.26)); e=1.45*s-.45*s*s; R0=TR(t,Zt)+(.023 if HR=='g' else .019 if HR=='p' else .014)+o; return R0+(R-R0)*e
def hipr(t,v,z,fl):   # kemerden başlayan, kalçaya oturan yarıçap (arkada çıkıntı yok)
    b=RB(t,z); bk=max(0.,-math.cos(t)); return b+.010+fl*v**.8*(1-.45*bk)
def kp(t,v,o=0.,amp=0.,sd=0.):
    fo=amp*v**.7*(math.sin(t*17+sd+1.2*math.sin(t*5+sd))+.4*math.sin(t*31+sd*2)); z=Zt+(Lz(t)-Zt)*v; R_=RB(t,z)+.020+(.115+.075*abs(math.sin(t)))*(1-.45*max(0.,-math.cos(t)))*v**.5+fo+o; R_=kdok(t,z,R_,fo+o); return np.array([math.sin(t)*R_,cyT-math.cos(t)*R_,z])
for c in range(12):
    a,b=PAN[c//3]; t=a+(b-a)*(c%3)/2
    for j in range(4): hd[f'sk{c}_{j}']=kp(t,j/4); tl[f'sk{c}_{j}']=kp(t,(j+1)/4)
def pw_(p,u,v):
    a=np.zeros(len(BN)); q=u*2; i=min(1,int(q)); f=q-i; w=min(3.999,max(0,v*4-.5)); j=min(3,int(w)); g=w-j; j2=min(3,j+1); top=float(1-ss(.0,.07,v))
    for c,x in((p*3+i,1-f),(p*3+i+1,f)): a[BI[f'sk{c}_{j}']]+=x*(1-g)*(1-top); a[BI[f'sk{c}_{j2}']]+=x*g*(1-top)
    a[BI['hips']]+=top; return a
# şalvarı kemer hizasında dar tut
_q=LG[0]
for i_ in range(len(_q)):
    p=_q[i_]
    if p[2]>zW-.34:
        t=math.atan2(p[0],-(p[1]-cyT)); rr=math.hypot(p[0],p[1]-cyT); dn=max(0.,zW-p[2]); bk=max(0.,-math.cos(t)); lim=RB(t,p[2])+.010+.30*dn*(1-.55*bk)+(.10*abs(math.sin(t))+.05)*float(ss(.06,.26,dn))*(1-.6*bk); fade=1-float(ss(.22,.34,dn)); f_=1-(1-lim/rr)*fade if rr>lim else 1.
        _q[i_,0]*=f_; _q[i_,1]=cyT+(p[1]-cyT)*f_
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'hero_salvar.py')).read())
part('trous'); addg(BODY,LG,lambda P,w:(lambda q:(q[0]*2,q[1]*2,q[2]*2))(lu['.L' if w[BI['thigh.L']]+w[BI['shin.L']]>w[BI['thigh.R']]+w[BI['shin.R']] else '.R'](P,w)),WOOL,lambda P,w:(.055,.095,.18))   # lacivert şalvar
part('kaftan')
def panel(p,sd):
    a,b=PAN[p]; nu,nv=(16,12) if LO else (34,22); th=.0045; amp=.0075; of=.004 if p in(1,2) else -.002
    P=lambda u,v,o=0.:kp(a+(b-a)*u,v,o+of,amp,sd)
    for side,o in((0,0.),(1,-th)): grid(BODY,[[P(j/nu,i/nv,o) for j in range(nu+1)] for i in range(nv+1)],lambda i,j:((a+(b-a)*j/nu)*.95+.1,i/nv*2.0),SILK,(1,1,1) if side==0 else (.20,.26,.42),lambda i,j:pw_(p,j/nu,i/nv),flip=side==0)
    E=[[(j/nu,1.) for j in range(nu+1)],[(0.,i/nv) for i in range(nv+1)][::-1],[(1.,i/nv) for i in range(nv+1)]]
    for A in E: grid(BODY,[[P(*q) for q in A],[P(*q,-th) for q in A]],lambda i,j:(j*.1,i*.03),GOLD,(1,.95,.85),lambda i,j:pw_(p,*A[j]),flip=True)
    tr=.045
    for (u0,u1,v0,v1,k) in((0,1,1-tr,1,'v'),(0,tr*1.1,0,1,'u'),(1-tr*1.1,1,0,1,'u')):
        if k=='v': grid(BODY,[[P(j/nu,v0+(v1-v0)*i/2,.0028) for j in range(nu+1)] for i in range(3)],lambda i,j:(j/nu*3,i*.12),GOLD,(1,.95,.85),lambda i,j:pw_(p,j/nu,v0+(v1-v0)*i/2),flip=True)
        else: grid(BODY,[[P(u0+(u1-u0)*j/2,i/nv,.0028) for j in range(3)] for i in range(nv+1)],lambda i,j:(j*.12,i/nv*2.4),GOLD,(1,.95,.85),lambda i,j:pw_(p,u0+(u1-u0)*j/2,i/nv),flip=True)
for p_ in range(4): panel(p_,1.3+p_*1.7)
part('mhem')
# zincir etek: kısa, bacakla birlikte hareket eder
def mh(t,v,o=0.): f=.004*v*math.sin(t*22+1); z=zW-.022-.155*v+.008*math.sin(t*16)*v; R_=hipr(t,v,z,.070+.045*abs(math.sin(t)))+.014+f+o; R_=kdok(t,z,R_,.013+o); return np.array([math.sin(t)*R_,cyT-math.cos(t)*R_,z])
def mw(t,v): a=np.zeros(len(BN)); k=.90*v**.8; l=float(ss(-.30,.30,math.sin(t))); a[BI['hips']]=1-k; a[BI['thigh.L']]=k*l; a[BI['thigh.R']]=k*(1-l); return a
nm=48 if LO else 110
for o,fl,cl in((0.,True,(.85,)*3),(-.004,False,(.3,)*3)): grid(BODY,[[mh(D2(5)+(2*pi-D2(10))*j/nm,i/4,o) for j in range(nm+1)] for i in range(5)],lambda i,j:(j/nm*14,i/4*1.5),MAIL,cl,lambda i,j:mw(D2(5)+(2*pi-D2(10))*j/nm,i/4),flip=fl)
part('arm')
# ---- kol zırhı (kolçak), omuzluk
allb=BVHTree.FromPolygons([tuple(v) for v in V],TF)
def limbmap(b,off,bias=0.):
    a,d,x,y,L_=limb(b,b); cache={}
    def rad(t):
        t=round(float(t),3)
        if t not in cache:
            rs=[]
            for q in range(16):
                e=x*math.cos(q*pi/8)+y*math.sin(q*pi/8); h=allb.ray_cast(Vector(a+d*L_*t+e*.16),Vector(-e),.16); rs.append(.16-h[3] if h[0] else .05)
            r=np.array(rs); cache[t]=(np.roll(r,1)+2*r+np.roll(r,-1))/4*.5+r.mean()*.5
        return cache[t]
    def f(ph,t,o=0.):
        r=rad(np.clip(t,.03,.97)); q=(ph/(2*pi)*16)%16;i=int(q);g=q-i; R=r[i%16]*(1-g)+r[(i+1)%16]*g+off+o; e=x*math.cos(ph)+y*math.sin(ph); return a+d*L_*t+e*R,e
    return f
for s in('.L','.R'):
    part('arm'); f=limbmap('farm'+s,.010); a,d,x,y,L_=limb('farm'+s,'farm'+s); w=one('farm'+s)
    out=np.cross(d,[0,1,0])*(1 if s=='.L' else -1); out=np.array([1 if s=='.L' else -1,.55,.2]); ph0=math.atan2(out@y,out@x)
    plate(BODY,lambda u,t:f(ph0+(u-.5)*D2(236),.16+.78*t,.010*ss(.16,.0,t)+.003*ss(.85,1.,t)),16,9,.0024,STEEL,w,(5,5),rim=(.03,.055))
    plate(BODY,lambda u,t:f(ph0+pi+(u-.5)*D2(112),.36+.56*t,.001),8,6,.002,LEATHER,w,(5,5),col=(.7,.6,.5))
    for t in(.42,.78): P=[[f(j/28*2*pi,t+k_*.028,.0045 if abs(k_)<1 else .001)[0] for j in range(28)] for k_ in(-1,-.7,.7,1)]; grid(BODY,P,lambda i,j:(j*.1,i*.05),LEATHER,(.5,.4,.33),w,closeu=True)
    # dirsek sivrisi
    lathe(BODY,[(.040,-.004),(.041,.002),(.036,.006),(.026,.014),(.012,.024),(.0003,.034)],a+d*.01+(-np.array([0,-1,0]))*.030*0+f(ph0,.03,.004)[1]*(.050),f(ph0,.03)[1]-d*.35,STEEL,w,24,6); lathe(BODY,[(.0425,-.005),(.0440,.001),(.0410,.005),(.0385,.004)],a+d*.01+f(ph0,.03,.004)[1]*.050,f(ph0,.03)[1]-d*.35,GOLD,w,24,8)
    part('should'); g=limbmap('uarm'+s,.020); au,du,xu,yu,Lu=limb('uarm'+s,'uarm'+s); o2=np.array([1 if s=='.L' else -1,0,.9]); pu=math.atan2(o2@yu,o2@xu); wu=one('uarm'+s)*.8+one('clav'+s)*.2
    for k_ in range(4): plate(BODY,lambda u,t:g(pu+(u-.5)*D2(196-14*k_),-.02+k_*.135+.175*t+.05*math.cos((u-.5)*pi)*.8,.013-.0035*k_+.007*(1-t)),14,3,.0022,STEEL,wu,(6,6),rim=(.03,.16) if k_ in(0,3) else None)
    p,e=g(pu,.10,.026); lathe(BODY,[(.030,-.004),(.031,.002),(.026,.005),(.018,.006),(.011,.011),(.0002,.013)],p,e,GOLD,wu,24,flute=lambda q,a:.05*math.cos(a*10)*(q>.3))
    part('leg')
    # dizçek ve baldırlık
    h=limbmap('shin'+s,.020); al,dl,xl,yl,Ll=limb('shin'+s,'shin'+s); fr=np.array([0,-1,0]); pf=math.atan2(fr@yl,fr@xl); wl=one('shin'+s)
    plate(BODY,lambda u,t:h(pf+(u-.5)*D2(150),.24+.56*t,.004*math.cos((u-.5)*pi)+.010*ss(.16,0,t)+.006*math.exp(-((u-.5)/.05)**2)),14,8,.0024,STEEL,wl,(5,5),rim=(.04,.05))
    kp=al+dl*.015+fr*.090; lathe(BODY,[(.066,-.030),(.067,-.022),(.062,-.012),(.050,.002),(.035,.012),(.018,.018),(.010,.022),(.0003,.030)],kp,fr+np.array([0,0,.10]),STEEL,wl*.55+one('thigh'+s)*.45,32,6,flute=lambda q,a:.018*math.cos(a*16)*(.2<q<.8)); lathe(BODY,[(.068,-.032),(.0705,-.025),(.0675,-.017),(.0635,-.017)],kp,fr+np.array([0,0,.10]),GOLD,wl*.55+one('thigh'+s)*.45,32,8)
    for t in(.36,.68): P=[[h(j/28*2*pi,t+k_*.022,.001 if abs(k_)<1 else -.004)[0] for j in range(28)] for k_ in(-1,-.7,.7,1)]; grid(BODY,P,lambda i,j:(j*.1,i*.05),LEATHER,(.5,.4,.33),wl,closeu=True)
part('scab')
# ---- kın (sol kalça) 
pS,_=tor(pi*.5,zW-.03,.055); sc=[]; 
for i in range(23):
    t=i/22; sc.append(pS+np.array([.030+.03*t,-.09+.50*t+.06*t*t,-.01-.72*t+.10*t*t]))
whip=one('hips'); loft(BODY,sc,lambda t:(.0135*(1-.35*t),.036*(1-.42*t**2)*(1 if t<.97 else .7)),LEATHER,whip,18,5,(.45,.18,.15),ref=(1,0,.1))
for a,b in((0,.09),(.27,.32),(.55,.60),(.86,1.0)):
    n0,n1=int(a*22),max(int(b*22),int(a*22)+2); q=sc[n0:n1+1]; loft(BODY,q,lambda t,a=a,b=b:tuple(np.array((.0135*(1-.35*(a+(b-a)*t))+.0035,.036*(1-.42*(a+(b-a)*t)**2)+.0035))*(1 if .02<t<.98 else .92)),GOLD,whip,18,6,ref=(1,0,.1))
for i,t in((6,.27),(12,.55)): loft(BODY,[sc[i]+[0,0,.02],(sc[i]+tor(pi*.5+(i-8)*.10,zW-.018,.05)[0])/2+[.012,0,0],tor(pi*.5+(i-8)*.10,zW-.018,.044)[0]],lambda t:(.010,.0035),LEATHER,whip,8,col=(.5,.4,.33),ref=(0,1,0))
part('helm')
# ---- çiçak miğfer
hv=np.array([V[i] for i in body if V[i][2]>zE+.035]); hx=np.abs(hv[:,0]).max()+.012; hy0,hy1=hv[:,1].min(),hv[:,1].max(); hc=np.array([0,(hy0+hy1)/2,zE+.036]); hy=(hy1-hy0)/2+.013; top=hv[:,2].max()-hc[2]; print('miğfer',hx,hy,top); wh=one('head')
prof=[(.955,-.012),(1.0,-.012),(1.01,0),(1.0,.012),(.985,.020)]+[(math.cos(a)**.80*.985,.02+(top+.052)*math.sin(a)**1.02) for a in np.linspace(.06,pi/2*.93,20)]; zt=prof[-1][1]
lathe(HEAD,[(a*hx,b) for a,b in prof],hc,(0,0,1),STEEL,wh,96,6,sx=1,sy=1,flute=None) if 0 else None
def helm(M_,prof,mat,seg=112,flu=0.,tw_=0.,uvs=5,col=(1,1,1),off=0.):
    P=[];L=[0]
    for a,b in zip(prof,prof[1:]):L.append(L[-1]+math.hypot((a[0]-b[0])*.1,a[1]-b[1]))
    for i,(r,z) in enumerate(prof):
        q=i/(len(prof)-1); P.append([hc+np.array([math.sin(t)*(r*hx+off),-math.cos(t)*(r*hy+off),z])*np.array([1,1,1])*(1) if not flu else hc+np.array([math.sin(t)*r*hx*(1+flu*math.sin(pi*min(1,max(0,(q-.12)/.8)))*(abs(math.cos(t*12+tw_*q))-.6)),-math.cos(t)*r*hy*(1+flu*math.sin(pi*min(1,max(0,(q-.12)/.8)))*(abs(math.cos(t*12+tw_*q))-.6)),z]) for t in[2*pi*j/seg for j in range(seg)]])
    grid(M_,P,lambda i,j:(j/seg*round(.62*uvs),L[i]*uvs),mat,col,wh,closeu=True)
helm(HEAD,prof,STEEL,60 if LO else 168,.045,2.2)
helm(HEAD,[(.99,-.015),(1.045,-.014),(1.055,-.005),(1.052,.020),(1.04,.026),(.99,.027)],GOLD,96,uvs=8)
helm(HEAD,[(1.05,.002),(1.062,.003),(1.062,.013),(1.05,.014)],STEEL,96,uvs=8)
lathe(HEAD,[(.024,-.012),(.026,-.004),(.018,.003),(.012,.010),(.015,.018),(.021,.028),(.017,.040),(.009,.050),(.007,.060),(.010,.068),(.006,.080),(.0004,.105)],hc+[0,0,zt],(0,0,1),GOLD,wh,24,8,flute=lambda q,a:.05*math.cos(a*8)*(.3<q<.6))
# siperlik
def brim(s,t): a=(s-.5)*D2(150); e=math.cos((s-.5)*pi)**.7; r=1.03; n=np.array([math.sin(a),-math.cos(a),0]); p=hc+np.array([math.sin(a)*(hx*r+.004),-math.cos(a)*(hy*r+.004),.000])+n*(.058*e*t)+np.array([0,0,-.010*t*e-.004]); return p,np.array([0,0,1.])*.94-n*-.2
plate(HEAD,brim,22,4,.0022,STEEL,wh,(6,6),rim=(.03,.14)) 
# burunluk
nb=lambda z,o=0:hc+np.array([0,-hy*1.03-.010-o,z])
plate(HEAD,lambda s,t:(nb(-.078+.175*t,.012*ss(.55,.40,t)+.010*(1-ss(.0,.35,t))-.020*ss(.62,1.,t))+np.array([(s-.5)*(.013+.020*math.exp(-((t-.07)/.07)**2)+.016*math.exp(-((t-.95)/.05)**2)),0,0]),np.array([0,-1.,0])),3,18,.0026,GOLD,wh,(6,6))
# yanaklıklar: sivri badem levha
for s in(-1,1):
    def ck(u,t,s=s):
        w_=math.sin(pi*min(1,.16+.84*(1-t)**.62)*.5)*1.0 if t<1 else .1; w_=(1-t**3.2)*.98+.02; a=s*(D2(76)+(u-.5)*D2(56)*w_*s*1); z=-.008-.132*t; r=1.02+.02*t-.10*t*t; p=hc+np.array([math.sin(a)*(hx*r+.004),-math.cos(a)*(hy*r+.004)+.006*t,z]); n=np.array([math.sin(a),-math.cos(a)*.8,-.12]); return p,n/np.linalg.norm(n)
    plate(HEAD,ck,9,9,.0024,STEEL,wh,(7,7),rim=(.06,.05))
    p,n=ck(.5,.36); lathe(HEAD,[(.016,.002),(.0165,.005),(.012,.007),(.007,.010),(.0002,.012)],p,n,GOLD,wh,18,flute=lambda q,a:.07*math.cos(a*8)*(q>.2))
# ense lameleri
for k_ in range(4):
    def nk(u,t,k_=k_): a=pi+(u-.5)*D2(150-6*k_); z=-.004-(k_*.026+.034*t); r=1.0+.030*k_+.045*t; p=hc+np.array([math.sin(a)*(hx*r+.004),-math.cos(a)*(hy*r+.004),z]); n=np.array([math.sin(a),-math.cos(a),.30]); return p,n/np.linalg.norm(n)
    plate(HEAD,nk,16,2,.0020,STEEL,wh,(6,6),rim=(.02,.16) if k_==3 else None)
# zincir peçe (omuza inen)
zh=hd['neck'][2]+.015
def av(i,j,n=72,m=10):
    t=D2(52)+(2*pi-2*D2(52))*j/n; q=i/m; r=1.0+.05*q; X=hx*.985*(1-q)+(.088+.026*q*q)*q+0*r; Y=hy*.985*(1-q)+(.092+.014*q*q)*q; f=.004*q*math.sin(t*22); z=hc[2]-.012+(zh-hc[2])*q; cy=hc[1]*(1-q)+(hd['neck'][1]+.012)*q; return np.array([math.sin(t)*(X+f),cy-math.cos(t)*(Y+f),z])
def aw(i,j): q=i/10; a=np.zeros(len(BN)); a[BI['head']]=float(1-ss(.15,.75,q)); r=1-a[BI['head']]; c=float(ss(.55,1.,q)); a[BI['neck']]=r*(1-c); a[BI['chest']]=r*c; return a
grid(HEAD,[[av(i,j) for j in range(73)] for i in range(11)],lambda i,j:(j/72*7,i/10*2.4),MAIL,(.85,.85,.85),aw,flip=True); grid(HEAD,[[av(i,j)*np.array([.97,.97,1])+np.array([0,hc[1]*.03,0]) for j in range(73)] for i in range(11)],lambda i,j:(j/72*7,i/10*2.4),MAIL,(.3,.3,.3),aw)
# sorguç: altın yuva ve kızıl tüy
so_=hc+np.array([.045,-hy*.93,.045]); lathe(HEAD,[(.013,-.01),(.014,0),(.009,.008),(.011,.020),(.007,.030),(.0045,.034)],so_,(.25,-.35,1),GOLD,wh,16)
for i in range(NH(46)+(8 if LO else 0)):
    a=rng.uniform(0,2*pi); sp_=rng.random()**.5; l=rng.uniform(.13,.21); b=np.array([.10+.34*sp_*math.cos(a),.05+.30*sp_*math.sin(a),1.]); pts=[so_+np.array([.005,-.010,.030])+b*l*t+np.array([.02,.13,-.05])*t**2.4*(l/.2) for t in np.linspace(0,1,6)]
    loft(HEAD,pts,lambda t:(.0030*(1-t*.75)*(.4+1.3*t if t<.4 else 1),.0009),SILK if 0 else SKIN,wh,4,col=tuple(np.array([.40,.020,.016])*rng.uniform(.55,1.35)),ref=(1,.2,0))
W0_=W; exec(open('tools/hero_parts.py').read()); exec(open('tools/hero_skirts.py').read())
if HB:
    W=W0_; exec(open('tools/hero_parts2.py').read()); exec(open('tools/hero_skirts2.py').read())
    if HR in('n','c','g'): W=W0_; exec(open('tools/hero_parts3.py').read()); exec(open('tools/hero_skirts3.py').read())
    if HR=='p': W=W0_; exec(open('tools/hero_parts4.py').read()); exec(open('tools/hero_skirts4.py').read())
    if HR=='t': W=W0_; exec(open('tools/hero_parts5.py').read())
    for k_ in list(PARTS):
        if k_.split('_')[1] not in ALLP: del PARTS[k_]
# ================= Blender nesneleri
ar=bpy.data.armatures.new('rig'); ro=bpy.data.objects.new('hero',ar); bpy.context.collection.objects.link(ro); bpy.context.view_layer.objects.active=ro; bpy.ops.object.mode_set(mode='EDIT')
for b in BN: e=ar.edit_bones.new(b); e.head=Vector(hd[b]); e.tail=Vector(tl[b])
for b in BN:
    if par[b]: ar.edit_bones[b].parent=ar.edit_bones[par[b]]
bpy.ops.object.mode_set(mode='OBJECT')
mats=[bpy.data.materials.new(n) for n in MN]
for i,m in enumerate(mats): m.use_nodes=True; m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.2+.1*i   # adları korunur
OB=[]
for M_ in PARTS.values():
    me=bpy.data.meshes.new(M_.n); me.from_pydata(M_.v,[],M_.f); uv=me.uv_layers.new(name='UVMap'); uv.data.foreach_set('uv',np.array([q for u in M_.uv for q in u],np.float32).ravel())
    ca=me.color_attributes.new('Color','FLOAT_COLOR','POINT'); ca.data.foreach_set('color',np.concatenate([np.array(M_.c,np.float32),np.ones((len(M_.v),1),np.float32)],1).ravel())
    for m in mats: me.materials.append(m)
    me.polygons.foreach_set('material_index',M_.m); me.polygons.foreach_set('use_smooth',[True]*len(M_.f)); o=bpy.data.objects.new(M_.n,me); bpy.context.collection.objects.link(o); OB.append(o)
    bm=bmesh.new(); bm.from_mesh(me)
    for e in bm.edges:
        if len(e.link_faces)==2 and e.calc_face_angle(0)>D2(62): e.smooth=False
    bm.to_mesh(me); bm.free()
    for b in BN: o.vertex_groups.new(name=b)
    Wm=np.array(M_.w); Wm=parmak(np.array(M_.v),Wm); Wm[Wm<.02]=0
    for i in range(len(Wm)):
        q=np.argsort(-Wm[i])[:4]; s_=Wm[i][q].sum()
        for c in q:
            if Wm[i,c]>0: o.vertex_groups[int(c)].add([i],float(Wm[i,c]/s_),'REPLACE')
    print(M_.n,'üçgen',sum(len(f)-2 for f in M_.f),'köşe',len(M_.v))
# ortam kapatması: kaftan/zırh altı koyulaşsın
S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.samples=48; w=bpy.data.worlds.new('w'); S.world=w; w.light_settings.distance=.25
LK=[set(x.split()) for x in LK2] if LK2 else [set('mail base plate sash trous kaftan mhem arm should leg scab helm'.split()),set('dolama base sash trous etek1 scab bork'.split()),set('mail base sash trous etek2 arm leg scab kurk pars'.split()),set('mail base plate sash trous etek3 arm should leg scab sarik yaka'.split())]
for o in OB:
    k0=next(l for l in LK if o.name.split('_')[1] in l)
    for q in OB: q.hide_render=q.name.split('_')[1] not in k0
    for q in bpy.context.selected_objects: q.select_set(False)
    o.select_set(True); bpy.context.view_layer.objects.active=o; me=o.data; at=me.color_attributes.new('ao','FLOAT_COLOR','POINT'); me.color_attributes.active_color=at; bpy.ops.object.bake(type='AO',target='VERTEX_COLORS'); n=len(me.vertices); a=np.empty(n*4,np.float32); me.color_attributes['ao'].data.foreach_get('color',a); c=np.empty(n*4,np.float32); me.color_attributes['Color'].data.foreach_get('color',c); c=c.reshape(-1,4); c[:,3]=np.clip(a.reshape(-1,4)[:,0]**.8,.06,1); c[:,:3]=np.clip(c[:,:3]/1.6,0,1); me.color_attributes['Color'].data.foreach_set('color',c.ravel()); me.color_attributes.remove(me.color_attributes['ao']); me.color_attributes.active_color=me.color_attributes['Color']
yup=lambda p:[float(p[0]),float(p[2]),float(-p[1])]
json.dump({'lip':float(lipz-zE),'grip':{k_:yup(v) for k_,v in GR.items()},'gripL':{k_:yup(v) for k_,v in GRL.items()},'eye':yup((eyeL+eyeR)/2),'joints':{b:yup(hd[b]) for b in BN},'tails':{b:yup(tl[b]) for b in BN}},open('work/hero%s_meta.json'%(SX),'w'))
import pickle; pickle.dump({'hd':hd,'tl':tl,'par':par,'BN':BN,'GR':GR,'GRL':GRL,'OP':OP,'PL':PL},open('work/hero%s.pkl'%(SX),'wb'))
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('work/hero%s.blend'%(SX)))
