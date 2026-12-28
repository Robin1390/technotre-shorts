# Lift Short (42 s): times come from w_lift.json (word times), t = voice time. python3 lift.py still 0 24 | OUT=fr_lift python3 lift.py vid 0 1012
from kit import *
import json
NF=1012;WD_=json.load(open('w_lift.json'));at=lambda i:WD_[i][1]
steel=mat('steel',(.6,.62,.65),.24,bump=('brush',1.2,.12));rail=mat('rail',(.72,.74,.77),.16,bump=('brush',1.6,.1));paint=mat('paint',(.05,.075,.11),.38,.3,bump=('noise',22,.06),Coat_Weight=.3);yel=mat('yel',(.85,.36,.015),.34,.05,bump=('noise',18,.05),Coat_Weight=.5);dark=mat('dark',(.03,.032,.038),.45,.4);zinc=mat('zinc',(.55,.56,.58),.35);brass=mat('brass',(.86,.56,.22),.25);wedge=mat('wed',(.78,.8,.83),.2)
conc=mat('conc',(.17,.165,.16),.85,0,bump=('noise',1.3,.5),vary=.35);beam=mat('beam',(.11,.107,.105),.8,0,bump=('noise',2.5,.5),vary=.3);wood=mat('wood',(.23,.1,.04),.38,0,bump=('brush',.35,.12),vary=.35,Coat_Weight=.4);floor=mat('floor',(.045,.047,.052),.3,0,Coat_Weight=.5);mirror=mat('mir',(.2,.21,.23),.36,bump=('brush',1,.1));rope=mat('rope',(.42,.41,.4),.38,.9,bump=('twist',9,.9))
warm=glow('warm',(1,.8,.56),9);cool=glow('cool',(.6,.8,1),11);red=glow('red',(1,.12,.05),6);spark=glow('spark',(1,.36,.07),34)
# ---- shaft
box(12,.5,80,conc,(0,3.3,-8),bev=0);box(.5,12,80,conc,(-4.6,0,-8),bev=0);box(.5,12,80,conc,(4.6,0,-8),bev=0)
for i in range(-6,5):
    z=i*7+2.4;box(9.2,.9,.8,beam,(0,2.9,z),bev=.05);box(.6,7,.8,beam,(-4.3,0,z),bev=.05);box(.6,7,.8,beam,(4.3,0,z),bev=.05)
    box(.16,.12,1.7,cool,(-3.55,2.95,z-3.3),bev=.04);box(.3,.1,1.95,dark,(-3.55,3.02,z-3.3),bev=.03)
for x in(3.2,3.42,3.62):wire([[(x,2.95,-48),(x,2.95,32)]],.055,dark)
RX=2.72
for s in(-1,1):
    box(.62,.17,80,rail,(s*(RX+.31),0,-8),bev=.03);box(.16,.95,80,rail,(s*(RX+.66),0,-8),bev=.03)
    for i in range(-22,16):
        z=i*2.1+.6;box(.95,.22,.34,zinc,(s*(RX+1.2),0,z),bev=.03);box(.12,1.25,.5,zinc,(s*(RX+.8),0,z),bev=.03)
        for y in(-.42,.42):bolt(zinc,(s*(RX+.56),y*1.02,z),r=.07,rot=(0,-s*pi/2,0))
    for i in range(-7,5):box(.05,1.0,.9,dark,(s*(RX+.55),0,i*5.2-1.3),bev=.01)
# ---- car, origin at its middle
CAR=empty('car')
box(4.5,3.6,.26,paint,(0,.35,-2.6),CAR);box(4.2,3.4,.06,floor,(0,.35,-2.44),CAR,.01);box(4.5,3.6,.22,paint,(0,.35,2.6),CAR)
box(4.3,.12,5,wood,(0,2.05,0),CAR,.02);box(2.1,.04,3.2,mirror,(0,1.97,.35),CAR,.01)
for x in(-1.09,1.09):box(.06,.08,3.3,steel,(x,1.95,.35),CAR,.015)
for s in(-1,1):
    for j in range(3):box(.08,1.05,4.96,[wood,steel,wood][j],(s*2.13,-.75+j*1.09,0),CAR,.02)
    box(.24,.22,5.2,steel,(s*2.1,-1.38,0),CAR,.03)
