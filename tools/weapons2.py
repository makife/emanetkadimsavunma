# 7-16. silahlar: hançer, pala, mızrak, nacak, külünk, tırpan, kırbaç, asâ, yay+ok, murassa kılıç
import os
s=open('tools/weapons.py').read(); i=s.index("a=Acc(); L=1.34;"); j=s.index("def ",s.index("tor_=lambda")) if "def " in s[s.index("tor_=lambda"):] else None
exec(s[:i]); from geo import *
rod_=None
exec(next(l for l in s.split('\n') if 'rod_=lambda' in l).split('; ',1)[1].split(';')[0].strip() if 'rod_=lambda' in s else ''); exec(next(l for l in s.split('\n') if l.startswith('tor_=')))
AX3=(np.array([1.,0,0]),np.array([0,0,1.]),np.array([0,1.,0]))
def side(p): x,y,z=p; return np.stack([np.array([0,0,1.]),np.array([1.,0,0]),np.array([0,1.,0])],1)
def gem(a,x,z,y,r=.013): 
    for s in(-1,1): lathe(a,[(0,.0),(r*1.35,0),(r*1.45,.004),(r*1.1,.007),(0,.007)],(x,s*y,z),BR,12,np.stack([[1.,0,0],[0,0,-s],[0,s,0]],1),1,.9); lathe(a,[(0,.0),(r,.004),(r*.8,.010),(0,.013)],(x,s*y,z),BL,8,np.stack([[1.,0,0],[0,0,-s],[0,s,0]],1),1,1.)
def pole(a,z0,z1,r=.022,rings=()):
    rod_(z0,z1,r,GR); [ring(a,z,r*1.5,.018) for z in rings]
# hançer (w6): oluklu, kıvrık
a=Acc(); L=.66; blade(a,L,lambda t:(-.02*sin(pi*t)-.16*t**2.2,0,t*L),lambda t:.088*(1-.25*t),40,.018,.62,tipe=1.3)
for s in(-1,1): prism(a,Polygon([(-.050,-.03),(.050,-.03),(.045,.05),(0,.15),(-.045,.05)]),lambda u,v,d,s=s:(u,s*(d+.007),v),.014,0,.004,BR,tint=.9)
ring(a,-.045,.046,.02); grip(a,-.06,-.26,.030,60); ring(a,-.27,.050,.022); lathe(a,[(0,-.05),(.03,-.045),(.046,-.02),(.046,0),(0,.0)],(0,0,-.28),BR,14); gem(a,0,-.0,.020); done(a,'w6')
# pala (w7): uca doğru genişleyen ağır ağız
a=Acc(); L=1.22; blade(a,L,lambda t:(.03-.07*sin(pi*t)+.06*t**2,0,t*L),lambda t:.095+.115*t**2.2,44,.024,.88,ful=.8,tipe=3.2)
for s in(-1,1): prism(a,Polygon([(-.06,-.04),(.06,-.04),(.06,.07),(.03,.20),(-.03,.12),(-.055,.10)]),lambda u,v,d,s=s:(u,s*(d+.009),v),.020,0,.006,BR,tint=.9)
tube(a,[(.05+.055*sin(pi*q),0,-.03-.28*q) for q in np.linspace(0,1,12)],lambda t:(.011,.016),8,BR,2); ring(a,-.05,.044); grip(a,-.07,-.31,.032,60); lathe(a,[(0,-.05),(.04,-.04),(.05,0),(.03,.03),(0,.035)],(0,0,-.35),BR,14); done(a,'w7')
# mızrak (w8)
a=Acc(); pole(a,-1.15,1.42,.021,(-1.13,-.6,-.1,.45,1.0,1.28,1.40)); lathe(a,[(0,-.16),(.010,-.14),(.026,-.02),(.024,.0),(0,0)],(0,0,-1.15),BL,10)
lathe(a,[(.024,1.40),(.034,1.44),(.022,1.50),(.018,1.54)],(0,0,0),BL,12,tint=.6); out=[(0,1.50),(.035,1.54),(.075,1.63),(.062,1.74),(.030,1.88),(0,2.02)]
for s in(-1,1):
    P=[[(x*q,s*.016*(1-q)*(1-((z-1.5)/.55)**4),z) for x,z in out] for q in(1,.5,0,-.5,-1)]; grid(a,P,lambda i,j:(j*.1,i*.1),BL,[[(abs(q),1-abs(q),.5,1)]*6 for q in(1,.5,0,.5,1)],flip=s>0)
