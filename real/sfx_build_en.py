# Sound for drone_build_en.js: voice, effects and a light tune, writes build_mix_en.wav at 1.06x
import numpy as np,subprocess
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
sr=48000;D=76.8;N=int(D*sr);t=np.arange(N)/sr;q=np.random.default_rng(5);n=q.normal(size=N)
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
def rd(f):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(sr),'-af','loudnorm=I=-16:TP=-2','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32);return x
SEG=[(0.05, 1.85, 0), (2.1, 3.52, 1.95), (3.85, 5.4, 3.72), (5.57, 6.95, 5.58), (7.31, 9.02, 7.78), (9.4, 10.56, 9.72), (10.84, 13.96, 11.12), (14.35, 16.15, 14.79), (16.44, 18.62, 16.28), (18.88, 21.4, 18.37), (21.48, 23.34, 21.2), (23.69, 25.88, 23.74), (26.13, 27.4, 25.68), (27.6, 28.6, 26.95), (28.9, 30.32, 27.9), (30.74, 32.2, 29.37), (32.32, 33.05, 30.96), (33.37, 34.62, 31.92), (34.79, 36.08, 33.42), (36.43, 37.84, 35.58), (37.97, 40.13, 37.12), (40.46, 41.52, 39.28), (41.74, 43.07, 40.4), (43.37, 45.22, 41.52), (45.38, 46.99, 43.36), (47.39, 49.25, 45.24), (49.54, 50.66, 47.2), (50.8, 52.0, 48.17), (52.25, 53.78, 49.45), (54.16, 55.7, 51.42), (56.0, 58.04, 53.32), (58.33, 59.0, 55.52), (59.3, 61.31, 56.28), (61.57, 64.46, 58.16), (64.66, 67.02, 61.3), (67.55, 69.9, 64.84), (70.4, 72.83, 67.68), (73.24, 74.09, 70.58), (74.17, 75.34, 71.55), (75.57, 76.25, 73.05), (76.61, 77.29, 73.92), (77.74, 79.46, 75.06)]
src=rd('v_en.mp3');v=np.zeros(N+sr)
for i,(a,b,at) in enumerate(SEG):  # each line lands on its scene, sped up only when the slot is short
    slot=(SEG[i+1][2] if i+1<len(SEG) else 76.75)-at-.03;k=max(1.,(b-a)/slot);y=src[int(a*sr):int(b*sr)].astype(np.float32)
    if k>1.005:y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-af',f'atempo={k:.4f}','-f','f32le','-'],input=y.tobytes(),capture_output=True,check=True).stdout,np.float32)
    y=y.copy();f=int(.01*sr);y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f);j=int(at*sr);v[j:j+len(y)]+=y
    if k>1.1:print('line',i,'speed',round(k,2))
v=v[:N]
sec=lambda s,e,f=.05:np.clip((t-s)/f,0,1)*np.clip((e-t)/f,0,1)
ss=lambda s,e:(lambda x:x*x*(3-2*x))(np.clip((t-s)/(e-s),0,1))
x=np.zeros(N)
# motors
f=np.full(N,150.);P=[(4.95,11.5),(14.45,23.72),(25.4,31.05),(35.55,45.2),(49.42,73.2)];am=np.zeros(N)
for a,b in P:am+=ss(a,a+.6 if a not in(35.55,49.42) else a+.05)*(1-ss(b-.12,b+.1))*.10
f+=-60*(1-ss(4.95,5.9))-60*(ss(14.4,14.41)-ss(14.45,15.2))+60*(ss(14.8,15.5)-ss(17.5,18.3))+60*(ss(36.95,37.3)-ss(38.3,38.7))+70*(ss(39.85,40.0)-ss(40.2,40.4))+70*(ss(40.75,40.9)-ss(41.1,41.3))+60*(ss(41.8,43.3)-ss(43.36,43.5))+70*(ss(51.6,52)-ss(55.3,55.5))+60*(ss(56.5,56.9)-ss(57.9,58.1))+35*np.sin(t*9.7)*sec(61.35,64.7)-45*ss(69,69.6)+70*ss(71.5,73)+18*np.sin(t*15)*sec(69.5,73.05)
am*=1+.6*sec(7.78,11.1)*np.abs(np.sin(t*24))
p=2*np.pi*np.cumsum(f)/sr;hum=(np.sin(p)+.5*np.sin(2*p+.3)+.33*np.sin(3*p)+.2*np.sin(5.02*p))*(1+.25*np.sin(p/5));x+=hum*am
def hit(s,fr=120,dec=16,amp=.5,nz=.5,lo=400,hi=5000):
    d=np.clip(t-s,0,None);return (t>=s)*(np.sin(2*np.pi*fr*d*(1+.6*np.exp(-d*30)))*np.exp(-d*dec)*amp+NB[(lo,hi)]*np.exp(-d*dec*1.8)*nz)
NB={k:bp(n,*k) for k in[(400,5000),(80,900),(1500,9000)]}
def whoosh(s,w=.12,amp=.55):return NB[(400,5000)]*np.exp(-((t-s)/w)**2)*amp
def pop(s,fr=520,amp=.3):
    d=np.clip(t-s,0,None);return (t>=s)*np.sin(2*np.pi*(fr*d+fr*.9*(1-np.exp(-d*22))/22))*np.exp(-d*19)*amp
