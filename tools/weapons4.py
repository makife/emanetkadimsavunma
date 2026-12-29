# 27-32. silahlar: harbe, el topu, şimşek kılıcı, saltanat gürzü, fatih kılıcı, ejder asâsı
from shapely.geometry import Point
exec(open('tools/wkit.py').read()); _w3=open('tools/weapons3.py').read(); exec(_w3[_w3.index('def pom('):_w3.index('# şeşper')])
# harbe (w26): hilal kanatlı, enli namlulu saray harbesi
a=Acc(); pole(a,-1.05,1.10,.024,(-1.03,-.50,.0,.50,.88,1.06)); lathe(a,[(0,-.13),(.028,-.02),(.026,0),(0,0)],(0,0,-1.05),BL,10); lathe(a,[(.026,1.02),(.044,1.08),(.050,1.13),(.034,1.20),(.022,1.24)],(0,0,0),BR,16,tint=.9)
o=[(0,1.18),(.055,1.26),(.085,1.40),(.060,1.62),(.030,1.80),(0,1.98)]
for q in(-1,1): grid(a,[[(x*k,q*.020*(1-abs(k))*(1-(z-1.18)/.95),z) for x,z in o] for k in(1,.55,.12,0,-.12,-.55,-1)],lambda i,j:(j*.12,i*.05),BL,[[(abs(k),1-abs(k),.5,1)]*6 for k in(1,.55,.12,0,.12,.55,1)],flip=q>0)
for s in(-1,1): prism(a,Polygon([(s*.02,1.20),(s*.10,1.14),(s*.20,1.17),(s*.275,1.30),(s*.285,1.47),(s*.235,1.34),(s*.16,1.27),(s*.09,1.27),(s*.03,1.31)][::s]),lambda u,v,d:(u,d,v),.009,-.009,.006,BL,tint=.8); gem(a,s*.075,1.205,.012,.012)
for i in range(16):
    t=i/16*2*pi; tube(a,[(.026*cos(t),.026*sin(t),1.03),(.050*cos(t),.050*sin(t),.98),(.040*cos(t+.2),.040*sin(t+.2),.87)],lambda q:(.006,.004),4,GR,1)
grip(a,.10,-.35,.028,80); done(a,'w26')
# el topu (w27): kısa, kalın, ejder ağızlı tunç top
a=Acc(); lathe(a,[(0,-.16),(.050,-.15),(.070,-.10),(.072,.10),(.060,.40),(.056,.62),(.075,.70),(.092,.78),(.090,.84),(.058,.84),(.050,.60),(.050,.40),(0,.40)],(.02,0,0),BR,20,tint=.75)
for z in(-.08,.04,.22,.40,.58): lathe(a,[(.066,-.014),(.084,-.008),(.084,.008),(.066,.014)],(.02,0,z),BL,18,tint=.5)
prism(a,Polygon([(-.040,-.20),(.040,-.20),(.036,.52),(-.036,.52)]),lambda u,v,d:(d-.055,u,v),.030,-.030,.012,GR); prism(a,Polygon([(-.036,-.62),(.036,-.62),(.040,-.30),(.038,-.16),(-.038,-.16),(-.040,-.30)]),lambda u,v,d:(d-.060-.11*max(0,min(1,(-.16-v)/.46)),u,v),.036,-.052,.014,GR); prism(a,Polygon([(-.040,-.65),(.040,-.65),(.040,-.61),(-.040,-.61)]),lambda u,v,d:(d-.172,u,v),.042,-.058,.006,BR,tint=.9)
for s in(-1,1): tube(a,[(.075,s*.045,.72),(.115,s*.060,.68),(.140,s*.075,.60)],lambda t:(.014*(1-t)+.002,)*2,7,BR,2); lathe(a,[(0,.012),(.010,.006),(.012,-.004)],(.085,s*.040,.78),BL,8)
tube(a,[(.085,0,-.06),(.120,0,-.09),(.135,0,-.05)],lambda t:(.010,.010),6,BL,2); tube(a,[(-.09,0,-.12),(-.135,0,-.16),(-.130,0,-.24),(-.10,0,-.27)],lambda t:(.007,.010),6,BR,2); ring(a,.12,.098); done(a,'w27')
# şimşek kılıcı (w28): kırıklı ağız, iki yanında çatal kıvılcım dişleri
a=Acc(); L=1.46; zz=lambda t:.030*(1-abs(((t*3.2)%1)*2-1)*2)*min(1,t*5)*(1-t*.5)
for q in(-1,1): grid(a,[[(zz(t)+k*.058*(1-.35*t)*(1 if t<.86 else (1-(t-.86)/.14)**.8),q*.012*(1-abs(k))*(1-t*.6),t*L) for t in np.linspace(0,1,49)] for k in(1,.5,0,-.5,-1)],lambda i,j:(j*.03,i*.1),BL,[[(abs(k),1-abs(k),.5,1)]*49 for k in(1,.5,0,.5,1)],flip=q>0)
for z,s,l in((.30,1,.16),(.55,-1,.15),(.80,1,.13),(1.03,-1,.11)):
    x=zz(z/L); 
    for q in(-1,1): grid(a,[[(x+s*(.03+l*.55*t),q*.008*(1-abs(k))*(1-t),z+l*t*1.1+k*.030*(1-t)) for t in np.linspace(0,1,5)] for k in(1,0,-1)],lambda i,j:(j*.05,i*.05),BL,[[(abs(k),1-abs(k),.5,1)]*5 for k in(1,0,1)],flip=(q>0)==(s>0))
