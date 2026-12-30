# dökümlü şalvar: LG=(P,yüzler,ağırlık,normal,kenar,iç). Kalça bölgesi gövde etrafında dışbükey zarfa, baldır kemik etrafında yuvarlak kesite çekilir.
_P,_F,_W=LG[0],LG[1],LG[2]; _cy=hd['hips'][1]*.5+cyT*.5; _m0=np.abs(_P[:,0])<.012; zCr=_P[_m0][:,2].min(); print('ağ',round(zCr,3),'bel',round(zW,3))
from scipy.spatial import ConvexHull
_nz,_nt=30,64; _z0,_z1=zCr-.16,zW; _RR=np.zeros((_nz,_nt)); _dz=(_z1-_z0)/(_nz-1)
for _i in range(_nz):
    _zz=_z0+_dz*_i; _zc=min(_zz,_P[:,2].max()-.012); _w=_dz*1.3
    while (np.abs(_P[:,2]-_zc)<_w).sum()<14: _w*=1.3
    _q=_P[np.abs(_P[:,2]-_zc)<_w][:,:2]-[0,_cy]; _h=_q[ConvexHull(_q).vertices]
    for _j in range(_nt):
        _t=_j/_nt*2*pi; _d=np.array([math.sin(_t),-math.cos(_t)]); _best=0
        for _a,_b in zip(_h,np.roll(_h,-1,0)):   # ışın-kenar kesişimi
            _e=_b-_a; _den=_d[0]*_e[1]-_d[1]*_e[0]
            if abs(_den)<1e-9: continue
            _s=(_a[0]*_e[1]-_a[1]*_e[0])/_den; _u=(_a[0]*_d[1]-_a[1]*_d[0])/_den
            if _s>0 and -1e-6<=_u<=1+1e-6: _best=max(_best,_s)
        _RR[_i,_j]=_best
_RR=gaussian_filter(_RR,(3.2,2.6),mode=('nearest','wrap'))
def _zarf(t,z): a=(t/(2*pi)%1)*_nt; b=np.clip((z-_z0)/(_z1-_z0),0,1)*(_nz-1); j=int(a);i=min(int(b),_nz-2); f,g=a-j,b-i; return (_RR[i,j%_nt]*(1-f)+_RR[i,(j+1)%_nt]*f)*(1-g)+(_RR[i+1,j%_nt]*(1-f)+_RR[i+1,(j+1)%_nt]*f)*g
_nb=[set() for _ in _P]
for f in _F:
    for a,b in zip(f,f[1:]+f[:1]): _nb[a].add(b); _nb[b].add(a)
_nb=[np.array(sorted(x)) for x in _nb]
# yuvarlak baldır
_lim={s:limb('thigh'+s,'thigh'+s) for s in('.L','.R')}
for _i in range(len(_P)):
    s='.L' if _P[_i,0]>0 else '.R'; a,d,x,y,L_=_lim[s]; t=(_P[_i]-a)@d/L_
    if .22<t<1.55:
        o=a+d*(t*L_); 
        if t>1: a2,d2,x2,y2,L2=limb('shin'+s,'shin'+s); o=a2+d2*((_P[_i]-a2)@d2)
        v=_P[_i]-o; r=np.linalg.norm(v); hedef=(.104-.022*min(1,max(0,(t-.3)/.7))-.012*max(0,t-1))*(.95 if HB=='f' else 1.10 if HB=='b' else 1)+.0035*math.sin(t*30+math.atan2(v@y,v@x)*2)+.004*math.sin(math.atan2(v@y,v@x)*5+t*4); k=.72*float(ss(.22,.50,t)*(1-ss(1.35,1.55,t)))
        _P[_i]=o+v*((1-k)+k*max(hedef,r*.94)/max(r,1e-6))
for _i in range(len(_P)):
    z=_P[_i,2]
    if z<_z0+.02: continue
    dx,dy=_P[_i,0],_P[_i,1]-_cy; r=math.hypot(dx,dy); t=math.atan2(dx,-dy); R=_zarf(t,z)
    k=float(ss(zCr-.17,zCr+.03,z))*float(ss(.35,.70,r/max(R,1e-6)))
    rr=r+(R-r)*k*(.96 if r<R else 1); _P[_i,0]=dx*rr/max(r,1e-6); _P[_i,1]=_cy+dy*rr/max(r,1e-6)
# ağ kısmı hafif aşağı sarkar, köşeler yumuşar
for _i in range(len(_P)):
    q=math.exp(-(_P[_i,0]/.045)**2)*float(ss(zCr+.07,zCr-.01,_P[_i,2]))*float(ss(zCr-.10,zCr-.04,_P[_i,2])); _P[_i,2]-=.035*q
_kenar={i for e in LG[4] for i in e}
for _it in range(12 if LO else 30): _P[:]=np.array([_P[i] if i in _kenar or _P[i,2]<zCr-.10 else _P[i]*.5+.5*_P[_nb[i]].mean(0) for i in range(len(_P))])
for _it in range(6 if LO else 22):
    _W2=_W.copy()
    for i in range(len(_P)):
        if _P[i,2]>zCr-.16: _W2[i]=_W[i]*.5+.5*_W[_nb[i]].mean(0)
    _W[:]=_W2
_W/=np.maximum(_W.sum(1,keepdims=True),1e-9)
_N=np.zeros_like(_P)
for f in _F: _N[f]+=np.cross(_P[f[2]]-_P[f[0]],_P[f[-1]]-_P[f[1]])
LG=(_P,_F,_W,_N/np.maximum(np.linalg.norm(_N,axis=1,keepdims=True),1e-12),LG[4],LG[5])
