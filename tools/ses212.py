import numpy as np, subprocess, base64, json, os
SR=44100; rng=np.random.default_rng(7)
def t(d): return np.arange(int(d*SR))/SR
def bp(x,f1,f2):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); g=1/(1+(f1/np.maximum(f,1))**4)/(1+(f/f2)**4); return np.fft.irfft(X*g,len(x))
def verb(x,d,w):
    n=int(d*SR); out=[]
    for c in range(2):
        ir=rng.normal(size=n)*np.exp(-np.arange(n)/SR*6.9/d); ir=bp(ir,150,5000); ir/=np.sqrt((ir**2).sum()); L=len(x)+n; out.append(np.pad(x,(0,n))+w*np.fft.irfft(np.fft.rfft(x,L)*np.fft.rfft(ir,L),L))
    return np.array(out)
def norm(x,p): return x/np.abs(x).max()*10**(p/20)
def cik(n,x,p):
    x=norm(x,p); x=np.atleast_2d(x); k=min(2000,x.shape[1]//8); x[:,-k:]*=np.linspace(1,0,k); y=(x.T*32767).astype('<i2'); ch=x.shape[0]; os.makedirs('work/sfx212',exist_ok=True); f=f'work/sfx212/{n}.wav'
    import wave; w=wave.open(f,'wb'); w.setnchannels(ch); w.setsampwidth(2); w.setframerate(SR); w.writeframes(y.tobytes()); w.close(); return f,ch
# şahin çığlığı: tiz, hafif çatallı, aşağı süzülen "kiii-ar"
def cig():
    T=t(.95); f=2300+900*np.minimum(1,T/.06)-1250*np.clip((T-.12)/.8,0,1)**.8; f*=1+.012*np.sin(2*np.pi*31*T)+.006*np.interp(T,np.linspace(0,.95,60),rng.normal(size=60)); ph=2*np.pi*np.cumsum(f)/SR; h=np.sin(ph)+.55*np.sin(2*ph+.4)+.32*np.sin(3*ph)+.16*np.sin(4*ph); nz=bp(rng.normal(size=len(T)),2500,7500); ras=.5+.5*np.sign(np.sin(2*np.pi*78*T))*np.clip((T-.25)*2,0,.7); e=np.minimum(1,T/.018)*np.exp(-np.maximum(0,T-.45)*7); x=np.tanh((h*.6*(.6+.4*ras)+nz*.55*(.4+.6*ras))*1.5)*e; return verb(bp(x,900,9000),1.3,.35)
# kanat: iki kısa hava itişi, tüy hışırtısı
def kanat():
    T=t(.26); e=np.sin(np.pi*np.clip(T/.17,0,1))**2; a=bp(rng.normal(size=len(T)),90,620)*e*1.6; b=bp(rng.normal(size=len(T)),1800,6500)*np.sin(np.pi*np.clip((T-.03)/.12,0,1))**2*.30*(1+.6*np.sin(2*np.pi*70*T)); return a+b
def boru(T,f0,at=.09,par=1.):  # nefir: dudak titreşimi, açılan parlaklık
    v=1+.004*np.sin(2*np.pi*5.2*T)*np.clip(T*2-.6,0,1); g=f0*(1-.05*np.exp(-T*22))*v; ph=2*np.pi*np.cumsum(g)/SR; e=np.minimum(1,T/at)**1.4; x=0
    for k in range(1,15): x=x+np.sin(ph*k+.3*k)*k**-.9*np.minimum(1,e*par*1.6)**(k*.42)*np.exp(-((k*f0-900)/2600)**2)
    return np.tanh(x*.9)*e+bp(rng.normal(size=len(T)),400,2600)*.03*e
def davul(T,f=62,d=6): return np.sin(2*np.pi*np.cumsum(f*(1+1.8*np.exp(-T*38)))/SR)*np.exp(-T*d)+bp(rng.normal(size=len(T)),200,2500)*np.exp(-T*60)*.5
def dol():
    T=t(.69); x=np.zeros(len(T)); b=boru(T,146.8,.10,.7)+.6*boru(T,220,.16,.6); x+=b*np.linspace(.45,1,len(T)); r=np.zeros(len(T)); st=0
    for i in range(9):
        k=int((.0+.69*(i/9)**.85)*SR); d=davul(t(.3),70+i*3,14)*(.3+.07*i); d=d[:len(T)-k]; r[k:k+len(d)]+=d
    return verb(x*.7+r*.8,.9,.25)[:,:int(.72*SR)]
def ana():
    T=t(2.5); x=np.zeros(len(T))
    def koy(s,a,g):
        k=int(a*SR); s=s[:len(T)-k]; x[k:k+len(s)]+=s*g
    N=t(1.5); en=np.exp(-np.maximum(0,N-.75)*4.5)
    for f,a,g in [(146.8,0,1),(293.7,0,.9),(220,0,.8),(440,.02,.35)]: koy(boru(N,f*2**(rng.normal()*.004),.035,1.2)*en,a,g*.42)
    for f,a,g in [(174.6,.34,.7),(349.2,.34,.7),(261.6,.34,.5)]: koy(boru(t(1.2),f,.03,1.2)*np.exp(-np.maximum(0,t(1.2)-.6)*5),a,g*.36)
    for a,g in [(0,1.3),(.17,.6),(.34,1.1),(.51,.5),(.68,.9)]: koy(davul(t(1.0),55,4.5),a,g)
    koy(bp(rng.normal(size=len(T)),2500,11000)*np.exp(-T*2.6),0,.35)  # zil
    # savaşçı narası: biçimlendirici süzgeçten geçen kalabalık ses
    V=t(1.1); s=0
    for q in range(9): f=rng.uniform(120,205); ff=f*(1+.10*np.sin(np.pi*np.clip(V/1.0,0,1)))*(1+.012*np.interp(V,np.linspace(0,1.1,30),rng.normal(size=30))); ph=np.cumsum(ff)/SR+rng.random(); s=s+(2*(ph%1)-1)*np.clip((V-rng.uniform(0,.06))/.07,0,1)
    s=bp(s,560,900)*1.2+bp(s,1000,1500)*.8+bp(s,2300,3000)*.35; koy(np.tanh(s*.55)*np.exp(-np.maximum(0,V-.55)*5),.05,.55); return verb(np.tanh(x*.8),1.9,.34)
j=json.load(open('assets/sfx.json'))
for n,x,p in [('kus_cig',cig(),-6),('kanat',kanat(),-6),('yoldas_dol',dol(),-9),('yoldas',ana(),-2)]:
    f,ch=cik(n,x,p); j[n]=base64.b64encode(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac',str(1 if n in('kus_cig','kanat') else 2),'-q:a','4','-f','mp3','-'],capture_output=True,check=True).stdout).decode(); print(n,len(j[n]),x.shape[-1]/SR)
json.dump(j,open('assets/sfx.json','w'),separators=(',',':'))
