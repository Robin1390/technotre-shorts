# Sound for cooker_nuclear.js -> cn_mix.wav
import re
S0=open('sfx_wire.py').read()
head=S0[:S0.index('# train: rolling hum')].replace("W=json.load(open('w_rocket2.json'))","W=json.load(open('w_cn.json'))['w']").replace("1011/24","1374/24").replace("v_wire.wav","v_cn.wav")
tail=S0[S0.index('# light plucked tune'):].replace('wire_mix.wav','cn_mix.wav').replace('24.2<s<27.6 or 6.0<s<6.9','2.4<s<4.0 or 8<s<9.9 or 26.4<s<27.8 or s>47.5').replace('60/112','60/122')
tail=re.sub(r"for a,b in\(\(.*?\)\):","for a,b in((.05,2.4),(2.5,5),(5.5,8),(10.5,12.5),(13,16),(16.5,21.5),(22,25.5),(25.8,28),(28,31),(31,36.6),(36.8,40.9),(41,43.8),(43.9,47.6),(47.7,51.4)):",tail)
exec(head)
def zap(s0,d,g):
    global x;k=(r.random(N)>.98)*r.normal(size=N);x+=sosfilt(butter(2,[1800,11000],'band',fs=sr,output='sos'),k)*S(s0,s0+.02)*(1-S(s0+d-.05,s0+d))*g;x+=.06*g*np.sign(np.sin(2*np.pi*100*t))*S(s0,s0+.03)*(1-S(s0+d-.08,s0+d))
def sweep(a,b,f0,f1,g):
    global x;f=np.interp(t,[a,b],[f0,f1]);x+=np.sin(2*np.pi*np.cumsum(f)/sr)*S(a,a+.08)*(1-S(b-.1,b))*g
def hiss(a,b,g,f=.06):
    global x;x+=C*S(a,a+f)*(1-S(b-f*2,b))*g+A*S(a,a+f)*(1-S(b-f*2,b))*g*.4
def crowd(a,b,g):
    global x;x+=bp(350,1400)*S(a,a+.2)*(1-S(b-.08,b))*g*(1+.3*np.sin(2*np.pi*.9*t))
hum=lambda a,b,g:(.6*np.sin(2*np.pi*100*t)+.3*np.sin(2*np.pi*200*t)+.15*np.sin(2*np.pi*300*t))*S(a,a+.3)*(1-S(b-.3,b))*g
L0=at(14)+.18;LD=at(25)-.28;BON=at(52)+.03;PR=at(145)+.28;g0=at(69)-.05
x+=LO*.05
# blast, lid in the ceiling, falling plaster
boom(.05,1.9);clank(.06,1.1,380);hiss(.05,1.0,.5,.01);clank(.22,1.5,210);thud(.22,1.2,60);boom(.23,.9);whoosh(.12,.1,1.0);letters(.17,8)
for i in range(16):thud(.75+.06*i+.03*(i%3),.16,190+20*(i%5))
crowd(.0,L0,.07);crowd(3.0,L0,.16);letters(at(11)-.05,11);whoosh(2.9,.3,.5)
# power cut
clank(L0,.7,300);thud(L0,1.0,60);sweep(L0,L0+.9,380,45,.16);letters(L0+.05,10)
x+=S(L0+.5,L0+1)*(1-S(BON-.4,BON))*.018*np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*3.1*t)>.2)
whoosh(6.1,.25,.4);letters(at(16),9);creak(6.4,.7,140,.3)
whoosh(7.7,.25,.4);whoosh(LD+.1,.2,.8);clank(LD+.34,1.2,520);clank(LD+.45,.5,760);whoosh(LD+.5,.15,.5);clank(LD+.64,.8,900)
hiss(10.7,23.0,.10,.1);whoosh(10.6,.18,.7);clank(10.85,.9,330);thud(10.85,.7,90)
for s0 in np.cumsum(np.interp(np.arange(150),[0,10,150],[.24,.085,.085]))+11.15:
    if s0<23.0:whoosh(s0,.05,.16)