box(4.44,.24,.5,steel,(0,-1.38,2.3),CAR,.03);box(4.4,.3,.12,steel,(0,-1.42,-2.44),CAR,.02)
wire([[(-1.95,1.7,-.7),(1.95,1.7,-.7)]],.06,steel,CAR,4)
for x in(-1.6,0,1.6):wire([[(x,1.7,-.7),(x,2.0,-.7)]],.04,steel,CAR,3)
for x in(-1.05,0,1.05):box(.75,2.3,.05,warm,(x,.3,2.46),CAR,.02)
box(.07,.5,1.7,steel,(2.06,-.72,-.1),CAR,.02)
for i in range(5):disc(.075,.04,warm if i==3 else zinc,CAR,(2.0,-.72,-.65+i*.23),b=.012,rot=(0,pi/2,0),N=24)
box(.03,.3,.24,red,(2.02,-.72,.55),CAR,.01)
for s in(-1,1): # steel sling around the car
    for y in(-.3,.3):box(.26,.16,7.1,paint,(s*2.36,y,.05),CAR,.03)
    for z in(-2.2,-.7,.8,2.3):bolt(zinc,(s*2.36,-.38,z),CAR,.08,(pi/2,0,0))
for y in(-.36,.36):box(5.1,.18,.62,paint,(0,y,3.45),CAR,.03);box(5.1,.18,.5,paint,(0,y,-3.12),CAR,.03)
for x in(-2.0,-1.3,1.3,2.0):bolt(zinc,(x,-.45,3.45),CAR,.1,(pi/2,0,0))
box(1.9,1.1,.14,yel,(0,0,3.83),CAR,.03);RP=[-.6,-.2,.2,.6]
for x in RP:disc(.13,.5,zinc,CAR,(x,0,4.1),b=.04,N=28);disc(.085,.5,brass,CAR,(x,0,4.5),b=.03,N=28)
for s in(-1,1): # guide rollers
    for z in(3.95,):
        box(.5,.9,.16,paint,(s*2.45,0,3.82),CAR,.03)
        for y in(-.26,.26):disc(.17,.13,dark,CAR,(s*2.86,y,z+.12),b=.03,rot=(0,pi/2,0),N=32)
# safety brake under the car: yellow housing, two wedges that slide up and in
WD=[];BRK=empty('brk',(0,0,0),CAR)
for s in(-1,1):
    g=empty('sg',(s*RX,0,-3.95),BRK)
    for y in(-1,1):
        flat([[(-.52,-.72),(.52,-.72),(.52,.72),(-.52,.72)]] if y>0 or s<0 else [[(-.52,.3),(.52,.3),(.52,.72),(-.52,.72)]],.2,yel,g,(0,y*.72,0),bev=.04,rot=(pi/2,0,0))
        flat([[(-.62,-.7),(-.40,-.7),(-.56,.7),(-.62,.7)]] if False else [[(-.62,-.7),(-.42,-.7),(-.24,.7),(-.62,.7)]],.92,zinc,g,(0,0,0),bev=.02,rot=(pi/2,0,y*pi/2))
        w=empty('w',(0,0,0),g);flat([[(-.40,-.58),(-.10,-.58),(-.10,.58),(-.26,.58)]],.62,wedge,w,(0,0,0),bev=.02,rot=(pi/2,0,y*pi/2))
        for k in range(7):box(.6,.03,.035,dark,(0,-y*.098,-.42+k*.14),w,.004)
        WD.append((w,y));wire([[(0,-y*.27,-.55),(0,-y*.27,-1.05)]],.05,brass,w,3)
        for z in(-.48,.48):
            for x in(-.36,.36) if (y>0 or s<0 or z>0) else ():bolt(zinc,(x,y*.83,z),g,.075,(-y*pi/2,0,0))
    box(1.2,1.62,.14,yel,(-s*.02,0,.8),g,.03)
    box(.16,1.62,1.1,yel,(-s*.6,0,.0),g,.03) if False else None

