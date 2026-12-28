# Sound for watch.js: voice, ticks on every beat, effects and a light tune. Writes watch_mix.wav (75.25 s, plays at 1x)
import numpy as np,subprocess,re
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
sr=48000;D=75.25;N=int(D*sr);t=np.arange(N)/sr;q=np.random.default_rng(5);n=q.normal(size=N)
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','v_watch.mp3','-ac','1','-ar',str(sr),'-af','loudnorm=I=-16:TP=-2','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)[:N];v=np.pad(v,(0,N-len(v))).astype(float)
# same beat list as watch.js
src=open('watch.js').read();B=eval(re.search(r'const BT0=(\[.*?\]);',src).group(1))
for a,b,d in re.findall(r'run\(([\d.]+),([\d.]+),([\d.]+)\)',src):
    x=float(a)
    while x<float(b)-1e-6:B.append(round(x,3));x+=float(d)
B+=[68.25,68.5,68.85,69.2];assert len(B)==len(set(B))
sec=lambda s,e,f=.05:np.clip((t-s)/f,0,1)*np.clip((e-t)/f,0,1)
ss=lambda s,e:(lambda x:x*x*(3-2*x))(np.clip((t-s)/(e-s),0,1))
NB={k:bp(n,*k) for k in[(400,5000),(80,900),(1500,9000),(2500,12000)]}
x=np.zeros(N)
def hit(s,fr=120,dec=16,amp=.5,nz=.5,lo=400,hi=5000):
    d=np.clip(t-s,0,None);return (t>=s)*(np.sin(2*np.pi*fr*d*(1+.6*np.exp(-d*30)))*np.exp(-d*dec)*amp+NB[(lo,hi)]*np.exp(-d*dec*1.8)*nz)
def whoosh(s,w=.12,amp=.55):return NB[(400,5000)]*np.exp(-((t-s)/w)**2)*amp
def pop(s,fr=520,amp=.26):
    d=np.clip(t-s,0,None);return (t>=s)*np.sin(2*np.pi*(fr*d+fr*.9*(1-np.exp(-d*22))/22))*np.exp(-d*19)*amp
def bell(s,fr,amp=.16,dec=7):
    d=np.clip(t-s,0,None);return (t>=s)*(np.sin(2*np.pi*fr*d)+.4*np.sin(2*np.pi*fr*2.76*d)*np.exp(-d*9))*np.exp(-d*dec)*amp
def buzz(s):
    d=np.clip(t-s,0,None);return (t>=s)*(d<.26)*np.sign(np.sin(2*np.pi*150*d))*.1
def tick(s,hi,a):  # short metal click, two tones
    i=int(s*sr);L=int(.09*sr);d=np.arange(L)/sr;f=2900 if hi else 2150;y=(np.sin(2*np.pi*f*d)*np.exp(-d*120)+.6*np.sin(2*np.pi*f*1.52*d)*np.exp(-d*170)+.35*np.sin(2*np.pi*620*d)*np.exp(-d*70)+.7*q.normal(size=L)*np.exp(-d*420))*a;y=y[:max(0,N-i)];x[i:i+len(y)]+=y
for k,s in enumerate(B):
    quiet=29.35<s<30.72 or 32.65<s<34.2 or 35<s<36.06 or 40.89<s<43.13
    a=1.5 if 18.4<s<26.3 else 1.1 if s<30 else .35 if 53<=s<57.5 or 66.5<=s<68.2 else .7
    tick(s,k%2,a*(.35 if quiet else 1))
# cuts
cuts=[1.9,3.0,4.79,7.09,10.26,13.09,15.33,18.45,22.53,26.37,29.35,30.72,32.65,34.2,35.0,36.06,39.19,40.89,43.13,45.2,46.92,48.59,51.19,55.45,57.73,60.82,63.64,66.36,69.55,71.56,72.55]
for s in cuts:x+=whoosh(s,.08,.3)
low=(80,900)
def boing(s,f=170,a=.4,dec=5):
    d=np.clip(t-s,0,None);return (t>=s)*np.sin(2*np.pi*f*d+5*np.sin(2*np.pi*11*d)*np.exp(-d*6))*np.exp(-d*dec)*a
x+=hit(.22,110,13,.8,.6,*low)+boing(.24)+hit(72.97,110,13,.7,.5,*low)+boing(73.0,170,.3)
# winding ratchet
for a,b in((2.1,2.95),(74.2,75.2)):
    for s in np.arange(a,b,.075):x+=hit(s,900+400*(s-a),70,.16,.35,1500,9000)
