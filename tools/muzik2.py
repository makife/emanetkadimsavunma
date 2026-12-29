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

# Dört makam ailesi. Her birinde: keşif, üç savaş parçası (1. 2. 3. dalga) ve dev. python3 tools/muzik2.py [h k r y]
MK={'h':dict(D=0,Eb=1.15,**{'F#':3.78},G=5,A=7,Bb=8,C=10),      # hicaz: kale, çöl
    'k':dict(D=0,Eb=1.0,**{'F#':3.0},G=5,A=7,Bb=8,C=10),        # kürdî: gece, deniz
    'r':dict(D=0,Eb=2.0,**{'F#':3.68},G=5,A=7,Bb=8.75,C=10),    # rast: saray, çarşı
    'y':dict(D=0,Eb=1.55,**{'F#':3.0},G=5,A=7,Bb=8.9,C=10)}     # hüseynî: Anadolu, yayla
S_={}; P_=lambda n,o:62+12*(o-4)+S_[n]
def line(t,L,b,d,g,pan,tr=0,att=.05,rel=.35):
    for n,o,l in L:
        if n: x=note(d,P_(n,o)+tr,l*B*1.02,'_v3' if 'Oboe' in d else '',att,rel); t.add(x,b,g+(1.5 if l>=2 else 0),pan,.004); 
        if n and l==.5 and 'Oboe' in d: t.add(note(d,P_(n,o)+tr+1,.07,'_v3',.01,.05),b-.09,g-5,pan,0)
        b+=l

MEL=[('A',4,3),('Bb',4,.5),('A',4,.5),('G',4,1),('F#',4,1),('Eb',4,1),('D',4,1),('F#',4,1.5),('G',4,.5),('A',4,2),('A',4,3),(None,0,1),('D',5,2),('C',5,1),('Bb',4,1),('A',4,1),('Bb',4,.5),('A',4,.5),('G',4,1),('F#',4,1),('Eb',4,1),('F#',4,1),('G',4,1),('F#',4,.5),('Eb',4,.5),('D',4,3),(None,0,1)]
AN2=[(None,0,2),('D',5,1),('Eb',5,1),('F#',5,2),('Eb',5,1),('D',5,1),('C',5,1),('Bb',4,1),('A',4,2),(None,0,4),('G',4,1),('A',4,1),('Bb',4,2),('A',4,1),('G',4,.5),('F#',4,.5),('G',4,2),('F#',4,1),('Eb',4,1),('D',4,1),('Eb',4,.5),('D',4,.5),('D',4,4)]

EZ={'h':(None,None),
 'k':([('A',4,2),('C',5,1),('Bb',4,1),('A',4,3),('G',4,1),('F#',4,2),('G',4,1),('A',4,1),('Eb',4,2),('D',4,2),('D',4,1),('F#',4,1),('A',4,1),('D',5,1),('C',5,2),('Bb',4,1),('A',4,1),('G',4,1),('Bb',4,1),('A',4,1),('F#',4,1),('Eb',4,1.5),('F#',4,.5),('D',4,2)],
      [('D',5,3),('C',5,1),('Bb',4,2),('A',4,2),('G',4,1.5),('A',4,.5),('Bb',4,2),('A',4,4),('F#',5,1.5),('Eb',5,.5),('D',5,2),('C',5,1),('D',5,1),('Bb',4,2),('G',4,1),('F#',4,1),('Eb',4,2),('D',4,4)]),
 'r':([('D',4,1),('Eb',4,1),('F#',4,2),('G',4,1),('F#',4,.5),('Eb',4,.5),('F#',4,2),('A',4,2),('G',4,1),('F#',4,1),('Eb',4,1),('D',4,3),('A',4,1.5),('Bb',4,.5),('D',5,2),('C',5,1),('Bb',4,1),('A',4,2),('G',4,.5),('A',4,.5),('G',4,1),('F#',4,1),('Eb',4,1),('D',4,4)],
      [('A',4,1),('D',5,2),('Eb',5,1),('F#',5,2),('Eb',5,1),('D',5,1),('Bb',4,1),('D',5,1),('A',4,2),(None,0,2),('G',4,1),('A',4,1),('Bb',4,1),('A',4,1),('G',4,2),('F#',4,1),('G',4,1),('Eb',4,1.5),('F#',4,.5),('D',4,4),(None,0,4)]),
 'y':([('A',4,3),('G',4,.5),('A',4,.5),('C',5,2),('Bb',4,1),('A',4,1),('G',4,2),('F#',4,1),('Eb',4,1),('A',4,2),(None,0,2),('D',5,1.5),('C',5,.5),('Bb',4,1),('A',4,1),('C',5,1),('Bb',4,.5),('A',4,.5),('G',4,2),('F#',4,1),('G',4,1),('Eb',4,2),('D',4,4)],
      [('D',5,1),('Eb',5,.5),('D',5,.5),('C',5,2),('A',4,1),('C',5,1),('D',5,2),('F#',5,1),('Eb',5,.5),('D',5,.5),('C',5,1),('Bb',4,1),('A',4,4),('G',4,1),('Bb',4,1),('A',4,2),('F#',4,1.5),('Eb',4,.5),('G',4,2),('F#',4,1),('Eb',4,1),('D',4,2),('D',4,4)])}