for i in range(26): t=i/26*2*pi; r=.05+.02*(i%3); tube(a,[(.022*cos(t),.022*sin(t),1.40),(r*cos(t),r*sin(t),1.33),(r*.9*cos(t),r*.9*sin(t),1.22-.03*(i%2))],lambda q:(.0055,.0055),4,GR,1)
done(a,'w8')
# nacak (w9): kısa saplı geniş ağızlı balta
def axe(a,cz,R,half,x0,thk,sg=1,n=20):
    P=[];C=[]; 
    out=[(x0+sg*R*cos(q*half),cz+R*1.15*sin(q*half)) for q in np.linspace(-1,1,n+1)]; inn=[(x0+sg*.02,cz+(.05+.02*abs(q))*np.sign(q)*min(1,abs(q)*2)) for q in np.linspace(-1,1,n+1)]
    for b,y,e in((1,-thk,0),(.5,-thk*.8,0),(.16,-thk*.35,.7),(0,0,1),(.16,thk*.35,.7),(.5,thk*.8,0),(1,thk,0)): P.append([(o[0]+(k[0]-o[0])*b,y,o[1]+(k[1]-o[1])*b) for o,k in zip(out,inn)]); C.append([(e,1. if b==.5 else 0,i/n,1) for i in range(n+1)])
    grid(a,P,lambda i,j:(j/n,i*.12),BL,C,flip=sg>0)
    for q in(0,-1): grid(a,[[p[q] for p in P[:4]],[p[q] for p in P[:2:-1]]],lambda i,j:(j*.05,i*.05),BL,None,flip=(q==0)==(sg>0))
