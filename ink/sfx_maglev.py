# Sound for maglev.js -> mag_mix.wav
import re
S0=open('sfx_wire.py').read()
head=S0[:S0.index('# train: rolling hum')].replace("W=json.load(open('w_rocket2.json'))","W=json.load(open('w_mag.json'))['w']").replace("1011/24","1320/24").replace("v_wire.wav","v_maglev.wav")
tail=S0[S0.index('# light plucked tune'):].replace('wire_mix.wav','mag_mix.wav').replace('24.2<s<27.6 or 6.0<s<6.9','3.3<s<4.1 or 25.3<s<26.2 or 37.4<s<38.4').replace('60/112','60/124')
tail=re.sub(r"for a,b in\(\(.*?\)\):","for a,b in((.1,3),(3.3,5),(8,10),(14.6,18),(19,22),(24.5,26.5),(27,30),(33,37),(37.6,41),(42,45),(46,48),(49,52),(52,54.9)):",tail)
exec(head)
def zap(s0,d,g):
    global x;k=(r.random(N)>.98)*r.normal(size=N);x+=sosfilt(butter(2,[1800,11000],'band',fs=sr,output='sos'),k)*S(s0,s0+.02)*(1-S(s0+d-.05,s0+d))*g;x+=.06*g*np.sign(np.sin(2*np.pi*100*t))*S(s0,s0+.03)*(1-S(s0+d-.08,s0+d))
def sweep(a,b,f0,f1,g):
    global x;f=np.interp(t,[a,b],[f0,f1]);x+=np.sin(2*np.pi*np.cumsum(f)/sr)*S(a,a+.08)*(1-S(b-.1,b))*g
x+=LO*.08
whoosh(.16,.14,.9);clank(.34,1.3,900);clank(.35,.9,1700);thud(.34,.9,80);ding(.36,.16,1500)
whoosh(1.9,.3,.5);whoosh(2.4,.2,.35);u=np.clip(t-2.7,0,.72);x+=np.sin(2*np.pi*np.cumsum(90+260*(u/.72)**2)/sr)*S(2.7,3.3)*(1-S(3.40,3.44))*(.6+.4*np.sin(2*np.pi*30*t))*.20
boom(3.44,1.3);clank(3.44,.9,520);whoosh(3.6,.3,1.0);letters(3.45,8);letters(at(12)-.05,10)
sweep(4.4,7.4,150,165,.03);whoosh(5.75,.2,.45);clank(6.18,.8,620);thud(6.18,.5,110);letters(7.1,3)
sweep(8.15,8.85,700,240,.10);whoosh(8.7,.35,.7);letters(at(25),10);clank(9.15,1.2,330);clank(9.28,.7,540);thud(9.15,.9,70)
for s0 in(10.35,10.52):whoosh(s0-.15,.15,.6);clank(s0,.9,260);thud(s0,.8,75)
letters(at(30)-.05,6)
for i in range(5):clank(at(35)-.2+.07*i,.45,980+60*i)
whoosh(11.8,.25,.6);thud(12.15,.4,140);ding(12.18,.10,660)
for i,s0 in enumerate((12.98,13.48,13.98)):ding(s0,.10*.75**i,740);whoosh(s0,.15,.25)
whoosh(14.55,.25,1.1);ding(14.56,.10,980)
for i in range(8):clank(16.72+.045*i,.45,700+50*i)
letters(at(51)-.05,4);zap(at(54)-.05,.7,1.0);letters(at(54)-.03,6);x+=S(18.0,18.2)*(1-S(23.9,24.2))*(.025*np.sign(np.sin(2*np.pi*100*t))+.03*np.sin(2*np.pi*200*t))
whoosh(19.05,.3,.8);sweep(18.95,21.5,140,620,.06)
for s0 in(19.3,19.8,20.2,20.55,20.85,21.1,21.35):zap(s0,.10,.55)
whoosh(22.0,.3,.9);sweep(21.9,22.65,700,260,.06)
for k0,f in((66,300),(68,420)):
    s0=at(k0)+.02;whoosh(s0+.12,.25,.8);clank(s0,.9,f);letters(s0-.05,8)
clank(at(66)+1.25,.5,210);clank(at(68)+1.0,.5,300)
letters(at(71)-.05,9);creak(24.3,1.2,70,.45);x+=MD*.10*S(24.25,24.5)*(1-S(25.5,25.6))
boom(25.55,1.7);clank(25.55,1.3,150);clank(25.62,.8,260);whoosh(25.8,.4,.9)
whoosh(26.6,.2,.5);clank(26.85,.6,480);x+=B*.11*S(27.2,27.6)*(1-S(31.8,32.4))+HI*.03*S(27.2,27.6)*(1-S(31.8,32.4))
for i,s0 in enumerate(np.arange(27.68,29.4,.072)):ding(s0,.035,1900-30*i)
ding(29.45,.2,1320);clank(29.45,.4,1900)
sweep(30.1,32.6,55,110,.16);x+=S(30.2,30.8)*(1-S(32.5,33))*.05*np.sin(2*np.pi*220*t)*(1+np.sin(2*np.pi*1.8*t))
whoosh(33.0,.3,.5)
for s0 in(33.6,34.5,35.4,36.3,37.0):ding(s0,.09,620)
whoosh(35.0,.15,.35);ding(35.08,.12,1180);whoosh(36.5,.3,.4)
PR=at(107)+.05;clank(PR,1.2,420);thud(PR,1.0,95);ding(PR+.03,.28,880);ding(PR+.14,.28,1320);ding(PR+.26,.22,1760)
GO=at(108)+.15;boom(GO,1.0);whoosh(GO+.3,.5,1.0);creak(GO,.7,90,.3)
V=I((GO,0),(GO+.35,.06),(39.68,.1),(41.58,.24),(42.22,.32),(45.41,.5),(46.37,.8),(46.77,1),(D,1));p=np.cumsum(70+430*V)/sr
x+=(V>0)*(np.sin(2*np.pi*p)*.05+np.sin(2*np.pi*p*2.01)*.025)*np.minimum(1,V*4)+A*V*.20+B*V*.08+LO*V*.5
roll=S(GO+.2,40)*(1-S(42.7,43.2))
x+=roll*LO*.5
for s0 in np.cumsum(np.interp(np.arange(60),[0,40],[.34,.07]))+GO+.3:
    if s0<42.9:thud(s0,.28,95)
sweep(42.7,43.7,180,520,.10);ding(at(126),.15,990);clank(43.3,.5,700);whoosh(43.0,.3,.5)
whoosh(45.5,.3,.7);whoosh(46.5,.4,1.2);boom(46.8,1.2);ding(46.8,.15,1480)
for s0 in np.arange(46.9,54.8,.42):whoosh(s0,.09,.32)
whoosh(49.1,.25,.4)
for s0 in np.arange(49.25,51.6,.09):ding(s0,.03,1500+300*(s0-49.25))
ding(51.65,.22,1320);whoosh(52.9,.3,.7);thud(53.2,.5,120);ding(at(154),.12,660);whoosh(54.7,.3,1.0)
x*=I((0,1),(8,1),(8.3,.8),(10,.8),(10.5,1),(24,1),(24.3,.55),(26,.55),(26.5,1),(45.5,1),(46.2,.55),(D,.55))  # keep the voice clear
exec(tail)
