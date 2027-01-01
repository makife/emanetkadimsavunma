# Türk bayrağı (2893 sayılı kanundaki oranlar) → assets/bayrak.jpg
import numpy as np,cv2,math
H=1024; W=1536; S=3; y,x=np.mgrid[0:H*S,0:W*S].astype(np.float32); x=(x+.5)/(H*S); y=(y+.5)/(H*S)-.5
ay=(np.hypot(x-.5,y)<.25)&~(np.hypot(x-.5625,y)<.2); cx=.5625-.2+1/3+.125; P=[(cx+.125*r*math.cos(math.pi+i*math.pi/5),.125*r*math.sin(math.pi+i*math.pi/5)) for i in range(10) for r in[(1,math.sin(math.pi/10)/math.sin(3*math.pi/10))[i%2]]]
m=ay.astype(np.uint8)*255; cv2.fillPoly(m,[np.array([[(px*H*S),((py+.5)*H*S)] for px,py in P]).round().astype(np.int32)],255); m=cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA)[...,None]/255.
r=np.random.default_rng(1); d=1+.05*(np.sin(np.arange(W)*2.1)[None,:,None]*np.sin(np.arange(H)*2.1)[:,None,None]); im=(np.array([23,10,227.])*(1-m)+np.array([246,248,250.])*m)*d*.97; cv2.imwrite('assets/bayrak.jpg',np.clip(im,0,255).astype(np.uint8),[1,90])
