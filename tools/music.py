# Usturlap müziği: Hicaz, 100 vuruş, 16 ölçü; üç katman aynı anda döner (keşif, savaş, dev). Enstrümanlar VSCO 2 CE (CC0). Ortam sesleri de burada.
import sys,re; sys.path.insert(0,'tools'); from snd_kit import *; from scipy.ndimage import gaussian_filter1d
V=P+'vsco/'; N={c:i for i,c in enumerate(['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'])}; BPM=100; B=60/BPM; LEN=64*B; NS=int(LEN*SR); O={}
_b={}
def bank(d,pat=''):
    if (d,pat) not in _b:
        L=[]
        for f in sorted(glob.glob(V+d+'/*.wav')):
            m=re.search(r'_([A-G]#?)(\d)_',f)
            if m and re.search(pat,f): L.append((N[m[1]]+12*(int(m[2])+(1 if 'Harp' in d else 2)),f))
        _b[d,pat]=L
    return _b[d,pat]
_n={}
def note(d,m,dur,pat='',att=.02,rel=.25,rr=0):
    k=(d,m,dur,pat,att,rel,rr)
    if k in _n: return _n[k]
    L=bank(d,pat); b=min(abs(q-m) for q,_ in L); C=[f for q,f in L if abs(q-m)==b]; q,f=next((q,f) for q,f in L if f==C[rr%len(C)]); x=rd(f,2); p=np.abs(x).max(); i=int(np.argmax(np.abs(x).max(0)>p*.02)); x=x[:,i:]/p; r=2**((m-q)/12); x=np.array([rate(c,r) for c in x]); n=int((dur+rel)*SR)
    if x.shape[1]<n: # uzun nota: iç bölümü yumuşak geçişle uzat
        a=int(.30*x.shape[1]); b2=int(.80*x.shape[1]); s=x[:,a:b2]; F=min(int(.25*SR),s.shape[1]//3); y=x[:,:b2].copy(); w=np.sqrt(np.linspace(0,1,F))
        while y.shape[1]<n: z=np.zeros((2,y.shape[1]+s.shape[1]-F)); z[:,:y.shape[1]]=y; z[:,y.shape[1]-F:y.shape[1]]*=w[::-1]; t=s.copy(); t[:,:F]*=w; z[:,y.shape[1]-F:]+=t; y=z
        x=y
    x=x[:,:n].copy(); a=max(1,int(att*SR)); x[:,:a]*=np.linspace(0,1,a); e=min(int(rel*SR),x.shape[1]); x[:,-e:]*=np.cos(np.linspace(0,np.pi/2,e))**2; _n[k]=x; return x
class Trk:
    def __init__(s,n=NS,loop=True): s.n=n; s.loop=loop; s.x=np.zeros((2,n if loop else n+int(6*SR)))
    def add(s,x,beat,g=0,pan=0,hum=.006):
        x=np.atleast_2d(x); x=np.repeat(x,2,0) if len(x)==1 else x; i=int((beat*B+R.normal(0,hum))*SR); a=(pan+1)*np.pi/4; x=x*np.array([[np.cos(a)],[np.sin(a)]])*1.414*db(g)
        if s.loop: idx=(i+np.arange(x.shape[1]))%s.n; np.add.at(s.x,(slice(None),idx),x)
        else: i=max(i,0); m=min(x.shape[1],s.x.shape[1]-i); s.x[:,i:i+m]+=x[:,:m]
    def room(s,T,w,damp=5000):
        h=ir(T,damp,.02,11)
        if s.loop: y=np.array([np.fft.irfft(np.fft.rfft(s.x[c])*np.fft.rfft(np.pad(h[c],(0,max(0,s.n-h.shape[1])))[:s.n]),s.n) for c in(0,1)])
        else: y=np.array([sg.fftconvolve(s.x[c],h[c])[:s.x.shape[1]] for c in(0,1)])
        s.x=s.x+y*w; return s.x
CE,CB,VN='Strings/Cello Section/','Strings/Solo Contrabass/','Strings/Violin Section/'; VA='Strings/Viola Section/'; OB='Woodwinds/Oboe/Vib'; FL='Woodwinds/Flute/susvib'; HN='Brass/F Horn/sus'; TB='Brass/Tenor Trombone/sus'; TU='Brass/Tuba/sus'
raw=lambda f,r=1.,d=None:(lambda x:fade(np.array([rate(c,r) for c in x/np.abs(x).max()])[:,:int(d*SR) if d else None],.0005,.15))(rd(V+f+'.wav',2)); G='VSCO 1 Percussion/drums/other/ethnic/giant/'
KOS=[raw(G+f'mallet/EthnicLargeMallet_hit_ff_{i}',.72,2.4) for i in(1,2)]; BD=[raw(f'Percussion/BDrumNewhit_v7_rr{i}_Sum',.85,2.2) for i in(1,2)]; DV=[raw(G+f'sticks/EthnicLargeSticks_hit_{k}_1',1.0,.9) for k in('f','fff')]; TEK=[raw(G+f'EthnicLargeStick_rimshot_{i}',1.15,.5) for i in(1,2,3)]; HD=[raw(G+f'hand/EthnicLargeHand_hit_{k}',1.1,.8) for k in('f_1','f_2','mp_1','mp_2')]
def kos(t,b,g=0): t.add(KOS[int(b*3)%2],b,g); t.add(BD[int(b*5)%2],b,g-3); t.add(boom(58,34,.9,5,2),b,g-7)
q=.0 # ton: hicazın koması
S_={'D':0,'Eb':1.15,'F#':3.78,'G':5,'A':7,'Bb':8,'C':10}
P_=lambda n,o:62+12*(o-4)+S_[n]
MEL=[('A',4,3),('Bb',4,.5),('A',4,.5),('G',4,1),('F#',4,1),('Eb',4,1),('D',4,1),('F#',4,1.5),('G',4,.5),('A',4,2),('A',4,3),(None,0,1),('D',5,2),('C',5,1),('Bb',4,1),('A',4,1),('Bb',4,.5),('A',4,.5),('G',4,1),('F#',4,1),('Eb',4,1),('F#',4,1),('G',4,1),('F#',4,.5),('Eb',4,.5),('D',4,3),(None,0,1)]
AN2=[(None,0,2),('D',5,1),('Eb',5,1),('F#',5,2),('Eb',5,1),('D',5,1),('C',5,1),('Bb',4,1),('A',4,2),(None,0,4),('G',4,1),('A',4,1),('Bb',4,2),('A',4,1),('G',4,.5),('F#',4,.5),('G',4,2),('F#',4,1),('Eb',4,1),('D',4,1),('Eb',4,.5),('D',4,.5),('D',4,4)]
def line(t,L,b,d,g,pan,tr=0,att=.05,rel=.35):
    for n,o,l in L:
        if n: x=note(d,P_(n,o)+tr,l*B*1.02,'_v3' if 'Oboe' in d else '',att,rel); t.add(x,b,g+(1.5 if l>=2 else 0),pan,.004); 
        if n and l==.5 and 'Oboe' in d: t.add(note(d,P_(n,o)+tr+1,.07,'_v3',.01,.05),b-.09,g-5,pan,0)
        b+=l
# ---- keşif: dem, arp, obua, flüt
a=Trk()
for bar in range(0,16,2):
    r={0:38,1:38,2:38,3:43,4:38,5:36,6:39.15,7:38}[bar//2]
    a.add(note(CE+'susvib',r,8*B,'_v1',.9,1.4),bar*4,-7,-.15); a.add(note(CB+'SusNV',r-12,8*B,'',1.0,1.5),bar*4,-8,.1); a.add(note(VA+'susvib',50+7 if r==38 else r+19,8*B,'_v1',1.4,1.6),bar*4,-14,.3); a.add(note(VN+'susVib',62 if bar%4 else 69,8*B,'_v1',1.6,1.6),bar*4,-17,-.35)
HA=['D','A','D','F#','A','G','F#','Eb']; HO=[3,3,4,4,4,4,4,4]
for bar in(2,3,6,7,8,9,12,13,15):
    for k in range(8 if bar%2 else 4): a.add(note('Strings/Harp',P_(HA[k],HO[k]),1.6,'',.001,.8),bar*4+k*.5+(0 if bar%2 else 2),-13-k*.4,.35)
line(a,MEL,0,OB,-6,-.12); line(a,AN2,32,FL,-7,.18)
for b in(0,16,32,48): kos(a,b,-15); a.add(TEK[0],b+2.5,-27,.3)
for b in(30,62): a.add(raw('Percussion/susCymb1-cresc-Median_v1',1,3.2),b-1.5,-24,.2)
O['muzik_kesif']=a.room(2.8,.42)
# ---- savaş: mehter usulü davullar ve yaylı ostinato
s=Trk()
for bar in range(16):
    b=bar*4; f=bar%4==3
    kos(s,b,-3); kos(s,b+1.5,-7); kos(s,b+2.5,-5)
    if f: [kos(s,b+3+k*.25,-10+k*2) for k in range(4)]
    for k,g in((.5,-14),(1,-9),(2,-9),(3,-8),(3.5,-12)): s.add(DV[int(k*2)%2],b+k,g,-.25)
    for k in np.arange(0,4,.25): s.add(HD[int(k*4+bar)%4],b+k,(-20 if k%1 else -16)+R.normal(0,1),.45 if int(k*4)%2 else .25)
    for k in(1,2.75,3): s.add(TEK[int(k)%3],b+k,-13,-.5)
    ro=[38,38,38,43,38,36,39.15,38,38,38,43,43,38,39.15,36,38][bar]
    for k,(iv,g) in enumerate([(0,0),(12,-6),(0,-3),(0,-5),(1.15,-1),(0,-5),(12,-4),(0,-4)] if bar%2==0 else [(0,0),(12,-6),(0,-3),(7,-4),(5,-2),(3.78,-3),(1.15,-1),(0,-3)]):
        s.add(note(CE+'spic',ro+iv,.32,'_v2',.001,.12,k),b+k*.5,-7+g,-.2); s.add(note(CB+'Spic',ro-12+iv,.32,'',.001,.12,k),b+k*.5,-9+g,.05)
        if k%2==0: s.add(note(VA+'spic',ro+12+iv,.3,'_v2',.001,.12,k),b+k*.5+.25,-14,.35)
for b in(0,32): s.add(raw('VSCO 1 Percussion/varMetal/Cymbals/clash/crash_hit_ff_loose',1,3.5),b,-15,.2)
for b in(16,48): s.add(raw('VSCO 1 Percussion/varMetal/Cymbals/clash/crash_hit_mp_loose',1,3),b,-17,-.3)
O['muzik_savas']=s.room(1.6,.22)
# ---- dev: bakır akorlar, tremolo, timpani
d=Trk(); CHD=[(38,45,50,53.78),(39.15,46,51.15,55),(36,43,48,51.15),(38,45,50,57)]
for bar in range(0,16,2):
    c=CHD[(bar//2)%4]; b=bar*4
    d.add(note(TU,c[0]-12,7*B,'',.12,.8),b,-6,.1); 
    for k,m in enumerate(c): d.add(note(TB if k<2 else HN,m,6.5*B,'_v[23]' if k>1 else '',.10,.9),b,-8,(-.4,-.15,.2,.45)[k])
    for m in(c[2]+12,c[3]+12): d.add(note(VN+'Trem',m,8*B,'',.5,.8),b,-13,-.4)
    d.add(note(CE+'trem',c[0],8*B,'',.4,.8),b,-10,.3)
    d.add(raw('Percussion/Timpani/Rolls/Timpani3_Roll_v5_rr1_Sum',2**((c[0]-37.25)/12),2.2),b+4.6,-13,.2); d.add(raw('Percussion/Timpani/Timpani3_Hit_v4_rr1_Sum',2**((c[0]-37.25)/12),2.5),b,-6,.15)
line(d,[('D',4,1.5),('Eb',4,.5),('F#',4,2),('G',4,1.5),('F#',4,.5),('Eb',4,2),('D',4,4),(None,0,4)]*2,32,HN,-6,.1,0,.06,.4)
d.add(raw('VSCO 1 Percussion/varMetal/Gong/gong_hit_f',.9,7),0,-12); d.add(raw('Percussion/susCymb1-cresc-Long_v1',1,5),24.5,-18,.3)
O['muzik_dev']=d.room(2.6,.34)
T={} # ---- kısa cıngıllar
def stg(n,f,dur,L): t=Trk(int(dur*SR),False); f(t); x=t.room(2.6,.34); T[n]=(x,L)
def f(t):
    for b,g in((0,-2),(.75,-5),(1.5,-1)): kos(t,b,g)
    [t.add(TEK[k%3],k*.25,-16+k*.8) for k in range(6)]; [t.add(note(HN,m,2.2*B,'_v[23]',.05,1.),1.5,-5,p) for m,p in((50,-.2),(57,.2),(62,0))]; t.add(note(TB,38,2.2*B,'',.05,1.),1.5,-5); t.add(raw('VSCO 1 Percussion/varMetal/Cymbals/clash/crash_hit_mp_loose',1,3),1.5,-14)
stg('dalga',f,4,-13)
def f(t):
    b=0
    for n,o,l in[('D',4,.5),('D',4,.5),('A',4,1),('Bb',4,.5),('A',4,.5),('D',5,4)]:
        for I,g,p in((HN,-4,-.2),(OB,-8,.2),(TB,-7,.1)): t.add(note(I,P_(n,o)-(12 if I==TB else 0),l*B*.95,'',.03,.3 if l<2 else 1.4),b,g,p)
        kos(t,b,-6); b+=l
    [t.add(note(VN+'Trem',m,4*B,'',.1,1.3),3,-9,-.4) for m in(62,69,78)]; [t.add(note(TU,m,4*B,'',.05,1.3),3,-5) for m in(38,)]; t.add(raw('VSCO 1 Percussion/varMetal/Cymbals/clash/crash_hit_fff_loose',1,4),3,-9); t.add(raw('Percussion/Timpani/Rolls/Timpani3_Roll_v5_rr1_Sum',2**(.75/12),2.4),3,-8); kos(t,3,0); [t.add(note('Strings/Harp',P_(n,o),1.5,'',.001,.8),3+k*.12,-11,.4) for k,(n,o) in enumerate([('D',4),('F#',4),('A',4),('D',5),('F#',5),('A',5)])]
stg('zafer',f,7,-11)
def f(t):
    kos(t,0,0); t.add(raw('VSCO 1 Percussion/varMetal/Gong/gong_hit_mf',.75,6),0,-6)
    for b,c in((0,(38,45,50)),(3,(36,43,51.15)),(6,(38,45,50))): [t.add(note(I,m,3*B,'',.25,1.6),b,-6,p) for m in c for I,p in((CE+'susvib',-.2),(TB,.2))]; t.add(note(CB+'SusVib',c[0]-12,3*B,'',.2,1.6),b,-5)
    line(t,[('A',4,1),('G',4,1),('F#',4,1),('Eb',4,3),('D',4,4)],0,OB,-7,0); kos(t,6,-5)
stg('yenilgi',f,8,-13)
def f(t):
    [t.add(note('Strings/Harp',P_(n,o),1.8,'',.001,1.),k*.16,-7+k*.3,-.4+k*.09) for k,(n,o) in enumerate([('D',4),('F#',4),('G',4),('A',4),('D',5),('Eb',5),('F#',5),('A',5),('D',6)])]; [t.add(note(VN+'susVib',m,3*B,'_v1',.5,1.4),.6,-10,p) for m,p in((62,-.3),(69,.3),(77.78,0))]; t.add(raw('Percussion/BellTree_Stroke1_v1_Sum',1,3),.3,-18); kos(t,0,-9)
stg('lutuf',f,4,-16)
def f(t):
    [t.add(note(OB,P_(n,o),.45 if k<2 else 1.4,'_v3',.02,.4),k*.5,-5) for k,(n,o) in enumerate([('A',4),('C',5),('D',5)])]; [t.add(note('Strings/Harp',m,1.5,'',.001,1.),1+k*.1,-9) for k,m in enumerate((74,77.78,81,86))]; kos(t,1,-6); t.add(raw('Percussion/Triangle3-Hit_v2_rr1_Sum',1,2),1,-18)
stg('basarim',f,3,-17)
# ---- ortam sesleri: 12 sn, dikişsiz
AL=12; AN_=AL*SR
def loopify(x,F=1.5): # baş-son yumuşak geçiş
    x=np.atleast_2d(x); x=np.repeat(x,2,0) if len(x)==1 else x; F=int(F*SR); n=AN_
    while x.shape[1]<n+F: y=x; k=min(F,y.shape[1]//3); w=np.sqrt(np.linspace(0,1,k)); z=np.zeros((2,2*y.shape[1]-k)); z[:,:y.shape[1]]=y; z[:,y.shape[1]-k:y.shape[1]]*=w[::-1]; u=y.copy(); u[:,:k]*=w; z[:,y.shape[1]-k:]+=u; x=z
    y=x[:,:n].copy(); w=np.sqrt(np.linspace(0,1,F)); y[:,:F]=y[:,:F]*w+x[:,n:n+F]*w[::-1]; return y
def wind(f,w,seed,gust=.5): t=np.linspace(0,AL+2,60); r=np.random.default_rng(seed); g=gaussian_filter1d(r.standard_normal(60),3); g=(g-g.min())/np.ptp(g); return loopify(sweep(AL+2,list(zip(t,f*(1+gust*g*1.4))),w,list(zip(t,.35+.65*g)),seed,2))
def spots(L): # (dalga,dB,an,pan)
    o=np.zeros((2,AN_))
    for x,g,t,p in L: i=(int(t*SR)+np.arange(len(x)))%AN_; a=(p+1)*np.pi/4; np.add.at(o,(slice(None),i),np.array([x*np.cos(a),x*np.sin(a)])*db(g))
    return o
def wet(x,T,w): h=ir(T,4500,.02,9); return x+w*np.array([np.fft.irfft(np.fft.rfft(x[c])*np.fft.rfft(np.pad(h[c],(0,AN_))[:AN_]),AN_) for c in(0,1)])
cl=lambda n,d=99,r=1.,o=.3:fade(rate(S(n),r)[:int(d*SR)],.02,min(o,.4*d)); far=lambda x,f:lp(x,f)
fire=loopify(np.array([S('campfire-1'),np.roll(S('campfire-1'),5*SR)]))
A={'a_acik':wind(380,.9,1)+db(-20)*spots([(cl('bird-1',3),-4,2,.6),(cl('bird-3',3),-6,7.5,-.7),(cl('crow-1',2),-10,10,.3)]),
 'a_deniz':loopify(np.array([S('ocean_wave-1'),rate(S('ocean_wave-2'),.9)[:len(S('ocean_wave-1'))] if len(S('ocean_wave-2'))>=len(S('ocean_wave-1')) else np.resize(S('ocean_wave-2'),len(S('ocean_wave-1')))]))*db(-2)+wind(300,.9,2)*db(-8)+spots([(cl('seagull-1',3),-22,3,.7),(cl('seagull-3',3),-25,8.6,-.6)]),
 'a_col':wind(620,.55,3,.9)+wind(180,.8,4)*db(-3),
 'a_kar':wind(900,.35,5,1.1)*db(-3)+wind(260,.7,6),
 'a_gece':wind(260,.8,7)*db(-5)+loopify(S('crickets-1'))*db(-20)+spots([(cl('owl-1',3),-22,4.5,-.5),(cl('wolf_howl-1',4) if 0 else cl('owl-3',2),-27,9.5,.6)]),
 'a_orman':wind(420,.8,8)*db(-6)+loopify(S('forest-1'))*db(-12)+spots([(cl('bird-2',3),-19,1.5,-.6),(cl('bird-4',3),-20,6,.5),(cl('bird-5',3),-22,10,.1)]),
 'a_salon':wet(wind(140,.8,9,.3)*db(-6)+fire*db(-17)+spots([(cl('impactWood_light_002'),-30,5,.5),(cl('creak2'),-32,9,-.6)]),2.6,.4),
 'a_sarnic':wet(wind(110,.8,10,.3)*db(-8)+loopify(S('water_flow-2'))*db(-28)+spots([(cl(f'drip-{i%4+1}'),-14-R.random()*10,R.random()*12,R.random()*1.6-.8) for i in range(13)]),3.6,.9),
 'a_ates':wet(fire*db(-4)+wind(130,.8,11,.3)*db(-4)+spots([(rate(S('clang-1'),.8)[:SR],-30,3,.7),(rate(S('hammer-2'),.8),-32,8,-.7)]),1.8,.3)}
def f16(n,x): import wave; w=wave.open('work/sfx/'+n+'.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x.T,-1,1)*32767).astype('<i2').tobytes()); w.close()
rms=lambda x:20*np.log10(np.sqrt((x**2).mean()))
pad=lambda x:np.concatenate([x[:,-int(.1*SR):],x,x[:,:int(.1*SR)]],1)
from numpy import tile
k=lim(np.array([O['muzik_kesif'][0]*0]*2)) if 0 else None
for n,x in O.items(): 
    x=np.array([hp(np.tile(c,2),32)[NS:] for c in x]); g={'muzik_kesif':-20,'muzik_savas':-16.5,'muzik_dev':-17.5}[n]-rms(x); y=np.array([c for c in lim(np.tile(x,2)*db(g),-1)])[:,NS//2:NS//2+NS]; y=np.roll(y,NS//2,1); print(n,round(rms(y),1),round(np.abs(y).max(),2),round(NS/SR,2)); f16(n,pad(y))
for n,x in A.items(): x=x*db(-24-rms(x)); print(n,round(np.abs(x).max(),2),end=' '); f16(n,pad(lim(x)))
for n,(x,L) in T.items(): x=np.array([hp(c,32) for c in x]); f16(n,level(tail(x),L))
print(list(T))