a=Acc(); pole(a,-.42,.86,.025,(-.40,-.05,.28,.62)); axe(a,.76,.34,.95,.0,.018); prism(a,Polygon([(-.055,.68),(.05,.67),(.05,.85),(-.055,.84)]),lambda u,v,d:(u,d,v),.030,-.030,.008,BR,tint=.9)
prism(a,Polygon([(-.15,.72),(-.05,.70),(-.05,.82),(-.15,.80)]),lambda u,v,d:(u,d,v),.024,-.024,.008,BL,tint=.4); lathe(a,[(0,.84),(.030,.86),(.022,.92),(0,.96)],(0,0,0),BR,12); grip(a,-.02,-.38,.031,120); lathe(a,[(0,-.03),(.04,-.02),(.04,.01),(0,.03)],(0,0,-.44),BR,12); done(a,'w9')
# külünk (w10): bir yanı çekiç, bir yanı kartal gagası
a=Acc(); pole(a,-.42,1.05,.026,(-.40,-.05,.30,.70,.92)); prism(a,Polygon([(-.06,.90),(.06,.90),(.06,1.06),(-.06,1.06)]),lambda u,v,d:(u,d,v),.046,-.046,.012,BR,tint=.9)
prism(a,Polygon([(-.24,.90),(-.20,.92),(-.05,.94),(-.05,1.02),(-.20,1.04),(-.24,1.06)]),lambda u,v,d:(u,d,v),.052,-.052,.012,BL,tint=.4)
P=[[(.05+.34*t,.034*(1-t)**.8*cos(v),.98-.02*0+(.05*(1-t)**.7+.002)*sin(v)+.05*sin(t*2.)-.17*t**2.2) for v in np.linspace(0,2*pi,11)[:-1]] for t in np.linspace(0,1,14)]; grid(a,P,lambda i,j:(j*.05,i*.05),BL,[[(t,.0,.5,1)]*10 for t in np.linspace(0,1,14)],closeu=True,flip=True)
lathe(a,[(0,1.05),(.034,1.07),(.028,1.13),(.012,1.24),(0,1.32)],(0,0,0),BL,8,tint=.8); grip(a,-.02,-.38,.032,120); lathe(a,[(0,-.03),(.045,-.02),(.045,.01),(0,.03)],(0,0,-.44),BR,12); done(a,'w10')
# tırpan (w11): sap ekseninde başlayıp öne kıvrılan uzun ağız
a=Acc(); pole(a,-.95,1.35,.023,(-.93,-.4,.1,.6,1.05,1.30)); L=1.
sp=lambda t:(.06+1.02*sin(t*1.45)*.92,0,1.40+.42*sin(t*2.3)-.36*t**2); blade(a,1.2,sp,lambda t:.130*(1-.45*t),46,.016,.55,ful=.6,tipe=1.25); prism(a,Polygon([(-.06,1.28),(.10,1.31),(.12,1.47),(.02,1.50),(-.06,1.42)]),lambda u,v,d:(u,d,v),.030,-.030,.008,BR,tint=.9)
lathe(a,[(0,-.10),(.030,-.05),(.026,0),(0,0)],(0,0,-.95),BR,10); done(a,'w11')
# kırbaç (w12): örgü saplı; kordonu oyunda fizikle sallanır
a=Acc(); grip(a,.10,-.34,.028,150); ring(a,.10,.040); ring(a,-.12,.036,.016); tube(a,[(0,0,.10),(0,0,.20),(0,0,.32)],lambda t:(.024-.010*t,.024-.010*t),8,GR,2); lathe(a,[(0,-.04),(.040,-.03),(.046,0),(.026,.03),(0,.03)],(0,0,-.36),BR,14); done(a,'w12')
a=Acc(); tube(a,[(0,0,z) for z in np.linspace(-.062,.062,5)],lambda t:(.030+.006*sin(pi*t),.030+.006*sin(pi*t)),7,GR,4); done(a,'w12link')
a=Acc(); lathe(a,[(0,-.12),(.05,-.09),(.07,-.02),(.06,.05),(.02,.20),(0,.34)],(0,0,0),BL,6,tint=.9); lathe(a,[(.065,-.05),(.085,-.03),(.085,.0),(.065,.02)],(0,0,0),BR,10,tint=.9); done(a,'w12ball')
# asâ (w13): hilal içinde parlayan küre
a=Acc(); pole(a,-1.05,1.25,.022,(-1.02,-.5,.0,.5,.95)); 
for k in range(2): tube(a,[(.030*cos(q*14+k*pi),.030*sin(q*14+k*pi),.60+.62*q) for q in np.linspace(0,1,50)],lambda t:(.007,.007),5,BR,1)
P=[]; n=30
for v in range(8):
    b=v/8*2*pi; P.append([((.20+(.034*sin(pi*min(1,max(0,q)))**.8+.003)*cos(b))*cos(-pi/2+(q-.5)*2*2.45),(.024*sin(pi*q)**.8+.002)*sin(b),1.50+(.20+(.034*sin(pi*q)**.8+.003)*cos(b))*sin(-pi/2+(q-.5)*2*2.45)) for q in np.linspace(0,1,n+1)])