CAL={'h':(OB,FL,-6,-7),'k':(FL,VN+'susVib',-6,-10),'r':(OB,HN,-6,-9),'y':(FL,OB,-5,-7)}
def aile(hm):
    S_.clear(); S_.update(MK[hm]); O={}; n2=38+S_['Eb']; h3=S_['F#']; h6=S_['Bb']; M1,M2=EZ[hm] if EZ[hm][0] else (MEL,AN2); c1,c2,g1,g2=CAL[hm]; sd='hkry'.index(hm)
    yol={'h':[38,38,38,43,38,36,n2,38],'k':[38,38,34,36,38,31+12,n2,38],'r':[38,43,38,45,43,38,45,38],'y':[38,36,38,43,41,36,45,38]}[hm]
    a=Trk()
    for bar in range(0,16,2):
        r=yol[bar//2]; a.add(note(CE+'susvib',r,8*B,'_v1',.9,1.4),bar*4,-7,-.15); a.add(note(CB+'SusNV',r-12 if r>=38 else r,8*B,'',1.0,1.5),bar*4,-8,.1); a.add(note(VA+'susvib',r+19 if r<=45 else r+12,8*B,'_v1',1.4,1.6),bar*4,-14,.3); a.add(note(VN+'susVib',62 if bar%4 else 69,8*B,'_v1',1.6,1.6),bar*4,-17,-.35)
    HA=[['D','A','D','F#','A','G','F#','Eb'],['D','F#','A','D','C','A','G','F#'],['D','G','A','D','F#','D','A','G'],['A','D','G','A','D','C','A','G']][sd]; HO=[[3,3,4,4,4,4,4,4],[3,3,3,4,4,3,3,3],[3,3,3,4,4,4,3,3],[2,3,3,3,4,4,3,3]][sd]
    for bar in([2,3,6,7,8,9,12,13,15],[0,1,3,5,7,8,10,11,14],[1,2,4,5,6,9,10,13,14],[0,3,4,7,8,11,12,15])[sd]:
        for k in range(8 if bar%2 else 4): a.add(note('Strings/Harp',P_(HA[k],HO[k]),1.6,'',.001,.8),bar*4+k*.5+(0 if bar%2 else 2),-13-k*.4,.35)
    pa=lambda c:'_v3' if 'Oboe' in c else ''
    line(a,M1,0,c1,g1,-.12); line(a,M2,32,c2,g2,.18)
    for b in(0,16,32,48): kos(a,b,-15); a.add(TEK[0],b+2.5,-27,.3)
    O['kesif']=a.room(2.8,.42)
    # 1. dalga: mehter yürüyüşü
    s=Trk(); R1=[[38,38,38,43,38,36,n2,38,38,38,43,43,38,n2,36,38],[38,38,34,34,36,36,38,38,43,43,38,34,36,n2,38,38],[38,38,43,43,45,45,38,38,43,43,38,38,45,43,45,38],[38,36,38,38,43,43,41,36,38,36,41,43,45,43,36,38]][sd]
    for bar in range(16):
        b=bar*4; f=bar%4==3; kos(s,b,-3); kos(s,b+1.5,-7); kos(s,b+2.5,-5)
        if f: [kos(s,b+3+k*.25,-10+k*2) for k in range(4)]
        for k,g in((.5,-14),(1,-9),(2,-9),(3,-8),(3.5,-12)): s.add(DV[int(k*2)%2],b+k,g,-.25)
        for k in np.arange(0,4,.25): s.add(HD[int(k*4+bar)%4],b+k,(-20 if k%1 else -16)+R.normal(0,1),.45 if int(k*4)%2 else .25)
        for k in(1,2.75,3): s.add(TEK[int(k)%3],b+k,-13,-.5)
        ro=R1[bar]; e=S_['Eb']
        for k,(iv,g) in enumerate([(0,0),(12,-6),(0,-3),(0,-5),(e,-1),(0,-5),(12,-4),(0,-4)] if bar%2==0 else [(0,0),(12,-6),(0,-3),(7,-4),(5,-2),(h3,-3),(e,-1),(0,-3)]):
            if ro!=38 and iv in(e,h3): iv=0 if iv==e else 7
            s.add(note(CE+'spic',ro+iv,.32,'_v2',.001,.12,k),b+k*.5,-7+g,-.2); s.add(note(CB+'Spic',ro-12+iv,.32,'',.001,.12,k),b+k*.5,-9+g,.05)
            if k%2==0: s.add(note(VA+'spic',ro+12+iv,.3,'_v2',.001,.12,k),b+k*.5+.25,-14,.35)
    O['s1']=s.room(1.6,.22)
    # 2. dalga: akıncı dörtnala; zurna karşılık verir
    s=Trk(); R2=[[38,38,43,38,36,36,38,38,38,43,43,38,n2,36,38,38],[38,34,36,38,38,34,36,38,43,41,38,34,36,36,38,38],[38,45,43,38,38,45,43,45,43,43,38,38,45,45,38,38],[38,38,36,36,41,41,43,38,38,36,41,43,36,43,38,38]][sd]
    cagri=[[('D',5,.5),('Eb',5,.5),('F#',5,.5),('Eb',5,.5),('D',5,1),('A',4,1)],[('A',4,.5),('C',5,.5),('D',5,1),('C',5,.5),('Bb',4,.5),('A',4,1)],[('F#',5,.5),('Eb',5,.5),('D',5,.5),('F#',5,.5),('A',5,1),('D',5,1)],[('D',5,.75),('C',5,.25),('A',4,.5),('C',5,.5),('D',5,2)]][sd]
    for bar in range(16):
        b=bar*4; ro=R2[bar]; kos(s,b,-3); kos(s,b+2,-5); kos(s,b+2.75,-9); 
        if bar%4==3: [kos(s,b+3+k*.25,-9+k*1.6) for k in range(4)]
        for q in range(4): # dörtnal: uzun kısa kısa
            for d_,g in((0,-9),(.5,-13),(.75,-11)): s.add(DV[(q+int(d_*4))%2],b+q+d_,g+(1.5 if q%2 else 0),-.28 if q%2 else .22); s.add(HD[(q*3+int(d_*4))%4],b+q+d_,g-4,.42)
            s.add(TEK[q%3],b+q+.5,-12,-.5)
            for d_,iv,g in((0,0,0),(.5,7 if q%2 else 12,-4),(.75,12 if q%2 else 7,-3)): s.add(note(VA+'spic',ro+12+iv,.26,'_v2',.001,.10,q),b+q+d_,-8+g,.25); s.add(note(CE+'spic',ro+(0 if d_==0 else iv-12 if iv==12 else iv),.28,'_v2',.001,.12,q),b+q+d_,-7+g,-.2)
            s.add(note(CB+'Spic',ro-12 if ro>=38 else ro,.34,'',.001,.12,q),b+q,-8,.05)
        if bar%4 in(2,3) and bar>3: line(s,cagri if bar%4==2 else [(n,o if n!='D' or o==4 else o,l) for n,o,l in cagri[::-1]],b,OB,-9,-.1,0,.02,.15); 
        if bar in(4,12): s.add(raw('VSCO 1 Percussion/varMetal/Cymbals/clash/crash_hit_mp_loose',1,3),b,-17,-.3)
    O['s2']=s.room(1.4,.22)
    # 3. dalga: kuşatma; ağır davul, bakır vuruşlar, titreyen yaylılar
    s=Trk(); R3=[[38,38,n2,38,36,36,43,38],[38,34,31+12,38,34,36,n2,38],[38,43,45,43,38,41,45,38],[38,41,36,38,41,43,45,38]][sd]
    for bar in range(16):
        b=bar*4; ro=R3[bar//2]
        for k,g in((0,0),(.75,-6),(1.5,-3),(3,-2),(3.5,-7)): kos(s,b+k,g-2)
        for k in np.arange(0,4,.5): s.add(DV[int(k)%2],b+k,-13+(2 if k%2==1 else 0),.3 if int(k*2)%2 else -.3)
        for k in range(16): s.add(HD[(k+bar)%4],b+k*.25,-21+3*(k%4==0)+k*.12,.4)
        s.add(raw('Percussion/Timpani/Timpani3_Hit_v4_rr1_Sum',2**((ro-37.25)/12),2.),b,-7,.15); s.add(raw('Percussion/Timpani/Timpani3_Hit_v4_rr1_Sum',2**((ro-37.25)/12),1.4),b+2.5,-12,.15)
        if bar%2==0:
            s.add(note(CE+'trem',ro,8*B,'',.25,.5),b,-9,-.2); s.add(note(CB+'SusNV',ro-12 if ro>=38 else ro,8*B,'',.2,.5),b,-9,.1); s.add(note(VN+'Trem',ro+24+(7 if bar%4 else 0),8*B,'',.5,.6),b,-14,-.4)
            for k,g in((0,-6),(1.5,-10),(4,-7),(7,-9),(7.5,-9)): s.add(note(TB,ro,.55*B if k else 1.2*B,'',.02,.25),b+k,g,-.15); s.add(note(HN,ro+(7 if k<4 else 12),.55*B if k else 1.2*B,'_v[23]',.02,.25),b+k,g-1,.25)
    ez=[[('D',4,3),('Eb',4,1),('F#',4,2),('Eb',4,2),('G',4,3),('F#',4,1),('Eb',4,2),('D',4,2)],[('A',4,3),('Bb',4,1),('A',4,2),('G',4,2),('F#',4,3),('G',4,1),('Eb',4,2),('D',4,2)],[('D',4,2),('F#',4,2),('A',4,3),('G',4,1),('F#',4,2),('G',4,2),('Eb',4,2),('D',4,2)],[('A',4,2),('C',5,2),('A',4,3),('G',4,1),('F#',4,2),('Eb',4,2),('D',4,4)]][sd]
    line(s,ez,16,HN,-7,.15,0,.05,.4); line(s,ez,48,HN,-6,.15,0,.05,.4); line(s,ez,48,VN+'susVib',-13,-.3,12,.08,.4)
    s.add(raw('VSCO 1 Percussion/varMetal/Cymbals/clash/crash_hit_ff_loose',1,3.5),0,-15,.2); s.add(raw('Percussion/susCymb1-cresc-Median_v1',1,3.2),29.5,-20,.2); s.add(raw('VSCO 1 Percussion/varMetal/Cymbals/clash/crash_hit_ff_loose',1,3.5),32,-16,-.2)
    O['s3']=s.room(2.0,.28)
    # dev: bakır koro, gong, koşan yaylılar
    d=Trk(); u=lambda r,t3:(r,r+7,r+12,r+12+t3); CH=[[u(38,h3),(n2,n2+7,n2+12,n2+16),(36,43,48,48+3.15),(38,45,50,57)],[u(38,3),(34,41,46,50),(36,43,48,52),(38,45,50,57)],[u(38,h3),(43,50,55,59),(45,52,57,61),(38,45,50,57)],[u(38,3),(41,48,53,57),(36,43,48,52),(43,50,55,58)]][sd]
    for bar in range(16):
        b=bar*4; c=CH[(bar//2)%4]
        if bar%2==0:
            d.add(note(TU,c[0]-12,7*B,'',.12,.8),b,-6,.1)
            for k,m in enumerate(c): d.add(note(TB if k<2 else HN,m,6.5*B,'_v[23]' if k>1 else '',.10,.9),b,-8,(-.4,-.15,.2,.45)[k])
            for m in(c[2]+12,c[3]+12): d.add(note(VN+'Trem',m,8*B,'',.5,.8),b,-13,-.4)
            d.add(note(CE+'trem',c[0],8*B,'',.4,.8),b,-10,.3); d.add(raw('Percussion/Timpani/Rolls/Timpani3_Roll_v5_rr1_Sum',2**((c[0]-37.25)/12),2.2),b+4.6,-13,.2); d.add(raw('Percussion/Timpani/Timpani3_Hit_v4_rr1_Sum',2**((c[0]-37.25)/12),2.5),b,-6,.15)
        kos(d,b,-4); kos(d,b+1.5,-9); kos(d,b+2.5,-7)
        if bar>=8: [d.add(note(VA+'spic',c[0]+12+iv,.2,'_v2',.001,.08,k),b+k*.25,-14,.3) for k,iv in enumerate([0,7,12,7]*4)]
    line(d,ez,0,TB,-9,-.1,-12,.05,.4); line(d,ez,32,HN,-6,.1,0,.06,.4); line(d,ez,48,OB,-8,.2,12,.04,.3); d.add(raw('VSCO 1 Percussion/varMetal/Gong/gong_hit_f',.9,7),0,-12); d.add(raw('Percussion/susCymb1-cresc-Long_v1',1,5),24.5,-18,.3)
    O['dev']=d.room(2.6,.34); return O
import base64,subprocess,json,wave
def f16(p,x): w=wave.open(p,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x.T,-1,1)*32767).astype('<i2').tobytes()); w.close()
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())); pad=lambda x:np.concatenate([x[:,-int(.1*SR):],x,x[:,:int(.1*SR)]],1)
for hm in(sys.argv[1:] or list('hkry')):
    D={}; os.makedirs('work/muz',exist_ok=True)
    for n,x in aile(hm).items():
        x=np.array([hp(np.tile(c,2),32)[NS:] for c in x]); g={'kesif':-20,'s1':-16.5,'s2':-16.5,'s3':-16.0,'dev':-16.5}[n]-rms(x); y=np.array([c for c in lim(np.tile(x,2)*db(g),-1)])[:,NS//2:NS//2+NS]; y=np.roll(y,NS//2,1); print(hm,n,round(rms(y),1),round(np.abs(y).max(),2),flush=True); f=f'work/muz/{hm}_{n}.wav'; f16(f,pad(y)); D[n]=base64.b64encode(subprocess.run(['ffmpeg','-v','error','-i',f,'-b:a','96k','-f','mp3','-'],capture_output=True,check=True).stdout).decode()
    json.dump(D,open(f'assets/muz_{hm}.json','w'),separators=(',',':')); print(hm,os.path.getsize(f'assets/muz_{hm}.json')/1e6)
