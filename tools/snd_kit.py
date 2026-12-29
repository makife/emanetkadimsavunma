# Ses atölyesi: örnek yükleme, süpürmeli gürültü, sentez, yankı, doygunluk, seviye
import subprocess,glob,os,numpy as np
from scipy import signal as sg
SR=44100; R=np.random.default_rng(1453); P='/tmp/snd/'; IDX={}
for d in('game-sound-effects','_fastmotion_sfx','media-cut-workbench-sounds-sfx','fd/sounds'):
    for f in glob.glob(P+d+'/**/*',recursive=True):
        if f.rsplit('.',1)[-1] in('mp3','wav','ogg','m4a'): IDX.setdefault(os.path.basename(f).rsplit('.',1)[0],f)
_c={}
def rd(f,ch=1):
    k=(f,ch)
    if k not in _c:
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac',str(ch),'-ar',str(SR),'-'],capture_output=True).stdout,np.float32).astype(np.float64); _c[k]=x.reshape(-1,ch).T if ch>1 else x
    return _c[k]
def S(n):
    x=rd(IDX[n]); p=np.abs(x).max(); i=np.argmax(np.abs(x)>p*.03); x=x[max(0,i-60):]/p; return fade(x,.0003,min(.25*len(x)/SR,.12))
def AP(x,b=.012): # tepe noktasına hizala
    e=np.convolve(np.abs(x),np.ones(400)/400,'same'); i=int(np.argmax(e)); return fade(x[max(0,i-int(b*SR)):],.004,.06)
db=lambda g:10**(g/20)
def rate(x,r):
    if abs(r-1)<1e-3: return x
    n=int(len(x)/r); return np.interp(np.arange(n)*r,np.arange(len(x)),x) if r<1 else np.interp(np.arange(n)*r,np.arange(len(x)),sg.sosfiltfilt(sg.butter(6,.92/r,output='sos'),x) if len(x)>60 else x)
def hp(x,f,o=2): return sg.sosfilt(sg.butter(o,f/(SR/2),'high',output='sos'),x)
def lp(x,f,o=2): return sg.sosfilt(sg.butter(o,min(f/(SR/2),.98),output='sos'),x)
def peak(x,f,g,q=1.):
    A=10**(g/40); w=2*np.pi*f/SR; a=np.sin(w)/2/q; b=[1+a*A,-2*np.cos(w),1-a*A]; c=[1+a/A,-2*np.cos(w),1-a/A]; return sg.lfilter(np.array(b)/c[0],np.array(c)/c[0],x)
def fade(x,i=.001,o=.02):
    x=x.copy(); a=min(int(i*SR),len(x)); b=min(int(o*SR),len(x)); x[...,:a]*=np.linspace(0,1,a); x[...,-b:]*=np.linspace(1,0,b)**2 if b else 1; return x
def env(x,pts): t=np.arange(x.shape[-1])/SR; return x*np.interp(t,[p[0] for p in pts],[p[1] for p in pts])
def sat(x,d): return np.tanh(x*d)/np.tanh(d)
def sweep(dur,fc,w,ev,seed=None,ch=1): # zamanla kayan bantlı gürültü: savuruş, rüzgâr, alev, yükseliş
    N=1024; H=256; n=int(dur*SR)+N; r=np.random.default_rng(seed) if seed is not None else R; O=[]
    for c in range(ch):
        f,t,Z=sg.stft(r.standard_normal(n),SR,nperseg=N,noverlap=N-H); lf=np.log2(np.maximum(f,20))[:,None]; g=lambda p:np.interp(t,[a for a,_ in p],[b for _,b in p]); c0=np.log2(np.interp(t,[a for a,_ in fc],[b for _,b in fc])); W=g(w) if isinstance(w,list) else np.full(len(t),w); Z=Z*np.exp(-.5*((lf-c0)/W)**2)*g(ev); O.append(sg.istft(Z,SR,nperseg=N,noverlap=N-H)[1][:int(dur*SR)])
    x=np.array(O) if ch>1 else O[0]; return x/np.abs(x).max()
