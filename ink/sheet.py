import cv2,numpy as np,sys
n=int(sys.argv[1]);out=sys.argv[2]
I=[cv2.resize(cv2.imread(f'still_{t}.jpg'),(360,640),interpolation=3) for t in sys.argv[3:]]
while len(I)%n:I.append(I[0]*0)
cv2.imwrite(out,np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]))
