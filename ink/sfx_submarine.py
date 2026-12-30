# Sound for submarine.js -> sub_mix.wav
import numpy as np,subprocess,re,json
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
W=json.load(open('w_sub.json'));at=lambda i:W[i][1];sr=48000;D=1836/24;N=int(D*sr);t=np.arange(N)/sr;r=np.random.default_rng(1);n=r.normal(size=N);bp=lambda a,b,x=n:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','v_sub.mp3','-ac','1','-ar',str(sr),'-af','loudnorm=I=-16:TP=-2','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)[:N].astype(float);v=np.pad(v,(0,N-len(v)))
S=lambda a,b:(lambda u:u*u*(3-2*u))(np.clip((t-a)/(b-a),0,1));A,B,C=bp(300,1800),bp(2500,9000),bp(40,220);x=np.zeros(N)
def ev(s,d):u=np.clip(t-s,0,None);return u,(t>=s)*np.exp(-u*d)
def clank(s,a,f):
    global x;u,e=ev(s,24);x+=a*(np.sin(2*np.pi*f*u)+.6*np.sin(2*np.pi*f*1.63*u)+.4*np.sin(2*np.pi*f*2.7*u))*e*.5+a*B*ev(s,90)[1]*.6
def thud(s,a,f=70):
    global x;u,e=ev(s,11);x+=a*(np.sin(2*np.pi*f*u)*e+A*e**3*.6)
def whoosh(s,w,a):
    global x;x+=A*np.exp(-((t-s)/w)**2)*a
def letters(s,k):
    global x
    for i in range(k):u,e=ev(s+i*.035,38);x+=np.sin(2*np.pi*(420+25*i)*u*(1+2*u))*e*.10
def noise(sig,a,b,g,w=.08):
    global x;x+=sig*S(a,a+w)*(1-S(b-w,b))*g
def ding(s,a,f):
    global x;u,e=ev(s,7);x+=a*(np.sin(2*np.pi*f*u)+.4*np.sin(2*np.pi*f*2.76*u))*e
def boom(s,a):
    global x;u,e=ev(s,6);x+=a*(np.sin(2*np.pi*62*u)*e+A*e**2*.9+B*ev(s,12)[1]*.5)
def drill(a,b):
    global x;f=np.interp(t,[a,a+.3,b-.3,b],[120,260,210,120]);p=np.cumsum(f)/sr;m=S(a,a+.1)*(1-S(b-.15,b));x+=m*(.07*np.sign(np.sin(2*np.pi*p))*.5+.05*np.sin(4*np.pi*p)+B*.10)
def scream(a,b,g):
    global x;f=2350+60*np.sin(2*np.pi*7*t)-500*np.exp(-np.clip(t-a,0,None)*9);p=np.cumsum(f)/sr;m=S(a,a+.12)*(1-S(b-.25,b));x+=m*g*(.05*np.sin(2*np.pi*p)+.02*np.sin(4*np.pi*p)+B*.22)
HI=bp(3500,11000)
# water, bubbles and machine sounds follow the picture (same times as submarine.js)
I=lambda *k:np.interp(t,[a for a,_ in k],[b for _,b in k])
W1=bp(120,700);LO=bp(35,160)
x+=W1*I((0,.13),(10,.13),(12.5,.05),(26,.04),(71.5,.03),(71.7,.14),(D,.13))*(1+.4*np.sin(2*np.pi*.6*t))+LO*I((0,0),(11,0),(13,.18),(26,.2),(26.5,.42),(71.4,.42),(71.7,.03),(D,0))
def letters(s0,k):
    global x
    for i in range(k):u,e=ev(s0+i*.035,38);x+=np.sin(2*np.pi*(420+25*i)*u*(1+2*u))*e*.10
def bub(a,b,rate,g,f0=250,f1=700):
    global x
    for s0 in np.arange(a,b,1/rate):
        s0+=r.random()/rate;f=f0+f1*r.random();j=int(s0*sr);d=np.arange(int(.07*sr))/sr;z=np.sin(2*np.pi*(f*d+2600*d*d))*np.exp(-d*48)*g*r.random();z=z[:max(0,N-j)];x[j:j+len(z)]+=z
def creak(s0,d,f,g):
    global x;u=np.clip(t-s0,0,d);m=S(s0,s0+.05)*(1-S(s0+d-.1,s0+d));x+=np.sign(np.sin(2*np.pi*np.cumsum(f*(1+.25*np.sin(2*np.pi*3*u)+.5*u/d))/sr))*m*g*.10+np.sin(2*np.pi*np.cumsum(f*2.1*(1+.4*u/d))/sr)*m*g*.12