# linkage: a bar joins the wedge rods and holds the governor rope
LB=empty('lb',(0,0,0),BRK);box(.16,.9,.1,brass,(RX,0,-5.0),LB,.03);box(.16,.95,.1,brass,(RX,-.8,-5.0),LB,.03);box(.24,.24,.34,yel,(RX,-1.15,-5.0),LB,.04)
for y in(-.27,.27):disc(.09,.16,zinc,LB,(RX,y,-5.0),b=.02,N=24)
GX,GY,GZ=RX+.6,-1.15,12.
# governor: wheel with two swinging weights inside a toothed ring
GOV=empty('gov',(GX,GY,GZ));GW=empty('gw',(0,0,0),GOV);GWf=empty('gwf',(0,0,0),GW)
def ringpts(r,a0,a1,n):return[(r*cos(a0+(a1-a0)*i/n),r*sin(a0+(a1-a0)*i/n)) for i in range(n+1)]
holes=[ringpts(.46,2*pi*i/5+.2,2*pi*(i+1)/5-.2,10)+ringpts(.2,2*pi*(i+1)/5-.42,2*pi*i/5+.42,6) for i in range(5)]
for y in(-.085,.085):flat([circ(.68)]+holes,.05,steel,GW,(0,y,0),bev=.012,rot=(pi/2,0,0))
flat([circ(.58),circ(.5)],.14,dark,GW,(0,0,0),bev=.01,rot=(pi/2,0,0));disc(.17,.44,brass,GW,(0,-.05,0),rot=(pi/2,0,0),N=32);disc(.07,.9,steel,GOV,(0,.05,0),rot=(pi/2,0,0),N=24)
FW=[]
for k in(0,1):
    a=k*pi;pv=(.36*cos(a),.36*sin(a));e=empty('fw',(pv[0],-.2,pv[1]),GW)
    L=ringpts(.60,a-.12,a+2.1,18)+[(.70*cos(a+2.2),.70*sin(a+2.2)),(.61*cos(a+2.36),.61*sin(a+2.36))]+ringpts(.36,a+2.2,a-.25,18)
    flat([[(x-pv[0],y-pv[1]) for x,y in L]],.12,yel,e,(0,0,0),bev=.025,rot=(pi/2,0,0));disc(.07,.2,zinc,e,(0,0,0),b=.02,rot=(pi/2,0,0),N=24);FW.append(e)
NT=20;inn=[]
for i in range(NT):
    a=-2*pi*i/NT;p=2*pi/NT;inn+=[(.98*cos(a),.98*sin(a)),(.84*cos(a),.84*sin(a)),(.84*cos(a-.25*p),.84*sin(a-.25*p))]
flat([circ(1.2,n=96),inn],.16,steel,GOV,(0,-.2,0),bev=.02,rot=(pi/2,0,0))
for i in range(6):a=i*pi/3+.5;bolt(zinc,(1.09*cos(a),-.28,1.09*sin(a)),GOV,.05,(pi/2,0,0))
for a in(.5,pi/3+.5+pi/3,pi+.5,5*pi/3+.5-.0):disc(.06,.5,steel,GOV,(1.09*cos(a),.05,1.09*sin(a)),rot=(pi/2,0,0),N=20)
box(3.1,.14,3.0,paint,(0,.36,0),GOV,.05);box(3.3,.9,.2,paint,(0,.1,-1.62),GOV,.04)
for x in(-1.35,1.35):
    for z in(-1.3,1.3):bolt(zinc,(x,.28,z),GOV,.08,(pi/2,0,0))