grid(a,P,lambda i,j:(j*.05,i*.03),BR,None,closev=True) if 'closev' in grid.__code__.co_varnames else grid(a,P+[P[0]],lambda i,j:(j*.05,i*.03),BR,None)
lathe(a,[(.105*sin(t),-.105*cos(t)) for t in np.linspace(0,pi,11)],(0,0,1.52),BL,14,tint=1.); lathe(a,[(0,-.0),(.032,-.0),(.05,.06),(.03,.10),(0,.10)],(0,0,1.22),BR,12,tint=.9); lathe(a,[(0,-.10),(.030,-.05),(.026,0),(0,0)],(0,0,-1.05),BR,10); done(a,'w13')
# yay (w14): kompozit Osmanlı yayı, kiriş
a=Acc(); B=lambda q:((lambda s:(.02+.20*math.sin(min(1,s*1.18)*pi*.86)-.19*max(0,s-.80)/.2,0,-.165+np.sign(q)*(.70*s-.0*s)))(abs(q)))
tube(a,[B(q) for q in np.linspace(-1,1,61)],lambda t:(lambda s:(.012+.012*math.exp(-(s/.12)**2)+.004*(s>.8),.030-.014*s+.004*math.exp(-(s/.10)**2)))(abs(2*t-1)),9,GR,2)
for q in(-.86,-.55,-.18,.18,.55,.86): p=B(q); lathe(a,[(.018,-.012),(.030,-.008),(.030,.008),(.018,.012)],p,BR,10,tint=.9)
e0,e1=B(-1),B(1); tube(a,[e0,(e0[0]-.0,0,(e0[2]+e1[2])/2),e1],lambda t:(.0035,.0035),4,BL,1); done(a,'w14')
a=Acc(); tube(a,[(0,0,-.40),(0,0,0),(0,0,.40)],lambda t:(.007,.007),6,GR,2); lathe(a,[(0,.38),(.012,.39),(.024,.41),(0,.52)],(0,0,0),BL,4,tint=.9)
for i in range(3): t=i/3*2*pi; P=[[(r*cos(t),r*sin(t),z) for z in(-.40,-.36,-.26,-.22)] for r in(.005,.04)]; grid(a,P,lambda i,j:(j*.1,i*.1),BR,None); grid(a,P,lambda i,j:(j*.1,i*.1),BR,None,flip=True)
done(a,'w14link'); a=Acc(); lathe(a,[(0,-.01),(.01,0),(0,.01)],(0,0,0),BL,6); done(a,'w14ball')
# murassa kılıç (w15)
a=Acc(); L=1.46; blade(a,L,lambda t:(-.02*sin(pi*t)-.09*t**2.4,0,t*L),lambda t:.118*(1-.18*t),46,.019,.86,tipe=1.7)
for s in(-1,1): prism(a,Polygon([(-.056,-.04),(.056,-.04),(.050,.16),(.022,.34),(0,.48),(-.022,.34),(-.050,.16)]),lambda u,v,d,s=s:(u,s*(d+.009),v),.018,0,.005,BR,tint=1.)
tube(a,[(x,0,-.045+.06*(abs(x)/.20)**2) for x in np.linspace(-.20,.20,21)],lambda t:(.020+.010*math.exp(-((t-.5)/.15)**2),.022+.012*math.exp(-((t-.5)/.15)**2)),12,BR,2)
for s in(-1,1): lathe(a,[(0,-.03),(.03,-.02),(.036,.0),(.026,.022),(0,.034)],(s*.205,0,.018),BR,14,tint=1.)
for z in(.02,.10,.18,.26): gem(a,0,z,.026,.014-.002*(z>.2))
gem(a,0,-.045,.034,.019); grip(a,-.07,-.30,.030,80); ring(a,-.185,.038,.014); lathe(a,[(0,-.06),(.03,-.055),(.052,-.02),(.052,.012),(.028,.036),(0,.04)],(0,0,-.345),BR,18,tint=1.); gem(a,0,-.35,.050,.016); done(a,'w15')
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('work/weapons2.blend')); bpy.ops.export_scene.gltf(filepath='work/weapons2.glb',export_format='GLB',export_yup=True,export_vertex_color='NAME',export_vertex_color_name='Color',export_materials='EXPORT')
s=open('tools/weapons.py').read(); t=s[s.index("S=bpy.context.scene"):].replace("i*.6-1.5","i*.55-3.8").replace("-5,.7","-9,.4").replace("shots/w.png","shots/w2.png").replace("resolution_x=900","resolution_x=1500").replace("c.lens=42","c.lens=40"); exec(t)