def gull(s0):
    global x;u,e=ev(s0,8);x+=.05*np.sin(2*np.pi*(1500*u-900*u*u))*e*(t<s0+.25)
def chain(a,b,g=.09):
    for s0 in np.arange(a,b,.055):clank(s0,g*(.6+.6*r.random()),1500+500*r.random())
for g0 in(.3,.62,3.2,5.9,73.4,73.75):gull(g0)
whoosh(.5,.25,.35);thud(.88,.8,80);clank(.9,.6,330);letters(2.26,9);clank(3.8,.35,620);whoosh(4.2,.15,.25)
for i in range(3):thud(4.75+.55*(i+1),.55,95);bub(4.8+.55*(i+1),5.0+.55*(i+1),40,.15)
clank(9.1,.45,420)
chain(6.6,7.5);thud(7.6,.5,90);clank(7.62,.45,380);chain(7.0,7.9);thud(7.95,.5,90);clank(7.97,.45,410)
noise(W1,8.45,10.3,.55,.2);bub(8.4,10.6,45,.30);noise(A,8.5,10.2,.10,.2);creak(10.4,.7,70,.5);noise(A,10.3,12.2,.20,.3);bub(10.4,13.4,40,.28);letters(12.8,12)
u=np.clip(t-14.2,0,2.2);x+=np.sin(2*np.pi*np.cumsum(420-130*u)/sr)*S(14.2,14.4)*(1-S(16.1,16.4))*.045;thud(16.1,.4,55)
for i in range(6):thud(16.5+.27*i,.22,130);noise(A,16.52+.27*i,16.68+.27*i,.16,.03)
bub(16.5,18.3,30,.2);whoosh(18.4,.25,.35);clank(18.72,.35,900);creak(18.8,.6,140,.18);ding(19.7,.10,1050);whoosh(21.0,.25,.3)
for i in range(3):u,e=ev(22.5+.95*i,3.2);x+=.05*np.sin(2*np.pi*(150+40*np.sin(2*np.pi*1.1*u))*u)*e
letters(24.35,15);whoosh(26.05,.3,.5);bub(26.1,28.6,18,.2)
for i,s0 in enumerate((26.55,27.25,28.25)):thud(s0,.45+.15*i,58-6*i);creak(s0+.1,.5,75+10*i,.35+.15*i)
creak(28.9,.5,95,.8)
for i in range(16):clank(29.15+.085*i+.03*r.random(),.55-.02*i,240+420*r.random());thud(29.15+.09*i,.3,70+40*r.random())
boom(29.2,.8);noise(A,29.2,30.6,.18,.1);bub(29.2,31.4,70,.42);whoosh(31.2,.3,.3);thud(32.4,.25,60)
whoosh(32.2,.35,.5);thud(32.7,.6,70);clank(32.72,.45,300);bub(32.0,33.4,20,.2)
for i in range(4):thud(34.1+.62*i,.4,52)
ding(36.1,.08,880);letters(37.4,12);whoosh(37.8,.3,.5);thud(38.15,.7,66);clank(38.17,.5,280)
for s0 in(39.2,40.1,41.0):noise(HI,s0,s0+.45,.05,.15);noise(HI,s0+.5,s0+.85,.03,.12)
whoosh(41.85,.12,.3);clank(42.15,.55,460);thud(42.15,.4,90)
bz=S(42.95,43.05)*(1-S(48.0,48.6));x+=np.sign(np.sin(2*np.pi*100*t))*bz*.018*(1+.6*np.sign(np.sin(2*np.pi*13*t)));noise(HI,43.0,43.25,.35,.03);noise(HI,43.45,43.6,.25,.02);bub(43.0,48.4,30,.15,600,900)
fan=S(45.1,45.8)*(1-S(48.2,48.9));p=np.cumsum(90+130*fan)/sr;x+=fan*(np.sin(2*np.pi*p)*.03+A*.10);letters(47.35,15)
whoosh(49.3,.2,.3);whoosh(50.1,.2,.3);whoosh(51.7,.2,.4);clank(52.12,.6,350);thud(52.12,.5,80)
pr=I((0,0),(52.1,0),(52.6,.6),(54.5,1),(59.5,1),(60.4,.4),(68.8,.4),(71.5,.8),(71.7,0),(D,0));p=np.cumsum(7+5*pr)/sr;x+=LO*np.clip(np.sin(2*np.pi*p),0,1)*pr*1.5+pr*.035*(np.sin(2*np.pi*np.cumsum(48+14*pr)/sr)+.5*np.sin(2*np.pi*np.cumsum(96+28*pr)/sr))
clank(53.3,.5,560);clank(53.36,.4,900);creak(54.0,.4,160,.2);whoosh(55.2,.6,.45);whoosh(57.0,.5,.4);bub(54.5,59.5,14,.16);letters(58.15,12)
u=np.clip(t-60.4,0,1);x+=np.sin(2*np.pi*np.cumsum(140-60*u)/sr)*S(60.4,60.6)*(1-S(61.1,61.5))*.10
def ping(s0,g):
    global x;u,e=ev(s0,2.4);x+=g*np.sin(2*np.pi*1240*u)*e*np.minimum(1,u*250)+g*.3*np.sin(2*np.pi*2480*u)*ev(s0,5)[1]