GR=empty('gr');GRl=wire([[(RX,GY,GZ),(RX,GY,GZ-70)],[(RX+1.2,GY,GZ),(RX+1.2,GY,GZ-70)],[(GX+.6*cos(pi*i/24),GY,GZ+.6*sin(pi*i/24)) for i in range(25)]],.05,rope,GR,3)
FER=empty('fer');
for i in range(-30,30):disc(.075,.16,brass,FER,(RX,GY,i*1.3),b=.02,N=20)
# ---- the first simple lift: a wooden box on one rope
pine=mat('pine',(.42,.24,.1),.5,0,bump=('brush',.3,.25),vary=.4);pine2=mat('pine2',(.33,.18,.075),.52,0,bump=('brush',.3,.25),vary=.4);iron=mat('iron',(.1,.1,.11),.45,.9)
CR=empty('cr');CRR=empty('crr',(0,0,0),CR)
for i in range(6):box(.58,.14,3.3,[pine,pine2][i%2],(-1.475+i*.59,1.35,0),CR,.03)
for s in(-1,1):
    for i in range(5):box(.14,.55,3.3,[pine2,pine][i%2],(s*1.75,-1.15+i*.56,0),CR,.03)
    for z in(-1.5,1.5):box(.2,.12,.3,pine,(s*1.7,-1.40,z),CR,.03)
    box(.3,.16,3.5,pine,(s*1.68,-1.5,0),CR,.04)
    for z in(-1.45,1.45):
        for y in(-1.59,):bolt(iron,(s*1.68,y,z),CR,.055,(pi/2,0,0))
for z in(-1.72,1.72):
    for i in range(5):box(3.7,.56,.16,[pine,pine2][i%2],(0,-1.15+i*.57,z),CR,.03)
    box(3.6,.12,.36,pine,(0,-1.465,z*.93),CR,.03)
HK=empty('hk',(0,0,0),CR);box(.9,.9,.08,iron,(0,0,1.86),HK,.02)
for x in(-.32,.32):
    for y in(-.32,.32):bolt(iron,(x,y,1.9),HK,.05)
o=lathe([(.24+.06*cos(a),.06*sin(a)) for a in[2*pi*i/12 for i in range(12)]],iron,HK,(0,0,2.12),40,(pi/2,0,0))
# ---- ropes on the lift
BZ=3.1;low=[wire([[(0,0,0)]*16]+[[(0,0,0)]*5 for _ in range(6)],.075,rope,CAR,3) for _ in RP];up=[wire([[(0,0,0)]*40],.075,rope,None,3) for _ in RP]
clow=wire([[(0,0,0)]*16]+[[(0,0,0)]*5 for _ in range(6)],.1,rope,CR,3);cup=wire([[(0,0,0)]*40],.1,rope,None,3)
for o in low+[clow]:
    for sp in list(o.data.splines)[1:]:
        for q in sp.points:q.radius=.2
def rope1(lo,hi,x,base,zc,u,i,off=0):  # u = seconds since it snapped (negative: whole), off = lifted out of place
    b=BZ+.22*((i*7)%4);L=b
    if u<0:P=[(x,0,base+b*k/15+off) for k in range(16)];U=[(x,0,zc+base+b+off+34*k/39) for k in range(40)]
    else:
        a=1-exp(-5*u);h=random.Random(i+3);sx,sy=h.uniform(.4,1)*(1 if i%2 else -1),h.uniform(-1,.1);P=[];px,py,pz=x,0,base
        for k in range(16):
            P.append((px,py,pz));f=(k/15)**1.6;an=a*f*(1.5+.35*sin(min(u,2)*13+i)*exp(-u*.8));d=(sx*sin(an)+.25*sin(u*21+k*.5+i)*f*exp(-2*u),sy*sin(an),cos(an)+.02);n=math.sqrt(sum(v*v for v in d));px,py,pz=px+d[0]/n*L/15,py+d[1]/n*L/15,pz+d[2]/n*L/15
        e=zc+base+b+11*(1-exp(-4*u));U=[(x+.5*sin(u*17+k*.45+i)*(1-k/39)**2*exp(-1.2*u),.35*cos(u*14+k*.4+i)*(1-k/39)**2*exp(-1.2*u),e+34*k/39) for k in range(40)]
    F=[];p=Vector(P[-1]);d=(p-Vector(P[-2])).normalized()
    for j in range(6):a=j*pi/3+i;r=Vector((cos(a),sin(a),0));F.append([tuple(p+(d*.09*k+r*.035*k*k*.5)*(1 if u>0 else 0)) for k in range(5)])
    setw(lo,[P]+F);setw(hi,[U])
