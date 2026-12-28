# Realistic look test: watch movement in Blender Cycles. python3 watch_look.py still <frame> | vid <a> <b>
import bpy,math,sys,os
from math import sin,cos,pi,radians as rad
W,H,SPP=int(os.environ.get('W',720)),int(os.environ.get('H',1280)),int(os.environ.get('SPP',32));FPS=24;NF=72
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;S.render.engine='CYCLES';cy=S.cycles;cy.device='CPU';cy.samples=SPP;cy.use_adaptive_sampling=True;cy.adaptive_threshold=.04;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.max_bounces=6;cy.diffuse_bounces=2;cy.glossy_bounces=4;cy.transmission_bounces=4;cy.caustics_reflective=cy.caustics_refractive=False;cy.sample_clamp_indirect=4
S.render.resolution_x,S.render.resolution_y,S.render.resolution_percentage=W,H,100;S.render.fps=FPS;S.frame_start,S.frame_end=0,NF;S.render.use_persistent_data=True;S.render.use_motion_blur=True;S.render.motion_blur_shutter=.45
S.view_settings.view_transform='AgX'
try:S.view_settings.look='AgX - Medium High Contrast'
except Exception as e:print(e)
S.render.image_settings.file_format='PNG'
def mat(n,c,r=.25,m=1.,bump=None,**k):
    M=bpy.data.materials.new(n);M.use_nodes=True;T=M.node_tree;b=T.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m
    for q,v in k.items():b.inputs[q.replace('_',' ')].default_value=v
    if bump:
        kind,sc,st=bump;tc=T.nodes.new('ShaderNodeTexCoord');bp=T.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=st;bp.inputs['Distance'].default_value=.02;mp=T.nodes.new('ShaderNodeMapping');T.links.new(tc.outputs['Object'],mp.inputs[0])
        if kind=='brush':x=T.nodes.new('ShaderNodeTexNoise');mp.inputs['Scale'].default_value=(sc*12,sc*.5,sc);x.inputs['Scale'].default_value=1;x.inputs['Detail'].default_value=3;out=x.outputs[0]
        elif kind=='ring':x=T.nodes.new('ShaderNodeTexWave');x.wave_type='RINGS';x.rings_direction='Z';x.inputs['Scale'].default_value=sc;x.inputs['Distortion'].default_value=.6;x.inputs['Detail'].default_value=2;out=x.outputs[1]
        elif kind=='geneva':x=T.nodes.new('ShaderNodeTexWave');x.wave_profile='SAW';mp.inputs['Rotation'].default_value=(0,0,rad(35));x.inputs['Scale'].default_value=sc;out=x.outputs[1]
        else:x=T.nodes.new('ShaderNodeTexNoise');x.inputs['Scale'].default_value=sc;x.inputs['Detail'].default_value=6;out=x.outputs[0]
        if kind=='geneva':
            cr=T.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].color=(*[v*.45 for v in c],1);cr.color_ramp.elements[1].color=(*[min(1,v*1.5) for v in c],1);T.links.new(out,cr.inputs[0]);T.links.new(cr.outputs[0],b.inputs['Base Color']);rr=T.nodes.new('ShaderNodeMapRange');rr.inputs[3].default_value=r*.75;rr.inputs[4].default_value=r*1.35;T.links.new(out,rr.inputs[0]);T.links.new(rr.outputs[0],b.inputs['Roughness'])
        T.links.new(mp.outputs[0],x.inputs[0]);T.links.new(out,bp.inputs['Height']);T.links.new(bp.outputs[0],b.inputs['Normal'])
    return M
brass=mat('brass',(.86,.58,.24),.2,bump=('ring',9,.12));gold=mat('gold',(.95,.62,.28),.13);steel=mat('steel',(.72,.74,.77),.16);satin=mat('satin',(.6,.62,.65),.3,bump=('brush',3,.25));blued=mat('blued',(.02,.07,.42),.14);dark=mat('dark',(.05,.055,.065),.35);rhod=mat('rhod',(.6,.62,.66),.25,bump=('geneva',.55,.35));base=mat('base',(.36,.38,.43),.3,bump=('geneva',.3,.35))
ruby=mat('ruby',(.75,.01,.07),.04,0,Transmission_Weight=.55,IOR=1.76,Coat_Weight=1.);dialm=mat('dial',(.008,.02,.075),.28,.55,Coat_Weight=.8,Coat_Roughness=.05);white=mat('white',(.85,.85,.83),.4,0);leather=mat('leather',(.03,.011,.005),.62,0,Specular_IOR_Level=.25,bump=('noise',7,.8));table=mat('table',(.018,.02,.024),.42,0,bump=('noise',30,.12),Coat_Weight=.25)
def obj(n,d,m,p=None,loc=(0,0,0)):
    o=bpy.data.objects.new(n,d);S.collection.objects.link(o);o.location=loc;o.parent=p
    if m:d.materials.append(m)
    return o