for s in(-1,1): tube(a,[(s*(.02+.18*q),0,-.03+.05*sin(q*pi*1.5)) for q in np.linspace(0,1,12)],lambda t:(.022-.012*t,.022-.012*t),9,BR,2); prism(a,Polygon([(-.05,-.06),(.05,-.06),(.055,.05),(.0,.20),(-.055,.05)]),lambda u,v,d,s=s:(u,s*(d+.009),v),.018,0,.005,BR,tint=1.)
gem(a,0,.01,.027,.024); ring(a,-.06,.044); grip(a,-.075,-.33,.031,80); pom(a,-.375,.055); done(a,'w28')
# saltanat gürzü (w29): iri, dikenli, altın kakmalı küre
a=Acc(); pole(a,-.58,.72,.032,(-.56,-.05,.30,.62)); lathe(a,[(0,.62),(.05,.63),(.13,.69),(.185,.80),(.205,.92),(.185,1.04),(.13,1.15),(.05,1.21),(0,1.21)],(0,0,0),BL,28,tint=.45)
for z,r in((.72,.158),(.92,.212),(1.12,.158)): lathe(a,[(r-.02,-.016),(r+.006,-.012),(r+.006,.012),(r-.02,.016)],(0,0,z),BR,28,tint=.95)
for z,n,ph in((.82,8,0.),(1.02,8,.39)):
    for i in range(n):
        t=i/n*2*pi+ph; r=.185; d=np.array([cos(t),sin(t),(z-.92)*2.2]); d/=np.linalg.norm(d); x=np.array([-sin(t),cos(t),0]); lathe(a,[(.036,-.02),(.034,.012),(.020,.050),(0,.115)],(r*cos(t),r*sin(t),z),BR if i%2 else BL,8,np.stack([x,np.cross(d,x),d],1),1,.9)