# ---- shots
SH=[('A',0),('B',at(16)),('C',at(20)),('D',at(34)),('E',at(42)),('F',at(49)-.12),('G',at(57)-.08),('H',at(58)-.05),('H2',at(64)-.08),('I',at(71)-.06),('J',at(78)-.05),('K',at(86)-.05),('L',at(96)-.05),('M',at(102)-.05),('N',at(110)-.08),('',NF/24)]
FR=1/FPS
SH=[(a,round(b*FPS)-.5 if b else -9) for a,b in SH] # cuts sit between frames
def shot(f):
    n=0
    while n<len(SH)-2 and f>=SH[n+1][1]:n+=1
    a=max(0,SH[n][1]);return SH[n][0],(f-a)/FPS,(SH[n+1][1]-a)/FPS,a/FPS
G=21.
def brake(t,t0,tb,ts,v,z0):  # falls at v until tb, stops at ts
    if t<tb:return z0-v*(t-t0)
    z1=z0-v*(tb-t0)
    if t<ts:u=t-tb;return z1-v*u+.5*v/(ts-tb)*u*u
    return z1-v*(ts-tb)/2-.045*sin((t-ts)*38)*exp(-(t-ts)*9)
SNB=at(19)+.02;SND=at(39)+.03;SNK=at(88)+.05;SNM=at(109)+.02;TBK=at(92);TSK=at(94)+.12
def free(t,s):return -.5*G*max(0,t-s)**2
def state(f):
    t=f/FPS;n,k,D,a=shot(f);p=cl(k/D);r=dict(n=n,k=k,p=p,z=0,g=0,cr=0,crx=0,brk=0,rig=0,pull=0,ths=0,phi=0,gx=0,gr=0)
    z=0
    if n=='A':r.update(crx=-5.2*(1-ss(-.5,at(3)+.1,k)),cr=-1.6+2.6*ss(at(10)-.1,at(15)+.5,k));l,aim_,fo,fs=(mix(4.6,3.9,p),-15.5,mix(2.4,3.0,p)),(0,0,mix(.5,1.2,p)),(0,-1.4,r['cr']),.5
    elif n=='B':
        c=1.0+free(t,SNB);r['cr']=c;l,aim_,fo,fs=(3.9,-15.5,3.0),(0,0,1.2+.35*max(c-1,-7)),(0,-1.4,max(c,-6)),.5
    elif n=='C':
        q=ss(at(25)-.2,at(28),t);r['z']=-.05*sin((t-at(26))*9)*exp(-(t-at(26))*2.2) if t>at(26) else 0;l,aim_,fo,fs=(mix(3.2,4.4,q),mix(-10,-18,q),mix(7.2,6.3,q)),(0,0,mix(4.0,2.0,q)),(0,-.3,mix(4.3,3.6,q)),mix(.35,.55,q)
    elif n=='D':
        z=r['z']=free(t,SND);c=max(z,-16);r['rig']=.8*c;l,aim_,fo,fs=(4.4,-18,6.3+.72*c),(0,0,2.0+.9*c),(0,-1.4,z+1),.55
    elif n=='E':
        q=1-ss(at(43)-.1,at(45)+.35,t);r.update(brk=-4.2*q,g=0);l,aim_,fo,fs=(mix(-2.6,-1.7,p),mix(-4.6,-3.4,p),-6.0),(1.9,0,-3.7),(RX-.3,-.4,-4.0),.5
    elif n in('F','J'):
        if n=='F':gs,ge,tb,ts=at(51)-.05,at(52)+.05,at(52),at(56)+.35
        else:gs,ge,tb,ts=at(80)-.05,at(81)+.1,at(81)+.12,at(85)+.25
        z=r['z']=brake(t,a,tb,ts,15,14 if n=='F' else 12);r['g']=ss(gs,ge,t);r['rig']=z
        e=.025*(1 if tb<t<ts else .25 if t<tb else 0)
        l,aim_,fo,fs=(mix(-1.55,-1.15,p)+e*sin(f*2.9),mix(-1.85,-1.5,p),z-5.75+e*sin(f*3.7)),(2.6,0,z-3.98),(RX-.25,-.1,z-4.0),.42
        if n=='J':l,aim_=(mix(-1.7,-1.3,p)+e*sin(f*2.9),mix(-3.0,-2.6,p),z-5.95+e*sin(f*3.7)),(2.45,-.35,z-4.15);r['gr']=z if t<gs else (brake(gs,a,tb,ts,15,12) if r['g']<1 else z+.62)
    elif n=='G':
        z=r['z']=-7;r.update(g=1,rig=-7);l,aim_,fo,fs=(mix(-3.6,-4.2,p),mix(-17.5,-19.5,p),z-.8),(0,0,z+.4),(0,-1.4,z),.6
    elif n=='H':r.update(g=0);l,aim_,fo,fs=(mix(.2,-.9,p),mix(-2.3,-2.8,p),-6.2),(2.62,0,-4.05),(RX-.2,-.2,-4.2),.42
    elif n in('H2','I'):
        if n=='H2':
            q=1-ss(.02,at(66)-a+.32,k);r.update(gx=5*q,pull=1-ss(at(68)-.15,at(70)+.15,t),ths=-3.0*max(0,t-at(69)));l,aim_,fo,fs=(GX+mix(-3.0,-2.2,p),mix(-8.6,-7.2,p),GZ+mix(1.8,1.2,p)),(GX-.05,GY,GZ-.35),(GX,GY-.2,GZ),.45
        else:
            tl=at(77);u=min(t,tl)-a;r['ths']=-3.0*(a-at(69))-(3*u+.5*18*u*u)-(.12*math.exp(-(t-tl)*14)*sin((t-tl)*60) if t>tl else 0);r['phi']=ss(at(72),tl-.03,t);e=.05*exp(-(t-tl)*9) if t>tl else 0
            l,aim_,fo,fs=(GX+mix(-1.9,-1.3,p)+e*sin(f*3),mix(-6.4,-5.4,p),GZ+mix(.9,.6,p)),(GX,GY,GZ-.05),(GX,GY-.25,GZ),.4
    elif n=='K':
        z=free(t,SNK)
        if t>TBK:
            z1=free(TBK,SNK);v=G*(TBK-SNK);u=min(t,TSK)-TBK;z=z1-v*u+.5*v/(TSK-TBK)*u*u-(.045*sin((t-TSK)*38)*exp(-(t-TSK)*9) if t>TSK else 0)
        r.update(z=z,g=ss(TBK-.12,TBK+.02,t),rig=z,gr=z);q=ss(TBK,TSK+.3,t);l,aim_,fo,fs=(mix(-4.6,-3.9,p),mix(-19.5,-18,q),z+mix(3.8,-.6,q)),(0,0,z+mix(2.2,.6,q)),(0,-1.4,z),.55
    elif n=='L':z=r['z']=-1.4+1.3*k;r.update(gr=z);l,aim_,fo,fs=(mix(-6.2,-3.2,ss(0,1,p)),mix(-19,-21.5,p),mix(-3.4,.6,p)),(0,0,mix(-.4,1.3,p)),(0,-1.4,z),.6
    elif n=='M':z=r['z']=free(t,SNM);c=max(z,-14);r['rig']=.6*c;l,aim_,fo,fs=(4.3,-18,mix(5.6,6,p)+.72*c),(0,0,1.7+.9*c),(0,-1.4,z+1),.55
    else:q=1-ss(-.05,1.75,k);r.update(crx=-3.97-6.5*q,cr=-1.6-6.5*q);l,aim_,fo,fs=(4.6,-15.5,2.4),(0,0,.5),(0,-1.4,-1.6),.5
    r.update(l=l,aim=aim_,fo=fo,fs=fs,t=t);return r
