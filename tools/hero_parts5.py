# 2.20 parçaları: 1915 Mehmetçiği, piyade, bordo bereli, su altı komandosu, pilot
PARTS.pop('body_base',None); BL=(.16,.15,.145); _nk=hd['neck'][2]
# ---- uzun kollu, bileğe inen üst giysi ağı; dar sürümü dalgıç için
def isuz(i):
    b=dom(i)
    if b in('spineA','spineB','chest') or b.startswith(('clav','uarm')): return True
    if b=='hips': return V[i][2]>zW-.12
    if b=='neck': return V[i][2]<_nk+.050
    return b.startswith('farm') and armt(i,b,b)<.93
def ouz(P,Wg,N):
    o=.014+.004*nz(P,9,1)
    for s in('.L','.R'):
        a,d,x,y,L_=limb('uarm'+s,'uarm'+s); t=(P-a)@d/L_; w=Wg[:,BI['uarm'+s]]+Wg[:,BI['farm'+s]]; o+=w*(.003+.0055*np.sin(t*24+2*nz(P,14,3))*ss(.35,.9,t)*(1-ss(1.75,1.9,t))+.007*np.exp(-((t-1.02)/.12)**2)-.006*ss(1.7,1.88,t))
    z=P[:,2]; o+=.006*np.sin(z*85+3*nz(P,7,5))*np.exp(-((z-zW-.02)/.06)**2); return o
UZ=garment(isuz,1,ouz,3); DR=garment(isuz,1,lambda P,Wg,N:np.full(len(P),.0055),3); DLG=garment(isleg,1,lambda P,Wg,N:np.full(len(P),.0065),3)
kol=lambda s:uvc(s); bac=lambda s:(lambda P,w:lu['.L' if P[0]>0 else '.R'](P,w))
def halka(b,t0,t1,r,mat,col,wd=.0,n=2,ek=0.):   # uzuv çevresinde bant; vücut yüzeyine oturur
    for s in('.L','.R'):
        a,d,x,y,L_=limb(b+s,b+s); G_=[]
        for t in np.linspace(t0,t1,n+1):
            row=[]
            for j in range(20):
                q=j/20*2*pi; dr=x*math.cos(q)+y*math.sin(q); h=ALB.ray_cast(Vector(a+d*L_*t+dr*.20),Vector(-dr),.2)[0]; rr=(np.array(h)-(a+d*L_*t))@dr if h else r; row.append(a+d*L_*t+dr*(rr+ek))
            G_.append(row)
        yield s,a,d,x,y,L_,np.array(G_)
ALB=BVHTree.FromPolygons([tuple(v) for v in V],[f for f in bf if not all(W[i,BI['head']]>.5 for i in f)])
def band(b,t,w,ek,mat,col,th=.004,uvs=8):   # kuşak: t ortası (uzuv boyuna oran), w metre
    for s,a,d,x,y,L_,G in halka(b,0,1,.05,mat,col): break
    for s in('.L','.R'):
        a,d,x,y,L_=limb(b+s,b+s); h=w/2/L_
        for _s,_a,_d,_x,_y,_L,G in halka(b,t-h,t+h,.05,mat,col,n=2,ek=ek):
            if _s!=s: continue
            dr=np.stack([x*math.cos(j/20*2*pi)+y*math.sin(j/20*2*pi) for j in range(20)]); P=np.stack([G[0]-dr*th,G[0]+dr*th*.6,G[1]+dr*th,G[2]+dr*th*.6,G[2]-dr*th]); nrm=np.cross(P[2][1]-P[2][0],P[3][0]-P[2][0])@dr[0]; grid(BODY,P,lambda i,j:(j*.016*uvs,i*.01*uvs),mat,col,one(b+s),closeu=True,flip=nrm<0)
def pnl(tc,hw,z0,z1,o,th,mat,col=(1,1,1),dome=0.,nu=7,nv=7,bev=.3,uvs=(7,7),eg=0.,rim=None):   # gövdeye oturan eğri levha: tc açı, hw yarı en (m)
    def fn(s,t): z=z0+(z1-z0)*t; a=tc+(s-.5)*2*hw/.15+eg*(z-(z0+z1)/2); return tor(a,z,o)
    plate(BODY,fn,nu,nv,th,mat,tw(tc,(z0+z1)/2),uvs,bev,col,dome,rim=rim)
BVU=BVHTree.FromPolygons([tuple(v) for v in UZ[0]],[list(f) for f in UZ[1]])
def kutu(tc,z,w,h,o,d,mat,col,kapak=True,zr=None):   # cep/kese: düz kutu, gövdeye dik durur
    z_=max(z,zW+.005) if zr is None else zr; p0,_=tor(tc,z_,0.); n=np.array([math.sin(tc),-math.cos(tc),0.]); x=np.array([math.cos(tc),math.sin(tc),0.]); g=0.
    for a in(-1,1): q=tor(tc+a*w/2/.15,z_,0.)[0]; g=max(g,float((p0-q)@n))
    g=min(g,.030); f=lambda hh,zo:(lambda s_,t_:(np.array([p0[0],p0[1],z+zo])+x*(s_-.5)*hh[0]+np.array([0,0,(t_-.5)*hh[1]])+n*(o-g),n)); W_=tw(tc,z_)
    plate(BODY,f((w,h),0.),4,4,d+g,mat,W_,(7,7),.5,col,.003)
    if kapak: plate(BODY,f((w+.004,h*.36),h*.33),4,3,d+g+.005,mat,W_,(7,7),.5,tuple(np.array(col)*.88),.001); lathe(BODY,[(.005,-.002),(.0055,.002),(.0002,.0035)],np.array([p0[0],p0[1],z+h*.22])+n*(o+d+.0075),n,STEEL,W_,8,col=(.5,.5,.5))
