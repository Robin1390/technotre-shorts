# Captions and sound for lift.py: frames in fr_lift/, voice v_lift.mp3, word times w_lift.json -> ../videos/lift-short.mp4 . "python3 finish_lift_full.py audio" makes only the sound
import json,sys,re,subprocess,numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
at=lambda i:json.load(open('w_lift.json'))[i][1]
WT=[x[1] for x in json.load(open('w_lift.json'))];at=lambda i:WT[i];NF=1012;D=NF/24;sr=48000;N=int(D*sr);t=np.arange(N)/sr;r=np.random.default_rng(2);n=r.normal(size=N)
def bp(a,b,x=n):return sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
B1,B2,B3,B4=bp(1200,9000),bp(150,1100),bp(200,2500),bp(60,240);S=lambda a,b:(lambda u:u*u*(3-2*u))(np.clip((t-a)/(b-a),0,1));sec=lambda a,b,f=.05:np.clip((t-a)/f,0,1)*np.clip((b-t)/f,0,1)
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','v_lift.mp3','-ac','1','-ar',str(sr),'-af','loudnorm=I=-16:TP=-2','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)[:N].astype(float);v=np.pad(v,(0,N-len(v)))
x=B4*.05
def ev(s,d):u=np.clip(t-s,0,None);return u,(t>=s)*np.exp(-u*d)
def clunk(s,a=1.,f=62):
    global x;u,e=ev(s,10);x+=a*(np.sin(2*np.pi*f*u)*e+.4*np.sin(2*np.pi*f*2.46*u)*e**1.6+B3*e**4*.8)
def metal(s,a=.3,f=1450):
    global x;u,e=ev(s,22);x+=a*((np.sin(2*np.pi*f*u)+.6*np.sin(2*np.pi*f*1.61*u)+.4*np.sin(2*np.pi*f*2.73*u))*e*.5+B1*e**3*.7)
def snap(s,a=1.):
    global x;u,e=ev(s,16);x+=a*B1*e*.9;u,e=ev(s,7);f=r.uniform(200,310);x+=a*(np.sin(2*np.pi*(f*u-60*u*u))*e*.22+np.sin(2*np.pi*f*2.76*u)*e*e*.12)
def whoosh(s,w=.14,a=.5):
    global x;x+=B2*np.exp(-((t-s)/w)**2)*a
def fall(a,b,g=.6):
    global x;x+=B2*S(a,a+(b-a)*.8)**2*(1-S(b-.02,b+.1))*g
def screech(a,b,g=1.):
    global x;m=S(a,a+.04)*(1-S(b-.06,b+.04));q=np.clip((t-a)/(b-a),0,1);f=2300-900*q+90*np.sin(2*np.pi*31*t);p=2*np.pi*np.cumsum(f)/sr;x+=g*m*(.11*np.sin(p)+.07*np.sin(1.503*p)+.05*np.sin(2.31*p)+B1*.33)*(1+.35*np.sin(2*np.pi*47*t))
def slide(a,b,g=.25):
    global x;x+=(B3*.5+B1*.15)*sec(a,b,.08)*g
def hum(a,b,f=50,g=.06):
    global x;x+=(np.sin(2*np.pi*f*t)+.6*np.sin(2*np.pi*2*f*t)+.3*np.sin(2*np.pi*4.02*f*t))*sec(a,b,.2)*g
