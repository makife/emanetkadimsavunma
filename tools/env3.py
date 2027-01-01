# 3. mekân: Otağ-ı Hümayun. Mehtapta ordugâh; savunulan: sancak
from scene_lib import *
bpy.ops.wm.read_factory_settings(use_empty=True); rnd.seed(33); A=Acc(); S,TI,RE,WO,TE,CV,CP,DI,LE,GO=range(10)
gz=lambda x,y:.05*fbm(x*.45,y*.45,2)*min(1,max(0,(math.hypot(x,y)-2)/3))
R_=[1.2+i*.62 for i in range(30)]; n=72; P=[[(r*sin(j*2*pi/n),r*cos(j*2*pi/n),gz(r*sin(j*2*pi/n),r*cos(j*2*pi/n))-.02) for j in range(n)] for r in R_]
f0=len(A.f); grid(A,P,lambda i,j:(R_[i]*sin(j*2*pi/n)*.33,R_[i]*cos(j*2*pi/n)*.33),DI,[[(.6,0,.2,1)]*n]*len(R_),closeu=True)
# sancak kaidesi: sekizgen taş basamak + çini kuşak
for r0,h0,h1 in((1.75,-.1,.20),(1.35,.20,.42),(.95,.42,.62)):
    for i in range(8):
        a0,a1=i/8*2*pi+pi/8,(i+1)/8*2*pi+pi/8; q=lambda r,a:(r*sin(a),r*cos(a)); prism(A,Polygon([q(.0+.05,a0),q(r0,a0),q(r0,a1),q(.05,a1)]),lambda u,v,d:(u,v,d),h1,h0,.03)
lathe(A,[(.0,.62),(.42,.62),(.42,.70),(.34,.76),(.26,.90),(.24,1.05),(.30,1.12),(.30,1.20),(.12,1.24),(0,1.24)],(0,0,0),S,16,tint=.8); rod(A,(0,0,1.2),(0,0,6.1),.065,WO,12,r2=.045)
for z in(1.6,2.6,5.95): lathe(A,[(.060,-.05),(.095,-.03),(.10,0),(.095,.03),(.055,.05)],(0,0,z),GO,14)
alem(A,(0,0,6.1),2.0)
# halılar
def carpet(x,y,w,h,a,z=.022):
    c,s=cos(a),sin(a); m=8; k=12; f=lambda u,v:(x+(u-.5)*w*c-(v-.5)*h*s,y+(u-.5)*w*s+(v-.5)*h*c); P=[[(*f(i/m,j/k),max(gz(*f(i/m,j/k))-.02,-.06)+z+.006*sin(i*2+j)) for i in range(m+1)] for j in range(k+1)]; grid(A,P,lambda i,j:(j/m,i/k),CP,[[(.8,0,0,1)]*(m+1)]*(k+1))
    for E in([P[0],1],[P[-1],-1]): pass
