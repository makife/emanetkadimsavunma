# Yeni mekânların dokuları: ahşap, otağ kumaşı, yelken bezi, halı, toprak, kurşun, sancak
src=open('tools/textures.py').read(); src=src[:src.index('# --- ortak')].replace('N=1024','N=512'); exec(src)
import sys
# ahşap 1 m, damar x boyunca
g=spec(1.1,2,200,aniso=(.05,1),s=101); g2=spec(1.6,1,20,aniso=(.10,1),s=102); f=spec(.5,60,250,aniso=(.1,1),s=103); ck=ss(1.5,2.4,spec(1.2,4,160,aniso=(.03,1),s=104))
c=mix(C(.33,.205,.115),C(.21,.125,.07),ss(-1.2,1.4,g+.6*g2)); c=mix(c,C(.40,.34,.27),.35*ss(.4,2,spec(1.5,2,30,s=105))); c*=(1+.06*f)[...,None]; c=mix(c,c*.28,ck)
save('wood',c,.0010*g+.0003*f-.003*ck,.74+.05*f+.1*ck,0.,1.,1.)
# otağ kumaşı: kırmızı zemin, altın rumî madalyon ve kemerli bordür, 2 m
u,v=X*2,Y*2; gold=np.zeros((N,N)); teal=np.zeros((N,N))
for ox,oy in((.25,.25),(.75,.75)):
    px=(((X-ox+.5)%1)-.5)*4; py=(((Y-oy+.5)%1)-.5)*4; r=np.hypot(px,py*.78); th=np.arctan2(py*.78,px)
    m=.62+.07*np.abs(np.cos(th*4))**.6; gold=np.maximum(gold,ss(.035,.018,np.abs(r-m))); gold=np.maximum(gold,ss(.018,.008,np.abs(r-m*.86))); teal=np.maximum(teal,ss(.01,-.01,r-.24)); gold=np.maximum(gold,ss(.012,-.004,r-(.15+.07*np.cos(th*8)))*ss(.03,.05,r))
    for k in range(8):
        a=k*np.pi/4; q=np.abs(((th-a+np.pi)%(2*np.pi))-np.pi); gold=np.maximum(gold,ss(.012,-.006,np.hypot((r-.40)*.9,q*r)-.075*(1-.5*ss(.36,.48,r)))); gold=np.maximum(gold,ss(.016,.006,np.abs(q*r-.035*np.sin((r-.25)*16)))*ss(.24,.27,r)*ss(.56,.53,r))
