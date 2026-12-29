import cv2,numpy as np,sys
E=sys.argv[1:]; R=[]
for i in range(30):
    r=[]
    for e in E:
        a=cv2.imread(f'/tmp/isik_{e}/{i}.jpg'); 
        if a is None: r+=[0,0,0]; continue
        g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY); r+=[int(g.mean()),int(np.percentile(g,20)),int(np.median(g))]
    R.append(r); print(i+1,r)
print('ort',np.mean(R,0).round())
for e in E:
    T=[cv2.resize(cv2.imread(f'/tmp/isik_{e}/{i}.jpg'),(206,366)) for i in range(30)]; cv2.imwrite(f'shots/isik_{e}.jpg',np.vstack([np.hstack(T[k*10:k*10+10]) for k in range(3)]))
