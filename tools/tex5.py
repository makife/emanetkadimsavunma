# 1.8: turkuaz su / buz
src=open('tools/textures.py').read(); src=src[:src.index('# --- ortak')].replace('N=1024','N=512'); exec(src)
b=spec(1.6,1,14,s=401); f=spec(.8,10,90,s=402); r1=np.abs(spec(1.5,2,22,s=403)); r2=np.abs(spec(1.4,3,30,s=404)); v=np.exp(-(r1/.10)**2)*.7+np.exp(-(r2/.08)**2)*.5
c=mix(C(.12,.50,.56),C(.36,.78,.80),ss(-1.4,1.5,b)); c=mix(c,C(.86,.97,.97),np.clip(v,0,1)*.75); c*=(1+.04*f)[...,None]; save('ice',c,.004*b+.0015*v,.16+.10*np.clip(v,0,1),0.,1.,1.)
