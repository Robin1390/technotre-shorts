import numpy as np,subprocess,re,json
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
sr=48000;D=9;N=D*sr;t=np.arange(N)/sr;r=np.random.default_rng(1);n=r.normal(size=N);bp=lambda a,b,x=n:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','v_cooker_test.mp3','-ac','1','-ar',str(sr),'-af','loudnorm=I=-16:TP=-2','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)[:N].astype(float);v=np.pad(v,(0,N-len(v)))
S=lambda a,b:(lambda u:u*u*(3-2*u))(np.clip((t-a)/(b-a),0,1));A,B,C=bp(300,1800),bp(2500,9000),bp(40,200);x=np.zeros(N)
def ev(s,d):u=np.clip(t-s,0,None);return u,(t>=s)*np.exp(-u*d)
def clank(s,a,f):
    global x;u,e=ev(s,26);x+=a*(np.sin(2*np.pi*f*u)+.6*np.sin(2*np.pi*f*1.63*u)+.4*np.sin(2*np.pi*f*2.7*u))*e*.5;x+=a*B*ev(s,90)[1]*.6
x+=A*(.10*(1-S(1.0,1.3))+.035*S(1.1,1.4))*(1-S(6.98,7.05));x+=B*.03*(1-S(6.98,7.1))
for s in np.arange(.1,6.9,.11):u,e=ev(s+.05*r.random(),45);x+=np.sin(2*np.pi*(240+260*r.random())*u*(1+3*u))*e*.05*(1 if s<1.1 else .5)
clank(1.15,.5,420)
for i in range(6):clank(1.36+i*.11,.33,900+70*i)
for i in range(14):u,e=ev(3.14+i*.035,38);x+=np.sin(2*np.pi*(420+25*i)*u*(1+2*u))*e*.10
x+=A*np.exp(-((t-4.85)/.14)**2)*.4
p=S(4.7,6.98);x+=C*p*.9*(1-S(6.96,7.0));f=700+1500*p**2;ph=2*np.pi*np.cumsum(f)/sr;x+=(np.sin(ph)*.05+B*.16)*p**2*(1-S(6.96,6.99))
for s in np.arange(5.2,6.95,.085):clank(s,.10*(s-5)/2,1250+200*r.random())
u,e=ev(6.98,5.5);x+=1.5*(np.sin(2*np.pi*(58*u-9*u*u))*e+C*e*1.2+A*ev(6.98,9)[1]*.9);x+=B*ev(6.98,4)[1]*.3
u,e=ev(7.42,10);x+=1.1*(np.sin(2*np.pi*85*u)*e+A*e**2*.9);clank(7.42,.9,330)
for i in range(16):clank(7.75+.9*r.random(),.07,1500+900*r.random())
m=np.zeros(N);bt=60/118
for i in range(int(D/(bt/2))):
    s=i*bt/2
    if 4.5<s<7.9:continue
    c=[(0,4,7),(5,9,12)][(i//8)%2];fr=196*2**(c[[0,2,1,2][i%4]]/12);d=np.arange(int(.25*sr))/sr;j=int(s*sr);z=(np.sin(2*np.pi*fr*d)+.4*np.sin(4*np.pi*fr*d)+.2*np.sin(6*np.pi*fr*d))*np.exp(-d*17)*.09;z=z[:N-j];m[j:j+len(z)]+=z
e=np.sqrt(np.maximum(sosfilt(butter(1,8,'low',fs=sr,output='sos'),v**2),0));y=v+np.tanh(x)*(1-.4*np.clip(e/.09,0,1))*.5+m*.7;y/=max(1,abs(y).max()/.97);wavfile.write('raw.wav',sr,(y*32767).astype(np.int16));g=0
for _ in range(4):o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i','raw.wav','-af',f'volume={g}dB,alimiter=limit=0.79:level=false:attack=3:release=60,ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;g+=-14-float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1])
subprocess.run(f'ffmpeg -y -v error -i raw.wav -af "volume={g}dB,alimiter=limit=0.79:level=false:attack=3:release=60" -ar 48000 -ac 2 t.wav',shell=True,check=True);print(re.findall(r'(?:I|Peak):\s+(-?[\d.]+)',o)[-2:])
