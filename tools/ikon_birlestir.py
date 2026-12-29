# katmanları birleştirir: zemin, sancak, hilal, savaşçı -> 1024 ikon + uyarlanabilir katmanlar
import cv2,numpy as np; N=1536; R=lambda f:cv2.resize(cv2.imread(f,-1),(N,N),interpolation=cv2.INTER_AREA).astype(np.float32)/255
w,h,b=[R(f'/tmp/ik_{k}.png') for k in 'whb']; W0=w.copy(); sat=W0[:,:,2]-np.minimum(W0[:,:,0],W0[:,:,1]); kir=((W0[:,:,1]<W0[:,:,2]*.62)&(np.mgrid[0:N,0:N][0]<800)&(W0[:,:,2]>.35)).astype(np.float32); kir=cv2.morphologyEx(kir,cv2.MORPH_OPEN,np.ones((2,2)));  kir[:,:]*=(np.mgrid[0:N,0:N][0]<700)&(np.mgrid[0:N,0:N][1]>540); 
yy,xx=np.mgrid[0:N,0:N].astype(np.float32)/N*1.5-.25
r=np.hypot(xx-.50,yy-.44); g=np.clip(1-r/.80,0,1)[...,None]; BG=np.array([.050,.040,.075])*(1-g**1.2)+np.array([.10,.20,.66])*g**1.5   # BGR: koyu zemin, ortada kor kızılı
def ov(A,L,k=1.,t=1.): a=L[:,:,3:]*k; return A*(1-a)+L[:,:,:3]*t*a
def golge(A,L,dx,dy,s,k): a=cv2.GaussianBlur(np.roll(np.roll(L[:,:,3],dx,1),dy,0),(0,0),s)[...,None]*k; return A*(1-a)
A=ov(BG,b,1.,.62); hal=cv2.GaussianBlur(h[:,:,3],(0,0),46)[...,None]; A=1-(1-A)*(1-hal*np.array([.05,.24,.55])*.95); A=golge(A,h,0,10,14,.45); A=ov(A,h,1.,1.0); yuz=np.zeros((N,N),np.float32); cv2.fillPoly(yuz,[(np.array([[318,249],[352,249],[356,300],[350,372],[262,372],[272,344],[296,328],[312,290]])*920/512+[285,300]).astype(np.int32)],1.); yuz=cv2.GaussianBlur(yuz,(0,0),3)[...,None]; L=w[:,:,:3]@np.array([.11,.55,.34],np.float32); L=L[...,None]; w[:,:,:3]=np.clip((L+(w[:,:,:3]-L)*np.array([.30]))*np.array([1.10,.97,.95]),0,1); w[:,:,:3]=np.where(kir[...,None]>0,W0[:,:,:3],w[:,:,:3]); w[:,:,:3]=np.clip(w[:,:,:3]*(1-yuz)+W0[:,:,:3]*np.array([1.25,1.3,1.35])*yuz,0,1); A=golge(A,w,-6,8,22,.62); A=ov(A,w,1.,1.0)
bl=cv2.GaussianBlur(np.clip(A-.62,0,1),(0,0),18); A=np.clip(A+bl*.55,0,1); v=np.clip(1.12-.42*np.hypot(xx-.5,yy-.46)**1.6,0,1)[...,None]; A=np.clip(A*v,0,1); out=(A*255).astype(np.uint8); cv2.imwrite('/home/claude/game/work/ikon_genis.png',out); out=cv2.resize(out[300:1220,285:1205],(1024,1024),interpolation=cv2.INTER_AREA); cv2.imwrite('/home/claude/game/work/ikon1024.png',out)
S=[cv2.resize(out,(k,k),interpolation=cv2.INTER_AREA) for k in(512,192,96,48)]; T=np.full((512,512+192+96+48+40,3),40,np.uint8); x=0
for q in S: T[:q.shape[0],x:x+q.shape[1]]=q; x+=q.shape[1]+10
cv2.imwrite('/home/claude/game/shots/ik.png',T)
