# 3 s look sample: the rope snaps, the lift drops, the safety brake grips the rails
from kit import *
NF=72;C1,C2=22,50 # cuts
steel=mat('steel',(.6,.62,.65),.24,bump=('brush',1.2,.12));rail=mat('rail',(.72,.74,.77),.16,bump=('brush',1.6,.1));paint=mat('paint',(.05,.075,.11),.38,.3,bump=('noise',22,.06),Coat_Weight=.3);yel=mat('yel',(.85,.36,.015),.34,.05,bump=('noise',18,.05),Coat_Weight=.5);dark=mat('dark',(.03,.032,.038),.45,.4);zinc=mat('zinc',(.55,.56,.58),.35);brass=mat('brass',(.86,.56,.22),.25);wedge=mat('wed',(.78,.8,.83),.2)
conc=mat('conc',(.17,.165,.16),.85,0,bump=('noise',1.3,.5),vary=.35);beam=mat('beam',(.11,.107,.105),.8,0,bump=('noise',2.5,.5),vary=.3);wood=mat('wood',(.23,.1,.04),.38,0,bump=('brush',.35,.12),vary=.35,Coat_Weight=.4);floor=mat('floor',(.045,.047,.052),.3,0,Coat_Weight=.5);mirror=mat('mir',(.5,.52,.55),.34,bump=('brush',1,.1));rope=mat('rope',(.42,.41,.4),.38,.9,bump=('twist',9,.9))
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
WD=[]
for s in(-1,1):
    g=empty('sg',(s*RX,0,-3.95),CAR)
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
# ---- ropes
SN=.62;BZ=6.1
low=[wire([[(0,0,0)]*16]+[[(0,0,0)]*5 for _ in range(6)],.075,rope,CAR,3) for _ in RP];up=[wire([[(0,0,0)]*40],.075,rope,None,3) for _ in RP]
for o in low:
    for sp in list(o.data.splines)[1:]:
        for q in sp.points:q.radius=.2
def ropes(t):
    for i,x in enumerate(RP):
        u=t-SN-.02*i;b=BZ-3.0+.25*((i*7)%4)-0
        if u<0:P=[(x,0,4.6+(b+3-4.6)*k/15) for k in range(16)];U=[(x,0,b+3+(34-b-3)*k/39) for k in range(40)]
        else:
            L=b+3-4.6;a=1-exp(-5*u);h=random.Random(i);sx,sy=h.uniform(-1,1),h.uniform(-1,.2);P=[];px,py,pz=x,0,4.6
            for k in range(16):
                P.append((px,py,pz));f=(k/15)**1.6;an=a*f*(1.5+.35*sin(u*13+i))*(1 if u<1 else 1);d=(sx*sin(an)+.25*sin(u*21+k*.5+i)*f*exp(-2*u),sy*sin(an),cos(an)+.02);n=math.sqrt(sum(v*v for v in d));px,py,pz=px+d[0]/n*L/15,py+d[1]/n*L/15,pz+d[2]/n*L/15
            e=b+3+11*(1-exp(-4*u));U=[(x+.5*sin(u*17+k*.45+i)*(1-k/39)**2*exp(-1.2*u),.35*cos(u*14+k*.4+i)*(1-k/39)**2*exp(-1.2*u),e+(34-e)*k/39) for k in range(40)]
        F=[];p=P[-1];q=P[-2];d=Vector(p)-Vector(q);d.normalize() if d.length else None
        for j in range(6):
            a=j*pi/3+i;r=Vector((cos(a),sin(a),0));F.append([tuple(Vector(p)+(d*.09*k+r*.035*k*k*.5)*(1 if u>0 else 0)) for k in range(5)])
        setw(low[i],[P]+F);setw(up[i],[U])
# ---- motion
G=21.;TB=1.52;TS=1.95;v0=G*(TB-SN);z0=-.5*G*(TB-SN)**2;dz=v0*(TS-TB)/2
def cz(t):
    if t<SN:return 0
    if t<TB:return -.5*G*(t-SN)**2
    if t<TS:u=(t-TB);return z0-v0*u+.5*v0/(TS-TB)*u*u
    return z0-dz-.045*sin((t-TS)*38)*exp(-(t-TS)*9)