for y in(3.9,7.0): carpet(0,y,2.0,2.9,rnd.gauss(0,.03))
carpet(-3.4,-2.2,1.9,2.7,.6); carpet(3.3,2.0,1.8,2.6,-.5); carpet(3.0,-3.8,1.9,2.7,.25)
# OTAĞ: dalgalı saçaklı, üç tepeli büyük çadır
OY=13.6; ax_,ay_=5.4,3.5
def otag(cx,cy,ax,ay,wh,pk,op,m,per,seg=112,inner=True):
    def pt(t,v,o=0.):  # v 0..1 duvar, 1..2 çatı ; t=pi açıklık yönü (-y)
        sc=abs(sin(t*per/2)); cu=1+.022*sc; 
        if v<=1: r=(1+.03*(1-v))*cu; z=wh*v
        else: q=v-1; r=(1-q)**1.0*(1+.0)*cu*(1+.07*(1-q)**8)+.015; z=wh+pk*(q**1.55*.9+q*.1)
        return np.array([cx+sin(t)*(ax*r-o),cy+cos(t)*(ay*r-o),z])
    a0=pi+op; a1=3*pi-op; vs=[0,.15,.4,.7,.93,1.]; 
    for o,fl in((0.,True),(.05,False)):
        if o and not inner: continue
        grid(A,[[pt(a0+(a1-a0)*j/seg,v,o) for j in range(seg+1)] for v in vs],lambda i,j:(j/seg*per/2*.5*(a1-a0)/(2*pi),vs[i]*wh*.5),m,[[(.75,0,.4*(1-v),1)]*(seg+1) for v in vs],flip=fl); rv=[1.,1.04]+[1+(.04+.96*q/12) for q in range(1,13)]
        grid(A,[[pt(j/seg*2*pi,v,o) for j in range(seg)] for v in rv],lambda i,j:(j/seg*per/4,(rv[i]-1)*2.2),m,[[(.85,0,0,1)]*seg for v in rv],closeu=True,flip=fl)
    # saçak
    for o,fl in((-.05,True),(-.03,False)): grid(A,[[pt(j/(seg*2)*2*pi,1.01,o-.05)+np.array([0,0,-(.0 if v==0 else (.22+.24*abs(sin(j/(seg*2)*per*2*pi/2)))*v)]) for j in range(seg*2)] for v in(0,.5,1)],lambda i,j:(j/seg*per/4,i*.12+.42),m,[[(1.,0,0,1)]*(seg*2)]*3,closeu=True,flip=fl)
    P=[[pt(j/seg*2*pi,1.0,-.075)+np.array([0,0,dz]) for j in range(seg)] for dz in(-.045,.0,.045)]; grid(A,P,lambda i,j:(j*.1,i*.1),GO,[[(1,0,0,1)]*seg]*3,closeu=True)
    lathe(A,[(0,-.1),(.16,-.08),(.13,.02),(.05,.08),(0,.1)],(cx,cy,wh+pk),GO,12); alem(A,(cx,cy,wh+pk+.03),1.6)
    return pt
pt=otag(0,OY,ax_,ay_,3.0,3.4,D2(34),TE,28)
for s in(-1,1):   # toplanmış perdeler ve direkler
    b=pt(pi+s*D2(34),0); rod(A,(b[0],b[1]-.1,0),(b[0]+s*0,b[1]-.1,3.1),.06,WO,10); lathe(A,[(0,0),(.09,.03),(.05,.10),(.08,.17),(0,.24)],(b[0],b[1]-.1,3.1),GO,10)
    lathe(A,[(.12,0.02),(.26,.3),(.22,.9),(.12,1.35),(.20,1.7),(.34,2.4),(.40,2.95)],(b[0]-s*.05,b[1]+.12,0),TE,14,uvs=.5,tint=.6); lathe(A,[(.135,-.04),(.165,0),(.135,.04)],(b[0]-s*.05,b[1]+.12,1.35),GO,14)
# iç: taht (sedir), halı, yastık, sandık
carpet(0,OY-.6,3.4,3.6,0,.03); bx(A,(0,OY+1.5,.24),(3.2,1.3,.48),WO,bev=.03,tint=.3); bx(A,(0,OY+1.45,.56),(3.1,1.2,.18),TE,bev=.07,uvs=.5); bx(A,(0,OY+2.05,1.0),(3.1,.24,.75),TE,bev=.09,uvs=.5); 
for x in(-1.35,1.35): bx(A,(x,OY+1.5,.78),(.34,1.1,.28),TE,bev=.10,uvs=.5)
for x in(-1.6,1.6): lathe(A,[(0,0),(.09,.02),(.05,.12),(.07,.5),(.05,.9),(.10,1.02),(.0,1.05)],(x*1.25,OY+.8,0),GO,12)
# diğer çadırlar
TN=[(1.02,14.6,2.2,CV),(1.62,14.4,2.0,TE),(2.18,14.8,2.3,CV),(-1.02,14.6,2.2,CV),(-1.62,14.5,2.0,TE),(-2.18,14.7,2.3,CV),(2.86,15.0,2.1,TE)]
for ph,r,s,m in TN:
    cx,cy=r*sin(ph),r*cos(ph); n0=len(A.v); ptt=otag(0,0,s,s,1.5,2.5,D2(20),m,16,48); lathe(A,[(0,0),(s*.96,.0),(s*.96,.02),(0,.02)],(0,0,0),DI,20,tint=.1); an=math.atan2(-cx,-cy)+pi; c_,s_=cos(-an),sin(-an); A.v[n0:]=[(cx+x*c_-y*s_,cy+x*s_+y*c_,z) for x,y,z in A.v[n0:]]
    for i in range(10):
        t=i/10*2*pi+.3; p=(cx+sin(t)*s*1.03,cy+cos(t)*s*1.03,1.5); q=(cx+sin(t)*(s+1.15),cy+cos(t)*(s+1.15),.05)
        if math.hypot(q[0],q[1])<12.4: continue
        rod(A,p,q,.012,CV,4); rod(A,(q[0],q[1],-.1),(q[0]+sin(t)*.05,q[1]+cos(t)*.05,.22),.03,WO,5)
