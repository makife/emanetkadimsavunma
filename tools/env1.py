# Rasathane'nin zengin hâli: env.py'deki yapıya mukarnas, yivli sütun, sağır kemer, oyma kuşak ve kırık taş ekler; üç malzeme: taş, çini, oyma
import env; from zengin import *; import zengin
A=env.A; rnd.seed(771); FI=[]; LMP=[(0,0,4.1,900)]
bordur(A,8.55,8.90,110,(TI,S,RE,S),.018) ; bordur(A,5.05,5.30,64,(RE,S),.35) if 0 else None
G=(-1.95,1.19,-1.6)
for a in(.62,-.62,2.55,-2.55,1.75): 
    if env.ztop(a)<3 : continue
    x,y=fl(a,12.1); h=rnd.uniform(1.4,3.4); yivli(A,x,y,0,h,.33,S,True,a*5); moloz(A,a+.10,11.8,4,.4,S,(.10,.34))
for a in(2.2,-2.3,-.95,.95): kasnak(A,*fl(a,11.9),.32,rnd.uniform(.8,1.3),a*3,S); moloz(A,a-.1,12.1,5,.5,S,(.08,.35))
W=lambda u,v,d:((12.97-d)*sin(u/13),(12.97-d)*cos(u/13),v)
for i in range(12):   # ayak üstlerinde mukarnas konsol ve oyma levha
    for o in(-.5,):
        a=((i+.5)/12*2*pi+pi)%(2*pi)-pi; u=a*13; zt=min(env.ztop(a-.03),env.ztop(a+.03))
        if zt>5.6: mukarnas(A,W,u-.55,u+.55,4.35,3,.22,.18,.07,S)
        if zt>3.2: prism(A,box(u-.34,1.0,u+.34,2.9),W,.05,-.05,.015,RE,lambda p,q:(p*.66,q*.66)); cerceve(A,W,u-.34,1.0,u+.34,2.9,.07,.08,-.05,S); prism(A,box(u-.52,.0,u+.52,.55),W,.12,-.05,.04,S)
for i in range(16): a=(i+.5)/16*2*pi; lathe(A,[(0,0),(.16,0),(.17,.05),(.12,.10),(.14,.16),(.05,.20),(0,.22)],(*fl(a,4.55),.36),S,12)   # havuz kenarında taş başlıklar
def th(x,y):
    r=math.hypot(x,y); a=math.atan2(x,y); q=r+4*fbm(x*.09,y*.09,3)+2.5*noise(a*3,5); s=min(1,max(0,(q-19)/16)); s=s*s*(3-2*s); rid=lambda f,z:1-abs(fbm(x*f+3,y*f+7,z,5))*2.2
    h=-.28+.35*fbm(x*.5,y*.5,1)*min(1,(r-14)/3)-s*(58+16*rid(.03,2))+s*(1-min(1,max(0,(q-60)/40)))*7*rid(.12,9); m=min(1,max(0,(r-170)/330)); m=m*m*(3-2*m); return h+m*(max(0,rid(.0042,4)-.15)**1.6*205*(.75+.35*sin(a*2+1)))+m*(16*rid(.018,6)+5*rid(.05,2))
zengin._run('env1',A,th,0,LMP,[],None,[],rad=(14.2,900,260,150),grass=(0,1),inner=14)
