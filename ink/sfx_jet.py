# Sound for jet.js -> jet_mix.wav
import numpy as np,subprocess,re,json
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
W=json.load(open('w_jet.json'));at=lambda i:W[i][1];sr=48000;D=1256/24;N=int(D*sr);t=np.arange(N)/sr;r=np.random.default_rng(1);n=r.normal(size=N);bp=lambda a,b,x=n:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','v_jet.mp3','-ac','1','-ar',str(sr),'-af','loudnorm=I=-16:TP=-2','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)[:N].astype(float);v=np.pad(v,(0,N-len(v)))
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
# fire roar, spinning whine and wind follow the picture (same times as jet.js)
I=lambda *k:np.interp(t,[a for a,_ in k],[b for _,b in k])
fire=I((0,.5),(.2,1),(10.7,1),(11.5,.9),(16.05,.9),(16.4,0),(18.5,0),(18.8,.9),(22.8,.8),(23.6,.45),(28.5,.45),(29.3,1),(33,.8),(33.8,.45),(37.8,.45),(38.6,1.7),(41.6,1.6),(42.2,.8),(48.4,.9),(49.2,.25),(51.8,.2),(51.95,.4),(D,.5))
fl=1+.35*np.interp(t,np.arange(0,D+.1,.07),r.normal(size=len(np.arange(0,D+.1,.07))))
x+=(bp(70,420)*.55+bp(500,2200)*.13)*fire*fl*.55
w=I((0,0),(10.35,0),(11.2,5.2),(22.7,5.2),(24.5,0),(28.45,0),(29.3,5.6),(31.6,3),(38.4,3.4),(39,6.2),(D,6.2));w=np.where(t>51.88,0,w)
p=np.cumsum(170+175*w)/sr;x+=(np.sin(2*np.pi*p)+.5*np.sin(2*np.pi*2.01*p)+.25*np.sin(2*np.pi*3.02*p))*np.clip(w/6,0,1)**1.5*.022*I((0,1),(33,1),(33.8,.5),(37.8,.5),(38.6,2),(41.8,1.6),(42.5,1),(D,1));x+=bp(1500,5000)*np.clip(w/6,0,1)*.03
x+=bp(250,1400)*I((0,0),(11.6,0),(13.2,.06),(16.2,.06),(18.4,.02),(33,.04),(44.5,.07),(48,.09),(50,.13),(51.7,.13),(51.95,0),(D,0))
for k in range(7):thud(.05+.93*k*.75,.12,75)
letters(2.35,9);
for s0 in(3.7,4.4,5.1,5.8,6.5):whoosh(s0,.16,.28);thud(s0+.1,.25,70)
whoosh(4.3,.12,.3);whoosh(7.65,.25,.5);clank(7.45,.4,380);clank(8.25,.45,430)
for i in range(6):whoosh(8.3+i*.33+.1,.08,.25);clank(8.3+i*.33+.24,.38,620+55*i)
for i in range(6):clank(10.05+.05*i,.14,1500+60*i)
boom(11.5,.55);whoosh(11.75,.35,.55);whoosh(12.4,.12,.3);letters(14.05,10)
for s0 in(15.4,15.75,16.1):whoosh(s0,.14,.4)
noise(A,16.1,16.7,.35,.1);u,e=ev(16.35,5);x+=np.sin(2*np.pi*(240*u-60*u*u))*e*.18
for k in range(4):thud(16.75+.16*k,.10,120)
whoosh(18.0,.18,.35);clank(18.12,.6,410);clank(18.14,.3,980);boom(18.6,.45);letters(21.42,9)
whoosh(25.65,.18,.35);clank(25.85,.6,330);clank(25.88,.3,840);whoosh(26.4,.3,.3);clank(27.1,.3,520);whoosh(27.3,.16,.3);whoosh(27.9,.25,.4);clank(28.35,.7,480);clank(28.38,.4,1100);letters(29.6,7)
u=np.clip(t-31.0,0,1.9);x+=np.sin(2*np.pi*np.cumsum(500-150*u)/sr)*S(31,31.2)*(1-S(32.8,33))*.035;noise(HI,31.2,33.2,.08,.3)
for k in range(7):thud(32.0+.17*k,.10,200-10*k)
whoosh(33.3,.22,.45);clank(33.6,.35,360);drill(33.62,35.45)
for i in range(36):clank(33.65+i*.047,.10,1250+(i%9)*45)
noise(HI,35.75,37.9,.11,.35);whoosh(36.0,.35,.3);whoosh(38.15,.18,.4)
boom(38.65,.7);noise(A,38.65,40.0,.4,.15)
for k in range(5):thud(38.8+.24*k,.4,58)
for i in range(15):
    s0=39.85+.125*i;u,e=ev(s0,24);x+=np.sin(2*np.pi*(190+12*i)*u*(1+3.5*u))*e*.42
