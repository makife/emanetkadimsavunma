# silah ucunun taşa sürtmesi (çelik ve ağır)
import re; src=open('/home/claude/game/tools/sfx.py').read(); i=src.index('def out('); j=src.index('\n',src.index('out(',i+8)) if False else None
pre=src[:src.index('def out(')]; pre=re.sub(r'.*(rmtree|os\.remove|unlink).*\n','',pre); exec(pre)
exec('\n'.join(src.split('\n')[3:6]))
V='/tmp/snd/vsco/'; cy=[V+'VSCO 1 Percussion/varMetal/Cymbals/susp/susp_FX_scrape_%d.wav'%k for k in(1,2,3)]; go=[V+'VSCO 1 Percussion/varMetal/Gong/gong_scrape_%d.wav'%k for k in(1,2,3)]
d=.62; E=[(0,0),(.015,1),(.18,.85),(.42,.55),(d,0)]
for i in range(3):
    m=hp(cut(AP(rate(rd(cy[i]),1.25),.02),d,.12),1400); g=cut(np.tile(rate(S('scratch_00%d'%(i+1)),1.05),6),d,.1); ch=np.interp(np.arange(len(g))/SR,np.arange(0,d+.02,.011),.45+.55*np.random.default_rng(i).random(len(np.arange(0,d+.02,.011)))); hiss=sweep(d,[(0,5200),(d,3400)],.35,E,77+i)
    out(f'surt_c{i}',mix((env(m,E),0,0),(hp(env(g*ch,E),1800),-2,0),(hiss*1.,-9,0),(cut(AP(rate(S('drawKnife%d'%(i+1)),.95),.03),.5,.3),-5,0),(rate(IM('Metal_heavy',i),1.3) if False else m[:10]*0,-60,0)),-16)
    m=cut(AP(rate(rd(go[i]),1.1),.03),d,.12); g=cut(np.tile(rate(S('scratch_00%d'%(i+1)),.62),4),d,.1); out(f'surt_a{i}',mix((env(m,E),-1,0),(env(g,E),0,0),(boom(95,45,.3),-6,0),(lp(sweep(d,[(0,500),(d,240)],.8,E,99+i),1400),-5,0)),-16)
import wave
for n,(x,c) in O.items():
    y=np.atleast_2d(x.mean(0) if x.ndim>1 else x); w=wave.open('work/sfx/'+n+'.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y.T,-1,1)*32767).astype('<i2').tobytes()); w.close(); X=np.abs(np.fft.rfft(y[0])); f=np.fft.rfftfreq(y.shape[1],1/SR); print(n,round(y.shape[1]/SR,2),'sn merkez',int((X*f).sum()/X.sum()),'Hz')
