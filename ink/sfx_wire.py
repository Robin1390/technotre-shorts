# Sound for wire.js -> wire_mix.wav
import numpy as np,subprocess,re,json
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
W=json.load(open('w_rocket2.json'));at=lambda i:W[i][1];sr=48000;D=1011/24;N=int(D*sr);t=np.arange(N)/sr;r=np.random.default_rng(1);n=r.normal(size=N);bp=lambda a,b,x=n:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','v_wire.wav','-ac','1','-ar',str(sr),'-af','loudnorm=I=-16:TP=-2','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)[:N].astype(float);v=np.pad(v,(0,N-len(v)))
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
I=lambda *k:np.interp(t,[a for a,_ in k],[b for _,b in k])
def creak(s0,d,f,g):
    global x;u=np.clip(t-s0,0,d);m=S(s0,s0+.05)*(1-S(s0+d-.1,s0+d));x+=np.sign(np.sin(2*np.pi*np.cumsum(f*(1+.25*np.sin(2*np.pi*3*u)+.5*u/d))/sr))*m*g*.10+np.sin(2*np.pi*np.cumsum(f*2.1*(1+.4*u/d))/sr)*m*g*.12
LO=bp(30,140);MD=bp(120,900)

# train: rolling hum, rail joints, wind; quieter in the close-ups, louder when it rushes past the weights
near=I((0,.9),(3.5,.8),(5,.5),(11.3,.5),(12,.6),(15.5,.6),(15.7,.3),(16.05,1.5),(18.6,1.4),(18.95,.6),(21,.4),(29,.5),(29.4,.7),(32,.45),(36.5,.45),(36.7,.7),(38.4,.9),(D,.9))
x+=LO*near*.55*(1+.25*np.sin(2*np.pi*1.14*t))+MD*near*.11+A*near*.035
x+=near*.020*(np.sin(2*np.pi*182*t)+.6*np.sin(2*np.pi*273*t))
for s0 in np.arange(.25,D,14/15.9525):
    g0=float(np.interp(s0,t[::4800],near[::4800]));thud(s0,.16*g0,88);thud(s0+.11,.12*g0,80)
def spark(s0,d,g):
    global x;k=(r.random(N)>.985)*r.normal(size=N);x+=sosfilt(butter(2,[2500,12000],'band',fs=sr,output='sos'),k)*S(s0,s0+.02)*(1-S(s0+d-.04,s0+d))*g