u,e=ev(41.7,9);x+=np.sin(2*np.pi*(150*u-40*u*u))*e*.35
whoosh(42.5,.22,.4);clank(42.75,.5,350);whoosh(43.25,.3,.65);clank(43.55,.7,290);boom(43.57,.4);noise(bp(400,3000),44.0,48.2,.09,.5);letters(46.96,8)
whoosh(48.2,.25,.5);clank(48.45,.6,370);clank(48.5,.4,720);whoosh(49.1,.45,.7);whoosh(49.55,.3,.5);clank(49.75,.6,300);thud(49.76,.6,70);whoosh(51.7,.28,.7);whoosh(52.1,.12,.3)
# light plucked tune; rests at the crash moments
mu=np.zeros(N);bt=60/120;ch=[(0,4,7),(9,12,16),(5,9,12),(7,11,14)]
for i in range(int(D/(bt/2))):
    s=i*bt/2
    if 16<s<18.5 or 38.4<s<42.2:continue
    c=ch[(i//8)%4];f=196*2**(c[[0,2,1,2][i%4]]/12);d=np.arange(int(.25*sr))/sr;j=int(s*sr);z=(np.sin(2*np.pi*f*d)+.4*np.sin(4*np.pi*f*d)+.2*np.sin(6*np.pi*f*d))*np.exp(-d*17)*.085
    if i%8==0:z+=np.sin(2*np.pi*f/2*d)*np.exp(-d*8)*.10
    z=z[:max(0,N-j)];mu[j:j+len(z)]+=z
e=np.sqrt(np.maximum(sosfilt(butter(1,8,'low',fs=sr,output='sos'),v**2),0));du=1-.45*np.clip(e/.09,0,1);fx=np.tanh(x*1.2)*du*.75;y=v+fx+mu*.7;y/=max(1,abs(y).max()/.97);wavfile.write('raw.wav',sr,(y*32767).astype(np.int16));g=0
for _ in range(4):o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i','raw.wav','-af',f'volume={g}dB,alimiter=limit=0.72:level=false:attack=3:release=60,ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;g+=-14-float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1])
subprocess.run(f'ffmpeg -y -v error -i raw.wav -af "volume={g}dB,alimiter=limit=0.72:level=false:attack=3:release=60" -ar 48000 -ac 2 jet_mix.wav',shell=True,check=True);print(re.findall(r'(?:I|Peak):\s+(-?[\d.]+)',o)[-2:])
q=lambda z,a,b:round(20*np.log10(np.sqrt(np.mean(z[int(a*sr):int(b*sr)]**2))+1e-6),1)
for a,b in((.1,2),(4,6),(8.5,10.5),(12,13),(16,17),(24,25),(29,30),(34,35.4),(38.7,39.6),(40,41.5),(45,46.5),(49,50.5)):print(a,'voice',q(v,a,b),'effects',q(fx+mu*.7,a,b))
