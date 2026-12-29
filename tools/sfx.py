# Usturlap ses efektleri. Kaynaklar CC0 kayıtlar (Kenney, OpenGameArt, Freesound) + sentez; insan efor sesleri Freedoom (BSD)
import sys; sys.path.insert(0,'tools'); from snd_kit import *
O={}
def out(n,x,L,ch=None): O[n]=(level(tail(x),L),ch)
v=lambda a,b:a+(b-a)*R.random(); ch=lambda *a:a[R.integers(len(a))]; cut=lambda x,d,o=.05:fade(x[...,:int(d*SR)],.0005,o)
IM=lambda k,i:S(f'impact{k}_{i%5:03d}')
# ---------------- savuruşlar: gövde + hava yırtılması + maden parıltısı
def swing(d,f,body,sharp,seed):
    p=d*.46; a=sweep(d,[(0,f*.45),(p,f*1.7),(d,f*.55)],[(0,.75),(p,.42),(d,.8)],[(0,0),(p*.55,.18),(p,1),(p+d*.12,.55),(d,0)],seed); b=sweep(d,[(0,120),(p,260),(d,110)],.6,[(0,0),(p,1),(d,0)],seed+1); c=sweep(d,[(0,3500),(p,7800),(d,3200)],.35,[(0,0),(p*.8,.1),(p,1),(p+d*.07,.2),(d,0)],seed+2); return a+b*body+c*sharp
