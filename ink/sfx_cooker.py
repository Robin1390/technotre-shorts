# Sound for cooker.js -> cooker_mix.wav
import numpy as np,subprocess,re,json
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
W=json.load(open('w_cooker.json'));at=lambda i:W[i][1];sr=48000;D=1288/24;N=int(D*sr);t=np.arange(N)/sr;r=np.random.default_rng(1);n=r.normal(size=N);bp=lambda a,b,x=n:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','v_cooker.mp3','-ac','1','-ar',str(sr),'-af','loudnorm=I=-16:TP=-2','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)[:N].astype(float);v=np.pad(v,(0,N-len(v)))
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
# boiling and flame all the way, rumble when the pressure rises
bub=np.zeros(N)
for s in np.arange(.05,D-.1,.085):
    s+=.05*r.random();f=260+300*r.random();j=int(s*sr);d=np.arange(int(.05*sr))/sr;z=np.sin(2*np.pi*(f*d+2200*d*d))*np.exp(-d*70)*.05*(.4+r.random());z=z[:max(0,N-j)];bub[j:j+len(z)]+=z
x+=bub*np.interp(t,[0,4,12,23,30,42,46,50,D],[1.2,.8,1,1,1,.8,.8,.7,1.2])+bp(90,500)*.035
rum=np.interp(t,[0,4.6,6.76,6.8,30.8,33,37.4,37.9,41.2,42.15,42.2,D],[0,0,.75,0,0,.55,.6,0,0,.5,0,0]);x+=C*rum
for a,b in((5.2,6.76),(31,34),(41.3,42.15)):
    for s in np.arange(a,b,.09):clank(s,.05+.12*(s-a)/(b-a),900+200*r.random())
whoosh(.7,.3,.25);thud(1.1,.6,95);clank(1.12,.4,420)
for i in range(6):clank(1.25+.1*i,.3,760+40*i)
letters(2.94,14);whoosh(4.8,.18,.3)
boom(6.76,1.1);whoosh(6.95,.2,.6);boom(7.2,.9)
for k in range(7):thud(7.45+.11*k+.05*r.random(),.13,150)
whoosh(8.45,.2,.35);thud(8.6,.7,90);clank(8.62,.5,380);whoosh(8.95,.12,.3)
for i in range(6):clank(9.1+.05*i,.2,780)
drill(9.15,9.95);clank(10.25,.4,1150);clank(10.67,.5,620);clank(10.8,.2,700);whoosh(12.0,.18,.35)
scream(13.28,16.45,1);letters(15.72,7);clank(16.5,.35,650);whoosh(16.9,.15,.3)
noise(HI,17.1,19.4,.13,.3);whoosh(19.5,.2,.35);whoosh(20.05,.22,.35);thud(20.35,.3,130);thud(20.95,.55,85)
for i in range(6):clank(21.05+.05*i,.25,780+30*i)
letters(21.82,6);whoosh(23.15,.18,.35);thud(23.3,.55,110)
u=np.clip(t-23.4,0,1.4);m=S(23.4,23.5)*(1-S(24.7,24.85));x+=np.sin(2*np.pi*np.cumsum(300+420*u)/sr)*m*.05;ding(24.85,.13,1180)
for s in(25.2,26.4,27.65):noise(HI,s,s+.55,.07,.1)
for k in range(9):thud(26.45+.06*k,.06,240)
for s in np.arange(27.35,28.55,.12):clank(s,.08,1500)
ding(28.55,.13,1320);ding(28.7,.10,1760)
for k in range(8):thud(30.3+.06*k,.14,190+12*k)
whoosh(32.1,.25,.3);x+=bp(180,700)*S(31.8,32.1)*(1-S(33.4,33.8))*.18*(1+np.sin(2*np.pi*9*t))
drill(34.05,34.85);clank(35.2,.4,1050);clank(35.55,.3,820)
u=np.clip(t-36.6,0,.8);x+=np.sin(2*np.pi*np.cumsum(420+700*u)/sr)*S(36.6,36.7)*(1-S(37.3,37.42))*.05
noise(B,37.42,40.5,.30,.12)
for k in range(8):thud(37.72+.07*k,.10,260)
letters(38.7,11);whoosh(40.45,.15,.3);clank(41.05,.3,1300);clank(41.12,.15,1700)
for i in range(6):clank(41.62+.08*i,.3,760+40*i)
boom(42.15,1.2);noise(A,42.17,43.2,.5,.05);whoosh(42.3,.25,.5)
for k in range(16):thud(42.4+.03*k+.05*r.random(),.14,170+90*r.random())
whoosh(43.65,.12,.3);clank(43.85,.45,430);whoosh(44.5,.25,.35);whoosh(44.4,.15,.25);clank(45.4,.2,560);thud(46.45,.6,100);clank(46.47,.35,480)
noise(HI,46.0,47.2,.05,.2);letters(48.68,8);whoosh(50.45,.15,.3);clank(50.62,.45,620);scream(50.92,52.25,.85);whoosh(52.65,.25,.4);whoosh(53.4,.2,.25)
# light plucked tune; rests at the crash moments
mu=np.zeros(N);bt=60/112;ch=[(0,4,7),(9,12,16),(5,9,12),(7,11,14)]
for i in range(int(D/(bt/2))):
    s=i*bt/2
    if 6.2<s<8.4 or 31<s<33.8 or 41.4<s<43.6:continue
    c=ch[(i//8)%4];f=196*2**(c[[0,2,1,2][i%4]]/12);d=np.arange(int(.25*sr))/sr;j=int(s*sr);z=(np.sin(2*np.pi*f*d)+.4*np.sin(4*np.pi*f*d)+.2*np.sin(6*np.pi*f*d))*np.exp(-d*17)*.085
    if i%8==0:z+=np.sin(2*np.pi*f/2*d)*np.exp(-d*8)*.10
    z=z[:max(0,N-j)];mu[j:j+len(z)]+=z
e=np.sqrt(np.maximum(sosfilt(butter(1,8,'low',fs=sr,output='sos'),v**2),0));du=1-.45*np.clip(e/.09,0,1);fx=np.tanh(x*1.2)*du*.75;y=v+fx+mu*.7;y/=max(1,abs(y).max()/.97);wavfile.write('raw.wav',sr,(y*32767).astype(np.int16));g=0
for _ in range(4):o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i','raw.wav','-af',f'volume={g}dB,alimiter=limit=0.72:level=false:attack=3:release=60,ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;g+=-14-float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1])
subprocess.run(f'ffmpeg -y -v error -i raw.wav -af "volume={g}dB,alimiter=limit=0.72:level=false:attack=3:release=60" -ar 48000 -ac 2 cooker_mix.wav',shell=True,check=True);print(re.findall(r'(?:I|Peak):\s+(-?[\d.]+)',o)[-2:])
q=lambda z,a,b:round(20*np.log10(np.sqrt(np.mean(z[int(a*sr):int(b*sr)]**2))+1e-6),1)
for a,b in((.1,2),(5,6),(7,8),(13.5,16),(17.5,19),(24,26),(34,35),(37.5,39.5),(42.2,43.2),(51,53)):print(a,'voice',q(v,a,b),'effects',q(fx+mu*.7,a,b))
