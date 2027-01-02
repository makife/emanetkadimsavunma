# açılış ekranı katmanları: ikon görselinden savaşçı (saydam) ve arka plan. python3 tools/acilis_gorsel.py → assets/acilis_s.webp, acilis_z.webp
import cv2,numpy as np
from PIL import Image
im=cv2.imread('mobil/magaza/ikon-kaynak.jpg'); H,W=im.shape[:2]
m=np.full((H,W),cv2.GC_PR_BGD,np.uint8)
dis=np.array([[512,45],[590,70],[640,120],[690,230],[735,360],[790,480],[800,550],[880,585],[970,650],[1010,700],[1023,800],[1023,1023],[0,1023],[0,960],[30,830],[70,740],[150,660],[225,615],[228,540],[290,360],[330,200],[385,115],[440,70]],np.int32)
ic=np.array([[512,75],[600,110],[650,230],[700,370],[750,500],[770,590],[870,620],[950,690],[975,800],[1000,1023],[30,1023],[70,850],[130,740],[240,660],[265,540],[320,380],[365,200],[420,110]],np.int32)
a=np.zeros((H,W),np.uint8); cv2.fillPoly(a,[dis],1); a=cv2.dilate(a,np.ones((25,25),np.uint8)); m[a==0]=cv2.GC_BGD
b=np.zeros((H,W),np.uint8); cv2.fillPoly(b,[ic],1); b=cv2.erode(b,np.ones((9,9),np.uint8)); d=np.zeros((H,W),np.uint8); cv2.fillPoly(d,[dis],1); m[d==1]=cv2.GC_PR_FGD; m[b==1]=cv2.GC_FGD
g=np.clip((im/255.)**.6*255,0,255).astype(np.uint8)
cv2.grabCut(g,m,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
f=((m==1)|(m==3)).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(f); f=(l==1+np.argmax(s[1:,4])).astype(np.uint8); f=cv2.morphologyEx(f,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); f=cv2.morphologyEx(f,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
al=cv2.GaussianBlur(f.astype(np.float32),(0,0),1.6); al=np.clip((al-.42)/.5,0,1)
# arka plan: savaşçının yeri çevreden doldurulur, simetrik motif ve kıvılcımlar kalır
bg=cv2.inpaint(cv2.resize(im,(512,512),interpolation=cv2.INTER_AREA),cv2.resize(cv2.dilate(f,np.ones((21,21),np.uint8)),(512,512),interpolation=cv2.INTER_NEAREST),5,cv2.INPAINT_TELEA); bg=cv2.resize(bg,(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32); k=cv2.GaussianBlur(cv2.dilate(f,np.ones((25,25),np.uint8)).astype(np.float32),(0,0),5)[...,None]; bg=im*(1-k)+cv2.GaussianBlur(bg,(0,0),4)*k
S=1536
u=cv2.resize(im,(S,S),interpolation=cv2.INTER_LANCZOS4).astype(np.float32); u=np.clip(u+(u-cv2.GaussianBlur(u,(0,0),1.5))*.7,0,255); A=cv2.resize(al,(S,S),interpolation=cv2.INTER_CUBIC).clip(0,1)
o=np.dstack([u[...,::-1],A*255]).round().astype(np.uint8); o[A<=0,:3]=o[A<=0,:3]//4
Image.fromarray(o,'RGBA').save('assets/acilis_s.webp',quality=86,alpha_quality=92,method=6)
Image.fromarray(bg.clip(0,255).astype(np.uint8)[...,::-1]).save('assets/acilis_z.webp',quality=84,method=6)
t=np.zeros((S,S,3),np.float32)+(150,60,190); cv2.imwrite('/tmp/kes.jpg',np.hstack([cv2.resize((u*A[...,None]+t*(1-A[...,None])).astype(np.uint8),(900,900)),cv2.resize(bg.astype(np.uint8),(900,900))]))
