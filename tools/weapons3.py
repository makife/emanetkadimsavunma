# 17-26. silahlar: şeşper, gaddare, kama, yaba, balyoz, cirit, tatar yayı, tüfek, alev kılıcı, ayaz baltası
from shapely.geometry import Point
exec(open('tools/wkit.py').read())
def pom(a,z,r=.045): lathe(a,[(0,-.05),(r*.8,-.04),(r,0),(r*.7,.03),(0,.035)],(0,0,z),BR,14)
def ycyl(a,x,y,z,r,h,m,n=14): lathe(a,[(0,-h),(r,-h),(r,h),(0,h)],(x,y,z),m,n,np.stack([[1.,0,0],[0,0,-1.],[0,1.,0]],1),1,.6)
# şeşper (w16): altı dilimli topuz
a=Acc(); pole(a,-.38,.70,.022,(-.36,-.05,.30,.60)); lathe(a,[(0,.62),(.045,.64),(.05,.95),(.03,1.0),(0,1.0)],(0,0,0),BL,14,tint=.5); lathe(a,[(.03,.98),(.045,1.02),(.02,1.08),(0,1.16)],(0,0,0),BR,12)
for i in range(6): t=i/6*2*pi; prism(a,Polygon([(.03,.62),(.09,.66),(.165,.80),(.135,.90),(.05,.99),(.03,.99)]),lambda u,v,d,t=t:(u*cos(t)-d*sin(t),u*sin(t)+d*cos(t),v),.014,-.014,.008,BL,tint=.8)
grip(a,-.02,-.34,.030,110); pom(a,-.40); done(a,'w16')
# gaddare (w17): düz sırtlı, enli
a=Acc(); L=1.36; blade(a,L,lambda t:(.02*t,0,t*L),lambda t:.150*(1-.05*t),44,.024,.92,ful=1.,tipe=3.6)
for z in(.18,.34,.50): prism(a,affinity.translate(Point(0,0).buffer(.022),0,z),lambda u,v,d:(u,d,v),.019,-.019,.003,BR,tint=1.)
tube(a,[(x,0,-.03-.03*(abs(x)/.17)) for x in np.linspace(-.17,.17,15)],lambda t:(.018,.024),10,BR,2); ring(a,-.055,.044); grip(a,-.07,-.36,.032,70); pom(a,-.41,.052); gem(a,0,-.03,.024,.014); done(a,'w17')
# kama (w18): iki ağızlı, oluklu Kafkas kaması
a=Acc(); L=.80; blade(a,L,lambda t:(0,0,t*L),lambda t:.105*(1-.12*t-.45*max(0,t-.62)**1.3/.38**1.3*.8),40,.018,.99,ful=.4,tipe=1.05)
for s in(-1,1): prism(a,Polygon([(-.058,-.05),(.058,-.05),(.052,.02),(-.052,.02)]),lambda u,v,d,s=s:(u,s*(d+.008),v),.020,0,.005,BR,tint=.9)
grip(a,-.05,-.20,.026,60); lathe(a,[(0,-.09),(.030,-.085),(.050,-.05),(.046,-.02),(.028,0),(0,0)],(0,0,-.20),BR,16); gem(a,0,-.015,.028,.013); [ycyl(a,0,0,z,.014,.034,BR,10) for z in(-.10,-.16)]; done(a,'w18')
# yaba (w19): üç dişli
a=Acc(); pole(a,-1.10,1.18,.022,(-1.08,-.55,-.05,.45,.95,1.15)); lathe(a,[(0,-.14),(.026,-.02),(.024,0),(0,0)],(0,0,-1.10),BL,10); lathe(a,[(.024,1.14),(.040,1.2),(.030,1.27),(.02,1.30)],(0,0,0),BR,14,tint=.9)
for s in(-1,0,1):
    P=[(0,0,1.20),(0,0,1.40),(0,0,1.62),(0,0,1.80)] if s==0 else [(0,0,1.22),(s*.13,0,1.27),(s*.185,0,1.38),(s*.17,0,1.55),(s*.16,0,1.70)]
    tube(a,P,lambda t:(.020-.004*t,.016),8,BL,2); e=P[-1]; o=[(0,e[2]-.02),(.050,e[2]+.03),(.026,e[2]+.14),(0,e[2]+.26)]
    for q in(-1,1): Pp=[[(e[0]+x*k,q*.014*(1-abs(k))*(1-(z-e[2])/.3),z) for x,z in o] for k in(1,.5,0,-.5,-1)]; grid(a,Pp,lambda i,j:(j*.1,i*.1),BL,[[(abs(k),1-abs(k),.5,1)]*4 for k in(1,.5,0,.5,1)],flip=q>0)
