# 2.20 sesleri: tabanca, seri tüfek, pompalı, keskin nişancı, bombaatar, şarjör, mekanizma, boş tetik, sekme
import sys; sys.path.insert(0,'tools'); from snd_kit import *
import json,subprocess,base64,wave,os
exec(open('tools/sfx.py').read().split("# ---------------- savuruşlar")[0].split("R.random()")[0].rsplit('\n',1)[0].split("import *",1)[1]) if 0 else None
O={}; out=lambda n,x,L:O.__setitem__(n,level(tail(x),L)); cut=lambda x,d,o=.05:fade(x[...,:int(d*SR)],.0005,o)
g1,g2=S('gunshot-1'),S('gunshot-2')
for i in range(3): out(f'oto{i}',verb(mix((crack(.004,3600),1,0),(crack(.022,1500),2,.003),(boom(180,52,.16,5,4),1,.003),(cut(rate((g1,g2)[i%2],1.32+.05*i),.34,.20),0,.0),(hp(cut(rate(g2,1.9),.16,.1),1800),-7,0),dur=.42),.8,.16),-13)
for i in range(2): out(f'taba{i}',verb(mix((crack(.005,3000),1,0),(crack(.030,1300),2,.004),(boom(230,66,.15,5,4),0,.004),(cut(rate((g2,g1)[i],1.18),.42,.26),0,0),dur=.55),.9,.18),-12)
for i in range(2): out(f'pompa{i}',verb(mix((crack(.009,2200),2,0),(crack(.07,900),4,.006),(boom(150,32,.55,6,4),4,.006),(cut(rate((g1,g2)[i],.80),1.1,.6),1,0),(cut(rate(S('explosionCrunch_00%d'%(i+1)),1.0),.7,.4),-5,.01),dur=1.3),1.6,.26),-9)
for i in range(2): out(f'nisan{i}',verb(mix((crack(.005,4200),4,0),(crack(.05,1500),3,.005),(boom(190,34,.7,6,4),3,.005),(cut(rate((g2,g1)[i],.92),1.7,1.0),1,0),(sweep(.9,[(0,2200),(.9,260)],.9,[(0,0),(.01,1),(.9,0)],2200+i,2),-8,.02),dur=1.9),2.4,.34),-8)
for i in range(2): out(f'bomba_at{i}',mix((boom(240,58,.22,4,3),3,0),(lp(cut(rate(g1,.7),.35,.2),900),0,0),(sweep(.30,[(0,900),(.3,240)],.8,[(0,0),(.02,1),(.3,0)],2230+i),-3,.01),(S('metalClick'),-12,.05),dur=.6),-12)
out('sarjor',mix((rate(S('metalLatch'),1.1),-2,0),(rate(S('handleSmallLeather'),1.2)[:int(.3*SR)],-7,.05),(rate(S('reload-1'),.95),0,.34),(rate(S('metalClick'),.9),-3,.50)),-20)
out('kurma',mix((S('reload-1'),0,0),(rate(S('metalLatch'),.9),-2,.14)),-18); out('bos',mix((rate(S('metalClick'),1.5)[:int(.12*SR)],0,0),),-24)
for i in range(3): out(f'sek{i}',mix((crack(.006,2600),-2,0),(cut(rate(S('clang-1'),2.1+.25*i),.22,.15),-10,0),(sweep(.20,[(0,5200),(.2,1700)],.3,[(0,0),(.01,1),(.2,0)],2260+i),-6,0)),-24)
j=json.load(open('assets/sfx.json')); os.makedirs('work/sfx220',exist_ok=True)
for n,x in O.items():
    x=np.atleast_2d(x); f=f'work/sfx220/{n}.wav'; w=wave.open(f,'wb'); w.setnchannels(x.shape[0]); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x.T,-1,1)*32767).astype('<i2').tobytes()); w.close(); j[n]=base64.b64encode(subprocess.run(['ffmpeg','-v','error','-i',f,'-q:a','4','-f','mp3','-'],capture_output=True,check=True).stdout).decode(); print(n,round(x.shape[1]/SR,2),round(float(np.abs(x).max()),2),len(j[n])//1000)
json.dump(j,open('assets/sfx.json','w'),separators=(',',':'))
