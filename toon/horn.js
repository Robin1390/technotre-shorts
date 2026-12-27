// Test scene: how a train horn works. Pull the lever, air rushes in, the metal diaphragm shakes, the bell makes it loud.
import {THREE,V,cl,ss,mix,back,rnd,PAL,mat,add,inst,box,cyl,ball,cap,tube,cutLathe,stage,scenery,wheel,gauge,hand,golu,arrow,puffs,caption} from './toonkit.js';
const {o,g,R,S,C,L}=stage(34);scenery(S,-7);
const T=new THREE.Group();S.add(T);
// loco roof
add(T,box(30,3,7,.5),PAL.red,0,-5.2,-1,6);add(T,box(30.1,.45,7.1,.1),PAL.cream,0,-5.9,-1,4);add(T,box(30,.3,5.6,.1),PAL.grey,0,-3.6,-1,5);inst(T,ball(.1,10),PAL.steel,30,(q,i)=>q.position.set(-9+i*.62,-4.15,2.45),2);
for(const x of[-2.1,1.6]){add(T,box(.5,2.5,.7,.08),PAL.dark,x,-2.4,-.7);add(T,box(1.4,.3,1.5,.08),PAL.dark,x,-3.4,-.5)}
// horn, axis x
const H=new THREE.Group();H.position.y=.4;T.add(H);
cutLathe(H,[[-2.6,.3],[-2.6,2],[-2.3,2.15],[-1.1,2.15],[-1.1,1.85],[-2.3,1.85],[-2.35,.3]],PAL.blue,PAL.gold);
for(const x of[-2.35,-1.0])cutLathe(H,[[x-.14,1.95],[x-.14,2.42],[x+.14,2.42],[x+.14,1.95]],PAL.gold,PAL.yellow);
const pr=x=>x<.2?.62:.62+1.75*Math.pow((x-.2)/4.3,2.5);const out=[],inn=[];for(let i=0;i<=26;i++){const x=mix(-1.45,4.5,i/26);out.push([x,pr(x)+.17]);inn.unshift([x,pr(x)])}cutLathe(H,[...out,...inn],PAL.gold,PAL.yellow);
cutLathe(H,[[-1.1,.8],[-1.1,2.1],[-.88,2.1],[-.88,.8]],PAL.blue,PAL.gold);
const dia=new THREE.Group();H.add(dia);const dm=add(dia,cyl(1.86,.1,56),PAL.steel,0,0,0,4);dm.rotation.z=Math.PI/2;
// pink air in the drum
const air=add(H,new THREE.CylinderGeometry(1.78,1.78,.62,48),PAL.pink,-1.94,0,-.02,0);air.rotation.z=Math.PI/2;
const bub=inst(H,ball(.1,10),PAL.lpink,26,q=>{},0);const rings=[0,1,2,3,4].map(()=>{const m=new THREE.Mesh(new THREE.TorusGeometry(1,.09,12,60),new THREE.MeshBasicMaterial({color:PAL.lpink,transparent:true}));m.rotation.y=Math.PI/2;H.add(m);return m});
// pipe and valve
const pts=[V(-2.45,.4,0),V(-3.2,.4,0),V(-3.8,-.1,0),V(-3.8,-1.2,0)];add(T,tube(pts,.34),PAL.steel);for(const y of[-.35,-1.15])add(T,cyl(.5,.2),PAL.gold,-3.8,y,0);const flow=add(T,tube(pts,.35),PAL.pink,0,0,.03,0);add(T,box(1.7,1.3,1.4,.15),PAL.gold,-3.8,-1.95,0);const win=add(T,box(1.1,.75,.1,.05),PAL.ink,-3.8,-1.95,.72,3);const gate=add(T,box(.95,.26,.08,.03),PAL.red,-3.8,-1.95,.8,2);add(T,cyl(.34,1.1),PAL.steel,-3.8,-3.05,0);
const lev=new THREE.Group();lev.position.set(-3.8,-1.95,.95);T.add(lev);add(lev,cyl(.2,.4),PAL.steel,0,0,0,4).rotation.x=Math.PI/2;add(lev,box(.26,2.3,.2,.08),PAL.steel,0,1.05,.15);add(lev,ball(.42),PAL.red,0,2.35,.15);
const gg=gauge(T,.62);gg.position.set(-1.72,3.35,.4);add(T,cyl(.12,.7),PAL.steel,-1.72,2.65,0,4);
const hd=hand(S);const G=golu(S);G.position.set(3.7,-3.4,1.6);
const M=new THREE.Object3D();
function frame(t){
 const pull=ss(.5,.95,t),fill=ss(.9,1.5,t),on=ss(1.4,1.7,t),z=t<3?0:1;
 lev.rotation.z=mix(.3,-.6,pull);gate.position.y=-1.95+.32*pull;flow.visible=fill>.02;flow.geometry.setDrawRange(0,Math.floor(60*fill)*120);air.scale.setScalar(1);air.visible=fill>.6;gg.set(.12+.7*fill+.03*Math.sin(t*50)*on);
 const vib=on*.15*Math.sin(t*2*Math.PI*9);dia.position.x=-1.55+vib;
 for(let i=0;i<26;i++){const a=rnd(i)*6.28,r=1.5*Math.sqrt(rnd(i+9));M.position.set(-1.72+.03,Math.cos(a)*r+.12*Math.sin(t*6+i),Math.abs(Math.sin(a))*0+.05+.0);M.position.x=mix(-2.2,-1.72,rnd(i+4));M.position.z=.12;M.scale.setScalar(fill>.6?.6+.9*rnd(i+2):0);M.updateMatrix();bub.setMatrixAt(i,M.matrix)}bub.instanceMatrix.needsUpdate=true;
 rings.forEach((m,i)=>{const u=((t*1.5+i/5)%1),x=mix(-1.2,7.6,u);m.visible=on>.3;m.position.x=x;const r=x<4.5?pr(x)*.86:2.05+(x-4.5)*.55;m.scale.set(r,r,1);m.material.opacity=x<4.5?1:cl(1-(x-4.5)/3)});
 const w=lev.localToWorld(V(0,2.35,.2));hd.position.copy(w).add(V(-.62,-.95,.25));hd.rotation.set(-.2,0,-.6);hd.grip(.75);hd.visible=t<3;
 G.pose(mix(.3,2.6,on)+.12*Math.sin(t*14)*on,mix(.3,2.6,on)-.12*Math.sin(t*14)*on);G.mouth(on);G.head.rotation.z=.08*Math.sin(t*5);G.position.y=-3.4+.16*Math.abs(Math.sin(t*9))*on;G.look(-1,.4);
 const sh=on*.045;C.position.set(mix(.2,-.4,ss(0,3,t))+sh*Math.sin(t*61),1.1+sh*Math.sin(t*47),mix(33.5,31,ss(0,3,t)));C.lookAt(.15,.35,0);C.updateMatrixWorld();
 R.render(S,C);g.drawImage(R.domElement,0,0);caption(g,t<1.4?'Lever *khincho*...':'Hawa se *plate* |*kaanpne* lagi!')}
await document.fonts.load('800 60px Baloo','a');await document.fonts.load('800 60px Baloo','अ');
window.shot=t=>{frame(t);return o.toDataURL('image/jpeg',.92)};window.ready=1;
