# shots/kp/<i>.png → assets/ui_p.jpg (5 sütun, 250×150)
import cv2,numpy as np,glob,os
o=cv2.imread('assets/ui_p.jpg'); H=np.zeros((9*150,1250,3),np.uint8); H[:min(1050,o.shape[0])]=o[:1050]
if o.shape[0]==1350: H=o.copy()
for f in glob.glob('shots/kp/*.png'):
    i=int(os.path.basename(f)[:-4]); H[i//5*150:i//5*150+150,i%5*250:i%5*250+250]=cv2.resize(cv2.imread(f),(250,150),interpolation=cv2.INTER_AREA)
cv2.imwrite('assets/ui_p.jpg',H,[1,86])
