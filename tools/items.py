# Giyilebilir eşyalar: sırt, omuz, tılsım, yüzük. Başlangıç noktası bağlandığı yer (sırt ortası, omuz üstü, göğüs), ön -y
import bpy,sys,math,random,numpy as np; sys.path.insert(0,'/home/claude/game/tools'); from math import sin,cos,pi
from geo import *; from shapely.geometry import Polygon,box,Point; from shapely import affinity
bpy.ops.wm.read_factory_settings(use_empty=True); rnd=random.Random(5); IT={}; cur=None
def item(n): global cur; cur=IT.setdefault(n,[])
def P_(k,c=(1,1,1)): a=Acc(); cur.append((a,k,c)); return a
def ax(d,up=(0,0,1.)): d=np.array(d,float); d/=np.linalg.norm(d); x=np.cross(up,d); x=x/np.linalg.norm(x) if np.linalg.norm(x)>1e-3 else np.array([1.,0,0]); return np.stack([x,np.cross(d,x),d],1)
def tube(a,P,r,seg=8,cl=False):
    P=[np.array(p,float) for p in P]; n=len(P); R=[]
    for i,p in enumerate(P): d=P[min(n-1,i+1)]-P[max(0,i-1)]; M=ax(d,(0,.31,.95)); rr=r(i/(n-1)) if callable(r) else r; R.append([tuple(p+M[:,0]*cos(t)*rr+M[:,1]*sin(t)*rr) for t in np.linspace(0,2*pi,seg+1)[:-1]])
    grid(a,R,lambda i,j:(j/seg*.3,i*.1),0,None,closeu=True)
def ftr(o,d,L,w,k0,k1,side=(1,0,0),bend=(0,.05,0),n=7):
    d=np.array(d,float); d/=np.linalg.norm(d); s=np.cross(np.cross(d,side),d); s/=np.linalg.norm(s); o=np.array(o,float)
    for lo,hi,c in((0,.66,k0),(.66,1,k1)):
        G=[[tuple(o+d*L*v+np.array(bend)*v*v+s*q*w*sin(pi*min(1,.10+.82*v))**.7) for q in(-1,0,1)] for v in np.linspace(lo,hi,n if lo==0 else 4)]; a=P_('skin',c); grid(a,G,lambda i,j:(0,0),0); grid(a,G,lambda i,j:(0,0),0,None,flip=True)