C=camera(.5);RIG=empty('rig')
def key(o,p,f):o.keyframe_insert(p,frame=f)
RNG=range(-4,(NF+1)*4+1)
if sys.argv[1]=='still':RNG=sorted({int(x)*4+d for x in sys.argv[2:] for d in range(-3,4)})
for q in RNG:
    f=q/4;r=state(f);CAR.location=(0,0,r['z']);key(CAR,'location',f);C.location=r['l'];aim(C,r['aim']);key(C,'location',f);key(C,'rotation_euler',f)
    for o,y in WD:o.location=(0,-y*(-.029+.1*(1-r['g'])),-.62*(1-r['g']));key(o,'location',f)
    LB.location=(0,0,-.62*(1-r['g'])+.05);key(LB,'location',f);BRK.location=(0,0,r['brk']);key(BRK,'location',f);RIG.location=(0,0,r['rig']);key(RIG,'location',f)
    CR.location=(-.12*r['crx'],r['crx'],r['cr']-.1*abs(r['crx']));key(CR,'location',f);GOV.location=(GX+r['gx'],GY,GZ);key(GOV,'location',f);GW.rotation_euler=(0,r['ths'],0);key(GW,'rotation_euler',f)
    for e in FW:e.rotation_euler=(0,.5*r['phi'],0);key(e,'rotation_euler',f)
    FER.location=(0,0,r['gr']);key(FER,'location',f)
