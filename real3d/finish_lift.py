# Captions and sound for lift_look.py -> lift_look_3s.mp4
import cv2,numpy as np,subprocess
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
W,H=1080,1920;F=ImageFont.truetype('poppins.ttf',84);CAP=[(.62,1.5,'The rope','snaps.'),(1.56,3.1,'The brake','grips the rail.')]
def text(a,l1,l2):
    im=Image.new('RGBA',(W,H),(0,0,0,0));sh=im.copy()
    for l,y,c in((l1,215,(255,255,255)),(l2,318,(255,196,92))):
        for m,q,dy in((sh,(0,0,0,int(235*a)),4),(im,(*c,int(255*a)),0)):
            d=ImageDraw.Draw(m);w=d.textlength(l,font=F);d.text(((W-w)/2,y+dy+(1-a)*14),l,font=F,fill=q)
    b=sh.filter(ImageFilter.GaussianBlur(16));return Image.alpha_composite(Image.alpha_composite(b,b),im)
p=subprocess.Popen('ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 24 -i - -c:v libx264 -crf 16 -pix_fmt yuv420p v.mp4',shell=True,stdin=subprocess.PIPE)
for f in range(72):
    x=cv2.cvtColor(cv2.imread(f'fr_lift/{f:04d}.png'),cv2.COLOR_BGR2RGB);x=cv2.resize(x,(W,H),interpolation=cv2.INTER_LANCZOS4);x=cv2.addWeighted(x,1.45,cv2.GaussianBlur(x,(0,0),1.6),-.45,0);im=Image.fromarray(x).convert('RGBA');t=f/24
    for a,b,l1,l2 in CAP:
        if a<=t<b:k=min(1,(t-a+.04)/.14);im=Image.alpha_composite(im,text(k*k*(3-2*k),l1,l2))
    p.stdin.write(np.asarray(im.convert('RGB')).tobytes())
p.stdin.close();p.wait()
sr=48000;N=3*sr;t=np.arange(N)/sr;r=np.random.default_rng(2);n=r.normal(size=N);bp=lambda a,b,x=n:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x);S=lambda a,b:np.clip((t-a)/(b-a),0,1)
def ev(s,d):u=np.clip(t-s,0,None);return u,(t>=s)*np.exp(-u*d)
x=.05*np.sin(2*np.pi*50*t)*(1-S(.6,.64))+.05*np.sin(2*np.pi*100.4*t)*(1-S(.6,.64))+bp(60,240)*.10
for i in range(4):
    u,e=ev(.62+.02*i,16);x+=bp(1200,9000)*e*.9;u,e=ev(.62+.02*i,7);f=(210+37*i);x+=np.sin(2*np.pi*(f*u-60*u*u))*e*.22+np.sin(2*np.pi*f*2.76*u)*e*e*.12
x+=bp(150,1100)*(S(.66,1.5)**2)*(1-S(1.9,2.02))*.75
g=S(1.5,1.54)*(1-S(1.9,1.98));f=2350-900*S(1.52,1.95)+90*np.sin(2*np.pi*31*t);ph=2*np.pi*np.cumsum(f)/sr;x+=g*(.16*np.sin(ph)+.1*np.sin(1.503*ph)+.07*np.sin(2.31*ph)+bp(1800,8000)*.45)*(1+.35*np.sin(2*np.pi*47*t))
for s,a in((1.5,.6),(1.96,1.3)):
    u,e=ev(s,9);x+=a*(np.sin(2*np.pi*58*u)*e+.4*np.sin(2*np.pi*143*u)*e**1.6+bp(200,2500)*e**4*.9)
u,e=ev(2.02,3.5);x+=(np.sin(2*np.pi*312*u)*(1+np.sin(2*np.pi*7*u))*.02)*e
y=x.copy()
for d,a in((.043,.3),(.071,.25),(.113,.2),(.167,.15),(.241,.1)):k=int(d*sr);y[k:]+=x[:-k]*a
y=np.tanh(y*1.1);y*=.52/abs(y).max();y[-2400:]*=np.linspace(1,0,2400);wavfile.write('t.wav',sr,(y*32767).astype(np.int16))
subprocess.run('ffmpeg -y -v error -i v.mp4 -i t.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart lift_look_3s.mp4',shell=True,check=True)