BK=ax((0,1,0),(0,0,1.))
# 0 Kalkan
item('i0'); c=(0,.055,-.02); a=P_('steel',(.95,.95,.95)); lathe(a,[(.265,-.03),(.262,-.018),(.20,.012),(.12,.032),(.0,.042)],c,0,36,BK,2); a=P_('leather',(.5,.32,.22)); lathe(a,[(0,-.012),(.20,-.02),(.262,-.030)],c,0,30,-BK*np.array([1,-1,1.]) if 0 else ax((0,-1,0)),2)
a=P_('gold'); lathe(a,[(.250,-.032),(.274,-.034),(.280,-.018),(.262,-.008),(.246,-.012)],c,0,40,BK,2); lathe(a,[(.0,.074),(.022,.062),(.05,.046),(.072,.040),(.074,.026)],c,0,24,BK,2); lathe(a,[(.150,.024),(.158,.034),(.168,.030),(.172,.018)],c,0,36,BK,2)
for i in range(8): t=i/8*2*pi; lathe(a,[(.018,-.004),(.019,.004),(.0,.014)],(c[0]+.212*cos(t),c[1]+.012,c[2]+.212*sin(t)),0,10,BK); 
for i in range(6): t=i/6*2*pi; f=lambda u,v,d,t=t:(c[0]+(.085+v)*cos(t)-u*sin(t),c[1]+.036-.10*v+d,c[2]+(.085+v)*sin(t)+u*cos(t)); prism(a,Polygon([(0,0),(.018,.028),(0,.062),(-.018,.028)]),f,.006,-.004,.002,0)
# 1 Pelerin: iki sırma broş; kumaşı oyunda fizikle dalgalanır
item('i1'); a=P_('gold')
for s in(-1,1): lathe(a,[(0,.016),(.016,.013),(.027,.006),(.031,-.002),(.028,-.008)],(s*.125,-.17,.115),0,18,ax((s*.25,-1,.35))); 
tube(a,[(-.125,-.175,.108),(-.06,-.205,.075),(0,-.215,.062),(.06,-.205,.075),(.125,-.175,.108)],.0045,6)
# 2 Tuğ: sırtta üç at kuyruklu sancak
item('i2'); a=P_('leather',(.8,.45,.3))
for k,(x,h,t) in enumerate(((0,.80,0),(-.10,.64,-.16),(.10,.64,.16))):
    p=np.array([x*.4,.05,-.22]); q=np.array([x+t*.9,.10,h]); tube(a,[p,q],.011,8); g=P_('gold'); d=(q-p)/np.linalg.norm(q-p); lathe(g,[(.012,-.05),(.022,-.03),(.030,.0),(.022,.03),(.010,.05),(.018,.062),(.0,.085)],q,0,14,ax(d))
    for i in range(7): t0=i/6*1.5*pi+.75*pi; 
    tube(g,[q+d*.115+np.array([.036*cos(w),0,.036*sin(w)]) for w in np.linspace(-1.1,pi+1.1,15)],lambda u:.0075*sin(pi*min(1,.06+.88*u))**.6+.001,6)
    for i in range(64): w=rnd.random()*6.28; r=.012+.02*rnd.random(); h_=P_('skin',[(.55,.05,.04),(.62,.58,.50),(.03,.025,.022)][k]) if i==0 else h_; o=q-d*.02; L=.34*rnd.uniform(.8,1.1); tube(h_,[o,o+[r*2.0*cos(w),r*2.0*sin(w),-.03],o+[r*2.6*cos(w),r*2.6*sin(w)+.01,-L*.55],o+[r*1.7*cos(w),r*1.7*sin(w)+.02,-L]],lambda u:.0030*(1-.7*u),3)
# 3 Çapraz kılıçlar
item('i3')
for s in(-1,1):
    d=np.array([s*.60,0,.80]); o=np.array([-s*.20,.050+.022*(s>0),-.32]); a=P_('leather',(.42,.12,.09)); C=lambda q,o=o,d=d,s=s:o+d*q+np.array([0,.03*sin(q*2.4),0])+np.array([-.8*s,0,.6])*-.035*sin(q*2.6)
    R=[]; 
    for q in np.linspace(0,.66,14): x=np.array([.8*s,0,-.6]); w=.030-.010*(1-q/.66); R.append([tuple(C(q)+x*w*cos(t)+np.array([0,.011*sin(t),0])) for t in np.linspace(0,2*pi,13)[:-1]])
    grid(a,R,lambda i,j:(j*.03,i*.1),0,None,closeu=True,flip=s>0); grid(a,R,lambda i,j:(j*.03,i*.1),0,None,closeu=True,flip=s<0); g=P_('gold')
    for q in(.0,.22,.46,.655): lathe(g,[(.022,-.014),(.036,-.012),(.036,.012),(.022,.014)],C(q),0,12,ax(d))
    x=np.array([.8*s,0,-.6]); tube(g,[C(.69)+x*.075,C(.685),C(.69)-x*.075],.0095,8); h_=P_('leather',(.35,.22,.16)); tube(h_,[C(.69),C(.78),C(.86)],lambda u:.0145-.002*sin(u*pi),10); lathe(g,[(0,-.02),(.018,-.015),(.022,0),(.016,.018),(0,.024)],C(.875),0,12,ax(d))
# 4 Simurg kanadı: altın tüyler
item('i4')
for s in(-1,1):
    B=np.array([(s*.045,.05,-.14),(s*.09,.10,.06),(s*.22,.19,.30),(s*.34,.25,.45),(s*.46,.27,.50)]); g=P_('gold'); tube(g,B,lambda u:.017-.010*u,8); L=np.linspace(0,1,5); at=lambda q:np.array([np.interp(q,L,B[:,k]) for k in range(3)])
    for i in range(15): q=.16+.84*i/14; ftr(at(q),(s*(.10+.60*q**2),.10,-1.+.6*q**3),.28+.24*sin(pi*q*.8),.034,(.80,.42,.08) if i%2 else (.95,.56,.14),(.62,.06,.03),(1,0,0),(s*.04,.04,-.02),6)
    for i in range(12): q=.2+.78*i/11; ftr(at(q)+[0,.014,0],(s*(.10+.5*q**2),.15,-1.+.5*q**3),.16,.030,(1.0,.70,.24),(.85,.34,.06),(1,0,0),(0,.02,0),4)
