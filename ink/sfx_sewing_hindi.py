# Sound for sewing_hindi.js -> sew_mix.wav
import re
S0=open('sfx_wire.py').read()
head=S0[:S0.index('# train: rolling hum')].replace("w_rocket2.json","w_sewhi.json").replace("1011/24","1404/24").replace("v_wire.wav","v_sewhi.wav")
tail=S0[S0.index('# light plucked tune'):].replace('wire_mix.wav','sew_mix.wav').replace('24.2<s<27.6 or 6.0<s<6.9','7.0<s<7.9 or 34.3<s<35.2 or 55.3<s<57.0')
tail=re.sub(r"for a,b in\(\(.*?\)\):","for a,b in((.3,3.5),(6,10),(11,16),(17,19),(21,24),(25,30),(33,35.5),(37,39),(41,44),(47,50),(50.5,54),(55,58)):",tail)
exec(head)
def needle(s,g=1):   # needle through cloth
    global x;x+=(B*.5+A*.5)*ev(s,45)[1]*.55*g;clank(s,.26*g,210)
def tick(s,g=.2,f=1250):clank(s,g,f)
x+=LO*.10+MD*.012    # quiet room
whoosh(.35,.4,.35);tick(.93,.5,1500);ding(.95,.07,1480)
whoosh(1.5,.25,.2);tick(1.95,.25,1900);whoosh(2.3,.2,.3);thud(2.43,.3,120)
for s0 in(2.72,3.52,4.33):needle(s0);tick(s0+.38,.15,620)
letters(at(13)-.1,12)
ding(6.5,.14,392);letters(at(19)-.05,9)
creak(7.8,1.2,150,.10);needle(8.35,.6);ding(at(25),.08,620)
whoosh(10.8,.25,.35);creak(11.05,1.55,320,.16);tick(12.62,.5,1500);ding(12.66,.13,1180)
needle(13.12);u=np.clip(t-14.4,0,1.6);x+=np.sin(2*np.pi*np.cumsum(260+180*u)/sr)*S(14.4,14.7)*(1-S(15.7,16.0))*.06;ding(16.36,.12,880)
whoosh(17.25,.25,.35);creak(17.55,1.15,240,.20);u=np.clip(t-18.5,0,.3);x+=np.sin(2*np.pi*np.cumsum(700+2200*u)/sr)*S(18.5,18.53)*(1-S(18.72,18.8))*.13
whoosh(20.4,.45,.35);clank(21.8,.6,980);ding(21.82,.10,1320);letters(at(70)-.08,6)
whoosh(24.0,.25,.45);whoosh(24.45,.2,.3);clank(24.78,.8,620);clank(24.9,.4,900);letters(at(73)-.05,4);needle(25.05,.7)
tick(25.75,.45,1500);creak(26.1,2.4,110,.16);tick(28.65,.35,1100);ding(at(91),.14,990)
for i in range(4):whoosh(29.5+.95*i*.9,.22,.14)
whoosh(32.5,.4,.45);clank(33.05,.7,760);letters(at(99)-.05,5);whoosh(33.5,.2,.35);creak(33.85,.75,260,.22)
boom(34.68,.45);clank(34.68,1.0,1100);letters(34.65,6);ding(35.5,.12,1180);whoosh(36.15,.2,.35)
for s0 in(37.12,37.77,38.42):needle(s0);tick(s0+.12,.22);tick(s0+.33,.15,620)
whoosh(39.5,.25,.35);whoosh(40.2,.35,.4);clank(40.85,.8,540);letters(at(122)-.05,5);needle(41.1,.8)
for a0 in(42.1,43.62):
    creak(a0,.5,140,.25)
    for i in range(5):tick(a0+.08*i,.16,800+60*i)
needle(42.9,.8)
for s0 in(44.45,45.25,45.95):needle(s0,.8)
whoosh(46.55,.25,.35);whoosh(47.0,.35,.55);clank(47.3,1.0,330);thud(47.3,.7,62);letters(at(140)-.05,5)
whoosh(47.7,.25,.4);clank(47.85,.6,520);clank(48.05,.7,300);creak(47.95,.5,210,.25);letters(at(142)-.05,4)
whoosh(49.1,.35,.45);clank(49.5,.8,240);thud(49.5,.6,66);letters(at(147)-.05,5);thud(50.33,.8,75)
# running machine: one beat a turn, from the real shaft turns
K=[(50.25,15.0),(50.9,15.6),(54.5,21.6),(55.6,22.9),(56.2,23.0)];tr=np.interp(t,[a for a,_ in K],[b for _,b in K]);run=S(50.3,50.9)*(1-S(55.3,56.0))
for n0 in range(15,23):
    for ph,f,g in((.45,210,1),(.57,1250,.4),(.9,620,.35)):
        s0=float(np.interp(n0+ph,[b for _,b in K],[a for a,_ in K]))
        if s0<55.9:(needle(s0,.75) if ph==.45 else tick(s0,.2*g,f))
x+=run*(MD*.10*(1+.5*np.sin(2*np.pi*tr))+.035*np.sin(2*np.pi*92*t)*(1+.4*np.sin(2*np.pi*tr)))
whoosh(52.2,.35,.5);clank(52.72,.9,170);thud(52.72,.6,70);letters(at(155)-.1,12);whoosh(54.9,.3,.4)
u=np.clip(t-55.2,0,1);x+=np.sin(2*np.pi*np.cumsum(520-240*u)/sr)*S(55.2,55.3)*(1-S(56.1,56.25))*.06;ding(56.1,.13,392)
for s0 in(56.5,56.65,56.8):whoosh(s0,.18,.35);tick(s0,.25,900)
whoosh(57.25,.2,.3);tick(57.36,.3,1500);whoosh(58.2,.35,.3)
exec(tail)