def boom(f0,f1,dur,k=6,d=1.5): # alt bas düşüşü
    t=np.arange(int(dur*SR))/SR; f=f1+(f0-f1)*np.exp(-t*18/dur); x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*k/dur); return sat(fade(x,.002,.05),d)
def crack(dur=.03,f=2500): t=np.arange(int(dur*SR))/SR; return hp(R.standard_normal(len(t)),f)*np.exp(-t*5/dur)*.5
def modes(fs,dur,dec,amp=None): # maden, cam ve buz çınlaması
    t=np.arange(int(dur*SR))/SR; x=sum((amp[i] if amp else 1/(1+i*.4))*np.sin(2*np.pi*f*t+R.random()*6)*np.exp(-t*(6.9/dec)*(1+i*.35)) for i,f in enumerate(fs)); return fade(x/np.abs(x).max(),.0008,.05)
_ir={}
def ir(T,damp=4500,pre=.012,seed=5):
    k=(T,damp,pre)
    if k in _ir: return _ir[k]
    r=np.random.default_rng(seed); n=int(T*1.15*SR); t=np.arange(n)/SR; O=[]
    for c in range(2):
        z=r.standard_normal(n); lo=lp(z,damp*.35)*np.exp(-t*6.9/T); hi=(lp(z,damp)-lp(z,damp*.35))*np.exp(-t*6.9/(T*.55)); x=lo*1.2+hi; e=np.zeros(n)
        for q in range(9): e[int((.007+.011*q+r.random()*.012)*SR)]+=(.8**q)*r.choice([-1,1])
        x=x*np.minimum(1,t/.03)*.12+lp(e,damp*1.6)*.9; O.append(np.concatenate([np.zeros(int(pre*SR)),x])) 
    a=np.array(O); a/=np.sqrt((a**2).sum(1)).mean(); _ir[k]=a; return a
def verb(x,T,w=.25,damp=4500,pre=.012): # mono -> stereo yankılı
    x=np.array([x,x]) if x.ndim==1 else x; h=ir(T,damp,pre); y=np.array([sg.fftconvolve(x[c],h[c]) for c in(0,1)]); y[:,:x.shape[1]]+=0; y*=w; y[:,:x.shape[1]]+=x; return y
def mix(*L,dur=None): # L: (dalga, dB, gecikme s[, pan])
    st=any(l[0].ndim>1 or len(l)>3 for l in L); n=max(int(l[2]*SR)+l[0].shape[-1] for l in L); n=int(dur*SR) if dur else n; o=np.zeros((2,n) if st else n)
    for l in L:
        x,g,t=l[:3]; i=int(t*SR); x=x[...,:max(0,n-i)]*db(g)
        if st and x.ndim==1: p=l[3] if len(l)>3 else 0; a=(p+1)*np.pi/4; x=np.array([x*np.cos(a),x*np.sin(a)])*1.2
        o[...,i:i+x.shape[-1]]+=x
    return fade(o,0,min(.3,dur*.25)) if dur else o
def lim(x,c=-1.): # ileri bakışlı sınırlayıcı
    p=np.abs(x).max(0) if x.ndim>1 else np.abs(x); n=int(.003*SR); from scipy.ndimage import maximum_filter1d,uniform_filter1d
    th=db(c); g=np.minimum(1,th/np.maximum(maximum_filter1d(p,2*n+1),1e-9)); return x*uniform_filter1d(g,n)
def loud(x): # K-ağırlığına yakın, en gür 200 ms
    y=x.mean(0) if x.ndim>1 else x; y=peak(hp(y,60),2500,4,.7); w=int(.2*SR); e=np.convolve(y**2,np.ones(w)/w,'full'); return 10*np.log10(e.max()+1e-12)
def level(x,L,c=-1.): x=x/np.abs(x).max(); return lim(x*db(min(L-loud(x),18)),c)
def tail(x,th=-52): # sessiz kuyruğu kes
    y=np.abs(x).max(0) if x.ndim>1 else np.abs(x); k=np.nonzero(y>db(th))[0]; return fade(x[...,:min(len(y),k[-1]+400 if len(k) else 1)],.0006,.03)
