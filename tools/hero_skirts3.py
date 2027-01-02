# 1.8 etekleri
part('etek13'); P,W_=skirt(D2(3),D2(357),lambda t:zS+.14-.06*math.sin(t*3.+.5),lambda t,v:(.125+.05*sid(t))*(1-.42*bkk(t))*v**.55,lambda t,v:.010*v*math.sin(t*14),PARS,LEATHER,110,10,1.6,uvv=1.4,col=(1.25,1.15,1.0),icol=(.3,.2,.14)); fringe(P,W_,700,.026,(.38,.24,.10),lambda u:(u,1.))
# zeybek: belden sarkan çapraz üçgen poşu
part('etek14'); skirt(D2(28),D2(200),lambda t:zS+.02+.42*abs((t-D2(112))/D2(86))**1.2,lambda t,v:(.115+.05*sid(t))*(1-.42*bkk(t))*v**.6,lambda t,v:.012*v*math.sin(t*15),SILK,WOOL,60,14,1.4,col=(1,1,1),icol=(.5,.3,.08),trim=GOLD,trimw=.05,uvv=2.4)
# derviş: çok bol, yere yakın ak tennure
part('etek15'); skirt(D2(3),D2(357),lambda t:zF+.10,lambda t,v:(.27+.05*sid(t))*(1-.25*bkk(t))*v**.75,lambda t,v:.017*v**.8*math.sin(t*16+.4),WOOL,WOOL,132,24,5.,col=(1.28,1.24,1.14),icol=(1.1,1.05,.95),trim=WOOL,trimw=.03,off=.006)
# müneccim: gece mavisi, sırma kenarlı, önü kapalı geniş cübbe eteği
part('etek16'); skirt(D2(3),D2(357),lambda t:zF+.09,lambda t,v:(.18+.06*sid(t))*(1-.36*bkk(t))*v**.62,lambda t,v:.018*v**.7*math.sin(t*11),SILK,WOOL,124,24,.9,col=(1,1,1),icol=(.62,.42,.10),trim=GOLD,trimw=.05,uvv=2.6,off=.010)
# kaptan: önü açık, kuyruklu uzun lacivert kaput
part('etek17'); skirt(D2(3),D2(357),lambda t:zS-.24-.10*bkk(t),lambda t,v:(.150+.055*sid(t))*(1-.40*bkk(t))*v**.62,lambda t,v:.012*v*math.sin(t*10),WOOL,WOOL,112,20,5.,col=(.035,.060,.20),icol=(.55,.055,.045),trim=GOLD,trimw=.06,off=.012)
# cellat: yırtık uçlu kara önlük, iki parça
part('etek18')
for a,b in((D2(-52),D2(52)),(D2(70),D2(290))): skirt(a,b,lambda t:zS-.20+.09*abs(math.sin(t*9.7))+.05*math.sin(t*23),lambda t,v:(.160+.055*sid(t))*(1-.40*bkk(t))*v**.48,lambda t,v:.010*v*math.sin(t*16),WOOL,WOOL,46 if b-a<2.5 else 78,18,5.,col=(.050,.045,.048),icol=(.22,.03,.028),trim=LEATHER,trimw=.02,off=.004)
# demirci: önde dize inen kalın deri önlük
part('etek19'); skirt(D2(-66),D2(66),lambda t:zS-.02+.05*abs(t),lambda t,v:(.165+.045*sid(t))*v**.6,lambda t,v:.006*v*math.sin(t*9),LEATHER,LEATHER,56,14,3.4,col=(.72,.44,.28),icol=(.3,.19,.13),trim=LEATHER,trimw=.03,off=.008)
# efe kızı: kat kat, dizde biten kloş etek
part('etek20'); skirt(D2(4),D2(356),lambda t:zS-.08,lambda t,v:(.185+.055*sid(t))*(1-.34*bkk(t))*v**.7,lambda t,v:.020*v**.8*math.sin(t*19),WOOL,WOOL,132,16,5.,col=(.42,.045,.10),icol=(.30,.035,.075),trim=GOLD,trimw=.05,off=.0)
skirt(D2(-30),D2(30),lambda t:zS+.02+.10*abs(t),lambda t,v:(.165+.05*sid(t))*v**.68,lambda t,v:.006*v*math.sin(t*14),SILK,WOOL,30,14,1.4,col=(1,1,1),icol=(.5,.3,.08),trim=GOLD,trimw=.05,uvv=2.4,off=.016)
# sultan: yere değen, arkada kuyruklu ağır kemha
part('etek21'); skirt(D2(5),D2(355),lambda t:zF+.07-.02*bkk(t),lambda t,v:(.225+.07*sid(t))*(1-.15*bkk(t))*v**.52,lambda t,v:.020*v**.8*math.sin(t*13),SILK,WOOL,132,24,1.,col=(1,1,1),icol=(.62,.42,.10),trim=GOLD,trimw=.05,uvv=2.8,off=.008)
part('base')