def aski(C_,w,th,mat,col,o=.006,uvs=7):   # askı: kaba eğri giysinin yüzeyine yatırılır, düz şerit olur
    C_=np.array(C_,float); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(C_,axis=0),axis=1))]); n=max(14,int(L[-1]/.022)); T=np.linspace(0,L[-1],n); Q=np.stack([np.interp(T,L,C_[:,k]) for k in range(3)],1); Pn=[]
    for q in Q:
        h,nn,_,_=BVU.find_nearest(Vector(q)); nn=np.array(nn); Pn.append((np.array(h),nn))
    P=np.array([a for a,_ in Pn]); N=np.array([b for _,b in Pn])
    for _ in range(4): P[1:-1]=(P[:-2]+2*P[1:-1]+P[2:])/4; N[1:-1]=(N[:-2]+2*N[1:-1]+N[2:])/4
    N/=np.linalg.norm(N,axis=1,keepdims=True); t=np.gradient(P,axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True); b=np.cross(t,N); b/=np.linalg.norm(b,axis=1,keepdims=True); P=P+N*o; prof=[(-w,-th),(-w,th*.5),(-w*.85,th),(w*.85,th),(w,th*.5),(w,-th)]; G=np.stack([P+b*x+N*y for x,y in prof]); nr=np.cross(G[2][3]-G[2][2],G[3][2]-G[2][2])@N[2]
    def wg(i,j): z=P[j][2]; a=tw(0,z); k=float(ss(zC+.06,zC+.14,z)); q=one('clav'+('.L' if P[j][0]>0 else '.R'))*.35+one('chest')*.65; return a*(1-k)+q*k
    grid(BODY,G,lambda i,j:(i*.02*uvs,j*.022*uvs),mat,col,wg,flip=nr<0)
def uzkutu(b,s,t,q,w,h,d,mat,col,ek=.014):   # uzuv üzerinde cep: q çevre açısı
    a,dd,x,y,L_=limb(b+s,b+s)
    def fn(u,v): qq=q+(u-.5)*w/.075; dr=x*math.cos(qq)+y*math.sin(qq); c=a+dd*(L_*t+(v-.5)*h); H=ALB.ray_cast(Vector(c+dr*.22),Vector(-dr),.22)[0]; return (np.array(H) if H else c+dr*.07)+dr*ek,dr
    plate(BODY,fn,4,4,d,mat,one(b+s),(7,7),.5,col,.003)
def boy(t,z,o=0.):   # boyun yüzeyi: yakalar buna oturur
    c=np.array([0,hd['neck'][1]+(z-_nk)*-.25,z]); dr=np.array([math.sin(t),-math.cos(t),0.]); h=ALB.ray_cast(Vector(c+dr*.16),Vector(-dr),.16)[0]; r=(np.array(h)-c)@dr if h else .062; return c+dr*(min(r,.085)+o)
def yaka(t0,t1,z0,z1,o0,o1,mat,col,uvs=6.,th=.003):
    G=[[boy(t,z,o) for t in np.linspace(t0,t1,20)] for z,o in((z0,o0),((z0+z1)/2,(o0+o1)/2+.002),(z1,o1))]; G=np.array(G); D_=np.stack([np.array([math.sin(t),-math.cos(t),0]) for t in np.linspace(t0,t1,20)]); I=G[::-1]-D_[None]*th; A_=np.concatenate([G,I]); n_=np.cross(A_[0][6]-A_[0][5],A_[1][5]-A_[0][5])@D_[5]; grid(BODY,A_,lambda i,j:(j*.012*uvs,i*.018*uvs),mat,col,one('neck'),flip=n_<0)
# ---- bot: taban dişli, bağcıklı; eldiven ve çıplak el
part('base'); BT5=garment(isboot,1,lambda P,Wg,N:oboot(P,Wg,N)*.9+.002,5); P=BT5[0]; P[:,2]=np.maximum(P[:,2],.014)
addg(BODY,BT5,lambda p,w:(bu['.L' if p[0]>0 else '.R'](p,w) if w[BI['shin.L']]+w[BI['shin.R']]>.5 else (p[0]*4,p[1]*4,1e9)),LEATHER,lambda p,w:BL if p[2]>.034 else (.06,.055,.05))
for s in('.L','.R'):
    m=[i for i in range(len(P)) if ((P[i,0]>0)==(s=='.L')) and P[i,2]<.060]; Q=P[m]; ys=np.linspace(Q[:,1].min()-.006,Q[:,1].max()+.006,23); G_=[]
    for k_,y in enumerate(ys):
        lo=min(Q[np.abs(Q[:,1]-y)<.022][:,0],default=0); hi=max(Q[np.abs(Q[:,1]-y)<.022][:,0],default=0); e=.020*ss(ys[0]+.05,ys[0],y)+.012*ss(ys[-1]-.03,ys[-1],y); z=.0 if k_%2 else .005; G_.append([(lo-.004+e,y,z),(hi+.004-e,y,z),(hi+.006-e,y,.028),(lo-.006+e,y,.028)])
    grid(BODY,G_,lambda i,j:(j*.1,i*.1),LEATHER,(.07,.065,.06),lambda i,j:(one('toe'+s) if i<7 else one('foot'+s)),closeu=True)
    BVb=BVHTree.FromPolygons([tuple(v) for v in P],BT5[1]); xf=hd['foot'+s][0]; 
    for k_ in range(7):   # bağcık çaprazları
        z=.085+.026*k_; 
        for sg in(-1,1):
            L=[]
            for q in np.linspace(-1,1,5): h=BVb.ray_cast(Vector((xf+q*.017,hd['foot'+s][1]-.24,z+sg*q*.010)),Vector((0,1,-.25)).normalized(),.4)[0]; L.append(np.array(h)+[0,-.003,.001] if h else None)
            if all(q is not None for q in L): loft(BODY,L,lambda t:.0021,WOOL,one('shin'+s if k_>1 else 'foot'+s),5,col=(.10,.095,.09))