END=z0-dz
C=camera(.5)
def cam(f):
    t=f/FPS
    if f<C1-.4:
        p=t/(C1/FPS);l=(mix(5.2,4.2,p),mix(-18.4,-17.2,p),mix(6.4,5.8,p));a=(0,0,2.1);return l,a,46,(0,0,3.9),.55
    if f<C2-.4:
        z=cz(t);p=(f-C1)/(C2-C1);e=.03*(1 if TB<t<TS else 0);return(mix(-1.5,-1.1,p)+e*sin(f*2.9),mix(-1.75,-1.5,p),z-5.75+e*sin(f*3.7)),(2.6,0,z-3.98),52,(RX-.25,-.1,z-4.0),.4
    p=ss(0,1,(f-C2)/(NF-C2));return(mix(-3.4,-4.3,p),mix(-16.5,-20.5,p),END+mix(-1.8,-.4,p)),(mix(.25,0,p),0,END+mix(-.7,.9,p)),46,(0,-1.4,END),.6
for q in range(-4,(NF+1)*4+1):
    f=q/4;t=f/FPS;CAR.location=(0,0,cz(t));CAR.keyframe_insert('location',frame=f)
    g=ss(TB-.17,TB+.02,t)
    for w,y in WD:w.location=(0,-y*(-.029+.1*(1-g)),-.62*(1-g));w.keyframe_insert('location',frame=f)
    l,a,le,fo,fs=cam(f);C.location=l;aim(C,a);C.keyframe_insert('location',frame=f);C.keyframe_insert('rotation_euler',frame=f)
linear()
# ---- sparks
NSP=240;SPK=[obj('s',bpy.data.meshes.new('sp'),None) for _ in range(NSP)]
M0=bpy.data.meshes.new('spk');M0.from_pydata([(0,0,-1),(1,0,0),(0,1,0),(-1,0,0),(0,-1,0),(0,0,1)],[],[(0,2,1),(0,3,2),(0,4,3),(0,1,4),(5,1,2),(5,2,3),(5,3,4),(5,4,1)]);M0.materials.append(spark)
for o in SPK:o.data=M0
LG=bpy.data.lights.new('gl','POINT');LG.color=(1,.5,.18);LG.shadow_soft_size=.3;LO=bpy.data.objects.new('gl',LG);S.collection.objects.link(LO)
def sparks(t):
    r=random.Random(4)
    for i,o in enumerate(SPK):
        b=TB-.02+(TS-TB+.02)*r.random();life=.16+.3*r.random();s=1 if r.random()<.8 else -1;y=r.choice((-1,1));vx,vy,vz=-s*r.uniform(1,6.5),y*r.uniform(.1,3),r.uniform(-2.5,5);u=t-b
        if u<0 or u>life or t>TS+.45:o.scale=(0,0,0);continue
        vc=(cz(b+.01)-cz(b))/.01;p=Vector((s*(RX+r.uniform(-.08,.05)),y*.11,cz(b)-3.95+r.uniform(-.3,.5)))+Vector((vx,vy,vz+vc*.82))*u+Vector((0,0,-9*u*u));v=Vector((vx,vy,vz+vc*.82-18*u))
        o.location=p;o.rotation_euler=v.to_track_quat('Z','Y').to_euler();w=(.0045*(1-u/life)+.002)*(1 if t<C2/FPS else 2.2);o.scale=(w,w,.015+.011*v.length)
    k=ss(TB-.02,TB+.05,t)*(1-ss(TS-.08,TS+.1,t));LG.energy=k*(150+80*sin(t*190));LO.location=(RX-.35,-.75,cz(t)-3.7)
# ---- light
world((.012,.016,.024));area((-6,-15,9),(0,0,2),7,9,1900,(.82,.9,1));area((7,-9,14),(0,0,3),3,8,1100,(1,.82,.62));area((-7,-15,END+7),(0,0,END),7,9,1900,(.82,.9,1));area((6,-10,END+10),(0,0,END),3,8,900,(1,.82,.62));area((0,-7,END-7),(0,0,END-3),5,2,300,(.7,.85,1))
FL=area((-2.2,.9,-5.6),(2.6,0,-3.9),1.4,1.4,170,(.85,.93,1),CAR);FL2=area((1.6,-3.2,-4.4),(2.6,0,-4),.6,1.6,80,(1,.8,.6),CAR);area((0,.3,2.38),(0,.3,-2),3,2.2,170,(1,.82,.6),CAR)
def per(f):
    t=f/FPS;ropes(t);sparks(t);l,a,le,fo,fs=cam(f);C.data.lens=le;C.data.dof.focus_distance=(Vector(fo)-Vector(l)).length;C.data.dof.aperture_fstop=fs;m=C1<=f<C2;FL.data.energy=190 if m else 0;FL2.data.energy=90 if m else 0
main(per)
