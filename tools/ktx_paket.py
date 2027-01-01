# work/ktx/*.ktx2 → assets/*.json; eski jpg üçlülerini kaldırır, index.html listesini günceller
import os,re,json,base64,glob
for f in glob.glob('work/ktx/*.ktx2'):
    n=os.path.basename(f)[:-5]; o=f'assets/{n}.json'
    if not os.path.exists(o) or os.path.getmtime(o)<os.path.getmtime(f): open(o,'w').write('{"b64":"'+base64.b64encode(open(f,'rb').read()).decode()+'"}')
    for x in 'anm':
        q=f'assets/{n[:-2]}_{x}.jpg'
        if os.path.exists(q): os.remove(q)
for x in 'anm':
    if os.path.exists(f'assets/brass_{x}.jpg') and os.path.exists('assets/gold_a.json'): os.remove(f'assets/brass_{x}.jpg')
h=open('index.html').read(); m=re.search(r'window\.ASSET_BYTES=(\{.*?\})',h); j=json.loads(m.group(1)); k=[x for x in j if os.path.exists('assets/'+x)]+[os.path.basename(f)[:-5]+'.json' for f in glob.glob('work/ktx/*.ktx2')]+['basis.json']
open('index.html','w').write(h.replace(m.group(1),json.dumps({f:os.path.getsize('assets/'+f) for f in sorted(set(k))},separators=(',',':'))))