band('shin',.40,.022,.010,LEATHER,BL,.005)
part('eldiven')
for s in('.L','.R'): a,d,x,y,L_=limb('hand'+s,'hand'+s); bodypart(BODY,lambda i:W[i,BI['hand'+s]]+W[i,BI['farm'+s]]>.98 and armt(i,'farm'+s,'farm'+s)>.84,WOOL,lambda p,n:(.20,.20,.17),lambda p:(((p-a)@x)*9,((p-a)@d)*9),.0025)
band('farm',.97,.026,.006,WOOL,(.13,.13,.12),.003)
part('ciplakel')
for s in('.L','.R'): a,d,x,y,L_=limb('hand'+s,'hand'+s); bodypart(BODY,lambda i:W[i,BI['hand'+s]]+W[i,BI['farm'+s]]>.98 and armt(i,'farm'+s,'farm'+s)>.84,SKIN,lambda p,n:tuple(np.array([.50,.295,.190])*(.92+.16*abs(noise3(*(p*24))))),lambda p:(((p-a)@x)*4,((p-a)@d)*4),.0)
# ---- kamuflaj takım: ceket, yaka, fermuar patı, kol cebi; pantolon, yan cep, dizlik
part('kamust'); addg(BODY,UZ,kol(1.7),KAMO,lambda P,w:tuple(np.full(3,.92+.16*noise3(*(P*7))))); pnl(0,.019,zW-.06,_nk-.010,.017,.004,KAMO,(.92,.92,.92),.001,3,12,uvs=(1.7,1.7))
yaka(.16,2*pi-.16,_nk-.018,_nk+.034,.012,.016,KAMO,(.95,.95,.95),1.7)
for s in('.L','.R'): uzkutu('uarm',s,.42,(0 if s=='.L' else pi),.075,.095,.007,KAMO,(.95,.95,.95),.016); 
band('farm',.90,.030,.004,KAMO,(.85,.85,.85),.003)
part('kampan'); addg(BODY,LG,bac(1.7),KAMO,lambda P,w:tuple(np.full(3,.92+.16*noise3(*(P*7)))))
for s in('.L','.R'): q=(0 if s=='.L' else pi); uzkutu('thigh',s,.62,q,.115,.15,.014,KAMO,(.95,.95,.95),.020); uzkutu('thigh',s,.50,q,.120,.042,.019,KAMO,(.86,.86,.86),.020)
part('dizlik')
for s in('.L','.R'):
    a,dd,x,y,L_=limb('shin'+s,'shin'+s); fq=math.atan2(-y[1],-x[1]); K0=.02
    def fnd(u,v): qq=fq+(u-.5)*1.9; dr=x*math.cos(qq)+y*math.sin(qq); c=hd['shin'+s]+np.array([0,0,1.])*(.5-v)*.17+np.array([0,0,-.01]); H=ALB.ray_cast(Vector(c+dr*.22),Vector(-dr),.22)[0]; return (np.array(H) if H else c+dr*.07)+dr*.026,dr
    plate(BODY,fnd,6,7,.010,LEATHER,one('shin'+s),(7,7),.5,(.20,.21,.17),.012)
band('shin',.03,.020,.022,WOOL,(.14,.15,.12),.003); band('shin',.20,.020,.020,WOOL,(.14,.15,.12),.003)
# ---- hücum yeleği: balistik levha, molle dokuma, şarjör gözleri, telsiz, bayrak arması, omuz askısı
def yelek(ad,c,mag=3,sirt=True):
    part(ad); c=np.array(c); dk_=tuple(c*.72); ct=tuple(c)
    g=sub(UZ,lambda p,w:armw(w)<.34 and p[2]>zW+.02 and p[2]<zC+.085,.012); addg(BODY,g,tuv(.16,9),WOOL,ct)
    pnl(0,.118,zW+.045,zC+.085,.030,.020,WOOL,ct,.006,9,9,.35,(9,9)); pnl(pi,.125,zW+.045,zC+.105,.030,.020,WOOL,ct,.006,9,9,.35,(9,9))
    for tc in(0,pi):
        for k_ in range(5 if tc else 2): z=zC+.066-.030*k_; pnl(tc,.108,z-.0095,z+.0095,.055,.0032,WOOL,dk_,0,9,2,.3)
    for s_ in(-1,1):   # omuz askısı ve yan bant
        aski([tor(s_*.55,zC+.03,.03)[0],[s_*.090,cyT-.09,_nk-.02],[s_*.095,cyT,_nk+.03],[s_*.092,cyT+.08,_nk-.01],tor(pi-s_*.55,zC+.05,.03)[0]],.026,.008,WOOL,ct,.020)
        pnl(s_*pi/2,.085,zW+.055,zW+.165,.026,.008,WOOL,dk_,.002,6,5)
    for i in range(mag): kutu((i-(mag-1)/2)*.50,zW+.112,.066,.120,.050,.030,WOOL,ct); 
    kutu(-.62,zC+.012,.058,.088,.050,.030,WOOL,dk_); a0,n0=tor(-.62,zC+.055,.068); loft(BODY,[a0,a0+np.array([0,0,.10]),a0+np.array([-.006,0,.20])],lambda t:.0026*(1-.5*t),LEATHER,tw(0,zC),5,col=(.05,.05,.05)); kutu(.62,zC+.012,.052,.072,.050,.026,WOOL,dk_)
    kutu(1.15,zW+.10,.070,.10,.030,.040,WOOL,dk_); kutu(-1.15,zW+.10,.070,.10,.030,.040,WOOL,dk_)
    if sirt: kutu(pi,zC-.045,.165,.190,.050,.048,WOOL,ct); kutu(pi-.42,zW+.095,.075,.11,.050,.032,WOOL,dk_); kutu(pi+.42,zW+.095,.075,.11,.050,.032,WOOL,dk_)
    pnl(.0,.036,zC+.036,zC+.070,.058,.0022,SILK,(.72,.030,.035),0,5,4,.2); M0=lambda a,z:tor(a/.15,zC+.053+z,.0615)[0]
    loft(BODY,[M0(-.008+.0105*math.cos(q),.0105*math.sin(q)) for q in np.linspace(.75,2*pi-.75,15)],lambda t:(.0030*math.sin(pi*min(1,max(.03,t)))**.7+.0003,.0006),SKIN,tw(0,zC),5,col=(.85,.85,.85),ref=(0,-1,0)); p,n=tor(.0085/.15,zC+.053,.0605)
    P5=[np.array(p)+np.array([1,0,0])*r_*math.cos(pi+i*pi/5)+np.array([0,0,1])*r_*math.sin(pi+i*pi/5)+n*.0018 for i in range(10) for r_ in[(.0052,.0021)[i%2]]]; BODY.add([p+n*.0024]+P5,[[0,1+i,1+(i+1)%10] for i in range(10)]+[[0,1+(i+1)%10,1+i] for i in range(10)],[[(0,0),(.1,0),(0,.1)]]*20,[(.85,.85,.85)]*11,[tw(0,zC)]*11,SKIN)
