# Sound for the 3 s submarine clip -> raw.wav
import numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
sr=48000;N=3*sr;t=np.arange(N)/sr;r=np.random.default_rng(4);n=r.normal(size=N);bp=lambda a,b:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),n)
A,B,W=bp(300,1800),bp(2500,9000),bp(120,700);x=np.zeros(N);S=lambda a,b:np.clip((t-a)/(b-a),0,1)
def ev(s,d):u=np.clip(t-s,0,None);return u,(t>=s)*np.exp(-u*d)
def clank(s,a,f):
    global x;u,e=ev(s,20);x+=a*(np.sin(2*np.pi*f*u)+.6*np.sin(2*np.pi*f*1.63*u)+.4*np.sin(2*np.pi*f*2.7*u))*e*.5
x+=W*.22*(1+.4*np.sin(2*np.pi*.7*t))*(1-.5*S(1.2,2))
for s,f in((.05,1500),(.32,1350)):u,e=ev(s,9);x+=.07*np.sin(2*np.pi*(f*u-900*u*u))*e*(1-S(s+.2,s+.25))
clank(.45,.6,300);x+=A*np.exp(-((t-.8)/.22)**2)*.45;clank(.72,.2,700)
x+=(A*.35+B*.12)*S(1.0,1.2)*(1-S(1.9,2.6))
for s in np.arange(1.0,2.95,.022):
    s+=.02*r.random();f=250+700*r.random();u,e=ev(s,55);x+=np.sin(2*np.pi*(f*u+3500*u*u))*e*.09*r.random()
for i in range(9):u,e=ev(1.2+i*.035,38);x+=np.sin(2*np.pi*(400+28*i)*u*(1+2*u))*e*.12
u,e=ev(2.05,2.6);x+=.22*np.sin(2*np.pi*1180*u)*e*np.minimum(1,u*200);u,e=ev(2.45,3);x+=.07*np.sin(2*np.pi*1180*u)*e*np.minimum(1,u*200)
p=np.cumsum(np.interp(t,[0,1,3],[34,44,48]))/sr;x+=.10*(np.sin(2*np.pi*p)+.6*np.sin(4*np.pi*p)+.3*np.sin(6*np.pi*p))
for i in range(12):f=[147,220,262,294,262,220,175,262,294,349,294,262][i];u,e=ev(i*.25,12);x+=.07*(np.sin(2*np.pi*f*u)+.4*np.sin(4*np.pi*f*u))*e
x*=1-S(2.9,3);x=np.tanh(x*1.3);x*=.7/abs(x).max();wavfile.write('raw.wav',sr,(x*32767).astype(np.int16))