for i in range(5): out(f'sw_kilic{i}',mix((swing(v(.34,.40),v(900,1200),.55,.40,i*9),0,0),(cut(hp(AP(rate(S('drawKnife%d'%(i%3+1)),v(1.15,1.4)),.06),2600),.26,.12),-15,.09),(hp(rate(S(ch('whoosh-2','whoosh-5')),v(.6,.8)),300),-7,.07)),-19)
for i in range(4): out(f'sw_hafif{i}',mix((swing(v(.20,.25),v(1700,2200),.2,.7,100+i*9),0,0),(rate(S(ch('whoosh-2','whoosh-5')),v(1,1.25)),-8,.03)),-21)
for i in range(4): out(f'sw_agir{i}',mix((swing(v(.50,.60),v(380,520),1.5,.12,200+i*9),0,0),(cut(lp(rate(S('whoosh-4'),v(.8,.95)),1800),.65,.3),-7,.0),(lp(rate(S('cloth%d'%(i%4+1)),.8),2500),-16,.02)),-18)
for i in range(4): out(f'sw_uzun{i}',mix((swing(v(.44,.52),v(620,820),1.0,.28,300+i*9),0,0),(cut(rate(S('whoosh-4'),v(1.0,1.2)),.55,.25),-9,.0)),-18)
for i in range(3): out(f'sw_sap{i}',mix((sweep(.26,[(0,500),(.09,2600),(.26,700)],.5,[(0,0),(.08,1),(.13,.35),(.26,0)],400+i),0,0),(rate(S('whoosh-5'),v(.9,1.1)),-6,.03),(hp(rate(S('drawKnife2'),1.5),3000)[:int(.2*SR)],-18,.04)),-19)
for i in range(3): out(f'sw_don{i}',mix((swing(.62,v(700,850),1.1,.35,500+i*9),0,0),(swing(.40,1200,.3,.4,540+i*9),-5,.20),(cut(rate(S('whoosh-4'),.85),.75,.3),-8,0)),-17)
for i in range(3): out(f'kirbac{i}',mix((sweep(.34,[(0,300),(.25,1800),(.34,5000)],.55,[(0,0),(.24,.7),(.27,.1),(.34,0)],600+i),-4,0),(cut(rate(S('whip-1'),v(.92,1.06)),.6),0,.13),(crack(.02,3000),1,.255),(boom(320,90,.10),-7,.255)),-17)
for i in range(4): out(f'zincir{i}',mix((cut(rate(S('chain-%d'%(i+1)),v(.9,1.05)),.55,.2),0,0),(lp(rate(S('chain-%d'%((i+1)%4+1)),.8),3000)[:int(.4*SR)],-6,.06)),-22)
for i in range(3): out(f'parilti{i}',mix((modes([v(2900,3300),v(4300,4700),v(5900,6400),v(7900,8300)],1.1,1.0),-3,0),(hp(cut(rate(S('drawKnife%d'%(i+1)),1.2),.5,.3),2500),-2,0)),-25)
for i in range(3): out(f'alevsav{i}',mix((sweep(.60,[(0,180),(.2,700),(.6,220)],.95,[(0,0),(.14,1),(.3,.5),(.6,0)],700+i),0,0),(cut(rate(S('thrusterFire_00%d'%i),1.1),.5,.3),-7,.03),(hp(cut(S('campfire-2'),.5,.2),1500),-8,.05)),-19)
for i in range(3): out(f'buzsav{i}',mix((sweep(.45,[(0,2500),(.16,6500),(.45,3000)],.4,[(0,0),(.14,1),(.45,0)],720+i),-5,0),(modes([v(3100,3500),v(4700,5100),v(6900,7300)],.8,.6),-9,.10),(hp(rate(S('ice-%d'%(i+1)),1.3),1800)[:int(.5*SR)],-9,.08)),-23)
# ---------------- darbeler: temas çıtırtısı + madde + gövde + alt bas
for i in range(6): out(f'v_kesik{i}',mix((crack(.014,2800),-2,0),(IM('Metal_heavy',i),-3,0),(AP(rate(S('knifeSlice' if i%2 else 'knifeSlice2'),v(.85,1)))[:int(.22*SR)],-5,.0),(IM('Punch_heavy',i),-1,.002),(rate(IM('Glass_medium',i),v(.8,.95)),-8,.008),(boom(170,52,.20),-2,0)),-14)
for i in range(6): out(f'v_ezik{i}',mix((crack(.012,1800),-5,0),(rate(IM('Punch_heavy',i),v(.7,.8)),0,0),(rate(IM('Soft_heavy',i),.8),-2,.003),(rate(IM('Mining',i),v(.7,.85)),-4,.006),(rate(S('ground_slam-%d'%(i%5+1)),.9),-4,.0),(boom(130,38,.34),1,0)),-13)
for i in range(4): out(f'v_demir{i}',mix((crack(.016,3000),0,0),(rate(S('clang-%d'%(i%3+1)),v(.8,1.0))[:int(1.1*SR)],-4,0),(IM('Metal_heavy',i),0,0),(rate(IM('Plate_heavy',i),.75),-3,.002),(modes([v(700,800),v(1650,1800),v(2700,2900),v(4100,4400)],1.0,.9),-12,0),(boom(150,55,.2),-3,0)),-14)
for i in range(3): out(f'v_kritik{i}',mix((crack(.02,2000),2,0),(cut(AP(rate(S('knifeSlice2'),.7)),.35,.2),-2,0),(boom(220,34,.5,5,2.5),2,0),(hp(rate(S('clang-4'),v(1.1,1.3)),900),-5,0),(verb(IM('Bell_heavy',i)[:int(.8*SR)],1.2,.5),-13,.01)),-12,2)
for i in range(6): # kristal yaratık dağılışı
    g=[(rate(IM('Glass_heavy',i+q),v(.65,1.1)),v(-9,-3),v(0,.10),v(-.7,.7)) for q in range(3)]+[(rate(IM('Mining',i+q),v(.7,1.2)),v(-10,-4),v(.02,.22),v(-.8,.8)) for q in range(4)]+[(rate(S('glass_00%d'%(q%6+1)),v(.8,1.2)),v(-16,-10),v(.10,.40),v(-1,1)) for q in range(5)]
    out(f'oldur{i}',verb(mix((boom(150,40,.42,5,2),0,0),(rate(S('explosionCrunch_00%d'%(i%5)),v(.85,1.05)),-6,0),(rate(S('ice-%d'%(i%4+1)),v(.75,.95)),-7,.02),*g,dur=1.1),.9,.16),-13,2)
