import numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
sr=48000;D=33.7;N=int(D*sr);t=np.arange(N)/sr;r=np.random.default_rng(3)
f=lambda x,lo,hi:sosfilt(butter(2,[lo,hi],'band',fs=sr,output='sos'),x)
def ch(sd):
    q=np.random.default_rng(sd);n=q.normal(size=N)
    g=.6+.4*np.sin(t*.9+sd)*np.sin(t*.37)
    w=f(n,120,700)*.5*g+f(n,700,1800)*.16*(1-g*.5)+f(n,3500,9000)*.05
    sec=lambda a,b,fd=.06:np.clip((t-a)/fd,0,1)*np.clip((b-t)/fd,0,1)
    out=w*(1-.45*sec(12.26,18.2)-.35*sec(27.9,40,.5))
    m=f(n,180,1100)
    def whoosh(a,b,rate,amp):
        ph=(t-a)*rate;return m*np.exp(-(((ph%1)-.5)/.16)**2)*sec(a,b)*amp
    out+=whoosh(0,4.1,3.2,1.5)+whoosh(4.1,7.72,4,1.9)+whoosh(20.0,22.0,2.4,1.5)
    e=np.clip((t-7.72)/3.6,0,1);ph=.9*(t-7.72)*(1-e*.5);out+=m*np.exp(-(((ph%1)-.5)/.16)**2)*sec(7.72,11.3)*(1-e)*.9
    gr=np.sign(np.sin(2*np.pi*58*t))*.5+np.sin(2*np.pi*(410+15*np.sin(t*20))*t)*.12
    out+=f(gr+n*.5,90,2600)*.13*sec(4.1,7.72)+f(gr+n*.4,200,3000)*.3*sec(18.7,19.9)*np.exp(-np.clip(t-18.7,0,9)*1.4)
    def hit(a,amp,lo=30,dec=5,cr=.6):
        x=np.clip(t-a,0,None);on=t>=a;return on*(np.sin(2*np.pi*(lo*x+30*(1-np.exp(-x*9))/9))*np.exp(-x*dec)*amp+n*np.exp(-x*(dec*2.4))*amp*cr)
    out+=hit(22.08,1.5,38,3.5,.8)+hit(25.2,.7,45,6,.9)+hit(27.1,1.7,30,3,.7)+hit(18.7,.5,60,11,.5)
    for a in(12.26,27.85,14.2,31.3):x=np.exp(-((t-a)/.13)**2);out+=f(n,900,5000)*x*.35
    out+=(t>11)*(t<11.6)*np.sin(2*np.pi*880*t)*np.exp(-np.clip(t-10.9,0,9)*9)*.12
    for a in(.6,5.3,20.6,24.5,28.7):x=np.clip(t-a,0,None);out+=(t>=a)*f(n,25,160)*np.exp(-x*1.3)*(1-np.exp(-x*30))*1.6
    rise=np.clip((t-20.1)/1.95,0,1)*(t<22.05);out+=np.sin(2*np.pi*np.cumsum(60+130*rise**2)/sr)*rise**2*.25
    return out
x=np.stack([ch(1),ch(2)],1);x=.75*x+.25*x.mean(1,keepdims=True);x/=np.percentile(abs(x),99.7);x=np.tanh(x*.8)*.85
x[-int(.12*sr):]*=np.linspace(1,0,int(.12*sr))[:,None]
wavfile.write('sfx.wav',sr,(x*32767).astype(np.int16))