whoosh(.15,.3,.35);clunk(at(3)+.12,.35,85);slide(at(4),at(7)+.05,.25);metal(at(7)+.1,.3);hum(at(10)-.1,at(15)+.5,55,.09)
snap(at(19)+.02,1.1);fall(at(19)+.05,at(20)-.05,.6)
for i in range(4):slide(at(21)-.1+.17*i,at(22)+.1+.17*i,.12);metal(at(22)+.1+.17*i,.28,1300+110*i)
whoosh(at(25)+.1,.3,.35);u,e=ev(at(26),2.4);x+=np.sin(2*np.pi*92*u+2*np.sin(2*np.pi*1.4*u))*e*.12
for i in range(4):snap(at(39)+.03+.02*i,.6)
fall(at(39)+.1,at(42)-.02,.7);whoosh(at(42),.08,.4);slide(at(43)-.1,at(45)+.3,.3);clunk(at(45)+.35,.7,75);metal(at(45)+.36,.25,1100)
b0=at(49)-.12;x+=B2*sec(b0,at(56)+.3,.06)*.42;metal(at(52)+.03,.4,1700);screech(at(52),at(56)+.35);clunk(at(56)+.36,1.1)
u,e=ev(at(57),1.6);x+=np.sin(2*np.pi*140*u)*e*.05
whoosh(at(64),.16,.5);clunk(at(66)+.3,.55,80);slide(at(68)-.1,at(70)+.1,.25);metal(at(70)+.15,.25,1500)
# governor: ticks get faster, then it locks
a0,l=at(69),at(77);s=a0
while s<l:
    w=3 if s<at(71) else 3+18*(s-at(71));metal(s,.05+.0035*min(w,30),2100);s+=max(.022,2*np.pi/w/8)
f=60+230*np.clip((t-at(71))/(l-at(71)),0,1)**1.3;p=2*np.pi*np.cumsum(f)/sr;x+=(np.sin(p)+.5*np.sin(2*p)+.25*np.sin(3.01*p))*sec(at(71),l,.03)*.10;clunk(l,1.2,70);metal(l,.7,900)
b0=at(78)-.05;x+=B2*sec(b0,at(85)+.2,.06)*.42;metal(at(80),.45,1200);clunk(at(81)+.1,.4,95);screech(at(81)+.12,at(85)+.25);clunk(at(85)+.26,1.1)
for i in range(4):snap(at(88)+.05+.02*i,.6)
fall(at(88)+.15,at(92),.75);screech(at(92),at(94)+.12,.8);clunk(at(94)+.13,1.2)
hum(at(96)-.05,at(102),60,.10);whoosh(at(96),.25,.3)
for k,fq in enumerate((523,659,784)):u,e=ev(at(100)+.05+.09*k,4);x+=np.sin(2*np.pi*fq*u)*e*.06
for i in range(4):snap(at(109)+.02+.02*i,.6)
fall(at(109)+.05,at(110)+.1,.7);whoosh(at(112),.35,.35);clunk(at(114)+.2,.3,85)
y=x.copy()
for d,a in((.043,.26),(.071,.22),(.113,.17),(.167,.12),(.241,.08)):k=int(d*sr);y[k:]+=x[:-k]*a
# low, calm pulse under everything
m=np.zeros(N);bt=60/100;ch=[(55,82.4,110),(49,73.4,98),(43.65,65.4,87.3),(49,73.4,98)]
for i in range(int(D/bt)+1):
    j=int(i*bt*sr);d=np.arange(int(.55*sr))/sr;c=ch[(i//8)%4];z=np.sin(2*np.pi*c[0]*d)*np.exp(-d*6)*.22+sum(np.sin(2*np.pi*q*2*d+k) for k,q in enumerate(c))*np.exp(-((d-.2)/.2)**2)*.022;z=z[:max(0,N-j)];m[j:j+len(z)]+=z
e=np.sqrt(np.maximum(sosfilt(butter(1,8,'low',fs=sr,output='sos'),v**2),0));duck=1-.55*np.clip(e/.09,0,1);y=np.tanh(y)*duck*.42;mix=v+y+m*(1-.4*np.clip(e/.09,0,1))*.8
wavfile.write('raw.wav',sr,(np.clip(mix/max(1,abs(mix).max()/.97),-1,1)*32767).astype(np.int16));g=0
for _ in range(4):o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i','raw.wav','-af',f'volume={g}dB,alimiter=limit=0.79:level=false:attack=3:release=60,ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;g+=-14-float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1])
subprocess.run(f'ffmpeg -y -v error -i raw.wav -af "volume={g}dB,alimiter=limit=0.79:level=false:attack=3:release=60" -ar 48000 -ac 2 t.wav',shell=True,check=True)
q=lambda z,a,b:round(20*np.log10(np.sqrt(np.mean(z[int(a*sr):int(b*sr)]**2))+1e-6),1)
for a,b in((.1,1.5),(5.9,7.2),(12.5,14),(18,20.4),(25.2,27),(28,29.8),(31,33.5),(38.5,39.4)):print(a,'voice',q(v,a,b),'effects',q(y,a,b))
if sys.argv[1:]==['audio']:sys.exit()
import cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=1080,1920;FT=lambda z:ImageFont.truetype('poppins.ttf',z);WH,GD=(255,255,255),(255,196,92)
CAP=[(0,4,'What if the','lift rope breaks?'),(4,10,'Tie a rope','on top'),(10,13,'Pull it','up'),(13,16,"There's",'your lift!'),(16,20,'The rope','snapped!'),(20,24,'So use','four ropes'),(24,28,'Any one','of them'),(28,34,'can hold the','whole lift alone'),(34,40,'What if','all four snap?'),(40,42,'It','falls!'),(42,49,'Put a brake','under the lift'),(49,53,'Steel wedges','slide up'),(53,57,'and grip','the rails'),(57,58,'','Stopped!'),(58,64,'But how does','the brake know?'),(64,67,'Add a','wheel'),(67,71,'with its','own rope'),(71,74,'Fall','too fast...'),(74,78,'and the wheel','locks'),(78,83,'The rope','pulls the brake'),(83,86,'and it','grips!'),(86,88,'Which','means...'),(88,91,'Cut','every rope'),(91,96,'and the lift','still stops!'),(96,102,"Now that's a",'real lift!'),(102,106,'But forget','the brake...'),(106,110,'and a rope','snaps?'),(110,112,'','No problem.'),(112,116,'First,','take a box...')]
CT=[(round(at(a)*24) if a else 0,round(at(b)*24) if b<116 else NF,p,q) for a,b,p,q in CAP]
memo={}
def text(a,l1,l2):
    k=(round(a,2),l1,l2)
    if k not in memo:
        im=Image.new('RGBA',(W,H),(0,0,0,0));sh=im.copy();L=[(l1,215,WH),(l2,322,GD)] if l1 else [(l2,268,GD)]
        for l,y0,c in L:
            z=88
            while ImageDraw.Draw(im).textlength(l,font=FT(z))>940:z-=2
            for m_,q,dy in((sh,(0,0,0,int(240*a)),4),(im,(*c,int(255*a)),0)):
                d=ImageDraw.Draw(m_);w=d.textlength(l,font=FT(z));d.text(((W-w)/2,y0+dy+(1-a)*14),l,font=FT(z),fill=q)
        b=sh.filter(ImageFilter.GaussianBlur(16));memo[k]=Image.alpha_composite(Image.alpha_composite(b,b),im)
    return memo[k]