# tuğlar: at kuyruğu
for ph,r in((.40,9.6),(-.40,9.6),(.62,10.4),(-.62,10.4)):
    x,y=r*sin(ph),r*cos(ph); rod(A,(x,y,-.1),(x,y,4.1),.045,WO,8,r2=.035); lathe(A,[(0,-.04),(.10,.0),(.13,.09),(.10,.18),(.04,.22),(0,.23)],(x,y,4.1),GO,14); alem(A,(x,y,4.32),.8)
    for k,zz in enumerate((3.95,3.45)):
        lathe(A,[(.05,-.03),(.085,0),(.05,.03)],(x,y,zz),GO,12)
        for i in range(11): t=i/11*2*pi+k; g=.05+.09*rnd.random(); grid(A,[[tuple(np.array([x+sin(t)*(.055+g*sin(pi*min(1,v/3.2)))+cos(t)*w_*.022*(1-v/4.4),y+cos(t)*(.055+g*sin(pi*min(1,v/3.2)))-sin(t)*w_*.022*(1-v/4.4),zz-v*.17])) for w_ in(-1,1)] for v in range(5)],lambda i_,j:(i_*.1,j*.03),TE if k==0 else LE,[[(.2,0,.0,1)]*2]*5); grid(A,[[tuple(np.array([x+sin(t)*(.05+g*sin(pi*min(1,v/3.2)))+cos(t)*w_*.022*(1-v/4.4),y+cos(t)*(.05+g*sin(pi*min(1,v/3.2)))-sin(t)*w_*.022*(1-v/4.4),zz-v*.17])) for w_ in(-1,1)] for v in range(5)],lambda i_,j:(i_*.1,j*.03),TE if k==0 else LE,[[(.2,0,.0,1)]*2]*5,flip=True)
# ateşler ve meşaleler
FI=[];LMP=[(0,OY-.4,2.3,260)]
for ph,r in((1.95,8.6),(-1.95,8.6),(3.05,9.2)):
    x,y=r*sin(ph),r*cos(ph)
    for i in range(9): t=i/9*2*pi; q=np.array([x+.55*sin(t),y+.55*cos(t),.05]); a=rnd.random()*3; lathe(A,[(0,-.12),(.13,-.08),(.17,.03),(.11,.13),(0,.16)],q,S,6,phase=a,tint=rnd.random()*.6)
    for i in range(5): t=i/5*2*pi+.3; rod(A,(x+.42*sin(t),y+.42*cos(t),.04),(x-.05*sin(t),y-.05*cos(t),.48),.055,WO,7,tint=.0)
    FI.append((x,y,.12,1.25)); LMP.append((x,y,.75,430))
for ph,r in((.27,11.0),(-.27,11.0),(1.32,11.2),(-1.32,11.2),(2.5,11.4),(-2.5,11.4)):
    x,y=r*sin(ph),r*cos(ph)
    for i in range(3): t=i/3*2*pi; rod(A,(x+.34*sin(t),y+.34*cos(t),-.05),(x-.05*sin(t),y-.05*cos(t),1.5),.028,WO,6)
    lathe(A,[(0,-.10),(.10,-.08),(.22,.08),(.24,.16),(.21,.16),(.12,.02),(0,.0)],(x,y,1.48),LE,12,tint=.2); FI.append((x,y,1.52,.70)); LMP.append((x,y,1.95,150))
