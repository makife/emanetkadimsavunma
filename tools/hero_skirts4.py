# padişah kaftanları
def kurkkenar(P,W_,t0,t1,c,kıl,uçlar=None,MT=FUR):   # önde açık iki kenara ve eteğe kürk
    for e in(0,1):
        G=[[P(e+(1-2*e)*(x*.030),v,.010+.014*math.sin(pi*min(1,max(0,x)))) for x in np.linspace(-.12,1,5)] for v in np.linspace(.02,1.,18)]; grid(BODY,G,lambda i,j:(j*.05,i*.06),MT,c,lambda i,j,G=G:skw(t0+(t1-t0)*(e+(1-2*e)*.015),G[i][j][2]),flip=e==0)
        for i in range(NH(620)): x=rng.random(); v=rng.random(); p=P(e+(1-2*e)*x*.030,v,.018); t=t0+(t1-t0)*(e+(1-2*e)*x*.03); n=np.array([math.sin(t)-(1-2*e)*.6*(x-.5),-math.cos(t),-.35])+rng.normal(0,.25,3); n/=np.linalg.norm(n); loft(BODY,[p,p+n*.012,p+n*.024+np.array([0,0,-.005])],lambda q:.0017*(1-.85*q)*(2.6 if LO else 1),SKIN,skw(t,p[2]),3,col=tuple(np.array(kıl if uçlar is None or i%9 else uçlar)*rng.uniform(.7,1.4)),ref=(1,.3,.2))
# iç entari: önü kapalı, bileğe inen kemha
part('etek23'); skirt(D2(6),D2(354),lambda t:zF+.13,lambda t,v:(.150+.050*sid(t)+.02*max(0,math.cos(t)))*(1-.40*bkk(t))*v**.46,lambda t,v:.013*v**.7*math.sin(t*13),SILK,WOOL,120,20,1.6,col=(1,1,1),icol=(.5,.3,.08),trim=GOLD,trimw=.04,uvv=4.,off=.014)
# dış kaftan: önü boydan açık, yere değen, iri desenli, samur kenarlı
part('etek22'); P,W_=skirt(D2(27),D2(333),lambda t:zF+.06-.02*bkk(t),lambda t,v:(.212+.075*sid(t))*(1-.28*bkk(t))*v**.56,lambda t,v:.017*v**.8*math.sin(t*10),SILK,WOOL,118,24,1.5,col=(1.05,1.05,1.05),icol=(.55,.09,.07),trim=GOLD,trimw=.05,uvv=4.0,off=.028); kurkkenar(P,W_,D2(27),D2(333),(.40,.30,.25),(.062,.038,.026))
part('etek25'); P,W_=skirt(D2(27),D2(333),lambda t:zF+.06-.02*bkk(t),lambda t,v:(.212+.075*sid(t))*(1-.28*bkk(t))*v**.56,lambda t,v:.017*v**.8*math.sin(t*9+1),SILK,WOOL,118,24,1.5,col=(1.05,1.05,1.05),icol=(.62,.42,.10),trim=GOLD,trimw=.05,uvv=4.0,off=.028); kurkkenar(P,W_,D2(27),D2(333),(1.5,1.47,1.38),(.74,.72,.66),(.02,.018,.018),WOOL)
# sefer kaftanı: diz altı, dört yırtmaç, geniş
part('etek24')
for a,b in((D2(12),D2(86)),(D2(94),D2(176)),(D2(184),D2(266)),(D2(274),D2(348))): skirt(a,b,lambda t:zS-.20,lambda t,v:(.205+.055*sid(t)+.030*max(0,math.cos(t)))*(1-.40*bkk(t))*v**.42,lambda t,v:.012*v*math.sin(t*12),SILK,WOOL,34,18,1.6,col=(1.05,1.05,1.05),icol=(.62,.42,.10),trim=GOLD,trimw=.07,uvv=3.2,off=.026)
part('base')