# omuz: köken sol omuz üstü (x dışarı +). Çift olanlar oyunda aynalanır
def plate(a,r0,r1,z0,z1,out,rim=None,n=18):
    G=[[((r0+(r1-r0)*v)*sin(t)*1.0+out*v,(r0+(r1-r0)*v)*.95*-cos(t),z0+(z1-z0)*v**1.4+.012*cos(t*2)*v) for t in np.linspace(-.35,pi+.35,n)] for v in np.linspace(0,1,7)]; grid(a,G,lambda i,j:(j*.03,i*.04),0,None,flip=True); grid(a,[[(x*.97,y*.97,z-.004) for x,y,z in r] for r in G],lambda i,j:(j*.03,i*.04),0); 
    if rim is not None: tube(rim,G[-1],.0050,6)
item('i5'); a=P_('steel'); g=P_('gold')   # çelik omuzluk
for k in range(4): plate(a,.030+.010*k,.088+.004*k,.052-.022*k,.004-.030*k,.018+.014*k,g)
lathe(a,[(.050,.030),(.034,.052),(.0,.062)],(0,0,0),0,18); lathe(g,[(.020,.056),(.016,.068),(.0,.078)],(0,0,0),0,12)
item('i6')   # şahin
b=np.array([.02,0,.16]); a=P_('skin',(.26,.18,.12)); lathe(a,[(0,-.10),(.028,-.085),(.050,-.03),(.052,.02),(.040,.07),(.026,.095)],b,0,14,ax((0,-.35,.94))); w=P_('skin',(.66,.58,.46)); lathe(w,[(0,-.05),(.030,-.04),(.043,.0),(.036,.05),(.0,.07)],b+[0,-.020,.005],0,12,ax((0,-.3,.95)))
h=b+np.array([0,-.040,.115]); lathe(a,[(0,-.032),(.024,-.022),(.031,.0),(.024,.022),(0,.031)],h,0,14); e=P_('skin',(.60,.36,.04)); [lathe(e,[(0,.0065),(.005,.004),(.0065,0)],h+[s*.0255,-.014,.006],0,8,ax((s,-.45,.1))) for s in(-1,1)]; k_=P_('skin',(.012,.010,.010)); [lathe(k_,[(0,.0045),(.0035,.002),(.004,0)],h+[s*.0290,-.0165,.0065],0,7,ax((s,-.45,.1))) for s in(-1,1)]; tube(k_,[h+[0,-.024,.004],h+[0,-.044,-.001],h+[0,-.050,-.016]],lambda u:.0095*(1-u)**.8+.0006,7)
for s in(-1,1):
    for i in range(7): ftr(b+[s*(.046+.003*i),.0,.060-.014*i],(s*.02,.46+.03*i,-.88),.19-.008*i,.018,(.24,.165,.11) if i%2 else (.33,.24,.16),(.06,.045,.035),(0,1,.4),(0,0,0),5)
    f=P_('skin',(.62,.42,.06)); tube(f,[b+[s*.020,-.005,-.085],b+[s*.022,-.012,-.150]],.0062,6); [tube(f,[b+[s*.022,-.012,-.150],b+[s*.022+q*.012,-.040,-.154],b+[s*.022+q*.016,-.052,-.170]],lambda u:.0052*(1-u*.8),5) for q in(-1,0,1)]