out('devol',verb(mix((boom(120,24,2.0,4,3),3,0),(boom(70,30,1.4,4,2),0,.34),(rate(S('explosionCrunch_002'),.55),0,0),(rate(S('lowFrequency_explosion_000'),.8),0,.02),(rate(S('firework-4'),.6),-5,.0),(rate(S('roar-2'),.62),-5,.02),(rd(P+'vsco/VSCO 1 Percussion/varMetal/Gong/gong_hit_ff.wav'),-7,.05),*[(rate(IM('Glass_heavy',q),v(.45,.9)),v(-10,-4),.05+v(0,.7),v(-1,1)) for q in range(9)],*[(rate(IM('Mining',q),v(.4,.8)),v(-9,-3),.1+q*.09,v(-1,1)) for q in range(14)],dur=3.6),2.6,.35),-9,2)
# ---------------- emanete gelen darbe, dev gelişi, düşman
for i in range(3): out(f'emanet{i}',verb(mix((boom(90,28,1.0,4,3),2,0),(rate(IM('Bell_heavy',i),.45),-4,0),(rate(IM('Plate_heavy',i),.5),0,0),(rate(S('explosionCrunch_00%d'%i),.7),-3,0),(rate(IM('Glass_heavy',i+1),.7),-8,.03)),1.8,.35),-12,2)
out('devgel',verb(mix((boom(60,26,2.2,3,3),1,.02),(rate(S('roar-1'),.58),0,.10),(rate(S('roar-3'),.45),-3,.25),(lp(rate(S('zombie-1'),.42),900),-3,.1),(rd(P+'vsco/VSCO 1 Percussion/varMetal/Gong/gong_hit_f.wav'),-9,0),(rate(S('ground_slam-1'),.6),0,0),(rate(S('ground_slam-2'),.6),-2,.9),dur=3.8),2.8,.4),-10,2)
for i,(n,r) in enumerate([('zombie-3',.72),('zombie-4',.62),('zombie-5',.70),('roar-4',.66),('roar-5',.8),('zombie-2',.75)]): out(f'hirla{i}',verb(mix((lp(rate(S(n),r),4200),0,0),(rate(S(n),r*.5),-7,.0),(sweep(.9,[(0,500),(.3,1800),(.9,500)],.4,[(0,0),(.3,1),(.9,0)],800+i),-16,0)),1.3,.30),-20)
for i in range(3): out(f'dogus{i}',verb(mix((sweep(.9,[(0,200),(.7,2600),(.9,900)],.45,[(0,0),(.68,1),(.75,.2),(.9,0)],820+i),-3,0),(rate(IM('Glass_light',i),.6),-6,.68),(modes([v(400,460),v(615,650),v(930,990)],1.0,.8),-10,.66),(boom(90,45,.35),-3,.68)),1.4,.4),-22)
# ---------------- patlama ve taş
for i in range(4): out(f'tas{i}',mix((rate(IM('Mining',i),v(.75,1)),0,0),(rate(IM('Plank_medium',i),.7),-7,.0),(rate(IM('Generic_light',i),.8),-6,v(.03,.08)),(rate(IM('Mining',i+2),1.2),-9,v(.08,.16)),(boom(140,60,.12),-6,0)),-18)
for i in range(5): out(f'kirinti{i}',mix(*[(rate(IM(ch('Mining','Generic_light'),q+i),v(1.0,1.7)),v(-10,-2),v(0,.22)) for q in range(4)]),-25)
for i in range(3): out(f'parca{i}',mix(*[(rate(IM(ch('Mining','Generic_light','Glass_light'),q+i),v(.8,1.6)),-2-q*1.1,.05*q+v(0,.06),v(-1,1)) for q in range(12)],dur=1.0),-21,2)
for i in range(3): out(f'patla{i}',verb(mix((crack(.03,1500),1,0),(boom(140,30,.9,5,3),2,0),(rate(S('explosionCrunch_00%d'%(i+1)),.75),0,0),(rate(S('lowFrequency_explosion_00%d'%(i%2)),1.0),-3,0),*[(rate(IM('Mining',q),v(.6,1)),v(-13,-7),.12+q*.05,v(-1,1)) for q in range(8)],dur=1.9),1.5,.28),-10,2)
# ---------------- süper güçler
def riser(d,a,b,w,seed,ev=2.2): t=np.linspace(0,1,40); return sweep(d,[(q*d,a*(b/a)**q) for q in t],w,[(q*d,q**ev) for q in t],seed,2)
HV=[73.42,110,146.83,220]
def tonal(d,fs,ev=2,det=.004): t=np.arange(int(d*SR))/SR; x=sum(sg.sawtooth(2*np.pi*np.cumsum(f*(1+k*det)*(1+.06*(t/d)**2))/SR) for f in fs for k in(-1,0,1)); return x/np.abs(x).max()*(t/d)**ev
C=.667 # etki anına kadar
rev=lambda n,r,d:(lambda x:np.concatenate([np.zeros(max(0,int(d*SR)-len(x))),x[-int(d*SR):]]))(rate(S(n),r)[:int(d*SR)][::-1])
GH=P+'vsco/VSCO 1 Percussion/'; CY=lambda n:rd(P+'vsco/Percussion/'+n+'.wav'); CY=lambda n:(lambda x:x/np.abs(x).max())(rd(P+'vsco/Percussion/'+n+'.wav')); cyr=lambda d:(lambda x:x[::-1]*np.linspace(0,1,len(x))**1.6)(CY('susCymb1-hit_fff_rr1')[:int(d*SR)])
out('sok_dol',fade(mix((riser(C,120,1800,.6,900),-3,0),(lp(tonal(C,[36.7,55,73.4]),700),-3,0),(cyr(C),-8,0),(rev('explosionCrunch_000',.8,C),-4,0),(modes([587,880,1174.7,1760],C,1.0)*np.linspace(.2,1,int(C*SR)),-14,0)),.001,.004),-14,2)
out('alev_dol',fade(mix((riser(C,150,1100,1.0,910),0,0),(cut(rate(S('gate-1') if 0 else S('campfire-1')[int(2*SR):],.9),C)*np.linspace(.1,1,int(C*SR)),-3,0),(rev('thrusterFire_001',.8,C),-2,0),(lp(tonal(C,[73.4,110]),500),-6,0)),.001,.004),-14,2)
out('yildirim_dol',fade(mix((riser(C,700,5200,.5,920),-5,0),(cut(hp(S('electric-1'),500),C)*np.linspace(.15,1,int(C*SR)),-1,0),(lp(tonal(C,[110,164.8,220],2.5),2600),-7,0),(cyr(C),-6,0),(lp(rate(S('thunder-1')[int(1.2*SR):],.7),300)[:int(C*SR)]*np.linspace(.2,1,int(C*SR)),0,0)),.001,.004),-14,2)
out('ayaz_dol',fade(mix((riser(C,1800,8500,.4,930),-5,0),(modes([1174.7,1760,2349,3520,4699],C,3.0)*np.linspace(.1,1,int(C*SR))**1.6,-6,0),(rev('ice-2',.8,C),-3,0),(cyr(C),-5,0),(lp(tonal(C,[73.4,146.8]),400),-8,0)),.001,.004),-15,2)
out('sok',verb(mix((crack(.03,1200),3,0),(boom(150,22,2.0,4,3.5),4,0),(boom(60,28,1.6,3.5,3),0,.22),(rate(S('explosionCrunch_002'),.62),0,0),(rate(S('lowFrequency_explosion_001'),.85),-1,0),(rate(S('ground_slam-1'),.6),0,0),(rate(S('impactPlate_heavy_002'),.45),-4,0),(sweep(1.3,[(0,1800),(.35,500),(1.3,110)],.9,[(0,0),(.03,1),(.4,.4),(1.3,0)],940,2),-3,.02),(verb(modes([587.3,880,1174.7,1760,2349],1.8,1.6),2,.6),-15,.03),*[(rate(IM('Mining',q),v(.45,1)),v(-11,-5),.15+q*.06+v(0,.05),v(-1,1)) for q in range(16)],dur=2.9),2.4,.32),-8,2)
out('alev',verb(mix((crack(.03,900),-2,0),(boom(120,32,1.1,4.5,3),2,0),(sweep(1.7,[(0,260),(.12,1500),(.6,700),(1.7,160)],1.1,[(0,0),(.05,1),(.35,.75),(1.0,.3),(1.7,0)],950,2),1,0),(rate(S('thrusterFire_003'),.7)[:int(1.4*SR)],-4,.02),(rate(S('explosionCrunch_004'),.7),-4,0),(rate(S('firework-2')[:int(2*SR)],.8),-10,.05),(hp(S('campfire-1')[int(4*SR):int(5.8*SR)],700),-5,.15),(lp(rate(S('roar-3'),.6),700),-9,0),dur=2.2),1.8,.28),-9,2)
def zap(d,seed): # sivri elektrik çıtırtısı
    r=np.random.default_rng(seed); n=int(d*SR); x=np.zeros(n); t=0
    while t<d: i=int(t*SR); m=min(n-i,int(.012*SR)); x[i:i+m]+=r.standard_normal(m)*np.exp(-np.arange(m)/(.0025*SR))*r.random()**.5*(1-t/d); t+=r.exponential(.011)
    return hp(x/np.abs(x).max(),900)