def bell(s,fr,amp=.16,dec=7):
    d=np.clip(t-s,0,None);return (t>=s)*(np.sin(2*np.pi*fr*d)+.4*np.sin(2*np.pi*fr*2.76*d)*np.exp(-d*9))*np.exp(-d*dec)*amp
for s in(7.78,11.1,14.76,18.37,23.72,27.88,31.9,35.55,41.5,45.22,49.42,55.5,58.14,61.26,64.8,67.65,73.88):x+=whoosh(s,.09,.4)
low=(80,900)
x+=hit(.28,95,13,.9,.8,*low)+hit(31.0,68,7,.8,.8,*low)+hit(73.05,60,6,.9,.8,*low)
for s in(2.5,2.75,3.0,3.25):x+=hit(s,240,24,.4,.5)+pop(s-.35,420,.14)
x+=hit(4.45,300,28,.35,.5)+hit(4.92,900,60,.3,.7,1500,9000)+hit(14.1,170,15,.5,.5)+hit(14.5,300,28,.3,.4)+hit(25.2,240,22,.45,.5)+hit(32.95,420,26,.35,.45)+hit(43.38,140,12,.8,.9)+hit(45.45,320,28,.35,.5)+hit(46.05,260,24,.4,.5)+hit(46.45,130,15,.6,.5)+hit(49.0,380,26,.4,.4)
x+=whoosh(11.75,.2,.7)+whoosh(24.6,.16,.45)+whoosh(33.6,.15,.4)+whoosh(47.35,.15,.4)+whoosh(54.4,.45,.8)+whoosh(75.8,.3,.4)
x+=NB[(400,5000)]*sec(29.35,31.0,.45)*.5*(1+.4*np.sin(t*7))
for s in(39.86,40.72):x+=hit(s,190,20,.6,.4)
x+=hum*0+sec(8.0,11.0)*NB[(80,900)]*np.abs(np.sin(t*24))*.35
for s,fr in((9.8,340),(13.3,470),(18.6,560),(21.15,430),(33.0,620),(33.95,520),(34.1,440),(36.45,430),(37.1,600),(43.45,380),(46.5,560),(47.25,520),(49.8,480),(51.6,600),(56.5,600),(59.3,430),(61.4,560)):x+=pop(s,fr,.26)
for s in(5.75,27.25,65.0):
    for k,fr in enumerate((1047,1319,1568)):x+=bell(s+k*.11,fr,.17)
x+=bell(41.0,1319,.14)+bell(48.98,1175,.14)
for s in(60.05,69.05,69.45):
    d=np.clip(t-s,0,None);x+=(t>=s)*(d<.26)*np.sign(np.sin(2*np.pi*150*d))*.11
crk=(q.random(N)>.9993)*q.normal(size=N)*7;x+=bp(crk,900,8000)*(sec(31,31.7,.02)+sec(69,70.6)+sec(73.05,73.8,.02))*.9
# light plucked tune, quiet under the voice
m=np.zeros(N);bt=60/112;ch=[(0,4,7),(-3,0,4),(-7,-3,0),(-5,-1,2)]
for i in range(int(D/(bt/2))):
    s=i*bt/2;c=ch[(i//16)%4];k=[0,2,1,2,0,2,1,2][i%8];fr=392*2**((c[k])/12);d=np.arange(int(.32*sr))/sr;j=int(s*sr);y=(np.sin(2*np.pi*fr*d)+.35*np.sin(4*np.pi*fr*d))*np.exp(-d*15)*.10
    if i%8==0:y+=np.sin(2*np.pi*fr/4*d)*np.exp(-d*7)*.22
    y=y[:max(0,N-j)];m[j:j+len(y)]+=y
x=x+m*(1-.8*(sec(7.78,9.6)+sec(29.4,31.9)+sec(67.65,73.9)))
e=np.sqrt(np.maximum(sosfilt(butter(1,8,'low',fs=sr,output='sos'),v**2),0));duck=1-.55*np.clip(e/.09,0,1)
y=v*1.0+x*duck*.42;wavfile.write('raw_en.wav',sr,(np.clip(y/max(1,abs(y).max()/.97),-1,1)*32767).astype(np.int16))
subprocess.run('ffmpeg -y -v error -i raw_en.wav -af "atempo=1.06,loudnorm=I=-14:TP=-1.8:LRA=9,aresample=48000" -ac 2 build_mix_en.wav',shell=True,check=True)
rv=lambda s,e:20*np.log10(np.sqrt(np.mean(v[int(s*sr):int(e*sr)]**2))+1e-6);rx=lambda s,e:20*np.log10(np.sqrt(np.mean((x*duck*.42)[int(s*sr):int(e*sr)]**2))+1e-6)
for s,e in((.1,1.4),(8.3,9),(19,21),(29.4,30.4),(36,37),(52,54),(62.4,64),(72,72.8)):print(s,'voice',round(rv(s,e),1),'effects',round(rx(s,e),1))
