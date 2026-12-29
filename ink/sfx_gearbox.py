# Sound for gearbox.js -> gear_mix.wav
import numpy as np,subprocess,re,json
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
W=json.load(open('w_gear.json'));at=lambda i:W[i][1];sr=48000;D=1364/24;N=int(D*sr);t=np.arange(N)/sr;r=np.random.default_rng(1);n=r.normal(size=N);bp=lambda a,b,x=n:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','v_gear.mp3','-ac','1','-ar',str(sr),'-af','loudnorm=I=-16:TP=-2','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)[:N].astype(float);v=np.pad(v,(0,N-len(v)))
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
# street hum, engine and gears follow the picture (same times as gearbox.js)
I=lambda *k:np.interp(t,[a for a,_ in k],[b for _,b in k])
x+=bp(80,500)*.025+bp(2500,6000)*.006
def engine(vol,rpm):
    global x;p=np.cumsum(rpm)/sr;x+=vol*(np.sin(2*np.pi*p)*.9+.6*np.sin(4*np.pi*p+.4)+.35*np.sin(6*np.pi*p)+.2*np.sin(10*np.pi*p)+A*.35*(1+np.sin(2*np.pi*p)))*.075
engine(I((0,.8),(2.3,.8),(3,1.5),(5.1,1.2),(5.4,.9),(5.6,0),(12.7,0),(13.1,.9),(19,.8),(21,.35),(43,.35),(52,.4),(53.8,.6),(54.1,1.05),(55.2,1.0),(55.7,.2),(56.2,.6),(D,.8)),
 I((0,46),(2.3,46),(4,95),(5.2,60),(5.5,22),(5.7,10),(12.75,18),(13.3,52),(22,52),(23.2,120),(24.8,125),(25.4,52),(53.9,52),(54.45,125),(54.5,75),(54.8,125),(54.85,80),(55.3,130),(55.8,60),(D,46)))
wt=I((0,0),(14.6,0),(15.4,1),(16.3,1),(16.75,0),(29.15,0),(29.7,1),(D,1));p=np.cumsum(260*wt+90)/sr;x+=(np.sin(2*np.pi*p)+.4*np.sin(4.02*np.pi*p))*wt*.018*I((0,1),(29,1),(30,2),(44,2),(45,.6),(52.4,.6),(53,0),(D,0));x+=bp(900,2600)*wt*.02
def tick(a,b,rate,vol,f):
    for s0 in np.arange(a,b,1/rate):clank(s0,vol,f*(1+.05*r.random()))
def horn(s0,d,f,a):
    global x;m=S(s0,s0+.02)*(1-S(s0+d-.04,s0+d));q=0
    for h in(1,2,3,4,5):q=q+np.sin(2*np.pi*f*h*t)/h+np.sin(2*np.pi*f*1.26*h*t)/h
    x+=q*m*a*.07
def pour(a,b,g):
    global x
    for s0 in np.arange(a,b,.028):
        f=350+500*r.random();j=int(s0*sr);d=np.arange(int(.05*sr))/sr;z=np.sin(2*np.pi*(f*d+3500*d*d))*np.exp(-d*60)*g*r.random();z=z[:max(0,N-j)];x[j:j+len(z)]+=z
def chain(a,b,g=.10):
    for s0 in np.arange(a,b,.055):clank(s0,g*(.6+.6*r.random()),1500+500*r.random())
