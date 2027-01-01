import cv2,sys,numpy as np
L=sys.argv[1:]; o=np.zeros((2*400,len(L)*400,3),np.uint8)
for i,n in enumerate(L): a=cv2.imread(f'work/doku/{n}_A.png',-1)[...,:3]; N=a.shape[0]; o[:396,i*400:i*400+396]=cv2.resize(a,(396,396),interpolation=cv2.INTER_AREA); k=N//2048 or 1; c=N//5; o[400:796,i*400:i*400+396]=a[c:c+396,c:c+396]
cv2.imwrite('shots/dk.jpg',o,[cv2.IMWRITE_JPEG_QUALITY,90])