for i in range(6): ftr(b+[(i-2.5)*.008,.035,-.075],((i-2.5)*.045,.42,-.90),.17,.014,(.36,.27,.19),(.07,.05,.04),(1,0,0),(0,0,0),5)
g=P_('gold'); lathe(g,[(.007,-.006),(.009,0),(.007,.006)],b+[.022,-.012,-.128],0,8); lp=P_('leather',(.62,.38,.26)); plate(lp,.030,.092,.024,-.040,.024,g)
item('i7')   # kurt başı: iki parça post, sol omuzda kafa
f=P_('fur',(.80,.78,.78)); 
for s in(1,):
    G=[[((.034+.080*v)*sin(t)+.030*v,-(.036+.088*v)*cos(t),.036-.070*v**1.5+.006*sin(t*9)*v) for t in np.linspace(-.6,pi+.6,24)] for v in np.linspace(0,1,8)]; grid(f,G,lambda i,j:(j*.05,i*.05),0,None,flip=True); grid(f,G,lambda i,j:(j*.05,i*.05),0); lathe(f,[(.045,.030),(.0,.050)],(0,0,0),0,14)
hd=np.array([.045,-.035,.055]); M=ax((.35,-.86,.12)); T=lambda x,y,z:tuple(hd+M@np.array([x,y,z])); 
R=[]; 
for q,(rx,ry,zz,oy) in enumerate(((.012,.012,-.075,0),(.050,.046,-.055,0),(.056,.050,-.015,0),(.046,.040,.022,-.002),(.026,.024,.050,-.010),(.020,.019,.086,-.013),(.006,.006,.098,-.013))): R.append([T(rx*cos(t),oy+ry*sin(t),zz) for t in np.linspace(0,2*pi,15)[:-1]])
grid(f,R,lambda i,j:(j*.03,i*.05),0,None,closeu=True)
for s in(-1,1): n_=np.array(T(s*.030,.040,-.020)); d_=np.array(T(s*.046,.100,-.030))-n_; lathe(f,[(.020,-.01),(.017,.02),(.0,np.linalg.norm(d_))],n_,0,7,ax(d_)); ey=P_('skin',(.75,.48,.05)); lathe(ey,[(0,.006),(.006,.003),(.007,-.002)],T(s*.026,.016,.034),0,8,M)
nz=P_('skin',(.02,.018,.018)); lathe(nz,[(0,.010),(.009,.005),(.009,-.004)],T(0,-.010,.097),0,8,M); tt=P_('skin',(.72,.66,.54)); [lathe(tt,[(.0045,0),(0,.020)],T(s*.012,-.024,.080-.02*k),0,6,ax(np.array(T(0,-1,0))-hd)) for s in(-1,1) for k in(0,1)]
item('i8'); a=P_('gold'); st=P_('steel',(.5,.42,.36))   # ejder omuzluk
for k in range(4): plate(st if k%2 else a,.030+.010*k,.090+.006*k,.056-.020*k,.012-.030*k,.020+.016*k,a)
for i in range(5): q=i/4; tube(a,[(.01+.085*q,-.060+.03*q*0+.12*(i%2),.046-.05*q),(.04+.10*q,-.075+.15*(i%2),.075-.045*q),(.075+.12*q,-.080+.16*(i%2),.120-.05*q)],lambda u:.0125*(1-u)**.8+.001,8)
R=[]; hd=np.array([.03,-.075,.048]); M=ax((.10,-.95,.25))
for rx,ry,zz,oy in((.020,.018,-.045,0),(.036,.030,-.02,0),(.034,.028,.012,0),(.022,.017,.044,-.004),(.018,.014,.066,-.002),(.004,.004,.076,-.002)): R.append([T(rx*cos(t),oy+ry*sin(t),zz) for t in np.linspace(0,2*pi,13)[:-1]])
grid(a,R,lambda i,j:(j*.03,i*.05),0,None,closeu=True); ru=P_('skin',(.75,.03,.03)); [lathe(ru,[(0,.007),(.006,.003),(.007,-.002)],T(s*.022,.016,.022),0,8,ax(np.array(T(s*.8,.5,.3))-hd)) for s in(-1,1)]; [tube(a,[T(s*.018,.022,-.01),T(s*.034,.045,-.035),T(s*.040,.048,-.075)],lambda u:.0085*(1-u)**.8+.0008,7) for s in(-1,1)]
# tılsımlar: köken göğüs ortası; ipi boyna çıkar
FR=ax((0,-1,0))
def cord(kind,c,r=.0032,w=.075,h=.150): a=P_(kind,c); tube(a,[(-w,.052,h),(-w*.92,.010,h*.72),(-w*.55,-.006,h*.34),(0,-.008,.030),(w*.55,-.006,h*.34),(w*.92,.010,h*.72),(w,.052,h)],r,6)
item('i9'); cord('leather',(.4,.28,.2))
for r,c,z in((.040,(.015,.06,.42),0),(.027,(.72,.72,.70),.004),(.018,(.10,.42,.68),.007),(.0095,(.01,.01,.015),.010)): a=P_('skin',c); lathe(a,[(0,.009+z),(r*.8,.007+z),(r,z),(r*.9,-.006)],(0,-.010,-.012),0,26,FR)
g=P_('gold'); lathe(g,[(.039,-.008),(.045,-.004),(.045,.004),(.039,.006)],(0,-.010,-.012),0,30,FR)
item('i10')
for i in range(25): t=-1.35+2.7*i/24; a=P_('skin',(.62,.24,.03)) if i==0 else a; x=.085*sin(t)*1.0; z=.150-.150*cos(t*.86)**1.2 if abs(t)<1.35 else .15; lathe(a,[(0,-.0078),(.0075,-.003),(.0075,.003),(0,.0078)],(x,-.006+.055*(abs(t)/1.35)**3,z-.0),0,8,FR)
m=P_('gold'); lathe(m,[(.006,-.050),(.010,-.040),(.006,-.012),(0,-.008)],(0,-.010,0),0,10); q=P_('skin',(.62,.26,.04)); lathe(q,[(0,-.034),(.018,-.026),(.024,-.004),(.016,.020),(0,.030)],(0,-.012,-.080),0,16); [tube(m,[(0,-.010,-.112),(.012*cos(w),-.010+.012*sin(w),-.135),(.010*cos(w),-.010+.010*sin(w),-.170)],.0018,4) for w in np.linspace(0,2*pi,9)[:-1]]
item('i11'); cord('steel',(1.1,1.1,1.1)); a=P_('steel',(1.3,1.3,1.35)); G=[]
for v in range(8): b=v/8*2*pi; G.append([(((.036+(.013*sin(pi*q)**.8+.001)*cos(b))*cos(pi/2+(q-.5)*2*2.45+pi)),-.010+(.008*sin(pi*q)**.8+.001)*sin(b),-.016+(.036+(.013*sin(pi*q)**.8+.001)*cos(b))*sin(pi/2+(q-.5)*2*2.45+pi)) for q in np.linspace(0,1,27)])
grid(a,G+[G[0]],lambda i,j:(j*.05,i*.03),0); grid(a,G+[G[0]],lambda i,j:(j*.05,i*.03),0,None,flip=True); b_=P_('skin',(.35,.55,.80)); lathe(b_,[(0,.012),(.010,.007),(.012,0),(.010,-.006)],(0,-.010,-.012),0,14,FR)
item('i12'); cord('gold',(1,1,1),.0045); g=P_('gold'); lathe(g,[(0,.004),(.030,.006),(.040,.013),(.050,.010),(.054,.0),(.048,-.008)],(0,-.010,-.022),0,32,FR,2); r_=P_('skin',(.70,.010,.025)); lathe(r_,[(0,.024),(.016,.021),(.027,.010),(.028,.004)],(0,-.010,-.022),0,12,FR); [lathe(r_ if i%2 else g,[(0,.018),(.0055,.014),(.006,.008)],(.041*cos(i/12*2*pi),-.010,-.022+.041*sin(i/12*2*pi)),0,8,FR) for i in range(12)]; [tube(g,[(s*.03,-.010,-.066),(s*.036,-.012,-.085),(s*.030,-.010,-.105)],lambda u:.004*(1-u)+.001,6) for s in(-1,0,1)]
s_i6=open('/home/claude/game/tools/items.py').read(); s_i6=s_i6[s_i6.index("b=np.array([.02,0,.16])"):s_i6.index("item('i7')")]
# ---- 2.3: ok kuburu, saltanat sancağı, sırma apolet, hüma kuşu, usturlap, fetih mührü, akik yüzük, mühr-i süleyman
item('i17'); T0=np.array([-.13,.075,-.30]); T1=np.array([.10,.085,.20]); a=P_('leather',(.75,.36,.24)); D_=(T1-T0)/np.linalg.norm(T1-T0); L_=np.linalg.norm(T1-T0); M_=ax(D_); lathe(a,[(0,0),(.042,.0),(.052,.05),(.060,L_*.7),(.066,L_),(.058,L_),(.052,L_-.06),(0,L_-.06)],T0,0,18,M_); g=P_('gold'); [lathe(g,[(r,z-.012),(r+.008,z-.006),(r+.008,z+.006),(r,z+.012)],T0,0,18,M_) for r,z in((.047,.03),(.055,.26),(.063,L_-.015))]
for i in range(6): w=i/6*2*pi; p_=T0+M_@np.array([.058*cos(w),.058*sin(w),.15]); lathe(g,[(.014,-.003),(.012,.004),(0,.007)],p_,0,8,ax(M_@np.array([cos(w),sin(w),0])))
sh=P_('leather',(1.6,1.1,.65)); fk=P_('skin',(.72,.68,.58)); fr_=P_('skin',(.50,.04,.035))
for i in range(11):
    w=i*2.4; r=.010+.036*(i/11)**.5; o=T0+M_@np.array([r*cos(w),r*sin(w),L_*.6]); d=D_+M_@np.array([cos(w),sin(w),0])*.06; e_=o+d*(L_*.4+.16+.02*sin(i*3)); tube(sh,[o,e_],.0038,5); q=ax(d)
    for k in range(3): n_=q@np.array([cos(k*2.09+i),sin(k*2.09+i),0]); F_=[[tuple(e_-d*(.012+.085*v)+n_*(u*(.017*(1-v*.35)))) for u in(0,1)] for v in np.linspace(0,1,4)]; c_=fr_ if k==0 else fk; grid(c_,F_,lambda i,j:(0,0),0); grid(c_,F_,lambda i,j:(0,0),0,None,flip=True)
