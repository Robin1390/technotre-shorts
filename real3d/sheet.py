import cv2,numpy as np,sys
n=int(sys.argv[1]);I=[cv2.resize(cv2.imread(f'still_{t}.png'),(270,480),interpolation=3) for t in sys.argv[3:]]
while len(I)%n:I.append(I[0]*0)
cv2.imwrite(sys.argv[2],np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]))
