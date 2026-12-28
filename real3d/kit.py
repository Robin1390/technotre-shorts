# Shared Blender helpers for the realistic Shorts: from kit import *
import bpy,math,sys,os,random
from math import sin,cos,pi,exp,radians as rad
from mathutils import Vector
W,H,SPP=int(os.environ.get('W',540)),int(os.environ.get('H',960)),int(os.environ.get('SPP',4));FPS=24
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;S.render.engine='CYCLES';cy=S.cycles;cy.device='CPU';cy.samples=SPP;cy.use_adaptive_sampling=True;cy.adaptive_threshold=.04;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.max_bounces=4;cy.diffuse_bounces=2;cy.glossy_bounces=3;cy.transmission_bounces=3;cy.caustics_reflective=cy.caustics_refractive=False;cy.sample_clamp_indirect=4
S.render.resolution_x,S.render.resolution_y,S.render.resolution_percentage=W,H,100;S.render.fps=FPS;S.render.use_persistent_data=True;S.render.use_motion_blur=True;S.render.motion_blur_shutter=.45;S.render.image_settings.file_format='PNG'
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
cl=lambda x,a=0,b=1:min(b,max(a,x))
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(cl((x-a)/(b-a)))
mix=lambda a,b,t:a+(b-a)*t
# material. bump = (kind, scale, strength), kind: brush, noise, twist. vary = colour variation 0..1
def mat(n,c,r=.25,m=1.,bump=None,vary=0,**k):
    M=bpy.data.materials.new(n);M.use_nodes=True;T=M.node_tree;b=T.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m
    for q,v in k.items():b.inputs[q.replace('_',' ')].default_value=v
    if bump:
        kind,sc,st=bump;tc=T.nodes.new('ShaderNodeTexCoord');mp=T.nodes.new('ShaderNodeMapping');bp=T.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=st;bp.inputs['Distance'].default_value=.03;T.links.new(tc.outputs['Object'],mp.inputs[0])
        if kind=='twist':x=T.nodes.new('ShaderNodeTexWave');mp.inputs['Rotation'].default_value=(0,rad(35),rad(35));x.inputs['Scale'].default_value=sc;out=x.outputs[1]
        else:
            x=T.nodes.new('ShaderNodeTexNoise');x.inputs['Scale'].default_value=1 if kind=='brush' else sc;x.inputs['Detail'].default_value=5;out=x.outputs[0]
            if kind=='brush':mp.inputs['Scale'].default_value=(sc*14,sc*14,sc*.4)
        T.links.new(mp.outputs[0],x.inputs[0]);T.links.new(out,bp.inputs['Height']);T.links.new(bp.outputs[0],b.inputs['Normal'])
        if vary:
            cr=T.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.3;cr.color_ramp.elements[1].position=.72;cr.color_ramp.elements[0].color=(*[v*(1-vary) for v in c],1);cr.color_ramp.elements[1].color=(*[min(1,v*(1+vary)) for v in c],1);T.links.new(out,cr.inputs[0]);T.links.new(cr.outputs[0],b.inputs['Base Color'])
    return M
def glow(n,c,s):
    M=bpy.data.materials.new(n);M.use_nodes=True;T=M.node_tree;T.nodes.clear();e=T.nodes.new('ShaderNodeEmission');o=T.nodes.new('ShaderNodeOutputMaterial');e.inputs[0].default_value=(*c,1);e.inputs[1].default_value=s;T.links.new(e.outputs[0],o.inputs[0]);return M
def obj(n,d,m,p=None,loc=(0,0,0),rot=(0,0,0)):
    o=bpy.data.objects.new(n,d);S.collection.objects.link(o);o.location=loc;o.rotation_euler=rot;o.parent=p
    if m:d.materials.append(m)
    return o
def empty(n,loc=(0,0,0),p=None):o=bpy.data.objects.new(n,None);S.collection.objects.link(o);o.location=loc;o.parent=p;return o
def box(sx,sy,sz,m,loc=(0,0,0),p=None,bev=.03,rot=(0,0,0)):
    x,y,z=sx/2,sy/2,sz/2;M=bpy.data.meshes.new('b');M.from_pydata([(a*x,b*y,c*z) for a in(-1,1) for b in(-1,1) for c in(-1,1)],[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]);o=obj('b',M,m,p,loc,rot)
    if bev:
        q=o.modifiers.new('v','BEVEL');q.width=min(bev,x*.9,y*.9,z*.9);q.segments=2
        for f in M.polygons:f.use_smooth=True
        w=o.modifiers.new('n','WEIGHTED_NORMAL');w.keep_sharp=True
    return o
