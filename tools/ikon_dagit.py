# mobil/magaza/ikon-kaynak.jpg -> Android, iOS ikonları ve açılış görselleri. python3 tools/ikon_dagit.py
import cv2,numpy as np,glob,os; K=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); Q=cv2.imread(K+'/mobil/magaza/ikon-kaynak.jpg')
X,Y,N=130,24,770; I=cv2.resize(Q[Y:Y+N,X:X+N],(1024,1024),interpolation=cv2.INTER_LANCZOS4) # yüze yakın kadraj: küçük boyda okunur
P=N//4+2; g=cv2.copyMakeBorder(Q,P*2,P*2,P*2,P*2,cv2.BORDER_REFLECT_101); b=cv2.GaussianBlur(g,(0,0),30); m=np.zeros(g.shape[:2],np.float32); m[P*2+8:-P*2-8,P*2+8:-P*2-8]=1; m=cv2.GaussianBlur(m,(0,0),8)[...,None]; g=(g*m+b*.8*(1-m)).astype(np.uint8); L=N//4; G=g[P*2+Y-L:P*2+Y+N+L,P*2+X-L:P*2+X+N+L] # uyarlanır ikonda görünen 2/3 aynı kadraj, dışı kaydırma payı
r=lambda a,s:cv2.resize(a,(s,s),interpolation=cv2.INTER_AREA); M=K+'/mobil/android/app/src/main/res/'
def maske(s,rad):
    k=4; m=np.zeros((s*k,s*k),np.uint8); q=int(s*k*rad); cv2.rectangle(m,(q,0),(s*k-q-1,s*k-1),255,-1); cv2.rectangle(m,(0,q),(s*k-1,s*k-q-1),255,-1); [cv2.circle(m,(x,y),q,255,-1,cv2.LINE_AA) for x in(q,s*k-q-1) for y in(q,s*k-q-1)]; return r(m,s)
y=lambda s,rad:np.dstack([r(I,s),maske(s,rad)])
for d,s in dict(mdpi=48,hdpi=72,xhdpi=96,xxhdpi=144,xxxhdpi=192).items():
    for b in (K+'/android/res/',M):
        if os.path.isdir(b+'mipmap-'+d): cv2.imwrite(b+f'mipmap-{d}/ic_launcher.png',y(s,.20))
    cv2.imwrite(M+f'mipmap-{d}/ic_launcher_round.png',y(s,.499))
bg=r(G,432)   # görünen 2/3'lük alan ikonla aynı kadraj
for b in (K+'/android/res/',M): cv2.imwrite(b+'drawable-nodpi/icon_bg.png',bg)
A=K+'/mobil/ios/App/App/Assets.xcassets/'; cv2.imwrite(A+'AppIcon.appiconset/AppIcon-512@2x.png',I)
def acilis(w,h): c=np.full((h,w,3),(13,17,22),np.uint8); s=int(min(w,h)*.34); q=y(s,.2); a=q[:,:,3:]/255; yy,xx=(h-s)//2,(w-s)//2; c[yy:yy+s,xx:xx+s]=q[:,:,:3]*a+c[yy:yy+s,xx:xx+s]*(1-a); return c
for f in glob.glob(M+'drawable*/splash.png'): h,w=cv2.imread(f).shape[:2]; cv2.imwrite(f,acilis(w,h))
for f in glob.glob(A+'Splash.imageset/*.png'): cv2.imwrite(f,acilis(2732,2732))
os.makedirs(K+'/mobil/magaza',exist_ok=True); cv2.imwrite(K+'/mobil/magaza/play-ikon-512.png',r(I,512))
p=np.full((432,900,3),60,np.uint8); c=np.zeros((432,432),np.uint8); cv2.circle(c,(216,216),144,255,-1); p[:,:432]=np.where(c[...,None]>0,bg,60); p[:,460:892]=bg; cv2.imwrite(K+'/shots/ik.png',p)
