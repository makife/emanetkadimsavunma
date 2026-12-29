# GIZLILIK.md dosyasından tek başına çalışan web sayfası üretir
import markdown,re,os
t=open('GIZLILIK.md',encoding='utf8').read(); tr,en=re.split(r'\n---\n',t,maxsplit=1)
tr=tr.replace(' · [English version below](#privacy-policy-emanet-kadim-savunma)','')
f=lambda s:re.sub(r'(?<![:\w])makifergan@gmail\.com','<a href="mailto:makifergan@gmail.com">makifergan@gmail.com</a>',markdown.markdown(s,extensions=['sane_lists']))
html=f'''<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Gizlilik Politikası: Emanet: Kadim Savunma</title>
<meta name="description" content="Emanet: Kadim Savunma oyununun gizlilik politikası. Privacy policy of the game.">
<style>
:root{{color-scheme:light dark;--z:#fbf8f2;--y:#2a211a;--a:#8a4b12;--c:#ddd0bd}}
@media(prefers-color-scheme:dark){{:root{{--z:#17120e;--y:#eee4d6;--a:#eeb56a;--c:#45382b}}}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--z);color:var(--y);font:17px/1.65 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;overflow-wrap:anywhere}}
main{{max-width:44rem;margin:0 auto;padding:24px 20px 64px}}
nav{{display:flex;gap:20px;padding-bottom:12px;border-bottom:1px solid var(--c)}}
nav a{{padding:8px 0}}
h1{{font-size:1.75rem;line-height:1.25;margin:32px 0 12px}}
h2{{font-size:1.25rem;line-height:1.3;margin:36px 0 8px}}
h3{{font-size:1.05rem;margin:24px 0 4px}}
p,ul{{margin:0 0 14px}}
ul{{padding-left:22px}}
li{{margin-bottom:6px}}
ol{{margin:0 0 14px;padding-left:24px}}
a{{color:var(--a)}}
section+section{{margin-top:56px;border-top:1px solid var(--c)}}
</style>
</head>
<body>
<main>
<nav><a href="#tr">Türkçe</a><a href="#en" lang="en">English</a></nav>
<section id="tr">
{f(tr)}
</section>
<section id="en" lang="en">
{f(en)}
</section>
</main>
</body>
</html>
'''
os.makedirs('gizlilik',exist_ok=True); open('gizlilik/index.html','w',encoding='utf8').write(html)
open('assets/gizlilik.html','w',encoding='utf8').write(html) # oyunun ayarlar sayfasında gösterilir