yelek('yelek',(.245,.250,.165),3); yelek('yelek2',(.175,.170,.150),4,False)
# bel: palaska, tabanca kılıfı, matara
part('palaska'); 
for z,w,m,c,o in((zW-.012,.024,WOOL,(.16,.165,.12),.016),): grid(BODY,[[tor(j/48*2*pi,z+w*(v-.5)*2,o+(.006 if 0<v<1 else -.004))[0] for j in range(48)] for v in(0,.02,.5,.98,1)],lambda i,j:(j*.16,i*.05),m,c,lambda i,j:tw(0,z),closeu=True,flip=False)
kutu(0,zW-.012,.058,.044,.018,.010,LEATHER,(.10,.10,.10),False); kutu(2.0,zW-.02,.085,.11,.018,.052,WOOL,(.20,.205,.135)); kutu(-2.0,zW-.02,.085,.10,.018,.046,WOOL,(.20,.205,.135)); 
a,dd,x,y,L_=limb('thigh.R','thigh.R'); uzkutu('thigh','.R',.30,pi,.085,.17,.034,LEATHER,(.13,.13,.12),.020); 
# ---- KASK: yüksek kesim, kamuflaj kılıf, yan ray, gece görüş yuvası, gözlük, çene bağı
part('kask')
def ks(u,v): t=u*2*pi; a=v*pi/2; cs=math.cos(t); yk=max(0,abs(math.sin(t))-.55)/.45; zb=-.018-.050*ss(.1,.95,-cs)+.014*yk; r=1.155*math.cos(a)**.56; return ell(t,r,zb+(.158-zb)*math.sin(a)**.92,.006)
shell(HEAD,ks,40 if LO else 72,16,KAMO,hw_,lambda i,j:(j*(.018 if not LO else .032),i*.022),lambda i,j:(.92,.92,.92) if i>0 else (.25,.25,.22),.006)
kb=lambda t,v,o=0.:(lambda p,n:(p+n*o,n))(np.array(ks(t/(2*pi)%1,v)),(lambda q:q/np.linalg.norm(q))(np.array(ks(t/(2*pi)%1,v))-hc-np.array([0,0,.03])))
def kp(tc,hw,v0,v1,o,th,mat,col,nu=5,nv=4): plate(HEAD,lambda s,t:kb(tc+(s-.5)*2*hw,v0+(v1-v0)*t,o),nu,nv,th,mat,one('head'),(6,6),.4,col)
for s_ in(-1,1): kp(s_*pi/2,.62,.05,.20,.003,.010,LEATHER,(.13,.13,.12),8,3); [kp(s_*(pi/2+q),.05,.07,.18,.012,.005,STEEL,(.25,.25,.24),2,2) for q in(-.45,-.15,.15,.45)]; kp(s_*(pi/2-.05),.30,.40,.62,.001,.003,WOOL,(.22,.23,.15),5,4)
kp(0,.15,.20,.50,.002,.012,LEATHER,(.12,.12,.11)); kp(0,.09,.28,.42,.014,.010,STEEL,(.22,.22,.21)); kp(0,.52,.52,.74,.001,.0028,WOOL,(.22,.23,.15),7,4); kp(pi,.30,.25,.55,.002,.014,WOOL,(.18,.185,.13),5,4)
for s_ in(-1,1): loft(HEAD,[ell(s_*1.35,1.10,-.030),ell(s_*1.20,1.04,-.085),ell(s_*.95,.98,-.128),ell(s_*.45,.93,-.158),ell(0,.92,-.164)],lambda t:(.0075,.0020),WOOL,one('head'),8,col=(.13,.14,.10),ref=(0,0,1)); loft(HEAD,[ell(s_*2.05,1.10,-.055),ell(s_*1.55,1.06,-.075),ell(s_*1.15,1.02,-.100)],lambda t:(.0070,.0020),WOOL,one('head'),8,col=(.13,.14,.10),ref=(0,0,1))
# koruyucu gözlük: kaskın önüne kaldırılmış
def gz(u,v): a=(u-.5)*2.15; return ell(a,1.215+.035*math.cos(a),.030+.052*v*(1-.15*abs(u-.5)*2),.012)
plate(HEAD,lambda s,t:(np.array(gz(s,t)),np.array([math.sin((s-.5)*2.15),-math.cos((s-.5)*2.15),.15])),11,5,.010,LEATHER,one('head'),(6,6),.5,(.10,.10,.10)); plate(HEAD,lambda s,t:(np.array(gz(.06+.88*s,.14+.72*t)),np.array([math.sin((s-.5)*2.0),-math.cos((s-.5)*2.0),.15])),11,5,.014,SKIN,one('head'),(2,2),.5,(.050,.030,.002),.004)
grid(HEAD,[[ell(t,1.19,.052+.016*k_,.010) for t in np.linspace(1.05,2*pi-1.05,26)] for k_ in(0,1)],lambda i,j:(j*.1,i*.05),WOOL,(.10,.10,.10),one('head')); grid(HEAD,[[ell(t,1.19,.052+.016*k_,.010) for t in np.linspace(1.05,2*pi-1.05,26)] for k_ in(0,1)],lambda i,j:(j*.1,i*.05),WOOL,(.10,.10,.10),one('head'),flip=True)
# ---- BORDO BERE: sağa yatık keçe, deri şerit, altın arma
part('bere')
def br(u,v):
    t=u*2*pi; 
    if v<.22: q=v/.22; r=1.055+.24*math.sin(q*pi/2)*(1+.35*max(0,-math.sin(t))); z=.018+.030*q+.010*math.cos(t)
    else: q=(v-.22)/.78; r=(1.295+.084*max(0,-math.sin(t)))*math.cos(q*pi/2)**.62; z=.048+.010*math.cos(t)+.062*math.sin(q*pi/2)+.004*math.sin(t*5+q*9)*math.sin(q*pi)
    yat=-.052*max(0,-math.sin(t))**1.2*(r/1.3)**2+.030*max(0,math.sin(t))*min(1,r/1.1); ar=-.012*max(0,-math.cos(t)); return ell(t,r,z+yat*min(1,v/.2)+ar)
