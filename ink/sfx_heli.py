# Sound for heli.js -> heli_mix.wav
import numpy as np,subprocess,re,json
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
W=json.load(open('w_heli.json'));at=lambda i:W[i][1];sr=48000;D=1402/24;N=int(D*sr);t=np.arange(N)/sr;r=np.random.default_rng(1);n=r.normal(size=N);bp=lambda a,b,x=n:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','v_heli.mp3','-ac','1','-ar',str(sr),'-af','loudnorm=I=-16:TP=-2','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)[:N].astype(float);v=np.pad(v,(0,N-len(v)))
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
# rotor: thump of the blades follows its speed (same key points as heli.js)
K=[(0,0),(at(11)-.1,0),(at(17),21),(at(57)-.2,21),(at(59),9),(at(112),9),(at(118),6),(at(130),8),(at(133),13),(at(138),20),(at(141),12),(at(157),12),(at(162),20),(at(164),16),(at(166)+.2,0),(D,0)]
w=np.interp(t,[a for a,_ in K],[b for _,b in K]);ph=np.cumsum(w*4/(2*np.pi)*.62)/sr;p=ph%1;x+=(C*1.5*np.exp(-p*7)+A*.35*np.exp(-p*9))*np.clip(w/21,0,1)*.62
off=np.clip(1-S(at(138),at(138)+.25)+S(at(159),at(161)),0,1);eng=np.cumsum(60+4.5*w)/sr;x+=(np.sin(2*np.pi*eng)+.6*np.sin(4*np.pi*eng+.5)+.3*np.sin(6*np.pi*eng))*np.clip(w/21,0,1)*.045*off;x+=B*np.clip(w/21,0,1)*.02*off
wind=np.interp(t,[0,at(72),at(77),at(134),at(155),at(158),D],[0,0,.10,.11,.05,0,0]);x+=bp(250,1400)*wind
whoosh(at(6),.25,.25);thud(at(8),.8,85);clank(at(8)+.02,.5,340);letters(at(14),10)
for i in range(4):whoosh(at(22)+.35+i*.95,.16,.3)
for s in np.arange(at(24),at(33),.42):u,e=ev(s,5);x+=np.sin(2*np.pi*(330*u+25*np.sin(2*np.pi*6*u)))*e*.05
whoosh(at(36),.2,.4);clank(at(38),.8,300);clank(at(38)+.06,.5,620);letters(at(47),9);whoosh(at(43),.1,.2)
whoosh(at(53),.45,.4);whoosh(at(59),.2,.3);clank(at(62),.18,900);clank(at(78),.3,760);clank(at(84),.25,520);clank(at(86),.25,980);letters(at(89),10)
for i in range(6):whoosh(at(94)+i*.38,.12,.28)
u,e=ev(at(105),4);x+=np.sin(2*np.pi*(260*u+260*u*u))*e*.10
m=S(at(108),at(110))*(1-S(at(113),at(117)));f=520-170*np.clip((t-at(108))/1.6,0,1);x+=np.sin(2*np.pi*np.cumsum(f)/sr)*m*.05+A*m*.22;whoosh(at(111),.3,.5);whoosh(at(116),.3,.35);letters(at(114),4)
for i in range(4):clank(at(121)+.25+.1*i,.45,820+90*i)
letters(at(132),13)
u,e=ev(at(138),6);x+=1.0*(np.sin(2*np.pi*70*u)*e+A*e**2*.8+B*ev(at(138),14)[1]*.5)
for k in(.18,.4,.55):thud(at(138)+k,.35,95)
x+=bp(400,2600)*S(at(144),at(147))*(1-S(at(156),at(158)))*.10
for s in np.arange(at(153)+.1,at(158),.11):u,e=ev(s,30);x+=A*e*.09
thud(at(158)+.05,.7,75);clank(at(158)+.07,.25,260);whoosh(at(160),.2,.45);clank(at(161),.35,480);clank(at(161)+.12,.3,700);whoosh(at(165),.22,.45);clank(at(167),.2,420)
# light plucked tune; rests at the crash moments
mu=np.zeros(N);bt=60/116;ch=[(0,4,7),(5,9,12),(7,11,14),(0,4,7)]
for i in range(int(D/(bt/2))):
    s=i*bt/2
    if at(108)<s<at(114) or at(137)<s<at(145):continue
    c=ch[(i//8)%4];f=196*2**(c[[0,2,1,2][i%4]]/12);d=np.arange(int(.25*sr))/sr;j=int(s*sr);z=(np.sin(2*np.pi*f*d)+.4*np.sin(4*np.pi*f*d)+.2*np.sin(6*np.pi*f*d))*np.exp(-d*17)*.085
    if i%8==0:z+=np.sin(2*np.pi*f/2*d)*np.exp(-d*8)*.10
    z=z[:max(0,N-j)];mu[j:j+len(z)]+=z
e=np.sqrt(np.maximum(sosfilt(butter(1,8,'low',fs=sr,output='sos'),v**2),0));du=1-.45*np.clip(e/.09,0,1);fx=np.tanh(x*1.2)*du*.75;y=v+fx+mu*.7;y/=max(1,abs(y).max()/.97);wavfile.write('raw.wav',sr,(y*32767).astype(np.int16));g=0
for _ in range(4):o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i','raw.wav','-af',f'volume={g}dB,alimiter=limit=0.72:level=false:attack=3:release=60,ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;g+=-14-float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1])
subprocess.run(f'ffmpeg -y -v error -i raw.wav -af "volume={g}dB,alimiter=limit=0.72:level=false:attack=3:release=60" -ar 48000 -ac 2 heli_mix.wav',shell=True,check=True);print(re.findall(r'(?:I|Peak):\s+(-?[\d.]+)',o)[-2:])
q=lambda z,a,b:round(20*np.log10(np.sqrt(np.mean(z[int(a*sr):int(b*sr)]**2))+1e-6),1)
for a,b in((.1,2),(5,8),(13,14),(20,24),(33,35),(47.2,47.6),(51,54),(55,57)):print(a,'voice',q(v,a,b),'effects',q(fx+mu*.7,a,b))
