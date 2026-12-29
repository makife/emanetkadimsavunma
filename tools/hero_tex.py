# Savaşçının döşenebilir dokuları (512): örme zincir, çintemani brokar, deri, altın kakma çelik
import re,sys
src=open('tools/textures.py').read(); src=src[:src.index('# --- ortak')].replace('N=1024','N=512'); exec(src)
_w=cv2.imwrite
def S(name,*a,**k): save('h_'+name,*a,**k)
# zincir: 8x8 halka sırası, dönüşümlü (0.08 m)
K=8; h=np.zeros((N,N)); idx=np.zeros((N,N))
for row in range(-1,K*2+2):
    for par in(0,1):
        cy=(row+.5)/(K*2); 
        for cx in ((np.arange(K+2)-.5+ (row%2)*.5)/K):
            dx=(X-cx)*K; dy=(Y-cy)*K; r=np.hypot(dx,dy*1.12); ring=1-((r-.40)/.115)**2; m=ring>0
            tilt=.5+.5*np.clip(dy/.5*(1 if row%2 else -1),-1,1); z=np.sqrt(np.clip(ring,0,1))*.5+tilt*.5; z=np.where(m,z,0); up=z>h; h=np.where(up,z,h)
        break
hg=gaussian_filter(h,.7,mode='wrap'); g=ss(.05,.5,hg); n1=spec(1.2,3,60,s=3)
c=mix(C(.035,.032,.030),mix(C(.50,.50,.50),C(.36,.33,.30),ss(.2,1.6,n1)),g); c=mix(c,C(.30,.17,.09),.35*ss(1.0,2.2,spec(1.4,3,80,s=5)))
S('mail',c,hg*.0021,.36+.25*(1-g)+.05*n1*.5,g,1.0,.08,aoS=1.2)
# brokar: koyu kırmızı ipek, altın çintemani (üç benek ve kaplan çizgisi), 0.30 m
def rot(x,y,a): return x*np.cos(a)-y*np.sin(a),x*np.sin(a)+y*np.cos(a)
gold=np.zeros((N,N)); blue=np.zeros((N,N))
for ox,oy in((0,0),(.5,.5)):
    px=((X-ox+.5)%1)-.5; py=((Y-oy+.5)%1)-.5
    for bx,by in((0,-.105),(-.095,.05),(.095,.05)):
        r=np.hypot(px-bx,py-by); r2=np.hypot(px-bx-.018,py-by-.022); gold=np.maximum(gold,ss(.074,.070,r)*(1-ss(.046,.042,r2))); r3=np.hypot(px-bx-.028,py-by-.032); gold=np.maximum(gold,ss(.022,.018,r3)); blue=np.maximum(blue,ss(.046,.042,r2)*ss(.018,.022,r3))
    for s in(0,1):
        yy=py-.175-s*.055; w=.020*np.cos(px*np.pi/.42)**2*(np.abs(px)<.21); gold=np.maximum(gold,ss(.0,.005,w-np.abs(yy+.022*np.sin(px*15))))
weave=np.sin(X*2*np.pi*128)*.5+np.sin((Y+X)*2*np.pi*64)*.5; tw=np.sin((X*96+Y*96)*2*np.pi)
c=mix(C(.33,.030,.028),C(.23,.016,.020),ss(-1,1.5,spec(1.6,2,30,s=8))); c*=(1+.10*tw)[...,None]; c=mix(c,C(.045,.09,.20),blue); c=mix(c,C(.80,.58,.25)*(1),gold*(.88+.12*weave))
S('silk',c,.00035*tw+.0011*gaussian_filter(gold,1.2,mode='wrap')+.0002*weave,.62-.24*gold+.05*tw,gold*.75,1.0,.30)
# deri 0.25 m
d,_=worley(1500,s=11); cell=ss(.0,.28,d[1]-d[0]); b=spec(1.5,2,40,s=12); cr=ss(.03,0,np.abs(spec(1.7,2,24,s=13)))*ss(.2,1.2,spec(1.5,2,20,s=14))
c=mix(C(.17,.085,.045),C(.26,.14,.075),ss(-1.4,1.4,b)); c=mix(c,c*.45,.5*(1-cell)+.4*cr); c=mix(c,C(.38,.25,.15),.35*ss(1.,2.2,spec(1.2,4,120,s=15)))
S('leather',c,.0007*cell+.0004*b-.0006*cr,.52+.14*(1-cell)+.05*b,0.,1.0,.25)
# çelik: altın kakma rumî kıvrım + yıldız, 0.20 m
b=spec(1.5,2,40,s=21); br=spec(.8,10,250,aniso=(.08,1),s=22); g=np.zeros((N,N))
for ox,oy,sg in((0,0,1),(.5,.5,-1)):
    px=((X-ox+.5)%1)-.5; py=((Y-oy+.5)%1)-.5; r=np.hypot(px,py); th=np.arctan2(py,px)
    for a0 in range(4):
        t=th*sg+a0*np.pi/2; sp=np.abs(((t/(2*np.pi)*1.0-r*2.1+10)%1)-.5); g=np.maximum(g,ss(.030,.012,sp*r*2.6)*ss(.36,.34,r)*ss(.10,.12,r))
    lf=.055+.028*np.cos(8*th); g=np.maximum(g,ss(.004,-.004,r-lf)*ss(.0,.01,r-.022)); g=np.maximum(g,ss(.006,.002,np.abs(r-.355)))
    lr=((th/(2*np.pi)*12)%1-.5)*2; g=np.maximum(g,ss(.0,.02,.035-np.hypot((r-.245)*1.,lr*r*.26*1.6)))
g=gaussian_filter(g,.6,mode='wrap'); wear=ss(.7,1.8,spec(1.4,3,90,s=23)); g*=1-.75*wear; rust=ss(1.5,2.5,spec(1.4,4,140,s=24))
c=mix(C(.60,.60,.60),C(.44,.43,.42),ss(-1.4,1.4,b)); c=mix(c,C(.86,.62,.27),g); c=mix(c,C(.24,.13,.07),.6*rust)
S('steel',c,.00010*br+.0006*g-.0006*rust+.0001*spec(.8,20,200,s=26),.27+.05*b*.5+.10*wear+.35*rust-.03*g,1-.8*rust,1.0,.20)

# yün/keten dokuma 0.12 m (rengi köşe renginden gelir)
a=np.sin(X*2*np.pi*48)*np.sign(np.sin(Y*2*np.pi*24)); b2=np.sin(Y*2*np.pi*48)*np.sign(np.sin(X*2*np.pi*24)); f=spec(.7,20,250,s=31); b=spec(1.5,2,30,s=32)
c=np.ones((N,N,3))*.62; c*=(1+.10*np.maximum(a,b2)+.05*f+.09*b)[...,None]
S('wool',c,.00016*np.maximum(a,b2)+.00005*f,.86+.03*f,0.,1.0,.12)
