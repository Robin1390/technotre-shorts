# Sound for tapri.js -> tapri_mix.wav: boiling kettle, steam, paper flutter, taps, river birds, light plucked tune
import re
S0=open('sfx_wire.py').read()
head=S0[:S0.index('# train: rolling hum')].replace("W=json.load(open('w_rocket2.json'))","W=json.load(open('w_tapri.json'))['w']").replace("1011/24","294/24").replace("v_wire.wav","v_tapri.wav")
tail=S0[S0.index('# light plucked tune'):].replace('wire_mix.wav','tapri_mix.wav').replace('24.2<s<27.6 or 6.0<s<6.9','6.5<s<7.2 or 10.4<s<11.1').replace('60/112','60/104')
tail=re.sub(r"for a,b in\(\(.*?\)\):","for a,b in((.05,1.8),(2.4,4),(4.3,5.3),(5.5,6.7),(7.2,8.8),(9.2,10.3),(11.1,12)):",tail)
exec(head)
def hiss(a,b,g,f=.1):
    global x;x+=(C*0+bp(2500,9000)*.7+bp(700,2600)*.5)*S(a,a+f)*(1-S(b-f,b))*g
def chirp(s0,g,f0=3400):
    global x
    for k in range(3):
        u,e=ev(s0+k*.11,34);x+=np.sin(2*np.pi*(f0*u+2600*np.minimum(u,.05)**1.5*6))*e*g*(u<.09)
# place: river wash, birds, bubbling, rattling lid
x+=bp(200,900)*.018*(1+.5*np.sin(2*np.pi*.35*t))
for s0,f in((.55,3500),(1.35,3900),(4.62,3600),(6.05,3200),(8.95,3800),(10.45,3500)):chirp(s0,.05,f)
for s0 in np.cumsum(r.uniform(.03,.085,260)):
    if s0<12.1:
        u,e=ev(s0,60);x+=np.sin(2*np.pi*(260+380*r.random())*u*(1+3*np.minimum(u,.05)))*e*.05
for s0 in np.arange(.05,12.2,.209):clank(s0,.07+.05*((int(s0*5))%2),1500)
hiss(0,12.25,.06,.05);hiss(0,.7,.07,.04)
# phirki: into the steam, planted, paper flutter
whoosh(.5,.4,.35);whoosh(2.5,.35,.3);thud(4.02,1.0,150);clank(4.02,.5,420);clank(4.05,.25,900)
ph=0;s0=2.95
while s0<12.2:
    rate=np.interp(s0,[2.95,4.4,8.5,9.1],[1.2,9.4,9.4,7]);whoosh(s0,.02,.20 if s0<5.6 else .10);s0+=1/rate
ding(4.32,.10,880);ding(4.42,.10,1175)
# finger on the glass
for s0 in(5.96+.10,6.34+.10,6.73+.10):ding(s0,.20,2350);ding(s0,.09,3700);clank(s0,.12,2600)
ding(6.95,.10,330);ding(7.08,.10,262)
# magnet clicks on, coils slide in
TM=at(21)+.34;TC=at(27)-.25;ON=at(29)+.02
whoosh(TM-.35,.25,.5);clank(TM,.9,620);clank(TM+.02,.6,1100);thud(TM,.5,180)
x+=A*S(at(22)+.3,at(22)+.5)*(1-S(TC-.05,TC))*.10;whoosh(TC-.15,.2,.5);thud(TC,1.0,110);clank(TC,.6,360)
V=np.clip((t-TM)/1.2,0,1);p=np.cumsum(55+70*V)/sr;x+=np.sin(2*np.pi*p)*V*.03
k=(r.random(N)>.97)*r.normal(size=N);x+=sosfilt(butter(2,[2000,11000],'band',fs=sr,output='sos'),k)*S(ON-.02,ON)*(1-S(ON+.18,ON+.26))*.7
for i,f in enumerate((784,988,1175,1568)):ding(ON+.10+.07*i,.20,f)
x+=S(ON,ON+.1)*.02*np.sin(2*np.pi*100*t)
x*=1.7
exec(tail)
