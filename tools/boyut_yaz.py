# index.html içindeki dosya boyu listesini assets klasörüyle eşitler
import os,re,json
h=open('index.html').read(); m=re.search(r'window\.ASSET_BYTES=(\{.*?\})',h); j=json.loads(m.group(1)); n={f:os.path.getsize('assets/'+f) for f in sorted(set(j)|{'foes.json','muz_h.json','muz_k.json','muz_r.json','muz_y.json'}) if os.path.exists('assets/'+f)}; open('index.html','w').write(h.replace(m.group(1),json.dumps(n,separators=(',',':'))))