tube(P_('leather',(.5,.28,.2)),[(.115,-.02,.14),(.10,.055,.20),(0,.066,-.04),(-.12,.060,-.24)],.010,6)
item('i18'); g=P_('gold'); o0=np.array([-.04,.055,-.24]); o1=np.array([-.20,.11,.92]); tube(P_('leather',(.75,.40,.28)),[o0,o1],.012,8); d=(o1-o0)/np.linalg.norm(o1-o0); lathe(g,[(.012,-.03),(.026,-.01),(.034,.02),(.020,.05),(.010,.06),(.017,.075),(.0,.10)],o1,0,16,ax(d)); tube(g,[o1+d*.135+np.array([.050*cos(w),0,.050*sin(w)]) for w in np.linspace(-1.1,pi+1.1,19)],lambda u:.010*sin(pi*min(1,.06+.88*u))**.6+.001,7)
def sn(u,v): return tuple(o1-d*(.05+.40*v)+np.array([-.10*u+.03*sin(u*7+v*1.5)*(.3+u),.012+.50*u,-.10*u*u-.03*u*sin(v*3)+(0 if u<.78 else (u-.78)*(.34 if v<.5 else -.34)*(1-abs(2*v-1))*1.0)]))
SN=[[sn(u,v) for u in np.linspace(0,1,17)] for v in np.linspace(0,1,9)]; k=P_('wool',(.045,.24,.105)); [grid(k,SN,lambda i,j:(j*.1,i*.1),0,None,flip=f) for f in(False,True)]
E_=[sn(u,0) for u in np.linspace(0,1,13)]+[sn(1,v) for v in np.linspace(.12,.88,7)]+[sn(u,1) for u in np.linspace(1,0,13)]; tube(g,E_,.0055,5)
for s in(-1,1):
    of=lambda u,v,s=s:np.array(sn(u,v))+np.array([s*.004,0,0]); C_=[[tuple(of(.40+(r*cos(w)+q0)*.77,.5+r*sin(w))) for r,q0 in((.27,0),(.225,.075))] for w in np.linspace(.42,2*pi-.42,26)]; [grid(g,C_,lambda i,j:(0,0),0,None,flip=f) for f in(False,True)]
    S_=[tuple(of(.60+(.105 if i%2==0 else .043)*cos(i*pi/5+pi)*.77,.5+(.105 if i%2==0 else .043)*sin(i*pi/5+pi))) for i in range(11)]; c0=tuple(of(.60,.5)); [grid(g,[[c0]*11,S_],lambda i,j:(0,0),0,None,flip=f) for f in(False,True)]
