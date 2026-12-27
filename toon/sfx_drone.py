# Sound for drone.js: joins the two voice takes, adds effects and a light tune, writes drone_mix.wav at 1.08x
import numpy as np,subprocess
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
sr=48000;D=74.07;N=int(D*sr);t=np.arange(N)/sr;q=np.random.default_rng(5);n=q.normal(size=N)
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
def rd(f):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(sr),'-af','loudnorm=I=-16:TP=-2','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32);return x
a,b=rd('v1.mp3'),rd('v2.mp3');v=np.zeros(N+sr)
def put(x,s,e,at):
    y=x[int(s*sr):int(e*sr)].copy();f=int(.012*sr);y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f);i=int(at*sr);v[i:i+len(y)]+=y
put(a,0,26.1,0);put(b,0,5.25,26.1);put(a,26.12,34.36,31.34);put(b,5.3,33.88,39.63);put(a,34.36,min(40.2,len(a)/sr),68.23);v=v[:N]
sec=lambda s,e,f=.05:np.clip((t-s)/f,0,1)*np.clip((e-t)/f,0,1)
ss=lambda s,e:(lambda x:x*x*(3-2*x))(np.clip((t-s)/(e-s),0,1))
x=np.zeros(N)
# motors: speed curve for the hum
f=np.full(N,150.);am=.10*(1-sec(4.15,4.96)-sec(17.3,19.55)*.9)
f+=70*(ss(27.2,27.5)-ss(28.95,29.3))-55*(ss(30.0,30.3)-ss(31.2,31.32))+45*(ss(32.4,32.8)-ss(36.4,36.52))+45*(ss(37.5,37.9)-ss(39.5,39.6))+30*np.sin(t*11)*sec(52.2,54.7)
f+=25*np.sin(t*23)*(sec(0,4.15)+sec(66.28,68.23))-60*(ss(59.7,60.6)-ss(62,62.1))-60*ss(72.6,73.8)
p=2*np.pi*np.cumsum(f)/sr;hum=(np.sin(p)+.5*np.sin(2*p+.3)+.33*np.sin(3*p)+.2*np.sin(5.02*p))*(1+.25*np.sin(p/5));x+=hum*am*(1+1.0*(sec(0,4.15)+sec(66.28,68.23))*np.abs(np.sin(t*9)))
def hit(s,fr=120,dec=16,amp=.5,nz=.5,lo=400,hi=5000):
    d=np.clip(t-s,0,None);return (t>=s)*(np.sin(2*np.pi*fr*d*(1+.6*np.exp(-d*30)))*np.exp(-d*dec)*amp+NB[(lo,hi)]*np.exp(-d*dec*1.8)*nz)
NB={k:bp(n,*k) for k in[(400,5000),(80,900),(1500,9000)]}
def whoosh(s,w=.12,amp=.55):return NB[(400,5000)]*np.exp(-((t-s)/w)**2)*amp
def pop(s,fr=520,amp=.3):
    d=np.clip(t-s,0,None);return (t>=s)*np.sin(2*np.pi*(fr*d+fr*.9*(1-np.exp(-d*22))/22))*np.exp(-d*19)*amp
def bell(s,fr,amp=.16,dec=7):
    d=np.clip(t-s,0,None);return (t>=s)*(np.sin(2*np.pi*fr*d)+.4*np.sin(2*np.pi*fr*2.76*d)*np.exp(-d*9))*np.exp(-d*dec)*amp
for s in(4.15,4.96,10.82,17.3,19.55,21.25,22.6,26.1,31.32,36.52,39.6,42.13,45.77,49.33,54.7,59.17,62.1,66.28,68.23,71.95):x+=whoosh(s,.09,.42)
crk=(q.random(N)>.9994)*q.normal(size=N)*7;x+=bp(crk,900,8000)*(sec(0,4.15)+sec(59.7,62.1)+sec(66.28,68.23)+sec(72.5,74.07))*.9
x+=hit(.02,85,7,.8,.7,80,900)+hit(60.57,70,8,.7,.6,80,900)+hit(73.7,80,8,.6,.5,80,900)
x+=NB[(400,5000)]*(sec(6.4,9.2,.4)*.17+sec(39.9,46.9,.5)*.34*(1+.5*np.sin(t*5)))
for s,fr in((12.55,430),(14.25,340),(19.68,470),(20.3,560),(21.35,400),(21.8,340),(27.3,620),(30.1,300),(32.5,520),(37.55,560),(62.3,400),(62.6,360),(63.45,560),(70.1,640)):x+=pop(s,fr)
x+=bell(4.2,880)+bell(18.0,1047,.2)+bell(18.12,1319,.2)+bell(18.24,1568,.2)+bell(44.85,1175,.2)+bell(47.4,1319,.14)+bell(24.1,784,.16)+bell(24.25,1047,.16)
for s in(61.0,68.67,69.45):
    d=np.clip(t-s,0,None);x+=(t>=s)*(d<.28)*np.sign(np.sin(2*np.pi*150*d))*.12
for i in range(56):
    s=49.4+i*.093;x+=bell(s,2100 if i%4 else 2600,.035,45)
x+=whoosh(35.2,.3,.7)+hit(57.25,150,14,.5,.4)+hit(36.9,200,20,.25,.3)
# light plucked tune, quiet under the voice
m=np.zeros(N);bt=60/112;ch=[(0,4,7),(-3,0,4),(-7,-3,0),(-5,-1,2)]
for i in range(int(D/(bt/2))):
    s=i*bt/2;c=ch[(i//16)%4];k=[0,2,1,2,0,2,1,2][i%8];fr=392*2**((c[k])/12);d=np.arange(int(.32*sr))/sr;j=int(s*sr);y=(np.sin(2*np.pi*fr*d)+.35*np.sin(4*np.pi*fr*d))*np.exp(-d*15)*.10
    if i%8==0:y+=np.sin(2*np.pi*fr/4*d)*np.exp(-d*7)*.22
    y=y[:max(0,N-j)];m[j:j+len(y)]+=y
x=x+m*(1-.8*(sec(0,4.15)+sec(59.17,62.1)+sec(71.95,74.07)))
e=np.sqrt(np.maximum(sosfilt(butter(1,8,'low',fs=sr,output='sos'),v**2),0));duck=1-.55*np.clip(e/.09,0,1)
y=v*1.0+x*duck*.42;wavfile.write('raw.wav',sr,(np.clip(y/max(1,abs(y).max()/.97),-1,1)*32767).astype(np.int16))
subprocess.run('ffmpeg -y -v error -i raw.wav -af "atempo=1.08,loudnorm=I=-14:TP=-1.8:LRA=9,aresample=48000" -ac 2 drone_mix.wav',shell=True,check=True)
rv=lambda s,e:20*np.log10(np.sqrt(np.mean(v[int(s*sr):int(e*sr)]**2))+1e-6);rx=lambda s,e:20*np.log10(np.sqrt(np.mean((x*duck*.42)[int(s*sr):int(e*sr)]**2))+1e-6)
for s,e in((.2,1.9),(7,8.8),(13,14),(27.3,28.8),(42.5,44.5),(50.5,52.4),(62.2,64)):print(s,'voice',round(rv(s,e),1),'effects',round(rx(s,e),1))