shell(HEAD,br,44 if LO else 72,18,WOOL,hw_,lambda i,j:(j*.05,i*.05),lambda i,j:tuple(np.array([.40,.018,.050])*(1+.10*noise3(i*.7,j*.5,2))),.005)
grid(HEAD,[[ell(t,1.055,.008+.018*k_+.010*math.cos(t),.004+.003*math.sin(pi*k_)) for t in np.linspace(0,2*pi,49)[:-1]] for k_ in(0,.33,.66,1)],lambda i,j:(j*.08,i*.05),LEATHER,(.10,.09,.085),one('head'),closeu=True)
for q in(-1,1): loft(HEAD,[ell(pi+q*.05,1.07,.012,.004),ell(pi+q*.10,1.10,-.015,.006),ell(pi+q*.13,1.08,-.045,.006)],lambda t:(.006,.0015),LEATHER,one('head'),6,col=(.10,.09,.085),ref=(0,-1,0))
p=np.array(br(.085,.16)); e=np.array([math.sin(.53),-math.cos(.53),.10]); lathe(HEAD,[(.021,.0),(.0215,.004),(.018,.006),(.016,.005),(.012,.010),(.0002,.012)],p,e,GOLD,hw1,22,flute=lambda q,a:.10*math.cos(a*9)*(q<.5)); 
for s_ in(-1,1): loft(HEAD,[p+e*.007+np.array([s_*q*.024*math.cos(.53),s_*q*.024*math.sin(.53),.004+.016*q**.7]) for q in np.linspace(.3,1.25,6)],lambda t:(.0045*(1-t*.8),.002),GOLD,hw1,6)
# ---- 1915: kabalak, hakî ceket, palaska fişeklik, dolak, ekmek torbası
HK=(.52,.415,.235); HK2=(.45,.36,.205)
part('kabalak')
def kbl(u,v):
    t=u*2*pi; a=v*pi/2; r=(1.12+.03*math.cos(2*t))*math.cos(a)**.55; z=-.004+.146*math.sin(a)**.85+.012*math.cos(t)*(1-v); return ell(t,r,z,.004)
shell(HEAD,kbl,36 if LO else 60,13,WOOL,hw_,lambda i,j:(j*.05,i*.05),lambda i,j:tuple(np.array(HK)*(1+.08*noise3(i*.6,j*.5,4))),.005)
for k_ in range(8):   # sarılmış kumaş katları: kubbeyi izler
    a_=(.03+.72*k_/7)*pi/2; z0=-.004+.140*math.sin(a_)**.85+.006; R_=1.12*math.cos(a_)**.55; tl_=(.013 if k_%2 else -.011)*(1-.07*k_); grid(HEAD,[[ell(t,R_+.014*math.sin(t*2+k_*1.7),z0+tl_*math.cos(t+k_*.9)+.0125*math.sin(a),.006+.0052*math.cos(a)*(1+.25*math.sin(t*9+k_*2+a*2))) for t in np.linspace(0,2*pi,73 if not LO else 45)[:-1]] for a in np.linspace(-pi/2,pi/2,7)],lambda i,j:(j*.05,i*.02),WOOL,lambda i,j,k_=k_:tuple(np.array(HK)*(.84+.20*math.sin(i/6*pi))*(1 if k_%2 else .95)),hw1,closeu=True)