p=subprocess.Popen('ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 24 -i - -i t.wav -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart ../videos/lift-short.mp4',shell=True,stdin=subprocess.PIPE)
sm=lambda a,b,x:(lambda u:u*u*(3-2*u))(min(1,max(0,(x-a)/(b-a))))
def zoom(f):  # slow push where the 3D camera stands still
    q=f/24
    if f<175:return 1+.05*max(0,min(1,(q-4.7)/2.55))
    if f<284:return 1+.03*sm(7.9,9,q)*(1-sm(9,10.6,q))
    if f<367:return 1+.07*max(0,min(1,(q-11.83)/2))
    if f>=946:return 1+.045*(1-min(1,(q-39.4)/(NF/24-.04-39.4)))
    return 1
for f in range(NF):
    im=cv2.cvtColor(cv2.imread(f'fr_lift/{f:04d}.png'),cv2.COLOR_BGR2RGB);z=zoom(f)*2;im=cv2.warpAffine(im,np.float32([[z,0,W/2-270*z],[0,z,H/2-480*z]]),(W,H),flags=cv2.INTER_LANCZOS4);im=Image.fromarray(cv2.addWeighted(im,1.45,cv2.GaussianBlur(im,(0,0),1.6),-.45,0)).convert('RGBA')
    for a,b,l1,l2 in CT:
        if a<=f<b:k=1 if a==0 else min(1,(f-a+1)/3);im=Image.alpha_composite(im,text(k*k*(3-2*k),l1,l2))
    p.stdin.write(np.asarray(im.convert('RGB')).tobytes())
p.stdin.close();p.wait()
