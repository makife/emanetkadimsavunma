import cv2,sys,numpy as np
L=sys.argv[1].split(','); K=(sys.argv[2] if len(sys.argv)>2 else 'on,arka,yuz').split(','); cv2.imwrite('shots/kk.jpg',np.vstack([np.hstack([cv2.resize(cv2.imread(f'shots/k/{c}_{k}.jpg'),(350,475)) for c in L]) for k in K]))