plate(HEAD,lambda s,t:(ell((s-.5)*1.7,1.13+.30*t*math.cos((s-.5)*1.5),.016-.030*t,.004),np.array([0,-.25,1.])),11,5,.005,WOOL,one('head'),(7,7),.4,HK2); plate(HEAD,lambda s,t:(ell(pi+(s-.5)*2.2,1.13+.26*t*math.cos((s-.5)*1.2),.010-.055*t,.004),np.array([0,.45,1.])),11,5,.005,WOOL,one('head'),(7,7),.4,HK2)
part('ceket15'); addg(BODY,UZ,kol(6),WOOL,lambda P,w:tuple(np.array(HK)*(1+.10*noise3(*(P*7)))))
pnl(.06,.022,zW-.07,_nk-.004,.017,.004,WOOL,HK2,.001,3,12)
for i in range(6): p,n=tor(.06,zW-.05+i*(_nk-.03-zW+.05)/5,.022); lathe(BODY,[(.0085,-.002),(.009,.002),(.0065,.0055),(.0002,.0068)],p,n,GOLD,tw(0,zC),12,col=(.75,.65,.5))
yaka(.05,2*pi+.02,_nk-.016,_nk+.036,.010,.011,WOOL,(.50,.40,.225))
for s_ in(-1,1): yaka(s_*.34-.17,s_*.34+.17,_nk-.004,_nk+.026,.0125,.0135,WOOL,(.42,.05,.045),6.,.002)
for s_ in(-1,1): kutu(s_*.52,zC+.005,.085,.085,.015,.007,WOOL,HK2); kutu(s_*.60,zW-.075,.095,.095,.016,.007,WOOL,HK2)
skt=lambda t,v:np.array([math.sin(t)*(.168+.055*v),hd['hips'][1]-.006-math.cos(t)*(.128+.050*v),zW-.055-.155*v])   # ceket eteği
for a0_,a1_ in((.10,pi+.05),(pi-.02,2*pi-.10)): shell(BODY,lambda u,v:skt(a0_+(a1_-a0_)*u,v)+np.array([0,0,.006*math.sin(u*14)])*v,18,6,WOOL,lambda i,j:skw(a0_+(a1_-a0_)*j/18,zW-.055-.155*i/6),lambda i,j:(j*.13,i*.15),HK,.004,closeu=False)
part('fiseklik'); grid(BODY,[[tor(j/48*2*pi,zW+.022*(v-.5)*2,.022+(.006 if 0<v<1 else -.004))[0] for j in range(48)] for v in(0,.02,.5,.98,1)],lambda i,j:(j*.16,i*.05),LEATHER,(.95,.52,.34),lambda i,j:tw(0,zW),closeu=True)
kutu(0,zW,.060,.050,.026,.006,GOLD,(1,1,1),False); [kutu(s_*q,zW-.002,.060,.072,.026,.034,LEATHER,(.90,.48,.30)) for s_ in(-1,1) for q in(.55,1.02)]
for s_ in(-1,1): aski([tor(s_*.60,zW+.01,.02)[0],tor(s_*.60,zC-.03,.02)[0],tor(s_*.58,zC+.05,.02)[0],[s_*.095,cyT-.07,_nk-.02],[s_*.100,cyT,_nk+.03],[s_*.090,cyT+.08,_nk-.02],tor(pi-s_*.45,zC+.02,.02)[0],tor(pi-s_*.22,zW+.02,.02)[0]],.013,.003,LEATHER,(.90,.48,.30),.006)
L=[tor(-1.05,zC+.10,.026)[0],tor(-.55,zC+.03,.026)[0],tor(0,zC-.05,.028)[0],tor(.62,zW+.07,.030)[0],tor(1.30,zW-.02,.034)[0]]; aski([tor(pi+.55,zC+.05,.02)[0],[-.095,cyT+.05,_nk],[-.105,cyT-.04,_nk+.02],tor(-.62,zC+.06,.02)[0],tor(-.2,zC-.02,.02)[0],tor(.5,zW+.09,.02)[0],tor(1.2,zW+.01,.02)[0]],.014,.003,WOOL,(.62,.53,.36),.009); kutu(1.55,zW-.085,.165,.155,.030,.045,WOOL,(.66,.57,.40)); lathe(BODY,[(.0002,-.07),(.045,-.06),(.055,0),(.050,.05),(.018,.065),(.018,.085),(.0002,.088)],tor(-1.75,zW-.07,.060)[0],(0,0,1),LEATHER,tw(-1.75,zW-.07),18,col=(.85,.46,.30))
part('dolak')
for s in('.L','.R'):
    a,d,x,y,L_=limb('shin'+s,'shin'+s); nn=11; BVl=BVHTree.FromPolygons([tuple(v) for v in LG[0]]+[tuple(v) for v in BT5[0]],LG[1]+[[i+len(LG[0]) for i in f] for f in BT5[1]])
    for k_ in range(nn):
        t0=.10+.72*k_/nn; G=[]
        for v,ek in((-.10,.006),(.0,.0120),(.085,.0100),(.10,.004)):
            row=[]
            for j in range(22): q=j/22*2*pi; t=t0+v*.72+.026*math.sin(q)*(1 if k_%2 else -1); dr=x*math.cos(q)+y*math.sin(q); c=a+d*L_*t; h=BVl.ray_cast(Vector(c+dr*.2),Vector(-dr),.2)[0]; rr=(np.array(h)-c)@dr if h else .05; row.append(c+dr*(rr+ek))
            G.append(row)
        G=np.array(G); dr0=x; nrm=np.cross(G[1][1]-G[1][0],G[2][0]-G[1][0])@dr0; grid(BODY,G,lambda i,j:(j*.09,i*.10),WOOL,tuple(np.array(HK2)*(.92 if k_%2 else 1.02)),one('shin'+s),closeu=True,flip=nrm<0)
# ---- SU ALTI KOMANDOSU: dalış elbisesi, başlık, maske, tüp, regülatör, dengeleyici, bacak bıçağı
NE=(.115,.118,.125); NE2=(.05,.20,.24)
part('dalust'); addg(BODY,DR,kol(5),LEATHER,lambda P,w:NE if not(abs(abs(fw(P))-1.0)<.16 and P[2]>zW-.05 and armw(w)<.3) else NE2); addg(BODY,DLG,bac(4),LEATHER,lambda P,w:NE); [band('uarm',q,.016,.007,LEATHER,NE2,.002) for q in(.30,.36)]; band('thigh',.35,.016,.008,LEATHER,NE2,.002); band('farm',.92,.03,.006,LEATHER,(.07,.07,.075),.003)
loft(BODY,[tor(0,z,.0085)[0] for z in np.linspace(zW-.05,_nk-.01,14)],lambda t:(.0055,.0028),STEEL,lambda t:tw(0,zW+t*.3),6,7,(.35,.35,.36),ref=(1,0,0))
part('dalbas')
def db(u,v):   # yüzü açık başlık
    t=u*2*pi; a=v*pi/2; fr=max(0,math.cos(t)); al=ss(.62,.90,fr); zb=-.235*(1-al)+.050*al; r=1.055*(math.cos(a)**.55 if v>0 else 1); z=zb+(.140-zb)*math.sin(a)**.9; k=1 if z>-.10 else 1-.28*ss(-.10,-.24,z); return ell(t,r*k,z,.004)
