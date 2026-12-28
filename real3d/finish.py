# Caption, soft film finish and ticking sound for the look test -> watch_look_3s.mp4
import cv2,numpy as np,subprocess
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy.io import wavfile
W,H=1080,1920;F=ImageFont.truetype('/tmp/pp/p.ttf',84)
def text(a):
    im=Image.new('RGBA',(W,H),(0,0,0,0));sh=Image.new('RGBA',(W,H),(0,0,0,0))
    for l,y,c in(('No battery.',215,(255,255,255)),('Just one spring.',318,(255,196,92))):
        for m,q,dy in((sh,(0,0,0,int(210*a)),4),(im,(*c,int(255*a)),0)):
            d=ImageDraw.Draw(m);w=d.textlength(l,font=F);d.text(((W-w)/2,y+dy+(1-a)*18),l,font=F,fill=q)
    return Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)),im)
p=subprocess.Popen('ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 24 -i - -c:v libx264 -crf 16 -pix_fmt yuv420p v.mp4',shell=True,stdin=subprocess.PIPE)
for f in range(72):
    x=cv2.cvtColor(cv2.imread(f'fr/{f:04d}.png'),cv2.COLOR_BGR2RGB);x=cv2.resize(x,(W,H),interpolation=cv2.INTER_LANCZOS4);b=cv2.GaussianBlur(x,(0,0),1.4);x=cv2.addWeighted(x,1.45,b,-.45,0)
    a=min(1,max(0,(f/24-1.35)/.35));im=Image.fromarray(x).convert('RGBA')
    if a>0:im=Image.alpha_composite(im,text(a*a*(3-2*a)))
    p.stdin.write(np.asarray(im.convert('RGB')).tobytes())
p.stdin.close();p.wait()
sr=48000;y=np.zeros(3*sr);r=np.random.default_rng(3)
for i in range(1,16):  # same beats as the lever in the scene
    t=(i-.35)/5
    for dt,g,k in((0,1,1),(.011,.55,1.18),(.02,.35,.85)):
        j=int((t+dt)*sr);d=np.arange(int(.12*sr))/sr;fr=(3300 if i%2 else 2750)*k;z=(np.sin(6.283*fr*d)*np.exp(-d*190)+.5*np.sin(6.283*fr*1.71*d)*np.exp(-d*260)+.3*np.sin(6.283*880*d)*np.exp(-d*75)+.6*r.normal(size=len(d))*np.exp(-d*600))*g;z=z[:max(0,len(y)-j)];y[j:j+len(z)]+=z
e=y.copy()
for dl,g in((.031,.22),(.047,.16),(.071,.1)):n=int(dl*sr);e[n:]+=y[:-n]*g
e*=.5/abs(e).max();e[-600:]*=np.linspace(1,0,600);wavfile.write('t.wav',sr,(e*32767).astype(np.int16))
subprocess.run('ffmpeg -y -v error -i v.mp4 -i t.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart watch_look_3s.mp4',shell=True,check=True)