item('i19'); g=P_('gold'); plate(P_('wool',(.40,.035,.04)),.034,.094,.050,.004,.020,g); lathe(g,[(.040,.040),(.052,.046),(.048,.054),(.030,.058),(.0,.066)],(0,0,0),0,24); r_=P_('skin',(.02,.10,.42)); lathe(r_,[(.018,.060),(.014,.070),(0,.076)],(0,0,0),0,12)
for i in range(34): w=-.35+(pi+.7)*i/33; q=np.array([.094*sin(w)+.030,-.100*cos(w),.004]); tube(g,[q,q+[.010*sin(w),-.010*cos(w),-.030],q+[.012*sin(w),-.012*cos(w),-.075]],lambda u:.0052*(1-.25*u),4)
item('i20'); _i6=s_i6
exec(_i6.replace("(.26,.18,.12)","(.70,.36,.05)").replace("(.66,.58,.46)","(.92,.70,.30)").replace("(.24,.165,.11)","(.78,.34,.04)").replace("(.33,.24,.16)","(.90,.55,.10)").replace("(.06,.045,.035)","(.62,.05,.03)").replace("(.36,.27,.19)","(.90,.50,.08)").replace("(.07,.05,.04)","(.03,.26,.42)").replace(".19-.008*i",".25-.010*i").replace(",.17,.014,",",.42,.020,").replace("range(6): ftr","range(7): ftr").replace("(i-2.5)*.045,.42,-.90","(i-3)*.11,.62,-.78"))
for i in range(5): t=(i-2)*.22; o=h+np.array([0,.006,.026]); tube(g,[o,o+[.020*sin(t),.020,.040*cos(t)],o+[.050*sin(t),.050,.070*cos(t)]],.0014,4); lathe(P_('skin',(.03,.26,.42)),[(0,-.008),(.007,0),(0,.010)],o+[.050*sin(t),.050,.074*cos(t)],0,7)
item('i21'); cord('gold',(1,1,1)); g=P_('gold'); lathe(g,[(0,.002),(.046,.002),(.048,.010),(.056,.012),(.060,.004),(.056,-.006)],(0,-.010,-.028),0,36,FR); lathe(P_('steel',(1.1,1.1,1.2)),[(.030,.006),(.036,.009),(.042,.006)],(0,-.010,-.028),0,30,FR); lathe(g,[(.016,.006),(.020,.012),(.024,.006)],(.010,-.010,-.020),0,20,FR)
for i in range(24): w=i/24*2*pi; prism(g,box(.047,-.0011,.054,.0011),lambda u,v,d,w=w:(u*cos(w)-v*sin(w),-.010-d,-.028+u*sin(w)+v*cos(w)),.0155,.010,.0006,0)
for w in(.6,2.2,4.0): prism(g,Polygon([(-.012,-.0022),(.043,-.0010),(.046,0),(.043,.0010),(-.012,.0022)]),lambda u,v,d,w=w:(u*cos(w)-v*sin(w),-.010-d,-.028+u*sin(w)+v*cos(w)),.016,.012,.0008,0)
lathe(P_('skin',(.02,.10,.42)),[(0,.022),(.005,.019),(.007,.012)],(0,-.010,-.028),0,12,FR); tube(g,[(.012*cos(w),-.010,.040+.012*sin(w)) for w in np.linspace(0,2*pi,17)],.0030,6)
item('i22'); cord('gold',(1,1,1),.0050); g=P_('gold'); prism(g,Polygon([(.052*cos(i*pi/4+pi/8),.052*sin(i*pi/4+pi/8)) for i in range(8)]),lambda u,v,d:(u,-.010-d,-.026+v),.010,-.006,.003,0); lathe(g,[(.030,.010),(.036,.016),(.042,.010)],(0,-.010,-.026),0,32,FR); e_=P_('skin',(.015,.30,.12)); lathe(e_,[(0,.026),(.015,.023),(.024,.014),(.026,.008)],(0,-.010,-.026),0,8,FR)
for i in range(8): w=i*pi/4+pi/8; lathe(P_('skin',(.62,.01,.03)) if i%2 else P_('skin',(.75,.72,.66)),[(0,.018),(.006,.014),(.007,.008)],(.046*cos(w),-.010,-.026+.046*sin(w)),0,9,FR)
for s in(-1,0,1): tube(g,[(s*.026,-.010,-.076),(s*.028,-.012,-.092)],.0022,5); lathe(P_('skin',(.62,.01,.03)),[(0,-.012),(.006,-.004),(.004,.006),(0,.010)],(s*.028,-.012,-.102),0,8)
# yüzükler: yalnız market resmi için büyük model
for n,(met,mc,gc) in enumerate((('steel',(.8,.8,.82),None),('steel',(1.2,1.2,1.25),(.05,.50,.52)),('gold',(1,1,1),(.02,.42,.16)),('gold',(1,1,1),(.62,.01,.03)),('steel',(1.2,1.2,1.25),(.50,.12,.02)),('gold',(1,1,1),(.03,.10,.55)))):
    item(f'i{13+n if n<4 else 19+n}'); a=P_(met,mc); G=[[((.5+(.07+.05*max(0,sin(w))**3)*cos(b)*.6)*cos(w),(.11+.06*max(0,sin(w))**3)*sin(b),(.5+(.07+.05*max(0,sin(w))**3)*cos(b)*.6)*sin(w)) for b in np.linspace(0,2*pi,13)[:-1]] for w in np.linspace(0,2*pi,49)]; grid(a,G,lambda i,j:(j*.1,i*.1),0,None,closeu=True); grid(a,G,lambda i,j:(j*.1,i*.1),0,None,closeu=True,flip=True)
    if gc: lathe(a,[(.10,.44),(.24,.54),(.25,.62),(.20,.64)],(0,0,0),0,24); q=P_('skin',gc); lathe(q,[(0,.80),(.10,.78),(.19,.70),(.215,.62),(.18,.58)],(0,0,0),0,10 if n==2 else 6 if n==5 else 16); [lathe(a,[(.03,.60),(.026,.70),(0,.72)],(.215*cos(k*pi/2+.78),.215*sin(k*pi/2+.78),0),0,7) for k in range(4)]
    else: lathe(a,[(.10,.46),(.21,.54),(.21,.60),(.17,.61),(.16,.585),(0,.585)],(0,0,0),0,8); [prism(a,box(-.02,-.13,.02,.13),lambda u,v,d,t=t:(u*cos(t)-v*sin(t),u*sin(t)+v*cos(t),.59+d),.02,-.01,.004,0) for t in(.5,-.5)]