def empty(n,loc=(0,0,0),p=None):o=bpy.data.objects.new(n,None);S.collection.objects.link(o);o.location=loc;o.parent=p;return o
def flat(n,loops,d,m,p=None,loc=(0,0,0),bev=.018,seg=2):  # filled 2D outline with holes, extruded, bevelled
    c=bpy.data.curves.new(n,'CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=max(.001,d/2-bev);c.bevel_depth=bev;c.bevel_resolution=seg;c.offset=-bev
    for L in loops:
        s=c.splines.new('POLY');s.points.add(len(L)-1);s.use_cyclic_u=True
        for q,(x,y) in zip(s.points,L):q.co=(x,y,0,1)
    return obj(n,c,m,p,loc)
circ=lambda r,x=0,y=0,n=96:[(x+r*cos(2*pi*i/n),y+r*sin(2*pi*i/n)) for i in range(n)]
def smooth(o,a=35):
    for f in o.data.polygons:f.use_smooth=True
    return o
def lathe(n,prof,m,p=None,loc=(0,0,0),N=128):
    v=[];f=[];k=len(prof)
    for i in range(N):
        a=2*pi*i/N;v+=[(r*cos(a),r*sin(a),z) for r,z in prof]
    for i in range(N):
        for j in range(k):a=i*k+j;b=i*k+(j+1)%k;c=((i+1)%N)*k+j;d=((i+1)%N)*k+(j+1)%k;f.append((a,c,d,b))
    M=bpy.data.meshes.new(n);M.from_pydata(v,[],f);o=smooth(obj(n,M,m,p,loc));e=o.modifiers.new('e','EDGE_SPLIT');e.split_angle=rad(32);return o
def disc(n,r,h,m,p=None,loc=(0,0,0),b=.03):return lathe(n,[(1e-4,-h/2),(r-b,-h/2),(r,-h/2+b),(r,h/2-b),(r-b,h/2),(1e-4,h/2)],m,p,loc)
def gear(N,md,w,hub,sp=5,round_=True):
    r=N*md/2;L=[];p=2*pi/N
    for i in range(N):
        for q,k in((r-1.2*md,-.3),(r+.1*md,-.22),(r+.7*md,-.14),(r+md,0),(r+.7*md,.14),(r+.1*md,.22),(r-1.2*md,.3)):a=(i+k)*p;L.append((q*cos(a),q*sin(a)))
    out=[L]
    if sp:
        R=r-3.4*md
        for i in range(sp):
            a,b=2*pi*i/sp,2*pi*(i+1)/sp;ao,ai=w/R,w/hub;n=22;out.append([(R*cos(a+ao+(b-a-2*ao)*j/n),R*sin(a+ao+(b-a-2*ao)*j/n)) for j in range(n+1)]+[(hub*cos(b-ai-(b-a-2*ai)*j/8),hub*sin(b-ai-(b-a-2*ai)*j/8)) for j in range(9)])
    return out
def screw(x,y,z,r=.17,p=None,a=.4):
    g=empty('s',(x,y,z),p);disc('sh',r,.12,blued,g,b=.035)
    q=bpy.data.meshes.new('slot');h=r*.95;t=r*.13;q.from_pydata([(-h,-t,.0615),(h,-t,.0615),(h,t,.0615),(-h,t,.0615)],[],[(0,1,2,3)]);obj('slot',q,dark,g);g.rotation_euler[2]=a
def jewel(x,y,z,p=None,r=.17):
    lathe('ch',[(r*1.0,-.05),(r*1.55,-.05),(r*1.62,.02),(r*1.55,.06),(r*1.12,.06),(r*1.0,.01)],gold,p,(x,y,z));lathe('j',[(r*.22,-.05),(r*1.0,-.05),(r*1.0,.03),(r*.8,.055),(r*.45,.03),(r*.22,.0)],ruby,p,(x,y,z));disc('pv',r*.2,.14,steel,p,(x,y,z+.0),b=.01)
B=(-1.58,-2.26);T=(2.16,-.79);E=(2.7,1.21);BA=(2.7+4.8*cos(rad(150)),1.21+4.8*sin(rad(150)));m=.0575
# plate, dial ring, case, strap, table
o=disc('plate',5.75,.3,base,None,(0,0,-.65),b=.05)
for x,y,r in((*B,2.5),(*BA,1.98),(*E,1.62),(*T,1.72)):lathe('sink',[(r,-.02),(r+.06,.0),(r+.1,.012),(r+.1,-.03),(r,-.03)],steel,None,(x,y,-.49))
lathe('dial',[(5.45,.62),(5.5,.7),(6.95,.7),(7.0,.62),(7.0,.3),(5.45,.3)],dialm);lathe('dr',[(5.36,.5),(5.38,.74),(5.46,.76),(5.5,.7),(5.5,.3),(5.36,.3)],gold)
for i in range(60):
    a=i*pi/30
    if i%5:flat('mn',[[(-.018,6.72),(.018,6.72),(.018,6.9),(-.018,6.9)]],.01,white,None,(0,0,.706),bev=.001,seg=0).rotation_euler[2]=-a
    else:
        for dx in((-.13,.13) if i==0 else (0,)):flat('ix',[[(-.075+dx,5.75),(.075+dx,5.75),(.075+dx,6.6),(-.075+dx,6.6)]],.16,gold,None,(0,0,.79),bev=.035).rotation_euler[2]=-a
lathe('case',[(7.0,.25),(7.0,.95),(7.12,1.12),(7.45,1.1),(7.85,.72),(7.95,.45),(7.95,-1.3),(7.7,-1.5),(7.0,-1.5)],steel,N=200);lathe('bez',[(7.02,.9),(7.05,1.2),(7.2,1.27),(7.42,1.18),(7.5,1.0),(7.3,.9)],gold,N=200)
for v in(1,-1):
    for u in(1,-1):flat('lug',[[(-.62,-1.3),(.62,-1.3),(.6,1.0),(.38,1.7),(-.38,1.7),(-.6,1.0)]],1.3,satin,None,(u*4.7,v*7.9,-.75),bev=.14,seg=4).rotation_euler[2]=(0 if v>0 else pi)-u*v*.1
    flat('strap',[[(-3.95,-7.6),(3.95,-7.6),(3.95,7.6),(-3.95,7.6)]],.7,leather,None,(0,v*15.0,-.72),bev=.22,seg=4)
    for u in(1,-1):
        for i in range(18):o=disc('st',.055,.42,white,None,(u*3.5,v*(8.5+i*.72),-.355),b=.02);o.rotation_euler[0]=pi/2
cr=empty('cr',(8.65,0,-.3));cr.rotation_euler=(0,pi/2,0);flat('crown',[[((.92+.05*(i%2))*cos(pi*i/36),(.92+.05*(i%2))*sin(pi*i/36)) for i in range(72)]],1.1,gold,cr,bev=.06)
M=bpy.data.meshes.new('tb');M.from_pydata([(-90,-90,0),(90,-90,0),(90,90,0),(-90,90,0)],[],[(0,1,2,3)]);obj('table',M,table,None,(0,0,-1.55))
# barrel and mainspring
gb=empty('gb',(*B,0));flat('bar',[gear(80,m,0,1,0)[0],circ(1.98)],.5,brass,gb,bev=.02);disc('bf',2.03,.05,dark,gb,(0,0,-.23),b=.01);disc('arb',.36,.6,steel,None,(*B,.02));flat('sq',[[(-.2,-.2),(.2,-.2),(.2,.2),(-.2,.2)]],.3,steel,None,(*B,.42),bev=.03)
def spiral(n,r,th,z,b,mt,p,loc):
    c=bpy.data.curves.new(n,'CURVE');c.dimensions='2D';c.fill_mode='NONE';c.extrude=z;c.bevel_depth=b;c.bevel_resolution=1;s=c.splines.new('POLY');s.points.add(len(r)-1)
    for q,(x,a) in zip(s.points,zip(r,th)):q.co=(x*cos(a),x*sin(a),0,1)
    return obj(n,c,mt,p,loc)
n=900;U=[i/n for i in range(n+1)];spiral('main',[.36+1.56*(.62*u+.38*u**9) for u in U],[2*pi*10*u for u in U],.17,.022,satin,gb,(0,0,.03))
# train
def pin(p,z,N=16):flat('pi',[gear(N,m,0,1,0)[0]],.42,steel,p,(0,0,z),bev=.012)
gc=empty('gc');pin(gc,0);flat('cw',gear(64,m,.09,.42),.13,brass,gc,(0,0,.34));disc('ca',.12,1.7,steel,gc,(0,0,.45))
gt=empty('gt',(*T,0));flat('tw',gear(56,m,.09,.4,4),.13,brass,gt,(0,0,-.08));pin(gt,.3)
ge=empty('ge',(*E,0));ge.rotation_euler[2]=rad(60);ew=empty('ew',p=ge);pin(ew,0);L=[];R=1.5
for i in range(15):
    a=i*2*pi/15
    for q,k in((R*.8,.03),(R*.93,.022),(R,0),(R,.07),(R*.9,.1),(R*.82,.16),(R*.79,.27)):L.append((q*cos(a+k),q*sin(a+k)))
hs=[]
for i in range(4):
    a=i*pi/2;hs.append([(R*.68*cos(a+.09+(pi/2-.18)*j/20),R*.68*sin(a+.09+(pi/2-.18)*j/20)) for j in range(21)]+[(R*.24*cos(a+pi/2-.25-(pi/2-.5)*j/8),R*.24*sin(a+pi/2-.25-(pi/2-.5)*j/8)) for j in range(9)])
flat('esc',[L]+hs,.14,steel,ew,(0,0,.62),bev=.015);disc('eh',.2,.2,gold,ew,(0,0,.65));disc('ea',.07,1.6,steel,ew,(0,0,.3))
lv=empty('lv',(0,1.733,0),ge)
fk=[(-.13,.28),(-.085,1.85),(-.25,2.1),(-.26,2.5),(-.15,2.52),(-.12,2.26),(.12,2.26),(.15,2.52),(.26,2.5),(.25,2.1),(.085,1.85),(.13,.28),(.45,.2),(.8,.0),(1.0,-.2),(.92,-.42),(.72,-.3),(.42,-.1),(.18,-.2),(-.18,-.2),(-.42,-.1),(-.72,-.3),(-.92,-.42),(-1.0,-.2),(-.8,0),(-.45,.2)]
flat('fork',[fk],.15,steel,lv,(0,0,.62),bev=.03,seg=3);disc('fh',.19,.2,steel,lv,(0,0,.64));disc('fa',.06,1.4,steel,lv,(0,0,.4))
for s in(-1,1):o=flat('pal',[[(-.085,-.25),(.085,-.25),(.085,.22),(-.085,.22)]],.17,ruby,lv,(s*.79,-.34,.62),bev=.015);o.rotation_euler[2]=s*.5
bw=empty('bw',(0,4.8,0),ge);lathe('rim',[(1.5,-.13),(1.74,-.13),(1.77,-.1),(1.77,.1),(1.74,.13),(1.5,.13),(1.47,.1),(1.47,-.1)],gold,bw,(0,0,.1),160)
for i in range(3):o=flat('arm',[[(-.12,.1),(-.075,1.5),(.075,1.5),(.12,.1)]],.12,gold,bw,(0,0,.1),bev=.025);o.rotation_euler[2]=2*pi*i/3
for i in range(14):
    a=2*pi*(i+.5)/14;g=empty('bs',(1.86*cos(a),1.86*sin(a),.1),bw);g.rotation_euler=(0,pi/2,a);disc('w',.1,.2,gold,g,b=.03)
disc('hub',.2,.5,steel,bw,(0,0,.25));disc('rol',.3,.09,steel,bw,(0,0,.62));flat('rarm',[[(-.13,0),(.13,0),(.09,-.68),(-.09,-.68)]],.08,steel,bw,(0,0,.62),bev=.02);disc('ip',.065,.3,ruby,bw,(0,-.62,.62),b=.02);disc('bst',.07,1.9,steel,bw,(0,0,.5))
hsC=bpy.data.curves.new('hair','CURVE');hsC.dimensions='2D';hsC.fill_mode='NONE';hsC.extrude=.045;hsC.bevel_depth=.011;hsC.bevel_resolution=0;hp=hsC.splines.new('POLY');hp.points.add(700);hso=obj('hair',hsC,blued,None,(*BA,.42))
def hair(b):
    for i,q in enumerate(hp.points):
        u=i/700;br=.02*b*sin(pi*u);r=.24+(1.06+br)*u**(1-.05*b);a=2*pi*9*u+(1-u)*b+1.0;q.co=(r*cos(a),r*sin(a),0,1)
stud=flat('stud',[[(-.1,-.09),(.1,-.09),(.1,.09),(-.1,.09)]],.4,steel,None,(BA[0]+1.3*cos(1.0),BA[1]+1.3*sin(1.0),.55),bev=.02)
# bridges
def bridge(P,w,z,h=.28,mt=rhod):
    import itertools
    L=[];n=len(P)
    def nrm(i):
        a=P[max(0,i-1)];b=P[min(n-1,i+1)];dx,dy=b[0]-a[0],b[1]-a[1];l=math.hypot(dx,dy);return(-dy/l,dx/l)
    A=[(P[i][0]+nrm(i)[0]*w[i],P[i][1]+nrm(i)[1]*w[i]) for i in range(n)];D=[(P[i][0]-nrm(i)[0]*w[i],P[i][1]-nrm(i)[1]*w[i]) for i in range(n)]
    def cap(i,s):
        c=P[i];a0=math.atan2(nrm(i)[1],nrm(i)[0]);return[(c[0]+w[i]*cos(a0+s*pi*j/14),c[1]+w[i]*sin(a0+s*pi*j/14)) for j in range(1,14)]
    return flat('br',[A+cap(n-1,-1)+D[::-1]+[ (P[0][0]-w[0]*cos(math.atan2(nrm(0)[1],nrm(0)[0])+(-pi*j/14)),P[0][1]-w[0]*sin(math.atan2(nrm(0)[1],nrm(0)[0])+(-pi*j/14))) for j in range(1,14)]],h,mt,None,(0,0,z),bev=.05,seg=3)
def bez(a,b,c,n=22):return[((1-t)**2*a[0]+2*t*(1-t)*b[0]+t*t*c[0],(1-t)**2*a[1]+2*t*(1-t)*b[1]+t*t*c[1]) for t in[i/n for i in range(n+1)]]
def lin(a,b,n):return[a+(b-a)*i/n for i in range(n+1)]
bridge(bez((-4.45,2.0),(-3.4,3.9),BA),lin(.62,.34,22),1.3);jewel(*BA,1.47);screw(-4.35,2.15,1.5,.24)
flat('ft',[circ(.6)],1.6,satin,None,(-4.4,2.05,.4),bev=.03)
bridge(bez((4.75,2.2),(3.9,2.4),E),lin(.42,.3,22),1.15);jewel(*E,1.32,r=.13);screw(4.7,2.2,1.35,.19);flat('ft',[circ(.4)],1.5,satin,None,(4.72,2.2,.3),bev=.03)
bridge(bez((3.9,-2.95),(2.6,-2.3),T),lin(.45,.3,22),.95);jewel(*T,1.12,r=.13);screw(3.85,-2.9,1.15,.19);flat('ft',[circ(.42)],1.3,satin,None,(3.88,-2.93,.2),bev=.03)
for x,y in((.6,5.0),(4.9,-.6),(1.2,-4.8),(-4.6,-.1),(-4.3,-3.0)):screw(x,y,-.44,.2,a=x)
# hands
def hnd(L,w,z,a):
    g=empty('hd',(0,0,z));g.rotation_euler[2]=-a;flat('h',[[(-w*.6,-L*.18),(w*.6,-L*.18),(w*.42,.0),(w,L*.62),(0,L),(-w,L*.62),(-w*.42,0)]],.07,blued,g,bev=.022);disc('hh',w*1.5,.1,blued,g);return g
hh=hnd(3.7,.2,1.5,2*pi*(7+20/60)/12);mh=hnd(5.6,.16,1.68,2*pi*20/60);disc('cp',.16,.5,gold,None,(0,0,1.62))
# motion: 5 ticks a second
BT=5;A=rad(235)
def state(t):
    x=t*BT+.35;i=math.floor(x);u=x-i;s=-1 if i%2 else 1;b=s*A*sin(pi*u)
    lat=.62*sin(b);l=-math.asin(lat/2.45) if (abs(b)<.76 and u<.3) else -rad(10)*s
    if u>.7 and abs(b)<.76:l=-rad(10)*s
    k=min(1,u/.16);k=k*k*(3-2*k);return b,l,rad(17)-rad(12)*(i-1+k)
mesh=lambda th,na,ph,nb:ph+pi+pi/nb-(na/nb)*(th-ph)
aT=math.atan2(E[1]-T[1],E[0]-T[0]);aC=math.atan2(T[1],T[0]);aB=math.atan2(-B[1],-B[0])
for q in range(-4,(NF+1)*4+1):
    f=q/4;b,l,e=state(f/FPS);er=rad(60)+e;tA=mesh(er,16,aT+pi,56);cA=mesh(tA,16,aC+pi,64);bA=mesh(cA,16,aB+pi,80)
    for o,a in((bw,b),(lv,l),(ew,e),(gt,tA),(gc,cA),(gb,bA)):o.rotation_euler[2]=a;o.keyframe_insert('rotation_euler',index=2,frame=f)
for a in bpy.data.actions:
    try:cs=a.fcurves
    except AttributeError:cs=[c for l in a.layers for s in l.strips for b in s.channelbags for c in b.fcurves]
    for c in cs:
        for k in c.keyframe_points:k.interpolation='LINEAR'
# light: soft boxes over a dark room
wd=bpy.data.worlds.new('w');S.world=wd;wd.use_nodes=True;wd.node_tree.nodes['Background'].inputs[0].default_value=(.02,.027,.04,1);wd.node_tree.nodes['Background'].inputs[1].default_value=1
def area(loc,tgt,sx,sy,pw,c):
    d=bpy.data.lights.new('a','AREA');d.shape='RECTANGLE';d.size,d.size_y=sx,sy;d.energy=pw;d.color=c;o=bpy.data.objects.new('a',d);S.collection.objects.link(o);o.location=loc;aim(o,tgt)
from mathutils import Vector
def aim(o,t):o.rotation_euler=(Vector(t)-Vector(o.location)).to_track_quat('-Z','Y').to_euler()
area((-13,9,17),(0,0,0),9,14,4200,(1,.93,.84));area((14,12,11),(0,1,0),3,16,2600,(.72,.86,1));area((2,-17,10),(0,0,0),16,3,1100,(1,.86,.7));area((0,20,7),(0,0,0),20,3,1500,(.85,.92,1));area((-3,-6,24),(0,0,0),7,7,900,(1,.96,.9))
cam=bpy.data.cameras.new('c');C=bpy.data.objects.new('c',cam);S.collection.objects.link(C);S.camera=C;cam.sensor_fit='VERTICAL';cam.sensor_height=36;cam.dof.use_dof=True;cam.dof.aperture_fstop=1.0
ez=lambda x:x*x*x*(x*(6*x-15)+10)
def camera(f):
    p=max(0,min(1,f/NF));q=ez(max(0,min(1,(p-.12)/.88)));mix=lambda a,b:a+(b-a)*q
    C.location=(mix(-5.4,1.2),mix(-4.3,-22)+.6*p,mix(7.2,41));t=(mix(-.55,0),mix(2.75,1.3),mix(.45,.2));aim(C,t);cam.lens=mix(58,58)
    fd=(Vector((mix(BA[0],0),mix(BA[1]-.3,0),.4))-C.location).length;cam.dof.focus_distance=fd;cam.dof.aperture_fstop=mix(.17,.14)
def go(f,out):
    hair(state(f/FPS)[0]/A);camera(f);S.frame_set(f);S.render.filepath=out;bpy.ops.render.render(write_still=True)
if sys.argv[1]=='still':
    for f in sys.argv[2:]:go(int(f),os.path.abspath(f'still_{f}.png'))
else:
    os.makedirs('fr',exist_ok=True)
    for f in range(int(sys.argv[2]),int(sys.argv[3])):
        p=os.path.abspath(f'fr/{f:04d}.png')
        if not os.path.exists(p):go(f,p)