letters(at(34)-.05,12)
clank(13.5,.5,1250);letters(at(37),7);ding(at(39),.09,330);ding(at(39)+.18,.09,262)
mg=at(45)-.16;whoosh(mg+.1,.2,.7);clank(mg+.26,1.0,410);letters(mg+.1,6)
for i in(0,1):whoosh(at(47)-.05+i*.2+.15,.2,.7);clank(at(47)-.05+i*.2+.3,.8,620+90*i)
letters(at(49),4);zap(at(49)+.05,.4,.5)
zap(BON,.35,.9);ding(BON+.05,.25,1046);ding(BON+.17,.22,1568);letters(BON,9);x+=hum(BON,23.0,.05)
zap(at(55)-.1,.55,.5);sweep(at(57)+.25,at(57)+.75,300,60,.10);letters(at(55),5)
for i in range(7):whoosh(at(58)+.15+i*.13,.12,.4);thud(at(58)+.38+i*.13,.3,150)
letters(at(60),13)
for i in range(9):clank(21.6+.16*i,.18,1500+70*(i%4))
# the cooker grows through the roof
whoosh(23.1,.3,.9);x+=LO*S(23.3,24)*(1-S(25.2,26))*.7;creak(g0-.35,.5,60,.5);boom(g0,1.9);thud(g0,1.2,50);clank(g0+.2,1.1,150);clank(g0+.5,.8,210);sweep(g0-.05,g0+1.1,70,190,.18);letters(at(69),19)
for i in range(18):thud(g0+.6+.06*i,.22,120+14*(i%5))
hiss(g0+.3,34.2,.09,.3);x+=B*S(25.1,25.6)*(1-S(33.8,34.2))*.10
sweep(25.1,28.8,52,62,.16);x+=LO*S(25.1,25.6)*(1-S(28.5,29.2))*.6
for s0 in np.arange(25.7,28.6,.075):thud(s0,.16,210+60*(int(s0*100)%4))
for s0 in np.arange(at(76)-.1,at(78)+.15,.06):ding(s0,.035,1200+200*(s0-at(76)))
ding(at(78)+.2,.2,1480)
whoosh(28.6,.35,.9);ding(at(89),.22,1900);ding(at(89)+.1,.18,2500);letters(at(90),7);ding(at(91),.16,990);ding(at(93),.18,1320);clank(at(94),.8,160);thud(at(94),.9,60)
# reactor
whoosh(34.35,.35,1.0);x+=hum(34.4,at(135),.045)
p1=at(105)-.05
x+=LO*S(p1+.4,p1+.9)*(1-S(at(135)-.3,at(135)))*.28
hiss(at(123),at(134)+.3,.10,.3);whoosh(at(129),.3,.5)
V=I((0,0),(at(132)-.25,0),(at(132)+.9,1),(at(134)+.35,1),(at(135)+.25,0),(D,0));p=np.cumsum(90+420*V)/sr;x+=(np.sin(2*np.pi*p)*.06+np.sin(2*np.pi*p*2.01)*.03)*V+A*V*.06
# city
C3=at(146)-.12;whoosh(C3,.4,1.2);boom(C3+.05,1.2);hiss(C3,at(152)-.1,.05,.3);x+=hum(C3,at(152)-.1,.05)
for s0 in np.arange(at(146),at(148)+.1,.055):ding(s0,.035,1000+500*(s0-at(146)))
ding(at(148)+.15,.22,1568);thud(at(148)+.15,.8,60)
for i in range(13):clank(at(149)+.085*i,.35,500+45*i);ding(at(149)+.085*i,.05,523*2**([0,2,4,7,9][i%5]/12+i//5))
# the match again, the whistle jams
C4=at(152)-.1;whoosh(C4,.3,.9);zap(C4+.12,.2,.4);ding(C4+.2,.15,1046);crowd(C4+.15,57.04,.17);letters(at(154)-.15,11);crowd(at(154),55.4,.12)
whoosh(55.0,.3,.5);hiss(55.2,56.5,.10,.1);sweep(55.4,57.2,240,980,.09);letters(at(160),11)
for s0 in np.arange(55.5,57.2,.07):clank(s0,.10+.35*max(0,(s0-55.5)/1.7),760+40*((int(s0*100))%5))
x*=I((0,1.1),(.5,1.1),(1.0,.7),(5.4,.7),(5.6,1),(D,.95))
# ---- now the film: the same pieces as SEG in cooker_nuclear.js, plus sounds for the new opening and ending
f2=lambda n:int(n/24*sr);X0=x;V0=v;D=1237/24;N=int(D*sr);t=np.arange(N)/sr;n=r.normal(size=N)
bp=lambda a,b,x=n:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x);A,B,C=bp(300,1800),bp(2500,9000),bp(40,220);LO,MD,HI=[bp(a,b) for a,b in((40,200),(300,1800),(3000,11000))]
S=lambda a,b:(lambda u:u*u*(3-2*u))(np.clip((t-a)/(b-a),0,1));x=np.zeros(N);v=np.zeros(N);fd=int(.015*sr);rmp=np.linspace(0,1,fd)
for to,fr,ln in((60,0,820),(880,989,102),(982,1208,161)):
    q=X0[f2(fr):f2(fr+ln)].copy();q[:fd]*=rmp;q[-fd:]*=rmp[::-1];x[f2(to):f2(to)+len(q)]+=q[:N-f2(to)]
def say(src,a,b,to,f=.008):
    q=src[int(a*sr):int(b*sr)].copy();k=int(f*sr);q[:k]*=np.linspace(0,1,k);q[-k:]*=np.linspace(1,0,k);j=int(to*sr);q=q[:N-j];v[j:j+len(q)]+=q
say(V0,0,34.12,2.5);say(V0,41.20,45.55,880/24+41.20-989/24);say(V0,50.265,57.06,982/24+50.265-1208/24)
rd=lambda f,a,b,sp:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',f'loudnorm=I=-16:TP=-2,aresample={sr},atrim={a}:{b},asetpts=PTS-STARTPTS,atempo={sp}','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
o1=rd('v_cnx.mp3',.05,2.75,1.1);o2=rd('v_cnx.mp3',3.24,7.6,1.06);E0=1143/24;say(o1,0,len(o1)/sr,.01);say(o2,0,len(o2)/sr,E0)
boom(.0,1.5);whoosh(.35,.4,1.0);hiss(.0,2.5,.07,.05);x+=hum(0,2.45,.06)
for i in range(12):clank(.15+.075*i,.35,500+45*i);ding(.15+.075*i,.06,523*2**([0,2,4,7,9][i%5]/12+i//5))
whoosh(2.42,.12,.9)
R0=880/24;whoosh(R0,.3,1.1);boom(R0,.9);letters(R0+.03,7);x+=hum(R0,R0+4.2,.045)
clank(E0,.8,300);thud(E0,1.1,60);sweep(E0,E0+.8,380,45,.16);letters(E0+.03,14);letters(E0+1.1,15);ding(E0+2.65,.16,1318);ding(E0+2.75,.12,1760)
for s0 in np.arange(E0+.1,D-.05,.11):clank(s0,.10+.16*(s0-E0)/3.9,760+40*(int(s0*100)%5))
hiss(E0+.4,D-.02,.05,.3);sweep(E0+1.2,D-.02,200,620,.05)
exec(tail)