M={k:bpy.data.materials.new(k) for k in('skin','leather','steel','gold','wool','fur')}; [setattr(m,'use_nodes',True) for m in M.values()]
from scene_lib import obj
for n,L in IT.items():
    e=bpy.data.objects.new(n,None); bpy.context.collection.objects.link(e); by={}
    for a,k,c in L: by.setdefault(k,[]).append((a,c))
    for k,l in by.items():
        os_=[]
        for a,c in l:
            if not len(a.v): continue
            o=obj(a,'t',[M[k]]); me=o.data; ca=me.color_attributes
            for x in list(ca): ca.remove(x)
            q=ca.new('Color','FLOAT_COLOR','POINT'); q.data.foreach_set('color',np.tile(np.array([*c,1.]),len(me.vertices))); os_.append(o)
        bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in os_]; bpy.context.view_layer.objects.active=os_[0]
        if len(os_)>1: bpy.ops.object.join()
        o=bpy.context.object; o.name=n+'_'+k; o.parent=e
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/game/work/items.blend'); bpy.ops.export_scene.gltf(filepath='work/items.glb',export_format='GLB',export_yup=True,export_vertex_color='NAME',export_vertex_color_name='Color',export_materials='EXPORT'); print('BİTTİ',{n:sum(len(o.data.polygons) for o in bpy.data.objects if o.type=='MESH' and o.name.startswith(n+'_')) for n in IT})