shell(HEAD,db,48 if LO else 84,18,LEATHER,lambda i,j:(lambda z:(lambda a:(a.__setitem__(BI['neck'],float(ss(-.11,-.22,z))),a.__setitem__(BI['head'],1-float(ss(-.11,-.22,z))),a)[2])(np.zeros(len(BN))))(db(j/(48 if LO else 84),i/18)[2]-hc[2]),lambda i,j:(j*.05,i*.06),NE,.005)
def ms(u,v): a=(u-.5)*1.75; return ell(a,1.155+.04*math.cos(a),.030+.075*v*(1-.18*(abs(u-.5)*2)**3),.014)
mn=lambda s,t:np.array([math.sin((s-.5)*1.75),-math.cos((s-.5)*1.75),.12])
plate(HEAD,lambda s,t:(np.array(ms(s,t)),mn(s,t)),11,6,.022,LEATHER,one('head'),(6,6),.5,(.06,.06,.065)); [plate(HEAD,lambda s,t,c_=c_:(np.array(ms(c_+(s-.5)*.40,.14+.72*t)),mn(c_+(s-.5)*.4,t)),6,5,.028,SKIN,one('head'),(2,2),.5,(.003,.050,.060),.003) for c_ in(.27,.73)]
grid(HEAD,[[ell(t,1.10,.062+.022*k_,.010) for t in np.linspace(.9,2*pi-.9,26)] for k_ in(0,1)],lambda i,j:(j*.1,i*.05),LEATHER,(.05,.05,.055),one('head')); grid(HEAD,[[ell(t,1.10,.062+.022*k_,.010) for t in np.linspace(.9,2*pi-.9,26)] for k_ in(0,1)],lambda i,j:(j*.1,i*.05),LEATHER,(.05,.05,.055),one('head'),flip=True)
part('tup'); wc=wv(chest=.75,spineB=.25)
for s_ in(-1,1):
    c=tor(pi+s_*.36,zC-.02,.062)[0]; c[0]=s_*.062; lathe(BODY,[(.0002,-.235),(.030,-.230),(.050,-.205),(.052,-.18),(.052,.145),(.048,.175),(.030,.198),(.014,.205),(.014,.225),(.020,.228),(.020,.245),(.0002,.248)],c,(0,0,1),SKIN,wc,26,col=(.62,.60,.28) if 0 else (.42,.30,.02)); [lathe(BODY,[(.0525,q-.012),(.056,q-.010),(.056,q+.010),(.0525,q+.012)],c,(0,0,1),WOOL,wc,24,col=(.08,.08,.085)) for q in(-.10,.08)]
    loft(BODY,[c+[0,0,.236],c+[-s_*.03,.0,.245],[0,c[1],c[2]+.240]],lambda t:.009,STEEL,wc,8)
    H=[np.array([s_*.01,c[1],c[2]+.240]),np.array([s_*.11,c[1]-.01,c[2]+.255]),np.array([s_*.155,cyT-.02,_nk+.035]),np.array([s_*.120,cyT-.13,_nk-.01]),tor(s_*.42,zC+.065,.055)[0],tor(s_*.30,zC-.015,.055)[0]]; T_=np.linspace(0,1,24); H_=[sum(math.comb(5,i)*t**i*(1-t)**(5-i)*H[i] for i in range(6)) for t in T_]; loft(BODY,H_,lambda t:.0078,LEATHER,wc,8,8,(.09,.09,.095))
p,n=tor(.30,zC-.015,.062); lathe(BODY,[(.0002,-.006),(.030,-.006),(.033,.004),(.030,.020),(.022,.026),(.0002,.027)],p,n,LEATHER,tw(.3,zC),20,col=(.10,.10,.105)); lathe(BODY,[(.020,.026),(.021,.029),(.016,.030)],p,n,STEEL,tw(.3,zC),18); p,n=tor(-.30,zC-.015,.062); lathe(BODY,[(.0002,-.004),(.026,-.004),(.028,.010),(.024,.016),(.0002,.017)],p,n,STEEL,tw(-.3,zC),20,col=(.5,.48,.3))
for s_ in(-1,1): pnl(s_*.46,.045,zW+.06,zC+.10,.016,.020,WOOL,(.085,.088,.095),.008,5,9); pnl(s_*pi/2,.075,zW+.04,zW+.12,.014,.014,WOOL,(.085,.088,.095),.004,5,5); aski([tor(s_*.5,zC+.06,.02)[0],[s_*.090,cyT-.08,_nk-.02],[s_*.096,cyT,_nk+.03],[s_*.090,cyT+.08,_nk-.02],tor(pi-s_*.45,zC+.05,.02)[0]],.021,.006,WOOL,(.085,.088,.095),.008)
pnl(0,.105,zW+.015,zW+.050,.014,.008,WOOL,(.085,.088,.095),.002,9,3); kutu(0,zW+.032,.050,.040,.024,.010,STEEL,(.40,.40,.41),False)
uzkutu('shin','.L',.30,0,.032,.185,.016,LEATHER,(.07,.07,.075),.014); uzkutu('shin','.L',.14,0,.024,.075,.022,LEATHER,(.30,.22,.05),.018)
# ---- PİLOT: uçuş tulumu, denge kuşağı, hayatta kalma yeleği, kask, siperlik, oksijen maskesi
YT=(.215,.235,.160)
part('tulum'); addg(BODY,UZ,kol(6),WOOL,lambda P,w:tuple(np.array(YT)*(1+.10*noise3(*(P*7))))); addg(BODY,LG,bac(5),WOOL,lambda P,w:tuple(np.array(YT)*(1+.10*noise3(*(P*7)))))
loft(BODY,[tor(0,z,.019)[0] for z in np.linspace(zW-.09,_nk-.005,16)],lambda t:(.006,.0022),STEEL,lambda t:tw(0,zW+t*.3),6,7,(.55,.55,.5),ref=(1,0,0)); [kutu(s_*.50,zC+.03,.075,.060,.015,.004,WOOL,tuple(np.array(YT)*.9),False) for s_ in(-1,1)]
yaka(.22,2*pi-.22,_nk-.018,_nk+.026,.012,.022,WOOL,YT)
for s in('.L','.R'): q=(0 if s=='.L' else pi); uzkutu('thigh',s,.55,-pi/2 if 0 else q,.10,.13,.006,WOOL,tuple(np.array(YT)*.9),.018); uzkutu('uarm',s,.40,q,.06,.07,.005,SILK if s=='.L' else WOOL,(.60,.03,.035) if s=='.L' else tuple(np.array(YT)*.85),.016)
part('gkusak'); [pnl(t,.060,zW-.07,zW+.05,.019,.012,WOOL,(.27,.27,.18),.005,6,5) for t in(-.5,.5)]; band('thigh',.45,.10,.022,WOOL,(.27,.27,.18),.006); band('thigh',.72,.06,.022,WOOL,(.27,.27,.18),.006); band('shin',.20,.09,.020,WOOL,(.27,.27,.18),.006); loft(BODY,[tor(.8,zW+.03,.035)[0],tor(1.05,zW-.05,.065)[0],tor(1.1,zW-.14,.075)[0]],lambda t:.010,LEATHER,tw(.9,zW),9,8,(.10,.10,.10))
part('canyelek')
for s_ in(-1,1):
    pnl(s_*.58,.055,zW+.05,zC+.09,.018,.016,WOOL,(.235,.235,.15),.008,6,9); aski([tor(s_*.5,zC+.05,.03)[0],[s_*.090,cyT-.08,_nk-.02],[s_*.095,cyT,_nk+.03],[s_*.090,cyT+.08,_nk-.02],tor(pi-s_*.45,zC+.04,.02)[0],tor(pi-s_*.15,zC-.06,.02)[0],tor(pi-s_*.10,zW+.05,.02)[0]],.020,.004,WOOL,(.30,.29,.19),.008); loft(BODY,[tor(s_*.30,z,.034+.014*math.sin((z-zW)/(zC-zW)*pi))[0] for z in np.linspace(zW+.01,zC+.11,10)],lambda t:(.024,.016),LEATHER,lambda t:tw(0,zW+t*(zC-zW)),10,5,(.30,.17,.045) if 0 else (.17,.175,.12))
    kutu(s_*.64,zC-.005,.062,.070,.034,.024,WOOL,(.20,.20,.13)); kutu(s_*.64,zW+.095,.066,.080,.034,.028,WOOL,(.20,.20,.13))
