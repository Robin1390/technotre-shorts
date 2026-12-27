import numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
sr=48000;D=12.;N=int(D*sr);t=np.arange(N)/sr
f=lambda x,lo,hi:sosfilt(butter(2,[lo,hi],'band',fs=sr,output='sos'),x)
def ch(sd):
    q=np.random.default_rng(sd);n=q.normal(size=N)
    sec=lambda a,b,fd=.03:np.clip((t-a)/fd,0,1)*np.clip((b-t)/fd,0,1)
    out=f(n,130,650)*.42+f(n,700,2200)*.12
    ph=t*2.6*3/6.283;out+=f(n,170,900)*np.exp(-(((ph%1)-.5)/.17)**2)*(sec(0,2.4)*.7+sec(5.2,8.8)*.6)
    def hit(a,amp,lo,dec,hi):
        x=np.clip(t-a,0,None);on=t>=a;return on*(np.sin(2*np.pi*(lo*x+45*(1-np.exp(-x*14))/14))*np.exp(-x*dec)*amp+f(n,500,9000)*np.exp(-x*dec*1.6)*hi)
    def tink(a,k,amp,dur):
        o=np.zeros(N)
        for i in range(k):
            s=a+dur*q.random()**1.7;x=np.clip(t-s,0,None);fr=2200+5200*q.random();o+=(t>=s)*np.sin(2*np.pi*fr*x)*np.exp(-x*(35+50*q.random()))*amp*q.random()
        return o
    out+=hit(.62,1.8,48,6,1.6)+tink(.62,45,.22,1.1)
    def whistle(a,b,f0,f1,amp):
        e=np.clip((t-a)/(b-a),0,1);fr=f0+(f1-f0)*e;p=2*np.pi*np.cumsum(fr)/sr
        return (np.sin(p+1.4*np.sin(2*np.pi*13*t))*.16+f(n,900,4200)*.5)*e**1.6*sec(a,b,.015)*amp
    out+=whistle(0,.62,1500,800,1.2)+whistle(5.35,8.45,1900,900,.55)+whistle(8.8,12.05,2100,1150,1.25)
    for a in(2.9,3.25,3.5,3.7):x=np.clip(t-a,0,None);out+=(t>=a)*f(n,1500,8000)*np.exp(-x*70)*1.5
    out+=hit(3.85,.9,70,9,1.3)+tink(3.85,30,.16,.9)
    for a in(5.2,8.8):out+=f(n,700,5000)*np.exp(-((t-a)/.12)**2)*.8
    out+=hit(8.42,.9,60,8,.5)
    return out
x=np.stack([ch(1),ch(2)],1);x=.75*x+.25*x.mean(1,keepdims=True);x/=np.percentile(abs(x),99.6);x=np.tanh(x*.95)*.85
wavfile.write('sfx2.wav',sr,(x*32767).astype(np.int16))