chain(.8,1.8);thud(1.5,.8,75);clank(1.52,.5,330);thud(1.95,.3,90);letters(3.05,12);whoosh(3.6,.5,.25)
noise(B,4.95,5.35,.35,.05);thud(5.35,.7,60);u,e=ev(5.4,5);x+=np.sin(2*np.pi*(120*u-40*u*u))*e*.35;noise(A,5.5,6.9,.14,.2);clank(5.9,.2,700)
horn(7.5,.28,415,1);horn(7.95,.16,520,.9);horn(8.16,.3,520,.9);horn(8.45,.55,350,1);horn(9.05,.35,415,.8)
whoosh(9.3,.35,.35);chain(9.5,10.1,.08);clank(10.12,.5,380);chain(10.2,11.0);thud(10.6,.4,130);clank(10.62,.4,520)
whoosh(10.95,.15,.3);clank(11.05,.4,430);pour(11.05,12.4,.35);clank(11.25,.4,900);clank(11.45,.4,1050);clank(12.15,.5,640);clank(12.58,.5,420)
whoosh(12.9,.2,.3);pour(13.9,16.4,.16);noise(bp(300,1500),13.9,19,.05,.5);noise(B,16.45,16.8,.28,.06);thud(16.8,.3,80);letters(19.5,15)
chain(20.9,21.45);thud(21.5,.45,120);chain(22.45,22.95);thud(23.0,.45,120);noise(B,21.7,22.4,.12,.1);chain(24.5,24.9);ding(24.95,.12,740);whoosh(25.6,.25,.35)
for s0,f in((26.72,700),(27.75,900),(27.9,980),(28.07,1060)):clank(s0,.55,f)
clank(28.95,.7,520);thud(28.95,.4,110);tick(29.4,30.3,16,.06,1300);thud(30.3,.8,70);clank(30.32,.6,360);tick(30.5,33.2,7,.09,900)
whoosh(31.1,.2,.3);thud(31.4,.25,130);clank(33.45,.7,820);clank(33.5,.4,1240);tick(33.7,36.8,18,.05,1500);whoosh(34.35,.2,.35);noise(bp(500,3000),34.5,35.8,.08,.3);letters(35.95,13);clank(37.2,.4,700);tick(37.5,41.5,18,.045,1450)
clank(39.35,.5,460)
for i in range(9):whoosh(39.68+.13*i,.05,.18);clank(39.8+.13*i,.42,900+70*i)
clank(41.05,.6,420);pour(41.25,42.0,.25);noise(B,41.55,42.0,.22,.1);thud(42.0,.8,62);clank(42.02,.4,300);letters(42.9,10);tick(42.2,44,7,.05,900)
u,e=ev(44.15,7);x+=np.sin(2*np.pi*(300*u+90*u*u))*e*.12
whoosh(45.6,.2,.4);clank(45.95,.45,560)
for i in range(7):ding(46.25+.16*i,.045,900+130*(i%4))
clank(47.4,.4,300);whoosh(48.3,.25,.4);clank(48.68,.5,380);pour(48.65,50.2,.34);noise(bp(300,1500),48.6,50.2,.10,.15);ding(49.7,.08,980);thud(50.45,.7,64);clank(50.47,.4,320);letters(51.27,9)
whoosh(52.35,.25,.5);clank(52.6,.45,520);clank(52.88,.8,330);thud(52.9,.6,80);chain(53.0,53.8,.09);thud(53.82,.8,72);clank(53.84,.5,340)
whoosh(54.6,.5,.5)
for i,s0 in enumerate((54.15,54.5,54.85)):ding(s0,.16,660*2**(i*4/12))
noise(bp(400,2600),54.2,55.6,.12,.3);whoosh(55.6,.35,.4)
# light plucked tune; rests at the crash moments
mu=np.zeros(N);bt=60/116;ch=[(0,4,7),(9,12,16),(5,9,12),(7,11,14)]
for i in range(int(D/(bt/2))):
    s=i*bt/2
    if 5.3<s<9.8 or 52.3<s<53.8:continue
    c=ch[(i//8)%4];f=196*2**(c[[0,2,1,2][i%4]]/12);d=np.arange(int(.25*sr))/sr;j=int(s*sr);z=(np.sin(2*np.pi*f*d)+.4*np.sin(4*np.pi*f*d)+.2*np.sin(6*np.pi*f*d))*np.exp(-d*17)*.085
    if i%8==0:z+=np.sin(2*np.pi*f/2*d)*np.exp(-d*8)*.10
    z=z[:max(0,N-j)];mu[j:j+len(z)]+=z
e=np.sqrt(np.maximum(sosfilt(butter(1,8,'low',fs=sr,output='sos'),v**2),0));du=1-.45*np.clip(e/.09,0,1);fx=np.tanh(x*1.2)*du*.75;y=v+fx+mu*.7;y/=max(1,abs(y).max()/.97);wavfile.write('raw.wav',sr,(y*32767).astype(np.int16));g=0
for _ in range(4):o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i','raw.wav','-af',f'volume={g}dB,alimiter=limit=0.72:level=false:attack=3:release=60,ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;g+=-14-float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1])
subprocess.run(f'ffmpeg -y -v error -i raw.wav -af "volume={g}dB,alimiter=limit=0.72:level=false:attack=3:release=60" -ar 48000 -ac 2 gear_mix.wav',shell=True,check=True);print(re.findall(r'(?:I|Peak):\s+(-?[\d.]+)',o)[-2:])
q=lambda z,a,b:round(20*np.log10(np.sqrt(np.mean(z[int(a*sr):int(b*sr)]**2))+1e-6),1)
for a,b in((.1,2),(5.4,6.5),(7.5,9.4),(11,12.4),(15,16),(22,25),(31,32.5),(39.6,41),(46,48),(48.7,50),(54.2,55.3)):print(a,'voice',q(v,a,b),'effects',q(fx+mu*.7,a,b))