ping(62.74,.34);ping(64.35,.12);ping(64.62,.05)
u=np.clip(t-65.2,0,1.6);x+=np.sin(2*np.pi*np.cumsum(120+70*np.sin(np.pi*u/1.6)+6*np.sin(2*np.pi*5*u))/sr)*S(65.2,65.5)*(1-S(66.5,66.8))*.09;letters(65.12,5)
clank(68.42,.7,640);clank(68.62,.6,420);noise(A,68.75,71.4,.42,.12);noise(B,68.75,71.2,.16,.12);bub(68.8,71.6,90,.45);creak(70.4,.8,80,.35)
u=np.clip(t-70.6,0,1.1);x+=np.sin(2*np.pi*np.cumsum(90+260*u)/sr)*S(70.6,70.8)*(1-S(71.6,71.75))*.10
noise(A,71.72,72.45,.32,.05);noise(B,71.75,72.4,.10,.08);boom(71.75,.35);whoosh(72.15,.2,.4);boom(72.55,.8);noise(A,72.52,73.7,.6,.03);noise(B,72.55,73.5,.22,.05);bub(72.6,74.6,40,.3)
clank(73.4,.3,700);noise(A,75.15,76.2,.38,.3);whoosh(75.6,.35,.5)
# light plucked tune; rests at the crash moments
mu=np.zeros(N);bt=60/112;ch=[(0,4,7),(9,12,16),(5,9,12),(7,11,14)]
for i in range(int(D/(bt/2))):
    s=i*bt/2
    if 14.2<s<16.4 or 28.8<s<32 or 60.4<s<65 or 68.7<s<72.6:continue
    c=ch[(i//8)%4];f=196*2**(c[[0,2,1,2][i%4]]/12);d=np.arange(int(.25*sr))/sr;j=int(s*sr);z=(np.sin(2*np.pi*f*d)+.4*np.sin(4*np.pi*f*d)+.2*np.sin(6*np.pi*f*d))*np.exp(-d*17)*.085
    if i%8==0:z+=np.sin(2*np.pi*f/2*d)*np.exp(-d*8)*.10
    z=z[:max(0,N-j)];mu[j:j+len(z)]+=z
e=np.sqrt(np.maximum(sosfilt(butter(1,8,'low',fs=sr,output='sos'),v**2),0));du=1-.45*np.clip(e/.09,0,1);fx=np.tanh(x*1.2)*du*.75;y=v+fx+mu*.7;y/=max(1,abs(y).max()/.97);wavfile.write('raw.wav',sr,(y*32767).astype(np.int16));g=0
for _ in range(4):o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i','raw.wav','-af',f'volume={g}dB,alimiter=limit=0.72:level=false:attack=3:release=60,ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;g+=-14-float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1])
subprocess.run(f'ffmpeg -y -v error -i raw.wav -af "volume={g}dB,alimiter=limit=0.72:level=false:attack=3:release=60" -ar 48000 -ac 2 sub_mix.wav',shell=True,check=True);print(re.findall(r'(?:I|Peak):\s+(-?[\d.]+)',o)[-2:])
q=lambda z,a,b:round(20*np.log10(np.sqrt(np.mean(z[int(a*sr):int(b*sr)]**2))+1e-6),1)
for a,b in((.1,2),(5,6.4),(8.6,10.2),(16.5,18.2),(29.2,30.8),(43,45),(46,48),(55,57),(62.7,64),(68.8,71),(72,72.7),(73,75)):print(a,'voice',q(v,a,b),'effects',q(fx+mu*.7,a,b))