linear()
# ---- sparks
NSP=240;M0=bpy.data.meshes.new('spk');M0.from_pydata([(0,0,-1),(1,0,0),(0,1,0),(-1,0,0),(0,-1,0),(0,0,1)],[],[(0,2,1),(0,3,2),(0,4,3),(0,1,4),(5,1,2),(5,2,3),(5,3,4),(5,4,1)]);M0.materials.append(spark);SPK=[obj('s',M0,None) for _ in range(NSP)]
LG=bpy.data.lights.new('gl','POINT');LG.color=(1,.5,.18);LG.shadow_soft_size=.3;LO=bpy.data.objects.new('gl',LG);S.collection.objects.link(LO)
WIN={'F':(at(52),at(56)+.35),'J':(at(81)+.12,at(85)+.25),'K':(TBK,TSK)}
def sparks(f,n):
    if n not in WIN:
        LG.energy=0
        for o in SPK:o.scale=(0,0,0)
        return
    tb,ts=WIN[n];t=f/FPS;wide=n=='K';r=random.Random(4);zz=lambda x:state(x*FPS)['z'];dur=ts-tb
    for i,o in enumerate(SPK):
        b=tb+dur*(r.random()**1.15);life=.16+.3*r.random();s=1 if r.random()<(.55 if wide else .8) else -1;y=r.choice((-1,1));vx,vy,vz=-s*r.uniform(1,6.5),y*r.uniform(.1,3),r.uniform(-2.5,5);dx,dz=r.uniform(-.08,.05),r.uniform(-.3,.5);u=t-b
        if u<0 or u>life:o.scale=(0,0,0);continue
        vc=(zz(b+.01)-zz(b))/.01;v0=vz+vc*.82;o.location=Vector((s*(RX+dx),y*.11,zz(b)-3.95+dz))+Vector((vx,vy,v0))*u+Vector((0,0,-9*u*u));v=Vector((vx,vy,v0-18*u));o.rotation_euler=v.to_track_quat('Z','Y').to_euler();q=(.0045*(1-u/life)+.002)*(2.4 if wide else 1);o.scale=(q,q,.015+.011*v.length)
    k=ss(tb-.02,tb+.05,t)*(1-ss(ts-.08,ts+.1,t));LG.energy=k*(150+80*sin(t*190));LO.location=(RX-.35,-.75,zz(t)-3.7)