out('yildirim',verb(mix((crack(.05,1500),5,0),(crack(.03,3000),2,.055),(zap(.55,3),0,.0),(boom(170,26,1.7,4.5,3),3,.01),(S('thunder-1'),1,.0),(rate(S('explosionCrunch_003'),.8),-2,0),(rate(S('firework-1'),.75),-6,.0),(lp(rate(S('thunder-1'),.55),420),0,.15),(cut(S('electric-1')[int(1*SR):],.7,.4),-7,.05),dur=3.6),2.6,.3),-8,2)
for i in range(4): out(f'carpma{i}',verb(mix((crack(.03,2200),3,0),(zap(.35,20+i),0,0),(boom(190,40,.6,5,2.5),1,0),(rate(S('explosionCrunch_00%d'%i),1.1),-3,0),(rate(S('thunder-1')[:int(1.2*SR)],v(1.0,1.25)),-3,0),dur=1.3),1.5,.28),-11,2)
out('ayaz',verb(mix((crack(.03,3500),1,0),(boom(120,30,1.0,5,2.5),1,0),(rate(S('ice-1'),.6),-1,0),(rate(S('ice-2'),.75),-3,.06),(sweep(1.8,[(0,2400),(.2,7000),(1.8,2500)],.5,[(0,0),(.04,1),(.5,.4),(1.8,0)],960,2),-4,0),*[(modes([f,f*1.51,f*2.27],.9,.7),-15-q*.4,.04+q*.055,v(-.9,.9)) for q,f in enumerate([1174,1480,1760,2217,2349,2960,3520,4435,4699,5920])],*[(rate(IM('Glass_heavy',q),v(.6,1.3)),v(-12,-6),q*.045+v(0,.04),v(-1,1)) for q in range(12)],dur=2.6),2.6,.4,7500),-10,2)
out('ayaz_kir',verb(mix((boom(140,45,.4),-2,0),*[(rate(IM('Glass_heavy',q),v(.7,1.4)),v(-8,-2),v(0,.30),v(-1,1)) for q in range(10)],(rate(S('ice-3'),.8),0,0),(rate(S('ice-4'),.8),-2,.08),dur=1.4),1.6,.3,7000),-12,2)
for i in range(2): out(f'hilal{i}',verb(mix((sweep(1.0,[(0,500),(.15,3200),(1.0,900)],.5,[(0,0),(.12,1),(.5,.35),(1.0,0)],970+i,2),0,0),(boom(200,60,.4),-4,.05),(modes([880,1318.5,1760,2637],1.2,1.0),-10,.05),(hp(rate(S('clang-1'),1.3),2000)[:int(.8*SR)],-12,.03)),1.6,.3),-14,2)
for i in range(3): out(f'kure{i}',verb(mix((sweep(.45,[(0,400),(.12,2200),(.45,900)],.5,[(0,0),(.08,1),(.45,0)],980+i),-3,0),(modes([v(580,600),879,1170,1760],.9,.7),-6,.02),(cut(rate(S('magic-%d'%(i+1)),.85),.8,.3),-6,0),(boom(160,70,.2),-5,.02)),1.2,.25),-18)
for i in range(3): out(f'kurevur{i}',verb(mix((crack(.015,2500),-3,0),(boom(180,45,.4),0,0),(rate(S('forceField_00%d'%i),1.2)[:int(.5*SR)],-7,0),(modes([v(700,760),1100,1730,2450],.8,.5),-7,0),(rate(IM('Glass_medium',i),.8),-6,0)),1.2,.25),-15)
# ---------------- menzilli silahlar
for i in range(3): out(f'yayger{i}',fade(mix((cut(rate(S('creak%d'%(i+1)),v(1.5,1.8)),.30,.05)*np.linspace(.3,1,min(int(.3*SR),len(cut(rate(S('creak%d'%(i+1)),1.5),.30))))[:len(cut(rate(S('creak%d'%(i+1)),v(1.5,1.8)),.30))][-1] if 0 else cut(rate(S('creak%d'%(i+1)),1.6+.1*i),.30,.05),-3,0),(cut(rate(S('handleSmallLeather'),1.1),.28),-3,0),(sweep(.30,[(0,350),(.3,1300)],.45,[(0,.1),(.25,1),(.3,0)],990+i),-12,0)),.002,.02),-21)
def pluck(f,d,seed): # Karplus-Strong kiriş
    r=np.random.default_rng(seed); N=int(SR/f); b=r.standard_normal(N); n=int(d*SR); x=np.zeros(n); x[:N]=b; a=np.zeros(N+2); a[0]=1; a[N]=-.489; a[N+1]=-.489; return (lambda y:y/np.abs(y).max())(sg.lfilter([1],a,np.concatenate([b,np.zeros(n-N)])))