lathe(a,[(.05,1.19),(.062,1.22),(.030,1.28),(.040,1.31),(0,1.44)],(0,0,0),BR,14); grip(a,-.02,-.36,.038,120); pom(a,-.60,.06); done(a,'w29')
# fatih kılıcı (w30): uzun, hafif kavisli, altın kakmalı, çift ejder balçak
a=Acc(); L=1.56; cv=lambda t:-.20*t**2.1; blade(a,L,lambda t:(cv(t),0,t*L),lambda t:.118*(1-.18*t+.10*np.exp(-((t-.80)/.10)**2)),64,.021,.90,ful=.55,tipe=1.5)
for s in(-1,1):
    for k in range(9): t=.05+k*.055; z=t*L; prism(a,affinity.rotate(box(-.012,-.028,.012,.028),20*(-1)**k),lambda u,v,d,s=s,z=z,t=t:(cv(t)+u-.006,s*(d+.0105),z+v),.004,0,.002,BR,tint=1.)
    P=[(s*(.02+.165*q),0,-.035-.045*sin(q*pi)+.10*q**3) for q in np.linspace(0,1,14)]; tube(a,P,lambda t:(.024-.008*t,.022-.006*t),10,BR,2); e=P[-1]; lathe(a,[(0,-.03),(.022,-.018),(.026,.004),(.014,.030),(0,.040)],e,BR,10); tube(a,[(e[0],0,e[2]+.02),(e[0]+s*.028,0,e[2]+.045),(e[0]+s*.026,0,e[2]+.080)],lambda t:(.009*(1-t)+.002,)*2,6,BR,2); [gem(a,e[0]+s*.004,e[2]+.004,q*.021,.007) for q in(1,)]
    prism(a,Polygon([(-.06,-.08),(.06,-.08),(.066,.06),(.030,.12),(0,.22),(-.030,.12),(-.066,.06)]),lambda u,v,d,s=s:(u,s*(d+.010),v),.020,0,.006,BR,tint=1.)
gem(a,0,.00,.030,.026); gem(a,0,.10,.026,.012); ring(a,-.09,.046); grip(a,-.105,-.36,.032,70); lathe(a,[(0,-.09),(.030,-.085),(.058,-.050),(.054,-.010),(.030,.03),(0,.03)],(-.012,0,-.385),BR,18); gem(a,-.012,-.44,.045,.014); done(a,'w30')
# ejder asâsı (w31): gövdesine ejder dolanmış, ağzında alev taşı
a=Acc(); pole(a,-1.10,1.28,.026,(-1.08,-.60,.0,.55)); lathe(a,[(0,-.10),(.030,-.02),(.028,0),(0,0)],(0,0,-1.10),BR,10)
G=[(.052*cos(q*22+.6)*(1-.25*q),.052*sin(q*22+.6)*(1-.25*q),.35+.98*q) for q in np.linspace(0,1,80)]; tube(a,G,lambda t:(.006+.022*min(1,t*2.5),)*2,9,BR,2)
for i in range(10,78,3): p=np.array(G[i]); r=np.array([p[0],p[1],0]); r/=np.linalg.norm(r); lathe(a,[(.010,-.006),(.008,.010),(0,.034)],p+r*.018,BL,5,np.stack([np.cross(r,[0,0,1.]),np.array([0,0,1.]),r],1),1,.9)
h=np.array(G[-1]); N_=[h,h+[0.02,0,.07],(.045,0,1.50),(.10,0,1.545),(.17,0,1.535)]; tube(a,N_,lambda t:(.028+.018*sin(pi*min(1,t*1.1)),.028+.014*sin(pi*min(1,t*1.1))),10,BR,2)
for s in(-1,1): tube(a,[(.075,s*.026,1.575),(.03,s*.045,1.63),(-.05,s*.055,1.67)],lambda t:(.012*(1-t)+.002,)*2,6,BL,2); gem(a,.115,1.572,s*.034,.010)
tube(a,[(.07,0,1.49),(.13,0,1.470),(.185,0,1.478)],lambda t:(.018*(1-.5*t),.024*(1-.4*t)),8,BR,2); lathe(a,[(0,-.052),(.030,-.034),(.045,0),(.030,.034),(0,.052)],(.225,0,1.51),BL,8,tint=1.); grip(a,.05,-.40,.031,110); done(a,'w31')
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('work/weapons4.blend')); bpy.ops.export_scene.gltf(filepath='work/weapons4.glb',export_format='GLB',export_yup=True,export_vertex_color='NAME',export_vertex_color_name='Color',export_materials='EXPORT')
s=open('tools/weapons.py').read(); t=s[s.index("S=bpy.context.scene"):].replace("i*.6-1.5","i*.72-1.9").replace("shots/w.png","shots/w4.png").replace("resolution_x=900","resolution_x=1300"); exec(t)