done(a,'w19')
# balyoz (w20): koca örs başlı
a=Acc(); pole(a,-.80,1.02,.030,(-.78,-.35,.10,.55,.80)); 
for s in(-1,1): prism(a,Polygon([(0,.82),(s*.10,.80),(s*.30,.76),(s*.33,.80),(s*.33,1.12),(s*.30,1.16),(s*.10,1.12),(0,1.10)][::s]),lambda u,v,d:(u,d,v),.125,-.125,.030,BL,tint=.45); prism(a,Polygon([(s*.18,.77),(s*.23,.76),(s*.23,1.16),(s*.18,1.15)][::s]),lambda u,v,d:(u,d,v),.140,-.140,.010,BR,tint=.9)
prism(a,Polygon([(-.07,.78),(.07,.78),(.07,1.15),(-.07,1.15)]),lambda u,v,d:(u,d,v),.135,-.135,.012,BR,tint=.8); lathe(a,[(0,1.12),(.05,1.14),(.035,1.20),(0,1.26)],(0,0,0),BR,12); grip(a,-.02,-.36,.036,110); pom(a,-.82,.05); done(a,'w20')
# cirit (w21)
a=Acc(); pole(a,-.62,.92,.017,(-.60,-.12,.12,.60,.88)); lathe(a,[(.018,.90),(.028,.94),(.030,1.0),(.016,1.16),(0,1.26)],(0,0,0),BL,8,tint=.9); lathe(a,[(0,-.10),(.018,-.02),(.018,0),(0,0)],(0,0,-.62),BR,10); grip(a,.10,-.10,.022,60)
for i in range(3): t=i/3*2*pi; P=[[(r*cos(t),r*sin(t),z) for z in(-.60,-.54,-.38,-.32)] for r in(.012,.065)]; [grid(a,P,lambda i,j:(j*.1,i*.1),GR,None,flip=f) for f in(False,True)]
done(a,'w21')
# tatar yayı (w22): kundaklı kurmalı yay; namlu +z yönünde
a=Acc(); prism(a,Polygon([(-.030,-.42),(.030,-.42),(.034,.0),(.028,.62),(-.028,.62),(-.034,.0)]),lambda u,v,d:(d,u,v),.030,-.040,.012,GR); prism(a,Polygon([(-.036,-.62),(.036,-.62),(.030,-.40),(-.030,-.40)]),lambda u,v,d:(d-.03,u,v),.035,-.075,.014,GR)
for s in(-1,1): tube(a,[(.004,s*(.02+.46*q),.58+.05*sin(q*pi*.6)-.20*q**2) for q in np.linspace(0,1,14)],lambda t:(.015-.006*t,.024-.010*t),8,BL,2); tube(a,[(.010,s*.47,.43),(.034,0,.08)],lambda t:(.0045,.0045),4,GR,1)
for z in(.10,.35,.58): lathe(a,[(.036,-.012),(.046,-.008),(.046,.008),(.036,.012)],(-.003,0,z),BR,10,tint=.9)
tube(a,[(-.045,0,-.05),(-.10,0,-.08),(-.10,0,-.16),(-.05,0,-.19)],lambda t:(.007,.009),6,BR,2); tube(a,[(-.03,-.05,.62),(-.05,-.05,.72),(-.05,.05,.72),(-.03,.05,.62)],lambda t:(.008,.008),6,BL,2); lathe(a,[(0,.08),(.007,.08),(.007,.60),(.016,.62),(0,.74)],(.040,0,0),BL,6,tint=.9); done(a,'w22')
# çakmaklı tüfek (w23)
a=Acc(); lathe(a,[(.0,-.10),(.027,-.10),(.024,.5),(.019,1.32),(.026,1.34),(.026,1.40),(.012,1.40),(.012,1.30)],(.022,0,0),BL,12,tint=.5); prism(a,Polygon([(-.026,-.16),(.026,-.16),(.024,.95),(-.024,.95)]),lambda u,v,d:(d-.020,u,v),.024,-.022,.010,GR)
prism(a,Polygon([(-.030,-.66),(.030,-.66),(.026,-.30),(.024,-.14),(-.024,-.14),(-.026,-.30)]),lambda u,v,d:(d-.030-.10*max(0,min(1,(-.14-v)/.52)),u,v),.030,-.050,.012,GR); prism(a,Polygon([(-.034,-.69),(.034,-.69),(.034,-.655),(-.034,-.655)]),lambda u,v,d:(d-.13,u,v),.036,-.056,.006,BR,tint=.9)
for z in(.05,.30,.55,.80,.94): lathe(a,[(.034,-.010),(.042,-.006),(.042,.006),(.034,.010)],(.004,0,z),BR,12,tint=.9)
prism(a,Polygon([(-.05,-.13),(.03,-.12),(.03,.07),(-.02,.09),(-.05,.02)]),lambda u,v,d:(u,-.026+d,v),.0,-.014,.004,BR,tint=.7); tube(a,[(.02,-.040,-.10),(.06,-.042,-.09),(.085,-.042,-.05),(.075,-.040,-.02)],lambda t:(.008,.009),6,BL,2); tube(a,[(.035,-.040,.02),(.065,-.040,.03)],lambda t:(.007,.012),6,BL,2); tube(a,[(-.045,0,-.10),(-.085,0,-.13),(-.085,0,-.20),(-.06,0,-.24)],lambda t:(.006,.009),6,BR,2); done(a,'w23')
# alev kılıcı (w24): dalgalı ağız
a=Acc(); L=1.44; blade(a,L,lambda t:(.030*sin(t*pi*6)*(1-.5*t)*min(1,t*6),0,t*L),lambda t:.115*(1-.22*t),72,.020,.94,tipe=1.4)
for s in(-1,1): tube(a,[(s*(.03+.17*q),0,-.02+.12*q**2+.03*sin(q*9)) for q in np.linspace(0,1,12)],lambda t:(.020-.013*t,.020-.012*t),9,BR,2); prism(a,Polygon([(-.05,-.05),(.05,-.05),(.06,.06),(.02,.13),(0,.24),(-.02,.13),(-.06,.06)]),lambda u,v,d,s=s:(u,s*(d+.009),v),.018,0,.005,BR,tint=1.)
gem(a,0,.02,.026,.020); ring(a,-.055,.042); grip(a,-.07,-.32,.031,80); pom(a,-.36,.05); done(a,'w24')
# ayaz baltası (w25): çift ağızlı, kristal
a=Acc(); pole(a,-.75,1.20,.024,(-.73,-.30,.15,.60,.82)); axe(a,1.0,.36,.92,.0,.020); axe(a,1.0,.36,.92,.0,.020,-1); prism(a,Polygon([(-.07,.88),(.07,.88),(.07,1.12),(-.07,1.12)]),lambda u,v,d:(u,d,v),.040,-.040,.010,BR,tint=.9); gem(a,0,1.0,.040,.030)
for i,(x,z,h,t) in enumerate(((0,1.12,.26,0),(.05,1.10,.16,.5),(-.05,1.10,.17,-.5),(.03,.86,.12,2.5),(-.03,.86,.12,-2.5))): d=np.array([sin(t),0,cos(t)]); lathe(a,[(.022,0),(.028,h*.3),(.02,h*.7),(0,h)],(x,0,z),BL,6,np.stack([[cos(t),0,-sin(t)],[0,1.,0],d],1),1,1.)
grip(a,-.02,-.40,.031,110); pom(a,-.77,.045); done(a,'w25')
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('work/weapons3.blend')); bpy.ops.export_scene.gltf(filepath='work/weapons3.glb',export_format='GLB',export_yup=True,export_vertex_color='NAME',export_vertex_color_name='Color',export_materials='EXPORT')
s=open('tools/weapons.py').read(); t=s[s.index("S=bpy.context.scene"):].replace("i*.6-1.5","i*.62-2.8").replace("-5,.7","-8,.4").replace("shots/w.png","shots/w3.png").replace("resolution_x=900","resolution_x=1500").replace("c.lens=42","c.lens=42"); exec(t)