# ---- light
world((.022,.028,.04));area((-6,-15,9),(0,0,2),7,9,3700,(.84,.91,1),RIG);area((7,-9,14),(0,0,3),3,8,1900,(1,.82,.62),RIG);area((5,-17,-3),(0,0,0),8,6,1100,(1,.9,.78),RIG)
FL=area((-2.2,.9,-5.6),(2.6,0,-3.9),1.4,1.4,170,(.85,.93,1),CAR);FL2=area((1.6,-3.2,-4.4),(2.6,0,-4),.6,1.6,80,(1,.8,.6),CAR);area((0,.3,2.38),(0,.3,-2),3,2.2,170,(1,.82,.6),CAR)
GL=[area((GX-5,GY-6,GZ+4),(GX,GY,GZ),4,5,620,(.85,.92,1)),area((GX+3.5,GY-4,GZ+3),(GX,GY,GZ),1.2,5,260,(1,.8,.58)),area((GX,GY-5,GZ-4),(GX,GY,GZ),4,1,120,(.7,.85,1))]
def kids(o):
    L=[o]
    for c in o.children:L+=kids(c)
    return L
SETS={'car':kids(CAR)+up,'brk':kids(BRK),'lb':kids(LB),'cr':kids(CR)+[cup],'crr':[clow,cup]+kids(HK),'gov':kids(GOV),'gr':[GRl]+kids(FER)}
def show(n,on):
    for o in SETS[n]:
        if o.hide_render==on:o.hide_render=not on
def per(f):
    r=state(f);n,t,z=r['n'],r['t'],r['z'];crate=n in'ABN';gv=n in('H2','I')
    show('cr',crate);show('crr',n=='B' or n=='A' and t>at(4)-.1);show('car',not crate and not gv);show('brk',n in('E','F','G','H','J','K','L'));show('lb',n in('J','K','L'));show('gov',gv or n in('K','L') and False);show('gr',n in('J','K','L') or gv and t>at(68)-.2)
    if crate:rope1(clow,cup,0,2.3,r['cr'],t-SNB if n=='B' else -1,1,off=9*(1-ss(at(4)-.05,at(7)+.1,t)) if n=='A' else 0)
    elif not gv:
        for i,x in enumerate(RP):
            u,off=-1,0
            if n=='C':off=9*(1-ss(at(21)-.1+.17*i,at(22)+.1+.17*i,t));off=off if t<at(25)-.25 or i==1 else 13*ss(at(25)-.2+.05*i,at(28)+.05*i,t)
            if n=='D':u=t-SND-.02*i
            if n in('F','J','G'):u=3
            if n=='K':u=t-SNK-.02*i
            if n=='M':u=t-SNM-.02*i
            rope1(low[i],up[i],x,4.6,z,u,i,off)
    if gv:
        e=5*r['pull'];setw(GRl,[[(RX,GY,GZ+e),(RX,GY,GZ-30+e)],[(RX+1.2,GY,GZ+e),(RX+1.2,GY,GZ-30+e)],[(GX+.6*cos(pi*i/24),GY,GZ+e+.6*sin(pi*i/24)) for i in range(25)]])
    elif n in('J','K','L'):setw(GRl,[[(RX,GY,z+40),(RX,GY,z-40)],[(RX+1.2,GY,z+40),(RX+1.2,GY,z-40)],[(RX,GY,z+40)]*25])
    sparks(f,n);m=n in('E','F','H','J');FL.data.energy=170 if m else 0;FL2.data.energy=80 if m else 0
    for o in GL:o.hide_render=not gv
    C.data.lens=46 if not m else 50;C.data.dof.focus_distance=(Vector(r['fo'])-Vector(r['l'])).length;C.data.dof.aperture_fstop=r['fs']
if __name__=='__main__':main(per)