# wire drops in, arm rises, touches
whoosh(.45,.35,.5);clank(.95,.5,760);ding(.97,.08,1240);letters(2.5,13)
whoosh(4.9,.3,.35);creak(4.8,.8,190,.22);clank(5.75,.3,620);clank(6.12,.8,880);spark(6.12,.6,1.6);boom(6.13,.25)
hum=S(7.1,7.4)*(1-S(9.2,9.5));x+=hum*(.045*np.sign(np.sin(2*np.pi*50*t))+.05*np.sin(2*np.pi*100*t)+.03*np.sin(2*np.pi*200*t));spark(7.45,.3,.8);thud(7.45,.6,60);ding(8.25,.12,990);whoosh(7.3,.25,.4);letters(9.85,10)
# heat, sag, weights
u=np.clip(t-12,0,3);x+=np.sin(2*np.pi*np.cumsum(3900+60*np.sin(2*np.pi*31*t))/sr)*S(11.8,12.4)*(1-S(15.2,15.6))*(.5+.5*np.sign(np.sin(2*np.pi*11*t)))*.010;ding(12.0,.12,520)
u=np.clip(t-12.9,0,2);x+=np.sin(2*np.pi*np.cumsum(420-150*u/2)/sr)*S(12.9,13.1)*(1-S(14.7,14.95))*.05;letters(14.6,6)
for i in range(3):spark(13.4+.6*i,.16,.7)
whoosh(15.9,.2,.6);clank(16.35,.9,300);thud(16.35,.9,58)
for s0 in np.arange(16.5,18.05,.085):clank(s0,.24,1050+300*r.random())
creak(16.5,1.6,120,.35);ding(18.1,.22,880);clank(18.1,.6,1300);letters(18.05,6)
letters(19.75,8);whoosh(19.6,.4,.35)
# scraping: gets worse with every pass, then a saw
sc=I((0,0),(21.0,0),(21.3,.25),(22.5,.4),(23.3,.55),(24.3,.7),(25.8,1.0),(26.9,1.1),(27.1,0),(D,0));x+=B*sc*.10*(1+.5*np.sin(2*np.pi*9*t))+HI*sc*.035
x+=sc**2*.013*np.sign(np.sin(2*np.pi*np.cumsum(520+60*np.sin(2*np.pi*4*t))/sr))
for s0 in(22.6,23.55):clank(s0,.5,980);spark(s0,.35,1.1)
spark(24.6,2.4,.5);sw=S(25.75,25.85)*(1-S(27.0,27.15));x+=B*sw*.22*np.abs(np.sin(2*np.pi*5.5*t))**.6;boom(26.0,.4)
whoosh(27.55,.35,.5);clank(28.55,.7,700);clank(28.68,.5,900);ding(28.6,.14,1180);letters(28.75,6);whoosh(29.35,.2,.4)
whoosh(29.95,.15,.45);ding(29.95,.16,700);whoosh(31.05,.15,.45);ding(31.05,.16,940)
for i,s0 in enumerate(np.arange(32.6,36.5,14/15.9525)):whoosh(s0,.18,.24);ding(s0,.035,1100 if i%2 else 830)
letters(37.35,8);u=np.clip(t-37.4,0,.5);x+=np.sin(2*np.pi*np.cumsum(300-160*u)/sr)*S(37.4,37.5)*(1-S(37.8,37.9))*.06
u,e=ev(39.3,1.6);x+=(np.sin(2*np.pi*370*u)+np.sin(2*np.pi*466*u))*np.minimum(1,u*20)*(1-S(39.75,39.9))*.07
creak(40.35,.6,170,.18);whoosh(41.4,.4,.5)
# light plucked tune; rests at the crash moments
mu=np.zeros(N);bt=60/112;ch=[(0,4,7),(9,12,16),(5,9,12),(7,11,14)]
for i in range(int(D/(bt/2))):
    s=i*bt/2
    if 24.2<s<27.6 or 6.0<s<6.9:continue
    c=ch[(i//8)%4];f=196*2**(c[[0,2,1,2][i%4]]/12);d=np.arange(int(.25*sr))/sr;j=int(s*sr);z=(np.sin(2*np.pi*f*d)+.4*np.sin(4*np.pi*f*d)+.2*np.sin(6*np.pi*f*d))*np.exp(-d*17)*.085
    if i%8==0:z+=np.sin(2*np.pi*f/2*d)*np.exp(-d*8)*.10
    z=z[:max(0,N-j)];mu[j:j+len(z)]+=z
e=np.sqrt(np.maximum(sosfilt(butter(1,8,'low',fs=sr,output='sos'),v**2),0));du=1-.45*np.clip(e/.09,0,1);fx=np.tanh(x*1.2)*du*.75;y=v+fx+mu*.7;y/=max(1,abs(y).max()/.97);wavfile.write('raw.wav',sr,(y*32767).astype(np.int16));g=0
for _ in range(4):o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i','raw.wav','-af',f'volume={g}dB,alimiter=limit=0.72:level=false:attack=3:release=60,ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;g+=-14-float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1])
subprocess.run(f'ffmpeg -y -v error -i raw.wav -af "volume={g}dB,alimiter=limit=0.72:level=false:attack=3:release=60" -ar 48000 -ac 2 wire_mix.wav',shell=True,check=True);print(re.findall(r'(?:I|Peak):\s+(-?[\d.]+)',o)[-2:])
q=lambda z,a,b:round(20*np.log10(np.sqrt(np.mean(z[int(a*sr):int(b*sr)]**2))+1e-6),1)
for a,b in((.2,2),(4,6),(7.2,9),(12,15),(16,18.5),(21.5,24),(24.5,27.3),(28,29),(30,32),(33,36),(37,40)):print(a,'voice',q(v,a,b),'effects',q(fx+mu*.7,a,b))
