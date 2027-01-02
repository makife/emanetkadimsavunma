# Atlı oyunun atı: anatomi, yumuşak birleşen uzaklık alanından örülür (kas, çene, göz çukuru, burun deliği), yele ve kuyruk telleri boyna yaslanarak dökülür.
# python3 tools/at.py → assets/at.json (yüksek), assets/at_lo.json (telefon düşük)
import numpy as np, json, base64, sys, os
from skimage import measure
rng=np.random.default_rng(7); F=np.float32
def sm(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def smax(a,b,k): return -smin(-a,-b,k)
from scipy.interpolate import PchipInterpolator, CubicSpline
# kontrol: [ileri, yukarı, yarı yükseklik, yarı genişlik]
def yol(K,n=180):
    K=np.array(K,float); d=np.r_[0,np.cumsum(np.hypot(*np.diff(K[:,:2],axis=0).T))]; s=np.linspace(0,d[-1],n); C=CubicSpline(d,K[:,:2])(s); R=PchipInterpolator(d,K[:,2:])(s); T=np.gradient(C,s,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; return dict(C=C.astype(F),R=R.astype(F),T=T.astype(F),s=s.astype(F),L=d[-1])
GOV=yol([[-1.09,1.265,.085,.065],[-1.02,1.25,.165,.130],[-.86,1.235,.258,.205],[-.6,1.220,.285,.240],[-.3,1.175,.300,.268],[0,1.135,.322,.268],[.22,1.125,.325,.225],[.38,1.135,.275,.175],[.47,1.155,.200,.135],[.515,1.17,.130,.10]])
BOY=yol([[.20,1.16,.33,.17],[.34,1.27,.285,.150],[.48,1.40,.232,.118],[.62,1.535,.190,.097],[.76,1.67,.158,.082],[.88,1.785,.134,.072],[.97,1.86,.105,.062]])
# baş yerel ekseni: a boyunca (ense→burun), v alın yönü
BP=np.array([.955,1.905]); ang=-.72; BA=np.array([np.cos(ang),np.sin(ang)]); BV=np.array([-BA[1],BA[0]])
HK=[(-.03,.040,-.075,.045),(.05,.082,-.150,.074),(.12,.098,-.178,.092),(.19,.104,-.172,.101),(.26,.095,-.142,.086),(.34,.078,-.100,.066),(.41,.063,-.078,.054),(.47,.056,-.070,.050),(.515,.049,-.062,.050),(.542,.040,-.052,.045),(.558,.026,-.036,.034)]
def hb(a,v): return BP+BA*a+BV*v
BAS=yol([[*hb(a,(t+b)/2),(t-b)/2,w] for a,t,b,w in HK],110)
def tup(Y,f,y,x,p=2.0,ek=None):
    C,R,T=Y['C'],Y['R'],Y['T']; n=len(C); out=np.empty(f.shape,F); S=np.empty(f.shape,F); V=np.empty(f.shape,F)
    for i in range(0,f.size,60000):
        q=slice(i,i+60000); df=f[q,None]-C[None,:,0]; dy=y[q,None]-C[None,:,1]; j=np.argmin(df*df+dy*dy,axis=1); a=df[np.arange(len(j)),j]; b=dy[np.arange(len(j)),j]; al=a*T[j,0]+b*T[j,1]; v=-a*T[j,1]+b*T[j,0]; h,w=R[j,0],R[j,1]; m=np.minimum(h,w); u=m*.75; uca=np.where(((j==n-1)&(al>0))|((j==0)&(al<0)),np.abs(al),0); r=(np.abs(v/h)**p+np.abs(x[q]/w)**p+(uca/u)**p)**(1/p); g=np.sqrt((v/h**2)**2+(x[q]/w**2)**2+(uca/u**2)**2)/np.maximum(r,1e-4); d=(r-1)/np.maximum(g,1/(np.maximum(h,w)*1.2)); out[q]=d; S[q]=Y['s'][j]; V[q]=np.arctan2(x[q]/w,v/h)
    return out,S,V
def elp(f,y,x,c,r,rot=0):
    a=f-c[0]; b=y-c[1]; z=x-c[2]
    if rot: cs,sn=np.cos(rot),np.sin(rot); a,b=a*cs+b*sn,-a*sn+b*cs
    k=np.sqrt((a/r[0])**2+(b/r[1])**2+(z/r[2])**2); g=np.sqrt((a/r[0]**2)**2+(b/r[1]**2)**2+(z/r[2]**2)**2); return k*(k-1)/np.maximum(g,1e-5)
def kap(f,y,x,p,q,r0,r1):
    p=np.array(p,F); q=np.array(q,F); d=q-p; t=np.clip(((f-p[0])*d[0]+(y-p[1])*d[1]+(x-p[2])*d[2])/(d@d),0,1); return np.sqrt((f-p[0]-d[0]*t)**2+(y-p[1]-d[1]*t)**2+(x-p[2]-d[2]*t)**2)-(r0+(r1-r0)*t)
H3=lambda a,v,x:(*hb(a,v),x)
def sdf(P,ayr=False):
    f,y,x=(P[:,i].astype(F) for i in range(3)); x=np.abs(x); g,sg,vg=tup(GOV,f,y,x,2.15); b,sb,vb=tup(BOY,f,y,x,2.0); h,sh,vh=tup(BAS,f,y,x,2.35)
    U=lambda d,k:None
    # gövde kasları
    g=smin(g,elp(f,y,x,(.17,1.455,0),(.25,.075,.045)),.07); g=smin(g,kap(f,y,x,(.14,1.43,.10),(.42,1.06,.150),.045,.045),.06); g=smin(g,elp(f,y,x,(.17,1.05,.215),(.17,.18,.065),-.5),.05); g=smin(g,elp(f,y,x,(.37,1.06,.085),(.125,.165,.072)),.035); g=smin(g,elp(f,y,x,(-.79,1.13,.135),(.24,.27,.100),.3),.08); g=smin(g,elp(f,y,x,(-.92,1.07,.115),(.115,.21,.070),-.1),.07); g=smin(g,kap(f,y,x,(-.90,.98,.135),(-.935,.68,.148),.090,.042),.07); g=smin(g,elp(f,y,x,(-.45,1.33,.14),(.10,.07,.10)),.08)
    # bacaklar
    L=kap(f,y,x,(.20,.98,.175),(.27,.53,.150),.100,.045); L=smin(L,elp(f,y,x,(.285,.52,.150),(.048,.062,.044)),.03); L=smin(L,kap(f,y,x,(.275,.50,.150),(.265,.20,.145),.034,.029),.03); L=smin(L,kap(f,y,x,(.235,.47,.150),(.235,.20,.145),.016,.015),.02); L=smin(L,elp(f,y,x,(.262,.175,.145),(.040,.042,.036)),.02); L=smin(L,kap(f,y,x,(.27,.16,.145),(.315,.075,.145),.030,.036),.02)
    A=kap(f,y,x,(-.68,1.0,.150),(-.90,.62,.150),.125,.056); A=smin(A,elp(f,y,x,(-.935,.57,.150),(.060,.070,.042),-.5),.03); A=smin(A,kap(f,y,x,(-.985,.63,.150),(-.90,.80,.155),.018,.03),.03); A=smin(A,kap(f,y,x,(-.935,.54,.150),(-.905,.20,.145),.038,.031),.03); A=smin(A,elp(f,y,x,(-.905,.18,.145),(.042,.044,.037)),.02); A=smin(A,kap(f,y,x,(-.90,.16,.145),(-.855,.075,.145),.031,.036),.02)
    for cx in (.325,-.845): t=np.maximum(np.abs(y-.037)-.037,0); rr=np.hypot(f-cx-.25*(.05-y),x-.145)-(.060-.22*y); q=np.maximum(rr,np.abs(y-.037)-.037); L=smin(L,q,.008) if cx>0 else L; A=smin(A,q,.008) if cx<0 else A
    g=smin(g,L,.07); g=smin(g,A,.08)
    # boyun: ense kirişi, şah damarı oluğu, yan kaslar
    C,R,T=BOY['C'],BOY['R'],BOY['T']; pn=lambda i,k,xx:(C[i,0]-T[i,1]*R[i,0]*k,C[i,1]+T[i,0]*R[i,0]*k,R[i,1]*xx)
    for i,j in ((25,45),(45,65),(65,86)): b=smin(b,kap(f,y,x,pn(i,.95,0),pn(j,.95,0),.030,.026),.03)
    for i,j in ((20,45),(45,68),(68,88)): b=smin(b,kap(f,y,x,pn(i,-.05,.66),pn(j,-.12,.66),.060,.034),.035); b=smin(b,kap(f,y,x,pn(i,-.74,.36),pn(j,-.78,.36),.050,.026),.03); b=smin(b,kap(f,y,x,pn(i,.52,.55),pn(j,.50,.55),.055,.034),.05)
    for i,j in ((22,45),(45,68),(68,84)): b=smax(b,-kap(f,y,x,pn(i,-.44,1.06),pn(j,-.50,1.08),.022,.014),.022)
    d=smin(g,b,.10)
    # baş
    h=smin(h,elp(f,y,x,H3(.125,-.082,.066),(.088,.074,.030),ang),.02); h=smin(h,elp(f,y,x,H3(.190,.046,.088),(.046,.034,.024),ang),.018); h=smin(h,kap(f,y,x,H3(.225,.004,.082),H3(.345,-.008,.056),.011,.006),.014); h=smin(h,kap(f,y,x,H3(.25,.070,.040),H3(.47,.044,.030),.018,.012),.02)
    h=smax(h,-elp(f,y,x,H3(.135,.080,.078),(.026,.018,.014),ang),.02); h=smax(h,-kap(f,y,x,H3(.30,-.045,.085),H3(.40,-.030,.070),.020,.014),.03)
    h=smin(h,elp(f,y,x,H3(.508,.011,.042),(.040,.032,.019),ang-.3),.014); h=smax(h,-elp(f,y,x,H3(.516,.010,.060),(.022,.0135,.024),ang-.55),.008); h=smin(h,kap(f,y,x,H3(.490,.028,.052),H3(.534,.024,.043),.007,.006),.008)
    h=smin(h,elp(f,y,x,H3(.478,-.066,0),(.032,.022,.028),ang),.02); h=smin(h,elp(f,y,x,H3(.522,-.054,0),(.030,.019,.028),ang+.10),.012); h=smin(h,elp(f,y,x,H3(.508,.006,0),(.050,.042,.046),ang),.02); h=smin(h,elp(f,y,x,H3(.520,-.010,.015),(.029,.034,.030),ang),.028)
    ha=(f-BP[0])*BA[0]+(y-BP[1])*BA[1]; hv=(f-BP[0])*BV[0]+(y-BP[1])*BV[1]; oy=-.040+.10*np.maximum(0,.49-ha)**1.2; ag=np.maximum(np.maximum(np.abs(hv-oy)-.0030,-.0+.455-ha),-(h+.016)); h=smax(h,-ag,.006)
    # göz: kapak ve yuva
    h=smin(h,kap(f,y,x,H3(.168,.050,.104),H3(.196,.064,.108),.006,.007),.006); h=smin(h,kap(f,y,x,H3(.196,.064,.108),H3(.224,.046,.102),.007,.005),.006); h=smin(h,kap(f,y,x,H3(.172,.040,.105),H3(.218,.034,.101),.005,.005),.006); h=smax(h,-elp(f,y,x,H3(.196,.047,.112),(.0225,.0135,.017),ang),.004)
    # yüz damarları
    for p,q,r in ((H3(.235,-.020,.085),H3(.29,-.055,.071),.0042),(H3(.29,-.055,.071),H3(.345,-.050,.060),.0036),(H3(.26,-.036,.079),H3(.33,-.012,.063),.0034)): h=smin(h,kap(f,y,x,p,q,r,r*.8),.006)
    h=smin(h,elp(f,y,x,H3(.018,.080,.047),(.032,.030,.024),ang),.02)
    t=smin(d,h,.045)
    if ayr: return t,dict(sb=sb,vb=vb,sh=sh,vh=vh,sg=sg,vg=vg,db=b,dh=h,dg=g,ha=ha,hv=hv)
    return t
HAM=sdf; IZ=None
def sdf(P,ayr=False):
    if ayr or IZ is None: return HAM(P,ayr)
    V,o,h=IZ; from scipy.ndimage import map_coordinates
    d=map_coordinates(V,((P-o)/h).T,order=1,mode='nearest').astype(F);    return d
def grad(P,e=.003):
    if IZ is not None and e<.01: e=np.where((P[:,0]>.95)&(P[:,1]>1.45),.004,.009)[:,None].astype(F)
    G=np.stack([sdf(P+np.eye(3,dtype=F)[i]*e)-sdf(P-np.eye(3,dtype=F)[i]*e) for i in range(3)],1); return G/np.maximum(np.linalg.norm(G,axis=1),1e-7)[:,None]
def yapis(P,o=0,n=5):
    for _ in range(n): P=P-(sdf(P)-o)[:,None]*grad(P)
    return P
# --- deri ağı
def ag(h,kut):
    ax=[np.arange(a,b+h,h,dtype=F) for a,b in kut]; sh=[len(a) for a in ax]; V=np.ones(sh,F); 
    kaba=[a[::6] for a in ax]
    # önce kaba ızgara, sonra yalnız yüzeye yakın hücreler
    from scipy.ndimage import zoom, map_coordinates; kb=5; kx=[np.arange(0,n+kb,kb) for n in sh]; G=np.stack(np.meshgrid(*[ax[q][0]+kx[q]*h for q in range(3)],indexing='ij'),-1).reshape(-1,3).astype(F); D=sdf(G).reshape([len(q) for q in kx])
    for i in range(0,sh[0],24):
        ii=np.arange(i,min(i+24,sh[0])); g=np.stack(np.meshgrid(ii/kb,np.arange(sh[1])/kb,np.arange(sh[2])/kb,indexing='ij')); d=map_coordinates(D,g.reshape(3,-1),order=1).astype(F); m=np.abs(d)<h*7.5+.012; P=np.stack([ax[q][0]+g[q].ravel()[m]*kb*h for q in range(3)],1).astype(F); d[m]=sdf(P); V[i:i+24]=d.reshape(len(ii),sh[1],sh[2])
    global IZ; from scipy.ndimage import gaussian_filter as gf; o=np.array([a[0] for a in ax],F); G=gf(V,.014/h); IZ=(G.astype(F),o,h)
    fx=ax[0][:,None,None]; yy=ax[1][None,:,None]; k=sm(.90,1.0,fx)*sm(1.40,1.5,yy); bl=sm(.80,.60,yy); G2=gf(V,.005/h); G=G*(1-bl)+G2*bl; G3=gf(V,.0042/h); V=G*(1-k)+G3*k; IZ=(V.astype(F),o,h)
    v,t,_,_=measure.marching_cubes(V,0,spacing=(h,)*3); v=v.astype(F)+np.array([a[0] for a in ax],F); return v,t
def sade(v,t,hedef,ag_=None,kat=2.0):
    import bpy
    m=bpy.data.meshes.new('a'); m.from_pydata(v.tolist(),[],t.tolist()); o=bpy.data.objects.new('a',m); bpy.context.scene.collection.objects.link(o); q=o.modifiers.new('d','DECIMATE'); q.ratio=min(1,hedef/len(t)); q.use_collapse_triangulate=True
    if ag_ is not None: g=o.vertex_groups.new(name='g'); [g.add([i],float(w),'REPLACE') for i,w in enumerate(ag_)]; q.vertex_group='g'; q.vertex_group_factor=kat; q.invert_vertex_group=True
    e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); V=np.empty(len(e.vertices)*3,F); e.vertices.foreach_get('co',V); T=np.array([p.vertices[:] for p in e.polygons]); bpy.data.objects.remove(o); return V.reshape(-1,3),T
def agir(P):
    # kemikler: 0 gövde, 1 boyun, 2 baş, 3-4 ön (sağ, sol) 5-6 arka, 7-8 ön alt, 9-10 arka alt
    _,I=sdf(P,True); W=np.zeros((len(P),11),F); bn=sm(.20,.62,I['sb'])*sm(.02,-.06,I['db']-I['dg']-.0) ; bn=np.where(I['dh']<I['db'],1,bn)*(P[:,0]>.15); hd=sm(-.045,.055,I['ha'])*(P[:,0]>.8)*(I['dh']<I['db']+.05); W[:,2]=hd; W[:,1]=bn*(1-hd); y=P[:,1]
    for on,ust,alt in ((1,3,7),(0,5,9)):
        m=(P[:,0]>.05) if on else (P[:,0]<-.4); yan=(P[:,2]<0).astype(int); u=sm(1.0,.74,y)*m*(1-bn)*(1-hd); a=sm(.58,.48,y)*m if on else sm(.64,.50,y)*m
        for s in (0,1): k=yan==s; W[k,ust+s]=(u*(1-a))[k]; W[k,alt+s]=(u*a)[k]
    W[:,0]=np.clip(1-W[:,1:].sum(1),0,1); return W
def gur(P,f=9,s=3):
    v=np.zeros(len(P)); r=np.random.default_rng(s)
    for o in range(3):
        for _ in range(5): k=r.normal(size=3)*f*2**o; v+=np.sin(P@k+r.uniform(0,6.28))*.5**o
    return v/5
def renk(P,N):
    _,I=sdf(P,True); ao=np.ones(len(P))
    for d,w in ((.02,.9),(.05,.7),(.11,.5)): ao-=w*np.clip(d-sdf(P+N*d),0,d)/d*.55
    ao=np.clip(ao,.16,1); C=np.tile(np.array([.215,.078,.027]),(len(P),1)); n=gur(P); C*=(1+.10*n)[:,None]; C=C*(1-.0*n)[:,None]; y=P[:,1]; ha,hv,x=I['ha'],I['hv'],np.abs(P[:,2]); bas=(I['dh']<I['db'])*1.
    kar=lambda C,k,m:C*(1-m[:,None])+np.array(k)*m[:,None]
    C=kar(C,[.30,.135,.060],.55*sm(1.05,.82,y)*(y>.7)*(1-bas)) ; C=kar(C,[.014,.010,.009],sm(.66,.46,y+.03*n)); C=kar(C,[.045,.036,.030],(P[:,1]<.078)*1.)
    C=kar(C,[.13,.045,.018],.5*sm(.3,.9,-N[:,1])); m=sm(.36,.48,ha+.02*n)*bas; C=kar(C,[.020,.014,.013],m*.93); C=kar(C,[.085,.040,.030],sm(.52,.56,ha)*bas*.25); e=np.hypot((ha-.196)/.046,(hv-.047)/.034); C=kar(C,[.018,.011,.010],sm(1.15,.6,e)*(x>.075)*bas); C=kar(C,[.008,.005,.005],sm(.009,.004,np.abs(hv+.040-.10*np.maximum(0,.49-ha)**1.2))*(ha>.45)*bas); C=kar(C,[.030,.010,.009],sm(.55,.25,np.hypot((ha-.516)/.045,(hv-.010)/.035))*(x>.035)*bas)
    t=sm(.021,.012,x+.005*gur(P,60,5)-.008*sm(.24,.16,ha))*sm(.10,.125,ha)*sm(.40,.34,ha)*(hv>.03)*bas; C=kar(C,[.60,.55,.48],t); C=kar(C,[.018,.013,.011],(I['db']<I['dh'])*(P[:,0]>.30)*sm(.90,.84,P[:,0])*sm(.050,.022,P[:,2])*sm(-.075,-.05,P[:,2])*(np.abs(I['vb'])<.9)*1.); return np.clip(C*ao[:,None]**1.1,0,1),I
def derı_uv(P,I):
    s=np.where(I['dh']<I['db'],I['sh'],np.where(I['db']<I['dg'],I['sb'],P[:,0])); a=np.where(I['dh']<I['db'],I['vh']*.09,np.where(I['db']<I['dg'],I['vb']*.14,I['vg']*.28)); return np.stack([s*4,a*4],1)
# --- saç kartı: kökten uca, yüzeye yaslanarak dökülür
def tel(kok,yon,L,n,tas,ag=.33,it=.010,gr=.0):
    P=[kok.copy()]; p=kok.copy(); d=yon/np.linalg.norm(yon,axis=1)[:,None]; ds=(L/n)[:,None]; G=np.array([-.10,-1,0],F)
    for i in range(n):
        d=d*(1-ag)+(G+tas*(.25+.5*i/n))*ag; d/=np.linalg.norm(d,axis=1)[:,None]; p=p+d*ds; s=sdf(p); m=s<it
        if m.any(): g=grad(p[m]); p[m]+=g*(it-s[m])[:,None]; dd=d[m]-np.minimum(0,(d[m]*g).sum(1))[:,None]*g; d[m]=dd/np.maximum(1e-5,np.linalg.norm(dd,axis=1))[:,None]
        P.append(p.copy())
    return np.stack(P,1)
def kart(S,gen,uc,ux):
    m,n,_=S.shape; T=np.gradient(S,axis=1); T/=np.maximum(1e-6,np.linalg.norm(T,axis=2))[:,:,None]; N=grad(S.reshape(-1,3).astype(F),.006).reshape(m,n,3); B=np.cross(N,T); B/=np.maximum(1e-5,np.linalg.norm(B,axis=2))[:,:,None]; u=np.linspace(0,1,n); w=(gen[:,None]*(.65+.55*np.sin(u*2.2))*(1-uc*u**3))[:,:,None]; V=np.stack([S-B*w,S+B*w],2).reshape(-1,3); UV=np.zeros((m,n,2,2)); UV[:,:,0,0]=ux[:,None]; UV[:,:,1,0]=ux[:,None]+.25; UV[:,:,:,1]=(1-u)[None,:,None]; NN=np.repeat(N*.75+np.array([0,.45,0]),2,axis=1); NN/=np.linalg.norm(NN,axis=2)[:,:,None]
    q=np.arange(m*n*2).reshape(m,n,2); a,b,c,d=q[:,:-1,0],q[:,:-1,1],q[:,1:,0],q[:,1:,1]; I=np.stack([a,c,b,b,c,d],-1).reshape(-1,3); return V,NN.reshape(-1,3),UV.reshape(-1,2),I,np.repeat(np.tile(u,(m,1)),2,axis=1).ravel()
def sac(k):
    C,R,T=BOY['C'],BOY['R'],BOY['T']; par=[]
    def crest(t): i=np.clip(t*(len(C)-1),0,len(C)-1); j=i.astype(int); j2=np.minimum(j+1,len(C)-1); f=(i-j)[:,None]; c=C[j]*(1-f)+C[j2]*f; r=R[j,0]; tt=T[j]; P=np.stack([c[:,0]-tt[:,1]*(r+.05),c[:,1]+tt[:,0]*(r+.05),np.zeros(len(t))],1).astype(F); return yapis(P,-.002),tt
    for say,len0,gen,it,ag_,ters in ((int(210*k),.27,.022,.006,.34,.0),(int(230*k),.30,.019,.014,.30,.03),(int(150*k),.24,.012,.024,.24,.07)):
        t=np.linspace(.30,1.0,say)+rng.normal(0,.006,say); P,tt=crest(np.clip(t,0,1)); P[:,2]+=rng.normal(0,.009,say); yn=np.where(rng.random(say)<ters,1.,-1.); d=np.stack([-tt[:,1]*.55-.25+rng.normal(0,.12,say),tt[:,0]*.75+rng.normal(0,.1,say),yn*(.62+rng.normal(0,.12,say))],1); L=len0*(.78+.38*rng.random(say))*(.72+.5*np.sin(np.clip(t,0,1)*3.0)); S=tel(P,d,L.astype(F),9,np.stack([-.22+rng.normal(0,.16,say),0*yn,yn*(.10+rng.normal(0,.10,say))],1),ag_,it); par.append((kart(S.astype(F),gen*(.7+.6*rng.random(say)),.55,rng.integers(0,4,say)*.25),1))
    # perçem
    s=int(64*k); P=yapis(np.array([[*hb(a,.10),x] for a,x in zip(rng.uniform(-.005,.035,s),rng.normal(0,.018,s))],F),-.002); d=np.stack([.9+rng.normal(0,.2,s),.5+rng.normal(0,.15,s),P[:,2]*18+rng.normal(0,.25,s)],1); S=tel(P,d,(.17+.10*rng.random(s)).astype(F),8,np.stack([.55+rng.normal(0,.12,s),0*P[:,0],rng.normal(0,.22,s)],1),.30,.008+.010*rng.random()); par.append((kart(S.astype(F),.014*(.7+.6*rng.random(s)),.6,rng.integers(0,4,s)*.25),2))
    # kuyruk: dörtnalda geriye savrulur
    s=int(90*k); P=np.stack([-1.075+rng.normal(0,.012,s),1.345+rng.normal(0,.02,s),rng.normal(0,.016,s)],1).astype(F); d=np.stack([-1+0*P[:,0],.35+rng.normal(0,.12,s),rng.normal(0,.12,s)],1); S=tel(P,d,(.70+.25*rng.random(s)).astype(F),9,np.stack([-1.0+rng.normal(0,.2,s),0*P[:,0],rng.normal(0,.22,s)],1),.20,.01); par.append((kart(S.astype(F),.030*(.7+.6*rng.random(s)),.7,rng.integers(0,4,s)*.25),0))
    V=[];N=[];U=[];I=[];W=[];B=[];o=0
    for (v,n,u,i,w),b in par: V.append(v);N.append(n);U.append(u);I.append(i+o);W.append(w);B.append(np.full(len(v),b));o+=len(v)
    V=np.concatenate(V).astype(F); B=np.concatenate(B); w=agir(V); w=np.where(B[:,None]==2,np.eye(11)[2],np.where(B[:,None]==0,np.eye(11)[0],w)); return V,np.concatenate(N),np.concatenate(U),np.concatenate(I),np.concatenate(W),w
# --- koşum: yüzeye oturan kayış
def serit(P,w,t,o=.002,kapali=False,N=None,n=None):
    P=yapis(np.array(P,F),o); m=len(P); md='wrap' if kapali else 'nearest'; from scipy.ndimage import gaussian_filter1d as g1
    for _ in range(14): # kayış gergin durur: çukurları atlar, çıkıntıya oturur
        u0,u1=P[0].copy(),P[-1].copy(); P=g1(P,2.2,axis=0,mode=md).astype(F); P[0],P[-1]=(P[0],P[-1]) if kapali else (u0,u1); s=sdf(P); i=s<o; P[i]+=grad(P[i])*(o-s[i])[:,None]
    T=np.gradient(P,axis=0) if not kapali else np.roll(P,-1,0)-np.roll(P,1,0); T/=np.linalg.norm(T,axis=1)[:,None]; N=g1(grad(P,.012),2,axis=0,mode=md); N/=np.linalg.norm(N,axis=1)[:,None]; B=np.cross(N,T); B/=np.linalg.norm(B,axis=1)[:,None]; k=[(-1,0),(-1,.7),(-.8,1),(.8,1),(1,.7),(1,0)]; V=np.stack([P+B*w*a+N*t*b for a,b in k],1); nn=np.stack([N*max(.15,b)+B*(a if abs(a)==1 else a*.25) for a,b in k],1); nn/=np.linalg.norm(nn,axis=2)[:,:,None]; I=[]
    for i in range(m if kapali else m-1):
        for j in range(5): a=i*6+j; b=((i+1)%m)*6+j; I+=[[a,b,a+1],[a+1,b,b+1]]
    u=np.zeros((m,6,2)); u[:,:,0]=(np.arange(m)/m*8)[:,None]; u[:,:,1]=np.linspace(0,1,6); return V.reshape(-1,3),nn.reshape(-1,3),u.reshape(-1,2),np.array(I)
def halka(c,eks,r,n=72): # başı çevreleyen halka: merkez c(f,y), eksene dik düzlemde
    a=np.linspace(0,2*np.pi,n,endpoint=False); v=np.array([-eks[1],eks[0]]); return np.stack([c[0]+v[0]*np.cos(a)*r,c[1]+v[1]*np.cos(a)*r,np.sin(a)*r],1)
def top(c,r,n=10,duz=1,Nn=None):
    u,v=np.meshgrid(np.linspace(0,np.pi,n),np.linspace(0,2*np.pi,n*2,endpoint=False),indexing='ij'); S=np.stack([np.sin(u)*np.cos(v),np.sin(u)*np.sin(v),np.cos(u)*duz],-1).reshape(-1,3); S0=S.copy()
    if Nn is not None: z=Nn/np.linalg.norm(Nn); x=np.cross(z,[0,1,.01]); x/=np.linalg.norm(x); y=np.cross(z,x); S0=S[:,:1]*x+S[:,1:2]*y+S[:,2:]*z
    m=n*2; I=[]; [I.extend([[i*m+j,(i+1)*m+j,i*m+(j+1)%m],[i*m+(j+1)%m,(i+1)*m+j,(i+1)*m+(j+1)%m]]) for i in range(n-1) for j in range(m)]; return np.array(c)+S0*r,S0/np.linalg.norm(S0,axis=1)[:,None],np.zeros((len(S),2)),np.array(I)
def kulak(s,k):
    nu,nv=int(26*k),int(24*k); u=np.linspace(0,1,nu); kok=np.array([*hb(.012,.088),.050*s]); yn=np.array([.14,.98,.16*s]); yn/=np.linalg.norm(yn); ac=np.array([.80,-.10,.58*s]); ac-=yn*(ac@yn); ac/=np.linalg.norm(ac); yan=np.cross(yn,ac); V=[];N=[];C=[]
    for ic in (0,1):
        for a in u:
            r=.0335*np.interp(a,[0,.12,.3,.5,.7,.86,1],[.80,.90,1.0,1.02,.80,.47,.05]); acik=np.interp(a,[0,.10,.22,1],[0,.12,.62,.95]); egr=.012*np.sin(a*2.6)
            for q in np.linspace(-1,1,nv): th=np.pi+q*(np.pi-acik*1.15); rr=r*(1-.10*ic)-(.0022 if ic else 0); d=ac*np.cos(th)*1.0+yan*np.sin(th)*.86; kv=1+.10*max(0,abs(q)-.7); V.append(kok+yn*(a*.168-.012)+ac*(egr+.004)+d*rr*kv); N.append(d*(-1 if ic else 1)+yn*.15); C.append(([.10,.050,.035] if ic else [.20,.072,.025])*np.array(1-.80*sm(.70,1,a)-.45*sm(.86,1,abs(q))) *(1 if not ic else .35+.65*sm(0,.6,a)))
    I=[]; 
    for ic in (0,1):
        for i in range(nu-1):
            for j in range(nv-1): a=ic*nu*nv+i*nv+j; b=a+nv; q=[[a,b,a+1],[a+1,b,b+1]]; I+=[t[::-1] for t in q] if (s>0)!=(ic==1) else q
    V=np.array(V);N=np.array(N);N/=np.linalg.norm(N,axis=1)[:,None]; I=np.array(I); fn=np.cross(V[I[:,1]]-V[I[:,0]],V[I[:,2]]-V[I[:,0]]); 
    if (fn*N[I[:,0]]).sum()<0: I=I[:,::-1]
    uv=np.zeros((len(V),2)); uv[:,0]=V@yn*4; uv[:,1]=V@yan*4; return V,N,uv,I,np.array(C)
def birlestir(L):
    o=0;V=[];N=[];U=[];I=[]
    for v,n,u,i in L: V.append(v);N.append(n);U.append(u);I.append(i+o);o+=len(v)
    return np.concatenate(V),np.concatenate(N),np.concatenate(U),np.concatenate(I)
def paket(V,N,U,I,W,C=None,sal=None):
    # konum 16 bit, ağırlık en büyük 2 kemik
    V=np.stack([V[:,2],V[:,1],-V[:,0]],1); N=np.stack([N[:,2],N[:,1],-N[:,0]],1); lo=V.min(0); hi=V.max(0); q=np.round((V-lo)/(hi-lo)*65535).astype('<u2'); j=np.argsort(-W,axis=1)[:,:4]; w=np.take_along_axis(W,j,1); w/=w.sum(1)[:,None]; wb=np.round(w*255).astype(int); wb[:,0]+=255-wb.sum(1); b=lambda a:base64.b64encode(a.tobytes()).decode(); I=I[:,::-1] if np.sum(np.cross(V[I[:,1]]-V[I[:,0]],V[I[:,2]]-V[I[:,0]])*N[I[:,0]])<0 else I
    d=dict(n=len(V),lo=lo.tolist(),hi=hi.tolist(),p=b(q),no=b(np.round(N*127).astype('i1')),uv=b(U.astype('<f4')) if U is not None else None,i=b(I.astype('<u4')),j=b(j.astype('u1')),w=b(wb.astype('u1')))
    if C is not None: d['c']=b(np.round(np.sqrt(np.clip(C,0,1))*255).astype('u1'))
    if sal is not None: d['s']=b(np.round(sal*255).astype('u1'))
    return d
def kur(ad,uc,k,v0,t0):
    print(ad); onem=np.clip(.25+.75*sm(.75,1.0,v0[:,0])-.15*(v0[:,1]<.9),.05,1); v,t=sade(v0,t0,uc,onem if uc>50000 else None); v=yapis(v,0,2); n=grad(v,.0025); C,I=renk(v,n); uv=derı_uv(v,I); W=agir(v); print(' deri',len(v),len(t)); Z={}
    KV=[kulak(s,k) for s in (1,-1)]; o=len(v); Ek=birlestir([x[:4] for x in KV]); kw=np.tile(np.eye(11)[2],(len(Ek[0]),1)); Z['deri']=paket(np.r_[v,Ek[0]],np.r_[n,Ek[1]],np.r_[uv,Ek[2]],np.r_[t if np.sum(np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]])*n[t[:,0]])*np.sum(np.cross(Ek[0][Ek[3][:,1]]-Ek[0][Ek[3][:,0]],Ek[0][Ek[3][:,2]]-Ek[0][Ek[3][:,0]])*Ek[1][Ek[3][:,0]])>0 else t[:,::-1],Ek[3]+o],np.r_[W,kw],np.r_[C]if 0 else np.r_[C,np.concatenate([x[4] for x in KV])])
    V,N,U,T,S,Wh=sac(k); print(' saç',len(V),len(T)); Z['sac']=paket(V,N,U,T,Wh,None,S)
    g=birlestir([top((*hb(.196,.046),.0885*s),.0235,14) for s in (1,-1)]); Z['goz']=paket(*g,np.tile(np.eye(11)[2],(len(g[0]),1)))
    # koşum
    E=BA; D=[]; M=[]; wB=[]
    hl=lambda a,v,r,eg=0:halka(hb(a,v),np.array([np.cos(ang+eg),np.sin(ang+eg)]),r,96)
    D.append(serit(hl(.375,-.01,.13),.0115,.0045,kapali=True)); D.append(serit(hl(.100,-.045,.20,.10),.0095,.0045,kapali=True))
    a=np.linspace(-1.45,1.45,44); D.append(serit([[*hb(.105,.10*np.cos(q)+.02),.14*np.sin(q)] for q in a],.0115,.0050))
    for s in (1,-1): D.append(serit([[*hb(a_,v_),.14*s] for a_,v_ in zip(np.linspace(.085,.455,40),np.interp(np.linspace(0,1,40),[0,.3,.7,1],[.030,-.030,-.040,-.040]))],.0095,.0045))
    cn=len(birlestir(D)[0]); 
    for s in (1,-1):
        for (aa,vv,r) in ((.105,.030,.0165),(.375,-.030,.0125)): p=yapis(np.array([[*hb(aa,vv),.14*s]],F),.005)[0]; M.append(top(p,r,9,.45,grad(p[None])[0]))
        p=yapis(np.array([[*hb(.458,-.040),.14*s]],F),.010)[0]; nz=grad(p[None])[0]; z=nz; x_=np.cross(z,[0,1,0]); x_/=np.linalg.norm(x_); y_=np.cross(z,x_); th=np.linspace(0,2*np.pi,28,endpoint=False); ph=np.linspace(0,2*np.pi,8,endpoint=False); VV=[];NN=[];II=[]
        for i,q in enumerate(th):
            for w in ph: d=x_*np.cos(q)+y_*np.sin(q); m_=d*np.cos(w)+z*np.sin(w); VV.append(p+d*.027+m_*.0042); NN.append(m_)
        for i in range(28):
            for j in range(8): a1=i*8+j;b1=((i+1)%28)*8+j;c1=i*8+(j+1)%8;d1=((i+1)%28)*8+(j+1)%8; II+=[[a1,b1,c1],[c1,b1,d1]]
        M.append((np.array(VV),np.array(NN),np.zeros((len(VV),2)),np.array(II)))
    p=yapis(np.array([[*hb(.145,.16),0]],F),.003)[0]; M.append(top(p,.021,10,.4,grad(p[None])[0]))
    g=birlestir(D); Z['kayis']=paket(*g,np.tile(np.eye(11)[2],(len(g[0]),1))); g=birlestir(M); Z['tunc']=paket(*g,np.tile(np.eye(11)[2],(len(g[0]),1)))
    # göğüslük ve kolan
    D=[]; q=np.linspace(-1,1,90); D.append(serit([[.56-.58*abs(t)**1.6,1.08+.22*abs(t)**1.3,.42*np.sign(t)*abs(t)**.72] for t in q],.019,.006)); g=birlestir(D); Z['kayis2']=paket(*g,agir(yapis(g[0].astype(F),0,1)))
    M=[]; 
    for t in np.linspace(-.72,.72,9): p=yapis(np.array([[.56-.58*abs(t)**1.6,1.08+.22*abs(t)**1.3,.42*np.sign(t)*abs(t)**.72]],F),.007)[0]; M.append(top(p,.0155 if t else .026,8,.5,grad(p[None])[0]))
    g=birlestir(M); Z['tunc2']=paket(*g,np.tile(np.eye(11)[0],(len(g[0]),1)))
    # eyer örtüsü: gövde yüzeyinin kabuğu
    nu,nv=int(44*k),int(70*k); uu=np.linspace(-.62,.20,nu); vv=np.linspace(-1,1,nv); P=np.array([[f,1.15+.34*np.cos(a*1.38),.36*np.sin(a*1.38)] for f in uu for a in vv],F); P=yapis(P,.013,6); N=grad(P,.01); uv=np.array([[i/(nu-1),j/(nv-1)] for i in range(nu) for j in range(nv)]); I=np.array([t for i in range(nu-1) for j in range(nv-1) for a in [i*nv+j] for t in ([a,a+nv,a+1],[a+1,a+nv,a+nv+1])]); Z['ortu']=paket(P,N,uv,I,np.tile(np.eye(11)[0],(len(P),1)))
    yol_=f'/home/claude/game/assets/{ad}.json'; json.dump(Z,open(yol_,'w'),separators=(',',':')); print(yol_,os.path.getsize(yol_)//1024,'KB')
if __name__=='__main__':
    h=float(sys.argv[1]) if len(sys.argv)>1 else .0065
    v,t=ag(h,((-1.27,1.50),(-.01,2.02),(-.42,.42))); print('ham',len(v),len(t)); kur('at',70000,1.0,v,t); kur('at_lo',40000,.7,v,t)
