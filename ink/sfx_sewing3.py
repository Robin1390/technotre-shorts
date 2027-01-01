# Sound for the 3 s sewing machine clip -> raw.wav
import numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
sr=48000;N=3*sr;t=np.arange(N)/sr;r=np.random.default_rng(4);n=r.normal(size=N);bp=lambda a,b:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),n)
A,B,W=bp(300,1800),bp(2500,9000),bp(120,700);x=np.zeros(N);S=lambda a,b:np.clip((t-a)/(b-a),0,1)
def ev(s,d):u=np.clip(t-s,0,None);return u,(t>=s)*np.exp(-u*d)
def clank(s,a,f,d=24):
    global x;u,e=ev(s,d);x+=a*(np.sin(2*np.pi*f*u)+.6*np.sin(2*np.pi*f*1.63*u)+.4*np.sin(2*np.pi*f*2.7*u))*e*.5
P=.92;near=.55+.45*S(1.2,2.3)
def at(ph):return [((ph-.5)/(2*np.pi)+k)*P for k in range(-1,5) if 0<=((ph-.5)/(2*np.pi)+k)*P<2.95]
for s in at(np.pi-.9):u,e=ev(s,45);x+=(B*.5+A*.5)*e*.6*near;clank(s,.28,210,40)   # needle through cloth
for s in at(np.pi+.5):clank(s,.16,1250,45)                                      # hook
for s in at(5.6):clank(s,.14,620,40);u,e=ev(s,30);x+=A*e*.3*near                 # feed
x+=W*.16*(1+.5*np.sin(2*np.pi*t/P*2));x+=.05*np.sin(2*np.pi*92*t)*(1+.4*np.sin(2*np.pi*t/P))
x+=(A*.5+B*.15)*np.exp(-((t-1.12)/.2)**2)*.6;clank(.58,.25,900);clank(1.30,.55,170,16);clank(1.43,.2,190,20)  # cover off, flap down
for i in range(12):u,e=ev(.25+i*.035,38);x+=np.sin(2*np.pi*(400+28*i)*u*(1+2*u))*e*.10
for s in(1.95,2.45):u,e=ev(s,30);x+=np.sin(2*np.pi*720*u*(1+u))*e*.12
for i in range(12):f=[147,220,262,294,262,220,175,262,294,349,294,262][i];u,e=ev(i*.25,12);x+=.07*(np.sin(2*np.pi*f*u)+.4*np.sin(4*np.pi*f*u))*e
x*=1-S(2.92,3);x=np.tanh(x*1.3);x*=.7/abs(x).max();wavfile.write('raw.wav',sr,(x*32767).astype(np.int16))
