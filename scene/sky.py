import numpy as np,cv2
rng=np.random.default_rng(4);H,Wd=1024,2048
def n(p,sx,seed):
    r=np.random.default_rng(seed).normal(size=(H,Wd));fy=np.fft.fftfreq(H)[:,None]*H;fx=np.fft.rfftfreq(Wd)[None]*Wd
    k=np.sqrt((fy*sx)**2+fx**2);k[0,0]=1;f=np.fft.rfft2(r)*k**-p;f[k<3]=0;o=np.fft.irfft2(f,s=(H,Wd));return (o-o.mean())/o.std()
a=n(1.75,.45,1);b=n(1.5,.5,2)
wx=(a*22).astype(np.float32);X,Y=np.meshgrid(np.arange(Wd,dtype=np.float32),np.arange(H,dtype=np.float32))
c=cv2.remap(a.astype(np.float32),(X+wx)%Wd,np.clip(Y+(b*14).astype(np.float32),0,H-1),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
c=c*.75+b*.4;d=np.clip(.5+.23*c,0,1)
lit=np.clip(.5+ (c-np.roll(c,-14,0))*.5,0,1)
v=(Y/(H/2)) # 1 at horizon
top=np.array([26,34,48.]);mid=np.array([74,92,108.]);hor=np.array([196,178,142.])
t=np.clip(v,0,1)[...,None];g=np.where(t<.75,top+(mid-top)*(t/.75),mid+(hor-mid)*((t-.75)/.25)**1.6)
img=g*(.5+.75*d[...,None])*(.72+.56*lit[...,None])
cv2.imwrite('sky.jpg',np.clip(img,0,255)[...,::-1].astype(np.uint8),[1,93])