# silahlıklar, kalkanlar, davullar, fıçı ve sandık
for ph,r in((.95,11.6),(-.95,11.6),(2.55,12.6)):
    x,y=r*sin(ph),r*cos(ph); a=-ph; X=np.array([cos(a),sin(a),0]); 
    for s in(-1,1): rod(A,np.array([x,y,0])+X*s*.85,np.array([x,y,1.25])+X*s*.85,.045,WO,7)
    rod(A,np.array([x,y,1.15])-X*.95,np.array([x,y,1.15])+X*.95,.035,WO,7)
    for i in range(6): b=np.array([x,y,0])+X*(-.7+.28*i); q=b+np.array([sin(ph)*.35,cos(ph)*.35,2.25]); rod(A,b-np.array([sin(ph),cos(ph),0])*.18,q,.017,WO,6); d=(q-b)/np.linalg.norm(q-b); rod(A,q,q+d*.30,.034,LE,4,r2=.002,tint=.9)
    for s in(-1,1): q=np.array([x,y,.55])+X*s*.45-np.array([sin(ph),cos(ph),0])*.16; nn=np.array([-sin(ph),-cos(ph),.35]);nn/=np.linalg.norm(nn);xx=np.cross([0,0,1],nn);xx/=np.linalg.norm(xx); lathe(A,[(.33,-.02),(.345,0),(.32,.02),(.24,.05),(.12,.075),(.10,.10),(.04,.13),(0,.14)],q,GO if s>0 else TE,20,np.stack([xx,np.cross(nn,xx),nn],1),2,tint=.7)
for x,y in((-2.9,9.4),(2.9,9.4)):  # kös
    lathe(A,[(0,.02),(.22,.05),(.46,.30),(.56,.62),(.57,.72),(.54,.74),(0,.75)],(x,y,.12),GO,22,uvs=1.5,tint=.4); lathe(A,[(0,.0),(.555,.0),(.565,.012),(.0,.016)],(x,y,.865),CV,22,tint=.9,uvs=.2)
    for i in range(12): t=i/12*2*pi; rod(A,(x+.57*sin(t),y+.57*cos(t),.84),(x+.42*sin(t+.26),y+.42*cos(t+.26),.36),.010,CV,4)
for x,y,s in((-7.4,9.0,.7),(7.6,8.7,.6),(6.9,9.3,.5),(-10.8,-6.4,.7)): bx(A,(x,y,s/2),(s*1.35,s*.85,s),WO,rnd.random()*2,bev=.03); 
for i in range(74):  # sivri kazıklı çit
    ph=i/74*2*pi; 
    if abs((ph+pi)%(2*pi)-pi)<.42 or any(abs(((ph-g)+pi)%(2*pi)-pi)<.13 for g in(.66,-.66,2.52,-2.52,1.32,-1.32)): continue
    r=17.3+.12*rnd.gauss(0,1); x,y=r*sin(ph),r*cos(ph); h=rnd.uniform(2.0,2.5); lathe(A,[(0,-.4),(.13,-.4),(.13,h),(.0,h+.36)],(x,y,0),WO,7,tint=rnd.random()*.7)
def th(x,y):
    r=math.hypot(x,y); rid=lambda f,z:1-abs(fbm(x*f+3,y*f+7,z,5))*2.2; s=min(1,max(0,(r-19)/30)); m=min(1,max(0,(r-150)/350)); return -.05+gz(x,y)*(r<20)-.10*min(1,max(0,(r-18)/2))+s*(2.2*fbm(x*.03,y*.03,3)+.5*fbm(x*.12,y*.12,3))-s*1.5+m*m*(3-2*m)*(max(0,rid(.0042,14)-.12)**1.5*190+8*rid(.02,6))
import zengin; zengin.start=None; _LV=[]; So_=Acc(); zengin.ENR['env3'](A,So_,FI,LMP,_LV)
json.dump([[x,z,-y,s] for x,y,z,s in FI][:32],open('work/env3_fires.json','w'))
finish(A,'env3',th,(-.50,.62,.60),(1.3,1.716,2.6),2,LMP,rad=(17.6,900,220,120),grass=(9000,.02),target=(0,0,6),soft=So_)