def flat(loops,d,m,p=None,loc=(0,0,0),bev=.018,seg=2,rot=(0,0,0)):
    c=bpy.data.curves.new('f','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=max(.001,d/2-bev);c.bevel_depth=bev;c.bevel_resolution=seg;c.offset=-bev
    for L in loops:
        s=c.splines.new('POLY');s.points.add(len(L)-1);s.use_cyclic_u=True
        for q,(x,y) in zip(s.points,L):q.co=(x,y,0,1)
    return obj('f',c,m,p,loc,rot)
circ=lambda r,x=0,y=0,n=64:[(x+r*cos(2*pi*i/n),y+r*sin(2*pi*i/n)) for i in range(n)]
def lathe(prof,m,p=None,loc=(0,0,0),N=64,rot=(0,0,0)):
    v=[];f=[];k=len(prof)
    for i in range(N):a=2*pi*i/N;v+=[(r*cos(a),r*sin(a),z) for r,z in prof]
    for i in range(N):
        for j in range(k):f.append((i*k+j,((i+1)%N)*k+j,((i+1)%N)*k+(j+1)%k,i*k+(j+1)%k))
    M=bpy.data.meshes.new('l');M.from_pydata(v,[],f)
    for q in M.polygons:q.use_smooth=True
    o=obj('l',M,m,p,loc,rot);e=o.modifiers.new('e','EDGE_SPLIT');e.split_angle=rad(32);return o
def disc(r,h,m,p=None,loc=(0,0,0),b=.03,rot=(0,0,0),N=64):return lathe([(1e-4,-h/2),(r-b,-h/2),(r,-h/2+b),(r,h/2-b),(r-b,h/2),(1e-4,h/2)],m,p,loc,N,rot)
def bolt(m,loc,p=None,r=.09,rot=(0,0,0)):
    g=empty('bo',loc,p);g.rotation_euler=rot;disc(r*1.5,.03,m,g,(0,0,.015),b=.008,N=24);flat([circ(r,n=6)],.09,m,g,(0,0,.07),bev=.015);return g
def wire(paths,r,m,p=None,res=2):  # round cable through points; returns object, change with setw
    c=bpy.data.curves.new('w','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=res
    for P in paths:s=c.splines.new('POLY');s.points.add(len(P)-1)
    o=obj('w',c,m,p);setw(o,paths);return o
def setw(o,paths):
    for s,P in zip(o.data.splines,paths):
        for q,v in zip(s.points,P):q.co=(*v,1)
def aim(o,t):o.rotation_euler=(Vector(t)-Vector(o.location)).to_track_quat('-Z','Y').to_euler()
def area(loc,t,sx,sy,pw,c,p=None):
    d=bpy.data.lights.new('a','AREA');d.shape='RECTANGLE';d.size,d.size_y=sx,sy;d.energy=pw;d.color=c;o=bpy.data.objects.new('a',d);S.collection.objects.link(o);o.location=loc;aim(o,t);o.parent=p;return o
def world(c,s=1):
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(*c,1);b.inputs[1].default_value=s
def camera(fstop=.3):
    d=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',d);S.collection.objects.link(o);S.camera=o;d.sensor_fit='VERTICAL';d.sensor_height=36;d.dof.use_dof=True;d.dof.aperture_fstop=fstop;return o
def linear():  # straight lines between keyframes, needed for true motion blur
    for a in bpy.data.actions:
        for l in a.layers:
            for s in l.strips:
                for b in s.channelbags:
                    for c in b.fcurves:
                        for k in c.keyframe_points:k.interpolation='LINEAR'
def main(per_frame):  # python3 scene.py still 0 20 | vid 0 72 ; frames already in fr/ are skipped
    def go(f,out):S.frame_set(f);per_frame(f);S.render.filepath=out;bpy.ops.render.render(write_still=True)
    if sys.argv[1]=='still':
        for f in sys.argv[2:]:go(int(f),os.path.abspath(f'still_{f}.png'))
    else:
        d=os.environ.get('OUT','fr');os.makedirs(d,exist_ok=True)
        for f in range(int(sys.argv[2]),int(sys.argv[3])):
            p=os.path.abspath(f'{d}/{f:04d}.png')
            if not os.path.exists(p):go(f,p)