for i in range(3): out(f'yaysal{i}',mix((crack(.008,2500),-3,0),(lp(pluck(v(92,104),.35,i),2600)*np.exp(-np.arange(int(.35*SR))/(.07*SR)),0,0),(IM('Wood_medium',i),-6,0),(rate(S('arrow-1')[:int(.5*SR)],1.05),-2,.0),(sweep(.38,[(0,3800),(.38,1100)],.4,[(0,0),(.02,1),(.15,.4),(.38,0)],1000+i),-6,.01),(boom(170,70,.12),-3,0)),-16)
for i in range(4): out(f'oksap{i}',mix((crack(.008,2000),-2,0),(rate(IM('Wood_heavy',i),v(.9,1.1)),0,0),(IM('Punch_medium',i),-4,0),(lp(pluck(v(150,190),.3,30+i),2200),-13,.005),(boom(160,70,.1),-4,0)),-17)
out('tatar',mix((crack(.01,2000),0,0),(IM('Wood_heavy',1),0,0),(IM('Metal_medium',1),-5,0),(lp(pluck(70,.4,40),2400)*np.exp(-np.arange(int(.4*SR))/(.08*SR)),0,0),(rate(S('arrow-1')[:int(.5*SR)],.9),-3,0),(boom(150,50,.2),0,0)),-14)
kr=rd(P+'vsco/Percussion/Ratchet1-Slow_v1_rr1_Sum.wav'); kr=kr/np.abs(kr).max(); out('kur',mix((cut(rate(kr,1.1),.55,.05),0,0),(cut(rate(S('creak1'),1.3),.5),-8,0),(S('lever-1'),-3,.52)),-20)
for i in range(2): out(f'tufek{i}',verb(mix((crack(.006,3000),2,0),(crack(.05,1200),4,.018),(boom(210,34,.8,5,4),4,.018),(rate(S('gunshot-%d'%(i+1))[:int(2.2*SR)],.85),1,.015),(rate(S('explosionCrunch_00%d'%(i+1)),.9),-2,.018),(sweep(.7,[(0,1500),(.7,300)],.9,[(0,0),(.02,1),(.7,0)],1010+i,2),-7,.03),dur=2.2),2.2,.35),-8,2)
out('tufekdol',mix((S('reload-1'),0,0),(S('metalLatch'),-4,.35),(S('metalClick'),-2,.75)),-22)
# ---------------- hareket
ST={'tas':('concrete',1.0,0),'cim':('grass',1.0,0),'kar':('snow',1.0,0),'hali':('carpet',.9,0),'kum':('snow',1.25,1)}
for k,(m,r,s) in ST.items():
    for i in range(5):
        x=rate(S(f'footstep_{m}_00{i}'),r*v(.93,1.05)); L=[(x,0,0),(boom(95,55,.09),-9 if k!='tas' else -6,0),(rate(IM('Soft_medium',i),.9),-9,0)]
        if k=='tas': L+=[(rate(S('footstep0%d'%i),.95),-3,.0),(hp(crack(.012,2200),2200),-9,0)]
        if k=='cim': L+=[(rate(S('leaves-%d'%(i+1)),1.1)[:int(.2*SR)],-13,.01)]
        if s: L=[(lp(x,3500),0,0)]+L[1:]
        out(f'ad_{k}{i}',mix(*L),-23)