x+=hit(3.75,420,26,.4,.5)+whoosh(3.55,.12,.4)+pop(5.67,560)+bell(5.95,1047,.14)+bell(6.06,1319,.14)+bell(6.17,1568,.14)
# hand whizzing round
f=420+900*(ss(7.6,8.3)-ss(8.6,9.2));p=2*np.pi*np.cumsum(f)/sr;x+=(NB[(400,5000)]*.35*(1+np.sin(2*np.pi*np.cumsum(5+8*(ss(7.6,8.1)-ss(8.5,9.2)))/sr))+np.sin(p)*.06)*sec(7.6,9.2,.12)
x+=hit(9.25,150,14,.6,.5)+boing(9.27,120,.3)
x+=boing(10.78,240,.5,3)+NB[(400,5000)]*sec(10.75,11.9,.3)*.35
for s in np.arange(10.8,12.1,.11):x+=pop(s,420+330*q.random(),.1)
x+=NB[(400,5000)]*.12*(1+np.sin(2*np.pi*4*t))*sec(13.1,15.2,.1)
for s,fr in((15.9,300),(17.0,340),(31.29,280),(51.64,380),(51.94,430),(52.24,480)):x+=hit(s,fr,22,.45,.55)+bell(s,fr*4,.09,10)
x+=pop(17.35,620)+pop(17.55,740)+pop(29.45,400)+buzz(30.0)+bell(31.95,1319,.14)+pop(32.8,500)+whoosh(32.85,.2,.35)
# playground swing squeak
for s in(35.2,41.2):
    d=np.clip(t-s,0,None);x+=(t>=s)*np.sin(2*np.pi*(700*d+60*np.sin(2*np.pi*1.2*d)))*np.exp(-((d-.3)/.16)**2)*.05
x+=bell(37.75,988,.1)+boing(42.3,140,.16)
for s in(45.2,45.6,46.0,46.4):x+=pop(s,640,.2)
for k,fr in enumerate((1047,1319,1568)):
    for s in(46.95,63.75):x+=bell(s+k*.11,fr,.16)
x+=NB[(400,5000)]*.1*sec(53.1,55.3,.2)+bell(55.2,1175,.16)+bell(56.65,1319,.16)
x+=pop(58.5,360)+hit(58.55,120,12,.5,.4,*low)+buzz(59.37)+buzz(59.7)+whoosh(60.42,.12,.8)
x+=hit(63.95,260,18,.5,.6)+whoosh(67.0,.25,.3)+whoosh(67.75,.25,.3)+pop(66.78,500)+pop(67.58,560)
f=np.where(t<68.2,300,300-140*ss(68.2,69.2));x+=hit(69.25,90,8,.5,.35,*low)+boing(69.7,110,.22)+pop(71.6,620)+bell(71.75,1568,.12)
# light plucked tune, out of the way in the listening moments
m=np.zeros(N);bt=60/112;ch=[(0,4,7),(-3,0,4),(-7,-3,0),(-5,-1,2)]
for i in range(int(D/(bt/2))):
    s=i*bt/2;c=ch[(i//16)%4];k=[0,2,1,2,0,2,1,2][i%8];fr=392*2**(c[k]/12);d=np.arange(int(.32*sr))/sr;j=int(s*sr);y=(np.sin(2*np.pi*fr*d)+.35*np.sin(4*np.pi*fr*d))*np.exp(-d*15)*.10
    if i%8==0:y+=np.sin(2*np.pi*fr/4*d)*np.exp(-d*7)*.22
    y=y[:max(0,N-j)];m[j:j+len(y)]+=y
x=x+m*(1-.9*(sec(9.2,10.2)+sec(18.45,26.4,.3)+sec(41.5,43.1,.3)+sec(68.3,71.5,.3)))
e=np.sqrt(np.maximum(sosfilt(butter(1,8,'low',fs=sr,output='sos'),v**2),0));duck=1-.5*np.clip(e/.09,0,1)
fx=x*duck*.5;y=v+fx;wavfile.write('raw_watch.wav',sr,(np.clip(y/max(1,abs(y).max()/.97),-1,1)*32767).astype(np.int16))
def lufs(a):
    o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i','raw_watch.wav','-af',a+'ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1])
g=0
for _ in range(4):g+=-14-lufs(f'volume={g}dB,alimiter=limit=0.79:level=false:attack=3:release=60,')
subprocess.run(f'ffmpeg -y -v error -i raw_watch.wav -af "volume={g}dB,alimiter=limit=0.79:level=false:attack=3:release=60" -ar 48000 -ac 2 watch_mix.wav',shell=True,check=True)
rms=lambda z,s,e:20*np.log10(np.sqrt(np.mean(z[int(s*sr):int(e*sr)]**2))+1e-6)
for s,e in((.1,1.4),(2,2.9),(8,9),(11.3,12.7),(18.9,20.3),(23.3,23.9),(27.5,29),(41,42.5),(53,55),(58.5,60.4),(68.5,69.1)):print(s,'voice',round(rms(v,s,e),1),'effects',round(rms(fx,s,e),1))