w=np.sin((X+Y)*2*np.pi*128); b=spec(1.6,1,24,s=111)
c=mix(C(.42,.040,.034),C(.30,.020,.024),ss(-1.2,1.4,b)); c=mix(c,C(.03,.21,.22),teal*(1-gold)); c=mix(c,C(.80,.58,.26),gold*.92); c*=(1+.05*w)[...,None]
save('tent',c,.0004*w+.0025*gaussian_filter(gold,1,mode='wrap')+.004*b*.3,.72-.22*gold,gold*.35,1.,2.)
w=np.sin(X*2*np.pi*96)*.5+np.sin(Y*2*np.pi*96)*.5; b=spec(1.6,1,30,s=121); st=ss(.012,.0,np.abs(((X*2)%1)-.5)-.10)
c=mix(C(.66,.58,.44),C(.52,.44,.32),ss(-1.2,1.5,b)); c=mix(c,C(.12,.24,.17),st*.9); c*=(1+.05*w)[...,None]; save('canvas',c,.0005*w+.002*b*.4,.86+.02*w,0.,1.,2.)
# halı: tek parça (0..1)
gx=np.minimum(X,1-X); gy=np.minimum(Y,1-Y); e=np.minimum(gx,gy*1.7); c=np.zeros((N,N,3))+C(.30,.032,.030); c=np.where((e<.13)[...,None],C(.045,.075,.19),c); rs=lambda k,a:((k*a)%1)-.5
bd=(e>.02)&(e<.11); t=np.where(gx<gy*1.7,Y*14,X*9); q=np.hypot(rs(t,1),(e-.065)*14); c=np.where((bd&(q<.30))[...,None],C(.62,.46,.22),c); c=np.where((bd&(q<.15))[...,None],C(.42,.05,.04),c)
for lo,hi in((.0,.012),(.115,.128),(.128,.134)): c=np.where(((e>=lo)&(e<hi))[...,None],C(.66,.52,.30) if hi<.13 else C(.06,.05,.05),c)
px=(X-.5)*2;py=(Y-.5)*2; r=np.abs(px)*1.25+np.abs(py)*.95; th=np.arctan2(py,px); R=np.hypot(px,py*.72)
c=np.where(((R<.46+.05*np.cos(th*16)))[...,None],C(.05,.10,.22),c); c=np.where((R<.37+.04*np.cos(th*8))[...,None],C(.58,.44,.22),c); c=np.where((R<.31+.05*np.cos(th*8+np.pi))[...,None],C(.34,.035,.03),c); c=np.where((R<.12+.035*np.cos(th*8))[...,None],C(.62,.52,.34),c)
k=(np.sin(X*np.pi*22)*np.sin(Y*np.pi*32)>.72)&(e>.14)&(R>.53); c=np.where(k[...,None],C(.58,.42,.18),c); b=spec(1.4,1,40,s=131); kn=np.sin(X*2*np.pi*128)*np.sin(Y*2*np.pi*128)
c=cv2.GaussianBlur(c,(3,3),.7)*(1+.07*b+.08*kn)[...,None]; save('carpet',c,.0006*kn+.0005*b,.93+.02*b,0.,1.,1.)
# toprak 3 m
big=spec(1.7,1,30,s=141);md=spec(1.2,5,120,s=142);fn=spec(.5,60,250,s=143);d,_=worley(900,144);peb=ss(.30,.12,d[0]+.05*md)*ss(-.1,1.2,spec(1.5,2,30,s=145)); grs=ss(.5,1.8,spec(1.3,3,90,s=146))
c=mix(C(.31,.225,.145),C(.215,.150,.095),ss(-1.3,1.4,big+.5*md)); c=mix(c,C(.42,.36,.28),.8*peb); c=mix(c,C(.17,.165,.07),.55*grs); c*=(1+.07*fn)[...,None]; save('dirt',c,.004*big*.5+.003*md+.0007*fn+.010*peb,.93-.1*peb,0.,1.1,3.)
b=spec(1.4,2,60,s=151); c=mix(C(.30,.32,.34),C(.19,.205,.22),ss(-1.2,1.4,b)); c=mix(c,C(.46,.47,.46),.4*ss(.8,2,spec(1.3,3,90,s=152))); save('lead',c,.0008*b+.0002*spec(.6,20,200,s=153),.52+.08*b*.5,.8,1.,1.)
# sancak (2:3, u boyunca uçuş): kızıl zemin, altın hilaller ve bordür
W_,H_=768,512; yy,xx=np.mgrid[0:H_,0:W_]; x=xx/H_;y=yy/H_; g=np.zeros((H_,W_)); cr=lambda cx,cy,R:ss(.004,-.004,np.hypot(x-cx,y-cy)-R)*(1-ss(.004,-.004,np.hypot(x-cx-R*.36,y-cy)-R*.80))
for cx,cy,R in((.62,.5,.20),(1.10,.28,.10),(1.10,.72,.10)): g=np.maximum(g,cr(cx,cy,R))
for cx,cy in((.70,.5),(1.13,.28),(1.13,.72)):
    s_=.085 if cy==.5 else .042; a=np.arctan2(y-cy,x-cx); rr=np.hypot(x-cx,y-cy); g=np.maximum(g,ss(.004,-.004,rr-s_*(.62+.38*np.cos(a*8))))
e=np.minimum(np.minimum(y,1-y),np.minimum(x,1.5-x)); g=np.maximum(g,ss(.004,0,np.abs(e-.045)-.010)); g=np.maximum(g,ss(.003,0,np.abs(e-.075)-.004)); t=np.where(np.minimum(y,1-y)<np.minimum(x,1.5-x),x,y); g=np.maximum(g,ss(.004,-.002,np.hypot(((t*14)%1-.5)/14,e-.022)-.012))
n=cv2.resize(b,(W_,H_)); c=np.zeros((H_,W_,3))+C(.50,.030,.032); c*=(1+.10*n)[...,None]; c=c*(1-g[...,None])+C(.86,.63,.27)*g[...,None]; cv2.imwrite('assets/sancak.jpg',(np.clip(c,0,1)*255).astype(np.uint8)[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,88])