for i in range(4): out(f'ad_su{i}',mix((cut(rate(S('splash-%d'%(i+1)),v(1.2,1.4)),.5,.2),0,0),(cut(rate(S('water_flow-%d'%(i%3+1)),1.2),.35,.2),-10,0),(boom(110,60,.1),-9,0)),-20)
for i in range(5): out(f'teç{i}'.replace('ç','c'),mix((S('cloth%d'%(i%4+1))[:int(.28*SR)],-2,0),(rate(S(['clothBelt','beltHandle1','beltHandle2','clothBelt2','handleSmallLeather2'][i]),1.1)[:int(.25*SR)],-3,.02),(hp(rate(S('chain-2'),1.5),2500)[:int(.2*SR)],-15,.03)),-29)
for i in range(3): out(f'zipla{i}',mix((sweep(.34,[(0,260),(.12,900),(.34,350)],.7,[(0,0),(.09,1),(.34,0)],1020+i),-2,0),(S('cloth%d'%(i+1))[:int(.35*SR)],0,0),(rate(S('footstep_concrete_00%d'%i),.9),-3,0),(boom(100,60,.1),-7,0)),-21)
for i in range(3): out(f'in{i}',mix((rate(IM('Soft_heavy',i),.8),0,0),(rate(S('footstep_concrete_00%d'%(i+1)),.8),0,.0),(rate(S('footstep_concrete_00%d'%i),.85),-3,.035),(S('cloth%d'%(i+1))[:int(.3*SR)],-7,.02),(boom(110,42,.24),1,0)),-17)
out('inagir',verb(mix((boom(120,30,.7,5,3),2,0),(rate(S('ground_slam-1'),.75),0,0),(rate(S('ground_slam-4'),.7),-2,.01),(rate(IM('Mining',2),.6),-3,.02),(rate(IM('Mining',3),.8),-6,.09)),1.2,.2),-12)
for i in range(3): out(f'suya{i}',mix((rate(S('splash-%d'%(i+1)),.85)[:int(1.1*SR)],0,0),(boom(130,45,.25),-3,0),(cut(S('bubbles-%d'%(i+1)),.6,.3),-14,.15)),-16)
# ---------------- kayma: taşta madeni sürtünme ve kıvılcım, yumuşakta çakıl/kar savrulması
print({k:round(len(S(k))/SR,2) for k in('scratch_001','scratch_002','scratch_003','scratch_004','scratch_005')})
for i in range(3):
    d=.62; grit=sweep(d,[(0,1500),(.12,2600),(d,900)],.8,[(0,0),(.03,1),(.35,.55),(d,0)],1100+i); r=np.random.default_rng(i); m=np.clip(np.interp(np.arange(len(grit)),np.arange(0,len(grit),180),r.random(len(range(0,len(grit),180)))),0,1); grit=grit*(.35+.9*m**2)
    met=hp(cut(np.tile(rate(S('scratch_00%d'%(i+1)),.75),4),.5,.25),1500); out(f'kay_tas{i}',mix((grit,0,0),(met,-9,.03),(cut(AP(rate(S('drawKnife%d'%(i+1)),.8),.05),.45,.3),-11,.04),(rate(S('footstep_concrete_00%d'%i),.8),-3,0),(lp(sweep(d,[(0,260),(d,110)],.7,[(0,0),(.04,1),(d,0)],1110+i),700),-3,0),(boom(110,45,.2),-3,0),(rate(IM('Soft_heavy',i),.8),-6,.42)),-15)
    sand=sweep(d,[(0,900),(.10,2000),(d,500)],1.1,[(0,0),(.05,1),(.3,.6),(d,0)],1120+i); out(f'kay_kum{i}',mix((sand*(.5+.7*m),0,0),(cut(rate(S('footstep_snow_00%d'%i),.55),.4,.2),-3,0),(cut(rate(S('footstep_grass_00%d'%i),.6),.4,.2),-5,.06),(boom(100,45,.2),-4,0),(rate(IM('Soft_heavy',i),.8),-6,.42)),-16)