kutu(0,zC-.03,.050,.032,.036,.010,STEEL,(.5,.5,.5),False); loft(BODY,[tor(-.3+.6*q,zC-.03,.036)[0] for q in np.linspace(0,1,7)],lambda t:(.011,.003),WOOL,tw(0,zC),6,7,(.30,.29,.19),ref=(0,0,1))
part('pilkask')
def pk(u,v): t=u*2*pi; a=v*pi/2; fr=max(0,math.cos(t)); al=ss(.45,.85,fr); zb=-.100*(1-al)+.030*al; r=(1.20+.02*abs(math.sin(t)))*math.cos(a)**.56; return ell(t,r,zb+(.166-zb)*math.sin(a)**.9,.010)
shell(HEAD,pk,44 if LO else 80,16,SKIN,hw_,lambda i,j:(j*.05,i*.05),lambda i,j:(.17,.18,.18) if not(38<j*(80/(44 if LO else 80))<42) else (.34,.012,.016),.008)
for s_ in(-1,1): lathe(HEAD,[(.040,-.004),(.041,.008),(.034,.014),(.020,.016),(.0002,.016)],ell(s_*pi/2,1.20,-.035,.010),(s_,0,0),LEATHER,hw1,22,col=(.13,.13,.13))
def vz(u,v): a=(u-.5)*2.5; return ell(a,1.245+.03*math.cos(a),.040+.088*v,.016-.010*v)
vn=lambda s,t:np.array([math.sin((s-.5)*2.5),-math.cos((s-.5)*2.5),.1+.45*t])
plate(HEAD,lambda s,t:(np.array(vz(s,t)),vn(s,t)),15,7,.006,SKIN,one('head'),(1.5,1.5),.5,(.040,.022,.002),.002); plate(HEAD,lambda s,t:(np.array(vz(s,.86+.16*t)),vn(s,1)),15,3,.011,LEATHER,one('head'),(6,6),.5,(.12,.12,.12)); kp2=lambda c_:None
lathe(HEAD,[(.010,0),(.011,.010),(.0002,.014)],vz(.5,1.05),(0,-.3,1),LEATHER,hw1,12,col=(.12,.12,.12))
part('maske')   # göğüse asılı oksijen maskesi ve hortumu
p,n=tor(-.10,zC+.075,.062); M1=np.array([0,-.35,1.]); lathe(BODY,[(.0002,-.030),(.022,-.028),(.034,-.008),(.036,.014),(.028,.034),(.020,.040),(.0002,.041)],p,n*.9+np.array([0,0,.35]),LEATHER,tw(0,zC),20,col=(.17,.18,.17),sx=1.,sy=1.25); lathe(BODY,[(.014,.038),(.016,.048),(.010,.052),(.0002,.052)],p,n*.9+np.array([0,0,.35]),STEEL,tw(0,zC),14)
H=[p+n*.01-np.array([0,0,.03]),p+n*.03-np.array([0,0,.12]),tor(.30,zW+.11,.075)[0],tor(.95,zW+.06,.062)[0]]; T_=np.linspace(0,1,30); loft(BODY,[(1-t)**3*H[0]+3*t*(1-t)**2*H[1]+3*t*t*(1-t)*H[2]+t**3*H[3] for t in T_],lambda t:.0125*(1+.14*math.sin(t*150)),LEATHER,lambda t:tw(0,zC-t*(zC-zW)),10,8,(.12,.12,.12))
for s_ in(-1,1): loft(BODY,[p+np.array([s_*.03,0,.01]),p+np.array([s_*.055,.01,.045]),np.array([s_*.085,cyT-.075,_nk+.005])],lambda t:(.006,.0016),WOOL,tw(0,zC),6,8,(.16,.16,.12),ref=(0,0,1))
