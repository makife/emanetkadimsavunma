# shots/kk → assets/ui_c.webp (6×6, 204×255)
from PIL import Image, ImageFilter
import glob
import numpy as np
def duzey(r,m):   # sis payını al, karşıtlığı ve doygunluğu toparla
    a=np.asarray(r).astype(float)/255; k=np.asarray(m)>200; l=a.mean(2)[k]; lo,hi=np.percentile(l,1.5),np.percentile(l,99.3); lo3=np.percentile(a[k],1.5,axis=0)*.9; a=np.clip((a-lo3)/(hi*1.06-lo3),0,1)**.86; g=a.mean(2,keepdims=True); a=np.clip(g+(a-g)*1.12,0,1); return Image.fromarray((a*255).astype('uint8'))
O=Image.new('RGBA',(1224,1530),(0,0,0,0))
for c in range(35):
    r=Image.open(f'shots/kk/{c}_r.png').convert('RGB'); m=Image.open(f'shots/kk/{c}_m.png').convert('L').filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.8)); r=duzey(r,m); r.putalpha(m); O.paste(r.resize((204,255),Image.LANCZOS),(c%6*204,c//6*255))
O.save('assets/ui_c.webp',quality=84,method=6)
b=Image.new('RGBA',O.size,(40,32,28,255)); b.alpha_composite(O); b.convert('RGB').save('shots/uic.jpg')