# ---------------- insan sesi: gerçek efor ve nefes kayıtları
J=S('dsjump'); PN=cut(S('dsplpain'),.36,.08); OU=cut(S('dsouch')[int(.08*SR):],.30,.08); B1=cut(S('breath-1'),.38,.1); B2=S('breath-2'); G1=cut(S('gasp-1'),.38,.1); G2=cut(S('gasp-2'),.42,.1)
wm=lambda x,b=3:peak(peak(hp(x,85),220,b,.8),3000,2,.8)
M=[(J,.88,B2,-9),(PN,.93,B1,-11),(OU,.92,B2,-10),(J,.97,B1,-8),(PN,1.02,B2,-9),(OU,1.0,G1,-13),(B1,.85,J,-10)]
for i,(a,r,b,g) in enumerate(M): out(f'e_vur{i}',wm(sat(mix((rate(a,r),0,0),(rate(b,.95),g,.01)),1.6)),-20)
for i,(a,r,b,g) in enumerate([(PN,.80,J,-6),(cut(S('dspldeth'),.5,.2),.92,PN,-4),(cut(S('dspdiehi'),.45,.2),.85,J,-4)]): out(f'e_guc{i}',wm(sat(mix((rate(a,r),0,0),(rate(b,r),g,.01),(rate(B1,.8),-9,0)),2.2),4),-17)
for i,(a,r) in enumerate([(J,.95),(J,1.04),(B2,.9)]): out(f'e_zipla{i}',wm(mix((rate(a,r),0,0),(rate(B2,1.0),-9,.0))),-22)
for i,(a,r,b) in enumerate([(J,1.26,B2),(G2,1.0,B1),(PN,1.34,B2),(OU,1.30,G1),(J,1.36,G1)]): out(f'k_vur{i}',peak(hp(mix((rate(a,r),0,0),(rate(b,1.2),-8,.01)),150),3200,3,.8),-21)
for i,(a,r) in enumerate([(PN,1.22),(cut(S('dspdiehi'),.5,.2),1.25)]): out(f'k_guc{i}',peak(hp(sat(mix((rate(a,r),0,0),(rate(G2,1.05),-5,0)),1.5),150),3200,3,.8),-18)
for i,(a,r) in enumerate([(J,1.3),(G1,1.15)]): out(f'k_zipla{i}',hp(rate(a,r),150),-23)
# ---------------- arayüz ve ödül
out('tik',mix((rate(S('impactWood_light_001'),1.1),0,0),(modes([1320,2640],.12,.08),-14,0),(boom(180,90,.05),-8,0)),-27)
out('ac',verb(mix((cut(S('bookFlip2'),.4,.15),0,0),(S('cloth2')[:int(.3*SR)],-8,0),(IM('Wood_light',2),-10,.05)),.8,.2),-25)
out('yok',mix((IM('Plate_light',1),-3,0),(rate(IM('Plate_light',2),.8),-1,.10),(boom(130,70,.15),-2,.0),(boom(100,60,.18),-2,.10)),-20)
for i in range(4): out(f'akce{i}',mix((rate(S('handleCoins' if i%2 else 'handleCoins2'),v(1,1.15))[:int(.35*SR)],0,0),(modes([v(3000,3400),v(5200,5600),v(7600,8000)],.5,.35),-9,.01)),-23)
out('kese',verb(mix((S('handleCoins'),0,0),(S('handleCoins2'),-2,.12),(rate(S('coins-pour') if 'coins-pour' in IDX else S('107-coins-pour'),1.0)[:int(1.3*SR)],-4,.05),(modes([1174.7,1760,2349,3520],1.4,1.2),-11,.05)),1.2,.25),-18,2)
AN=CY('Anvil_Hit1_v3_Sum'); out('satin',verb(mix((S('handleCoins'),0,0),(S('chipsX') if 0 else S('metalLatch'),-4,.18),*[(modes([f,2*f,3*f],1.3,1.1),-13,.20+q*.07,(-.4,.0,.4)[q]) for q,f in enumerate([587.3,740,880])],(boom(110,55,.3),-4,.2)),1.6,.35),-17,2)
out('gelistir',verb(mix((AN[:int(1.6*SR)],-2,0),(rate(AN,1.06)[:int(1.4*SR)],-3,.24),(IM('Metal_heavy',2),-4,0),(IM('Metal_heavy',3),-4,.24),(riser(.55,1500,7000,.4,1040),-12,.0),*[(modes([f,2*f],1.6,1.3),-13,.5+q*.06,(-.5,0,.5)[q]) for q,f in enumerate([880,1174.7,1480])]),1.8,.35),-16,2)
out('kusan',mix((S('drawKnife1'),0,0),(S('beltHandle1'),-3,.05),(S('metalLatch'),-4,.18),(boom(120,60,.15),-6,.18)),-20)
out('kalp',mix((boom(62,40,.22,5,2),0,0),(boom(54,36,.24,5,2),-3,.26),(lp(S('heartbeat-1')[:int(.8*SR)],260),-3,0)),-17)
import wave,shutil; D='work/sfx/'; shutil.rmtree(D,ignore_errors=True); os.makedirs(D)
def save(n,x):
    x=np.atleast_2d(x); w=wave.open(D+n+'.wav','wb'); w.setnchannels(len(x)); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x.T,-1,1)*32767).astype('<i2').tobytes()); w.close()
bad=0
for n,(x,c) in O.items():
    y=x if c==2 and x.ndim>1 else (x.mean(0) if x.ndim>1 else x); p=np.abs(y).max()
    if not np.isfinite(y).all() or p<.01: print('BOZUK',n,p); bad+=1
    save(n,y)
print(len(O),'ses',round(sum(x.shape[-1] for x,_ in O.values())/SR,1),'sn, bozuk',bad)
