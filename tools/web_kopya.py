# web (artifact) için hafif kopya: work/web2
import glob,os,re,json,base64
for f in glob.glob('work/web2/k/*.ktx2'): open('work/web2/assets/'+os.path.basename(f)[:-5]+'.json','w').write('{"b64":"'+base64.b64encode(open(f,'rb').read()).decode()+'"}')
h=open('index.html').read(); m=re.search(r'window\.ASSET_BYTES=(\{.*?\})',h); j=json.loads(m.group(1))
for k in [k for k in j if re.fullmatch(r'(hero(_[mbfncgpt])?|at)\.json',k)]: del j[k]
for f in os.listdir('work/web2/assets'): j[f]=os.path.getsize('work/web2/assets/'+f)
open('work/web2/index.html','w').write(h.replace(m.group(0),'window.HAFIF=1;window.ASSET_BYTES='+json.dumps(j,separators=(',',':')))); print('web',sum(j.values())/1e6,len(j))
for p in('env','lod','hero','muz'): print(p,sum(v for k,v in j.items() if k.startswith(p))/1e6)
print(sorted(((v//1000,k) for k,v in j.items()),reverse=True)[:30])
