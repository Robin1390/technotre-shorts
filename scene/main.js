import * as THREE from 'three';import {W} from './words.js';
const V=(x,y,z)=>new THREE.Vector3(x,y,z),cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)},mix=(a,b,t)=>a+(b-a)*t;
const h=(n)=>{const s=Math.sin(n*127.1+11.7)*43758.5453;return s-Math.floor(s)};
const o=document.getElementById('o'),g=o.getContext('2d');
const R=new THREE.WebGLRenderer({antialias:true});R.setSize(1080,1920,false);R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFShadowMap;R.toneMapping=THREE.ACESFilmicToneMapping;
const S=new THREE.Scene(),C=new THREE.PerspectiveCamera(50,9/16,.3,3000);S.fog=new THREE.Fog(0x8f948c,180,1100);
const tex=await new THREE.TextureLoader().loadAsync('sky.jpg');tex.colorSpace=THREE.SRGBColorSpace;tex.wrapS=THREE.RepeatWrapping;
const sky=new THREE.Mesh(new THREE.SphereGeometry(1500,48,32),new THREE.MeshBasicMaterial({map:tex,side:THREE.BackSide,fog:false}));S.add(sky);
const hemi=new THREE.HemisphereLight(0xaac0d8,0x4a4a34,1.5),sun=new THREE.DirectionalLight(0xffe2b4,3.2);S.add(hemi,sun,sun.target);sun.position.set(110,150,120);sun.target.position.set(0,50,0);
sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-95,right:95,top:95,bottom:-95,near:10,far:420});sun.shadow.bias=-.0006;sun.shadow.normalBias=.15;
// ground
const gh=(x,z)=>{const r=Math.hypot(x,z);return ss(30,240,r)*(9*Math.sin(x*.011+1)+8*Math.cos(z*.013)+4*Math.sin((x+z)*.03))-ss(200,900,r)*0+ss(300,1000,r)*24*Math.sin(Math.atan2(z,x)*5+1)};
{const G=new THREE.PlaneGeometry(2400,2400,220,220);G.rotateX(-Math.PI/2);const p=G.attributes.position,c=[];for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i);p.setY(i,gh(x,z));const f=Math.sin(x*.02+Math.sin(z*.013)*2)*Math.cos(z*.017)>0.1,n=.8+.4*h(i);const k=f?[.20,.25,.09]:[.33,.31,.13];c.push(k[0]*n,k[1]*n,k[2]*n)}G.setAttribute('color',new THREE.Float32BufferAttribute(c,3));G.computeVertexNormals();const m=new THREE.Mesh(G,new THREE.MeshStandardMaterial({vertexColors:true,roughness:1}));m.receiveShadow=true;S.add(m)}
{const N=420,a=new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1,1),new THREE.MeshStandardMaterial({color:0xffffff,roughness:1,flatShading:true}),N*2),M=new THREE.Matrix4();let k=0;for(let i=0;i<N;i++){const q=h(i)*6.283,r=95+h(i+900)*520,cx=Math.cos(q)*r,cz=Math.sin(q)*r;if(cz>30&&Math.abs(cx)<70)continue;const s=3+3.5*h(i+50);for(let j=0;j<2;j++){M.compose(V(cx+j*1.6,gh(cx,cz)+s*(.7+j*.8),cz),new THREE.Quaternion().setFromEuler(new THREE.Euler(i,j,i*2)),V(s*(1-j*.3),s*(1.05-j*.25),s*(1-j*.3)));a.setMatrixAt(k,M);a.setColorAt(k,new THREE.Color().setHSL(.24+.05*h(i),.35,.13+.07*h(i+7)));k++}}a.count=k;a.castShadow=true;S.add(a)}
const std=(c,r=.5,m=0)=>new THREE.MeshStandardMaterial({color:c,roughness:r,metalness:m});
const add=(p,geo,mat,x=0,y=0,z=0)=>{const m=new THREE.Mesh(geo,mat);m.position.set(x,y,z);m.castShadow=m.receiveShadow=true;p.add(m);return m};
{const H=new THREE.Group();H.position.set(38,0,16);H.rotation.y=.5;S.add(H);add(H,new THREE.BoxGeometry(13,5,8),std(0x9c4a35,.9),0,2.5);const r=add(H,new THREE.CylinderGeometry(.01,6,4,4,1),std(0x3a3f47,.8),0,7);r.rotation.y=Math.PI/4;r.scale.set(1.6,1,1);for(const x of[-4,0,4])add(H,new THREE.BoxGeometry(1.5,1.7,.2),new THREE.MeshBasicMaterial({color:0xffd58a}),x,2.7,4.05)}
// turbine
const BL=40,HUB=70,ZR=5.4,NS=34,NA=18;
const prof=u=>{const chord=u<.06?1.7:u<.2?mix(1.7,4.1,ss(.06,.2,u)):mix(4.1,.75,Math.pow((u-.2)/.8,.8)),th=u<.06?1.7:mix(1.5,.1,Math.pow(cl((u-.06)/.94),.4));return[chord,Math.min(th,chord)]};
function bladeBase(u0,u1){const P=[],I=[],Cc=[];for(let i=0;i<=NS;i++){const u=mix(u0,u1,i/NS),[c,t]=prof(u),tw=.22*(1-u)*(1-u);for(let j=0;j<NA;j++){const a=j/NA*6.2832,cs=Math.cos(a),k=ss(.05,.2,u);let x=cs*c/2+k*c*.12,z=Math.sin(a)*t/2*mix(1,(.55+.45*cs),k);P.push(x*Math.cos(tw)-z*Math.sin(tw),u*BL+1.2,x*Math.sin(tw)+z*Math.cos(tw));const red=(u>.72&&u<.82)||u>.91;Cc.push(...(red?[.72,.03,.02]:[.86,.87,.88]))}}
for(let i=0;i<NS;i++)for(let j=0;j<NA;j++){const a=i*NA+j,b=i*NA+(j+1)%NA,c=a+NA,d=b+NA;I.push(a,c,b,b,c,d)}
const cap=NS*NA;for(let j=1;j<NA-1;j++){I.push(cap,cap+j+1,cap+j);I.push(0,j,j+1)}const G=new THREE.BufferGeometry();G.setAttribute('position',new THREE.Float32BufferAttribute(P,3));G.setAttribute('color',new THREE.Float32BufferAttribute(Cc,3));G.setIndex(I);G.userData.base=P.slice();return G}
function deform(G,p,b){const q=G.userData.base,a=G.attributes.position,c=Math.cos(p),s=Math.sin(p);for(let i=0;i<a.count;i++){const x=q[i*3],y=q[i*3+1],z=q[i*3+2],u=y/BL;a.setXYZ(i,x*c+z*s,y-Math.abs(b)*.12*u*u*u,-x*s+z*c-b*u*u)}a.needsUpdate=true;G.computeVertexNormals()}
const bm=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.38,side:THREE.DoubleSide});
const gm=[.34,.24,.16,.1,.06].map(q=>new THREE.MeshStandardMaterial({vertexColors:true,roughness:.5,transparent:true,opacity:q,depthWrite:false,side:THREE.DoubleSide}));
const white=std(0xdfe3e6,.42),dark=std(0x30363c,.5,.6);
const T=new THREE.Group();S.add(T);const BRK=30;
const tr=y=>mix(2.5,1.45,y/HUB);
const low=new THREE.Group();T.add(low);add(low,new THREE.CylinderGeometry(tr(BRK),tr(0),BRK,40,1),white,0,BRK/2);add(low,new THREE.CylinderGeometry(4,4.6,1.4,32),std(0x8b8b84,.95),0,.4);add(low,new THREE.BoxGeometry(1.2,2.6,.3),dark,0,2.2,2.45);
for(const y of[22])add(low,new THREE.CylinderGeometry(tr(y)+.07,tr(y)+.07,.35,40),std(0xb9bec2,.5),0,y);
const up=new THREE.Group();up.position.y=BRK;T.add(up);add(up,new THREE.CylinderGeometry(tr(HUB),tr(BRK),HUB-BRK-1.5,40,1),white,0,(HUB-BRK-1.5)/2);add(up,new THREE.CylinderGeometry(tr(48)+.07,tr(48)+.07,.35,40),std(0xb9bec2,.5),0,18);
const nac=new THREE.Group();nac.position.y=HUB-BRK;up.add(nac);
{const s=new THREE.Shape(),w=2.1,hh=2,r=.7;s.moveTo(-w+r,-hh);s.lineTo(w-r,-hh);s.quadraticCurveTo(w,-hh,w,-hh+r);s.lineTo(w,hh-r);s.quadraticCurveTo(w,hh,w-r,hh);s.lineTo(-w+r,hh);s.quadraticCurveTo(-w,hh,-w,hh-r);s.lineTo(-w,-hh+r);s.quadraticCurveTo(-w,-hh,-w+r,-hh);const G=new THREE.ExtrudeGeometry(s,{depth:11,bevelEnabled:true,bevelSize:.25,bevelThickness:.4,bevelSegments:3});G.translate(0,0,-8);add(nac,G,white);add(nac,new THREE.BoxGeometry(2.6,.7,2.4),dark,0,2.5,-5.5);for(const s of[-1,1])for(let i=0;i<4;i++)add(nac,new THREE.BoxGeometry(.1,.16,2.6),dark,s*2.38,.7-i*.42,-4.6);add(nac,new THREE.BoxGeometry(4.75,.5,9),std(0xc0281c,.5),0,-1.1,-2.8)}
const shaft=add(nac,new THREE.CylinderGeometry(1.15,1.15,1.6,28),dark,0,0,3.9);shaft.rotation.x=Math.PI/2;
const beacon=add(nac,new THREE.SphereGeometry(.38,16,12),new THREE.MeshBasicMaterial({color:0xff2010}),0,3.1,-5.5);
const rot=new THREE.Group();rot.position.z=ZR;nac.add(rot);
{const G=new THREE.SphereGeometry(2.05,40,28);G.scale(1,1,1.35);add(rot,G,white,0,0,.3);for(let i=0;i<3;i++){const b=new THREE.Group();b.rotation.z=-i*2.0944;rot.add(b);const c=add(b,new THREE.CylinderGeometry(1.02,1.1,.7,30),dark,0,1.9,0);for(let k=0;k<14;k++){const a=k/14*6.283;add(b,new THREE.CylinderGeometry(.07,.07,.2,6),std(0xb0b5ba,.3,.8),Math.cos(a)*.95,2.32,Math.sin(a)*.95)}}}
const full=bladeBase(0,1),stub=bladeBase(0,.56),tipG=bladeBase(.56,1);
const blades=[0,1,2].map(i=>{const m=new THREE.Mesh(i==0?full.clone():full,bm);if(i==0)m.geometry.userData.base=full.userData.base;m.rotation.z=-i*2.0944;m.castShadow=m.receiveShadow=true;rot.add(m);return m});const G0=blades[0].geometry;
const mark=add(rot,new THREE.BoxGeometry(.01,.01,.01),white);
const ghosts=gm.map(m=>{const q=new THREE.Group();q.position.z=ZR;nac.add(q);const bs=[0,1,2].map(i=>{const b=new THREE.Mesh(i==0?G0:full,m);b.rotation.z=-i*2.0944;q.add(b);return b});q.bs=bs;return q});
const tip=new THREE.Mesh(tipG,bm);tip.castShadow=true;S.add(tip);deform(tipG,0,0);{const a=tipG.attributes.position;for(let i=0;i<a.count;i++)a.setY(i,a.getY(i)-31);tipG.computeVertexNormals()}
// background turbines
const bg=[[-210,-330],[190,-420],[-60,-560],[330,-300]].map(([x,z],i)=>{const q=new THREE.Group();q.position.set(x,gh(x,z),z);S.add(q);const a=new THREE.Mesh(new THREE.CylinderGeometry(1.45,2.5,HUB,16),white);a.position.y=HUB/2;const r=new THREE.Group();r.position.set(0,HUB,ZR);const n=new THREE.Mesh(new THREE.BoxGeometry(4,4,11),white);n.position.set(0,HUB,-1);q.add(a,n,r);for(let k=0;k<3;k++){const b=new THREE.Mesh(bgB(),bm);b.rotation.z=-k*2.0944+i;r.add(b)}return q});
function bgB(){if(!bgB.g){bgB.g=bladeBase(0,1);deform(bgB.g,1.5,0)}return bgB.g}
// particles
const PN=260,pm=new THREE.InstancedMesh(new THREE.BoxGeometry(1,1,1),new THREE.MeshStandardMaterial({color:0xffffff,roughness:.6}),PN);pm.castShadow=true;pm.frustumCulled=false;S.add(pm);const sp=new THREE.InstancedMesh(new THREE.BoxGeometry(1,1,1),new THREE.MeshBasicMaterial({color:0xffc060,toneMapped:false}),PN);sp.frustumCulled=false;S.add(sp);
for(let i=0;i<PN;i++)pm.setColorAt(i,new THREE.Color(i%5==0?0xa81810:i%3?0xd8dcde:0x555b60));
const puff=(()=>{const c=document.createElement('canvas');c.width=c.height=128;const x=c.getContext('2d');for(let i=0;i<26;i++){const a=h(i)*6.28,r=h(i+40)*34,X=64+Math.cos(a)*r,Y=64+Math.sin(a)*r,q=14+h(i+9)*16,gr=x.createRadialGradient(X,Y,0,X,Y,q);gr.addColorStop(0,'rgba(255,255,255,.28)');gr.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=gr;x.fillRect(0,0,128,128)}return new THREE.CanvasTexture(c)})();
const smoke=[...Array(44)].map((_,i)=>{const s=new THREE.Sprite(new THREE.SpriteMaterial({map:puff,transparent:true,depthWrite:false,color:0x2b2d30,rotation:h(i)*6}));S.add(s);return s});
const glow=(()=>{const c=document.createElement('canvas');c.width=c.height=64;const x=c.getContext('2d'),q=x.createRadialGradient(32,32,0,32,32,32);q.addColorStop(0,'rgba(255,255,255,1)');q.addColorStop(.25,'rgba(255,255,255,.4)');q.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=q;x.fillRect(0,0,64,64);const s=new THREE.Sprite(new THREE.SpriteMaterial({map:new THREE.CanvasTexture(c),blending:THREE.AdditiveBlending,depthWrite:false,color:0xff3018}));s.scale.set(7,7,1);S.add(s);return s})();
// wind streaks
const NW=30,NK=22,wm=new THREE.InstancedMesh(new THREE.BoxGeometry(1,1,1),new THREE.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.92,toneMapped:false}),NW*NK);wm.frustumCulled=false;S.add(wm);
for(let i=0;i<NW*NK;i++)wm.setColorAt(i,new THREE.Color(1,1,1));
const M=new THREE.Matrix4(),Q=new THREE.Quaternion(),col=new THREE.Color();
const cuts=[0,4.1,7.72,12.26,18.2,20.02,23.15,27.8,99];
const IMP=22.08;const Wv=(p)=>{const v=p.clone().project(C);return[(v.x+1)*540,(1-v.y)*960,v.z]};
function frame(t){
 let s=0;while(t>=cuts[s+1])s++;const k=t-cuts[s],D=cuts[s+1]-cuts[s];
 let ang=0,om=0,pitch=0,bend=0,shake=0,sm=0,spk=0,storm=1,fall=0,broken=false,wind=0,red=0;
 up.rotation.set(0,0,0);T.position.set(0,0,0);T.rotation.set(0,0,0);C.fov=50;let cp,ct;
 if(s==0){om=6.2+k*.5;ang=6.2*k+.25*k*k+.5;bend=3+.5*Math.sin(k*9);shake=.5;sm=1;spk=1;cp=V(mix(24,17,k/D),mix(5,8,k/D),mix(86,62,k/D));ct=V(1,mix(56,64,k/D),0);C.fov=62;red=1}
 else if(s==1){om=8.4;ang=8.4*k;bend=3.2;shake=.6;sm=1;spk=1.4;const a=mix(.95,.55,k/D);cp=V(Math.sin(a)*27,HUB+mix(1,5,k/D),Math.cos(a)*27+3);ct=V(0,HUB-.5,1);C.fov=54;red=1}
 else if(s==2){const e=cl((k-1.1)/2.6),w0=1.9;ang=w0*(k<1.1?k:1.1+2.6*(e-e*e*e/3*1.0-0*e))*1+.3;if(k>=1.1){ang=.3+w0*1.1+w0*2.6*(e-e*e+e*e*e/3)}om=w0*(1-e)*(1-e);pitch=1.5*ss(1.4,3.3,k);bend=1.6*(1-e);cp=V(mix(-34,-14,k/D),mix(34,24,k/D),mix(128,140,k/D));ct=V(0,54,0);}
 else if(s==3){ang=0;pitch=-1.44*ss(1.9,3.0,k);bend=.8*(1-ss(1.9,3,k));wind=1;const a=mix(.6,.13,ss(.8,3.4,k));cp=V(Math.sin(a)*25,HUB+13+k*.4,Math.cos(a)*25+ZR);ct=V(0,HUB+8.5,ZR-1);C.fov=50}
 else if(s==4){ang=.05*Math.sin(k*3);const j=ss(.15,.55,k);pitch=-.42*j+(k>.5?.035*Math.sin(k*70)*Math.exp(-(k-.5)*1.2):0);spk=k>.5?2:0;wind=1;shake=k>.5?.5*Math.exp(-(k-.5)*2):0;cp=V(mix(11,9.5,k/D),HUB+7,ZR+mix(14.5,12,k/D));ct=V(0,HUB+3,ZR);red=k>.5?1:0}
 else if(s==5){const slow=t<IMP-.35?1:t<IMP?mix(1,.35,(t-IMP+.35)/.35):.35;const q=IMP-t;/*angle so blade0 at bottom at IMP*/ang=q>0?Math.PI-(q>.35?4.6*(q-.35)+.35*3.1:q*3.1):Math.PI+(-q)*1.5;om=q>.35?4.6:q>0?3:1.5;bend=t<IMP?mix(1.2,5.05,ss(20.1,IMP,t)):2.2;broken=t>=IMP;shake=broken?2.2*Math.exp(q*3):.35;cp=V(mix(74,50,ss(0,2,k)),mix(40,38,k/D),mix(40,26,ss(0,2,k)));ct=V(0,mix(50,37,ss(0,2,k)),1);C.fov=64;red=1}
 else if(s==6){broken=true;fall=cl((t-25.2)/1.9);fall=fall*fall*(.55+.45*fall);om=mix(3,.5,k/D);ang=3.6+2.6*k-.28*k*k;bend=2;sm=1;shake=.4+(t>27.1?2.4*Math.exp(-(t-27.1)*4):0)+(t>25.2?1*Math.exp(-(t-25.2)*4):0);cp=V(mix(74,84,k/D),mix(17,11,k/D),mix(92,100,k/D));ct=V(mix(-6,-14,ss(2,4,k)),mix(50,32,ss(2,4,k)),-4);C.fov=52}
 else{storm=.75;ang=0;pitch=1.5;cp=V(mix(-26,-10,ss(0,6,k)),mix(9,16,ss(0,6,k)),mix(74,122,ss(0,6,k)));ct=V(0,mix(58,56,ss(0,6,k)),0);C.fov=54;ang=.03*Math.sin(k*1.3)}
 const sh=shake*.35;cp.x+=sh*Math.sin(t*41);cp.y+=sh*Math.sin(t*53+1);C.position.copy(cp);C.up.set(.012*shake*Math.sin(t*37),1,0);C.lookAt(ct);C.updateProjectionMatrix();C.updateMatrixWorld();
 // lightning
 let fl=0;for(const L of[.55,3.3,5.2,20.5,24.3,28.6]){const d=t-L;if(d>=0&&d<.4)fl=Math.max(fl,Math.exp(-d*9)*(d>.08&&d<.13?.3:1))}
 const lit=s==7?1.12:s==3||s==4||s==2?1.05:.8;hemi.intensity=1.5*lit+fl*4;sun.intensity=3.2*lit;sky.material.color.setScalar((s==7?1.12:s==2||s==3?1:.72)+fl*1.1);sky.rotation.y=t*.012+(s==7?.6:0)+2.2;S.fog.color.set(s==7?0xa9a288:s==2||s==3?0x989a90:0x6f746f).multiplyScalar(1+fl*.6);
 // turbine
 up.rotation.set(-fall*.3,0,fall*2.2);up.position.y=BRK-fall*3;if(!broken&&s<6)T.rotation.z=.004*shake*Math.sin(t*19);
 rot.rotation.z=-ang;deform(full,pitch,bend);let G=broken?stub:G0;blades[0].geometry=G;deform(G,pitch,bend);
 ghosts.forEach((q,i)=>{q.visible=om>2.4;q.rotation.z=-ang+om*(i+1)/5*.052;q.bs[0].geometry=G});
 tip.visible=broken&&s==5||s==6;
 if(s==5&&broken){const d=(t-IMP)*.8;tip.position.set(-1-d*16,HUB-31+d*5-4.9*d*d*2,ZR-3.5+d*7);tip.rotation.set(d*1.6,d*1.2,Math.PI+d*2.6)}
 if(s==6){const d=k*.75;const y=46-4.9*d*d*1.3-d*4;if(y>2){tip.position.set(-24-d*8,y,12);tip.rotation.set(d*2,d,1+d*2)}else{tip.position.set(-44,1.6,14);tip.rotation.set(1.5,.4,1.45)}}
 // debris
 for(let i=0;i<PN;i++){let on=false,x,y,z,sz=.15+h(i)*h(i+3)*1.1;
  if(s==5&&broken){const d=(t-IMP)*.55;on=i<130;x=(h(i+1)-.5)*34*d;y=HUB-38+(h(i+2)-.25)*26*d-9.8*d*d;z=2+(h(i+4)-.15)*30*d}
  if(s==6&&t>25.2){const d=t-25.2,f=i<120?0:1.85;if(d>f){const e=d-f,v=i<120?16:34;on=true;x=(i<120?0:-32)+(h(i+1)-.5)*v*e;z=(i<120?0:-2)+(h(i+4)-.5)*v*e;y=Math.max(.3,(i<120?BRK:3)+h(i+2)*(i<120?9:24)*e-9.8*e*e)}}
  if(on)M.compose(V(x,y,z),Q.setFromEuler(new THREE.Euler(i+t*5*h(i),i*2+t*4,i)),V(sz*2,sz*.3,sz));else M.makeScale(0,0,0);pm.setMatrixAt(i,M)}pm.instanceMatrix.needsUpdate=true;
 nac.updateWorldMatrix(true,true);const np=nac.localToWorld(V(0,2,-4)),hp=nac.localToWorld(V(0,0,3.6));if(s==4)hp.copy(nac.localToWorld(V(0,2.2,ZR+.8)));
 for(let i=0;i<PN;i++){const per=.35+.4*h(i),a=((t+h(i+8)*per)%per),n=Math.floor((t+h(i+8)*per)/per);const on=spk>0&&i<110*spk;if(!on){M.makeScale(0,0,0);sp.setMatrixAt(i,M);continue}const q=h(i+n*7)*6.28,v=(s==4?5:9)+10*h(i+n);const vx=Math.cos(q)*v*(s==4?.5:1),vy=Math.sin(q)*v*(s==4?.5:1)+3,vz=(h(i+n*3)-.3)*6;const p=V(hp.x+vx*a+(s==4?0:Math.cos(q)*1.2),hp.y+vy*a-14*a*a+(s==4?0:Math.sin(q)*1.2),hp.z+vz*a),d=V(vx,vy-28*a,vz).normalize();const f=(1-a/per)*(s==4?.45:1);M.compose(p,Q.setFromUnitVectors(V(0,1,0),d),V(.07*f+.01,(s==4?.5:1.1)*f,.07*f+.01));sp.setMatrixAt(i,M)}sp.instanceMatrix.needsUpdate=true;
 smoke.forEach((q,i)=>{let on=sm>0;const life=2.6,a=((t*1+i/44*life)%life)/life;q.position.set(np.x+(h(i)-.5)*3+a*24,np.y+a*15+h(i+5)*2,np.z-a*30);const z=3+a*15;q.scale.set(z,z,1);q.material.opacity=.62*(1-a)*ss(0,.08,a);q.material.color.set(0x25272a);
  if(s==6&&t>27.05&&i>8){const d=t-27.05,an=h(i)*6.28;on=true;q.position.set(-32+Math.cos(an)*d*46*h(i+2),2+h(i+3)*12*d*2,-2+Math.sin(an)*d*40);q.scale.setScalar(7+d*34);q.material.opacity=.7;q.material.color.set(0x8a7c62)}
  if(s==5){on=broken&&i<20;const d=t-IMP;q.position.set((h(i)-.5)*10*d*3,HUB-38+(h(i+1)-.5)*20*d,2.5+(h(i+2)-.3)*16*d);q.scale.setScalar(2+d*11);q.material.opacity=.6*Math.exp(-d*1.5);q.material.color.set(0xc8c8c4)}
  q.visible=on});
 beacon.getWorldPosition(glow.position);const bl=red?(Math.sin(t*14)>0?1:.15):.5;glow.material.opacity=bl;glow.visible=s!=3&&s!=4;beacon.material.color.setRGB(bl,.08*bl,.04*bl);
 // wind
 wm.visible=wind>0;if(wind){const kk=Math.cos(pitch);for(let i=0;i<NW;i++){const row=i%10,cn=Math.floor(i/10);const x0=(cn-1)*1.25+(h(i)-.5)*.5,y=HUB+4.5+row*1.55+h(i+3)*.5;const head=((t*(1.0)+h(i+20)*1.0)%1.0);for(let j=0;j<NK;j++){const f=head*1.5-j/NK*.5,z=mix(17,-15,f);const X=zz=>{const e=ss(6,.2,zz)*kk,side=x0>=0?1:-1,edge=2.9*side;return x0+(edge-x0)*e+(zz<0?kk*side*.7*ss(0,-5,zz)*Math.sin(zz*.55+i):0)};const p=V(X(z),y+(z<0?kk*.5*ss(0,-5,z)*Math.sin(z*.6+i*2):0),ZR+z),p2=V(X(z-.6),y+(z-.6<0?kk*.5*ss(0,-5,z-.6)*Math.sin((z-.6)*.6+i*2):0),ZR+z-.6);const on=f>0&&f<1;const w=.11*(1-j/NK)*Math.sin(cl(f)*3.14);on?M.compose(p,Q.setFromUnitVectors(V(0,0,-1),p2.sub(p).normalize()),V(w,w,.85)):M.makeScale(0,0,0);wm.setMatrixAt(i*NK+j,M);const hot=kk*ss(9,1,Math.abs(z));col.setRGB(mix(.25,1,hot),mix(.9,.28,hot),mix(1,.1,hot));wm.setColorAt(i*NK+j,col)}}wm.instanceMatrix.needsUpdate=true;wm.instanceColor.needsUpdate=true}
 R.toneMappingExposure=1;R.render(S,C);
 g.globalAlpha=1;g.drawImage(R.domElement,0,0);
 // bolt
 if(fl>.12&&(s==0||s==5||s==6||s==7)){g.save();g.globalAlpha=cl(fl*1.3);g.strokeStyle='#eaf3ff';g.shadowColor='#9cc4ff';g.shadowBlur=30;let x=s==5?230:s==6?900:s==7?850:160,y=0;const sd=Math.floor(t*7);g.lineWidth=7;g.beginPath();g.moveTo(x,y);for(let i=0;i<14;i++){x+=(h(i+sd)-.5)*110;y+=58;g.lineTo(x,y)}g.stroke();g.restore()}
 // rain
 g.strokeStyle='rgba(205,220,235,1)';const nr=storm*(s==3||s==4||s==2?170:330);for(let i=0;i<nr;i++){const dp=.4+h(i)*.9,sl=s==5||s==6?-.35:.42,v=2300*dp,yy=((h(i+5)*2300+t*v)%2300)-200,xx=((h(i+9)*2000+t*v*sl)%2000+2000)%2000-460,l=74*dp;g.globalAlpha=.13+.16*dp;g.lineWidth=1.1+1.6*dp;g.beginPath();g.moveTo(xx,yy);g.lineTo(xx+l*sl,yy+l);g.stroke()}g.globalAlpha=1;
 let v=g.createRadialGradient(540,900,560,540,960,1240);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(4,8,14,.62)');g.fillStyle=v;g.fillRect(0,0,1080,1920);
 if(red){v=g.createRadialGradient(540,960,640,540,960,1180);v.addColorStop(0,'rgba(255,20,0,0)');v.addColorStop(1,`rgba(255,20,0,${.34*bl})`);g.fillStyle=v;g.fillRect(0,0,1080,1920)}
 if(s==5&&broken&&t-IMP<.12){g.fillStyle=`rgba(255,255,255,${.75*(1-(t-IMP)/.12)})`;g.fillRect(0,0,1080,1920)}
 // HUD
 g.textAlign='center';g.textBaseline='alphabetic';g.lineJoin='round';
 const txt=(q,x,y,sz,f,st='#0a0e14',lw=sz*.2)=>{g.font=`800 ${sz}px M`;if(lw){g.strokeStyle=st;g.lineWidth=lw;g.strokeText(q,x,y)}g.fillStyle=f;g.fillText(q,x,y)};
 const pill=(q,y,bgc,f,sz=62)=>{g.font=`800 ${sz}px M`;const w=g.measureText(q).width+80;g.fillStyle=bgc;g.beginPath();g.roundRect(540-w/2,y-sz*1.02,w,sz*1.5,20);g.fill();g.fillStyle=f;g.fillText(q,540,y)};
 if(s==0){const z=1+.12*Math.exp(-k*7);g.save();g.translate(540,350);g.scale(z,z);txt('ब्रेक फेल!',0,0,170,'#ff3b24','#fff',26);g.restore()}
 if(s==1){const n=Math.round(mix(28,44,ss(0,2.6,k))),X=540,Y=430,r=150;g.fillStyle='rgba(8,12,18,.78)';g.beginPath();g.arc(X,Y,r+34,0,7);g.fill();g.lineCap='butt';g.lineWidth=26;for(const[a,b,c]of[[0,.36,'#46c46a'],[.36,.55,'#ffc53a'],[.55,1,'#ff3b24']]){g.strokeStyle=c;g.beginPath();g.arc(X,Y,r,2.36+a*4.71,2.36+b*4.71);g.stroke()}const f=2.36+4.71*cl(n/50+.012*Math.sin(t*40));g.strokeStyle='#fff';g.lineWidth=10;g.lineCap='round';g.beginPath();g.moveTo(X,Y);g.lineTo(X+Math.cos(f)*r*.82,Y+Math.sin(f)*r*.82);g.stroke();txt(n+' RPM',X,Y+122,58,'#fff','#0a0e14',12)}
 if(s==2){const n=Math.round(mix(48,90,ss(.1,1.4,k)));pill(`हवा: ${n} km/h`,330,n>=90?'#ff3b24':'rgba(8,12,18,.8)','#fff',76);if(k>3.1)pill('AUTO STOP',455,'#1fa855','#fff',60)}
 if(s==3){const p=ss(1.9,3,k);if(k<2)pill('हवा का पूरा धक्का',330,'#e0361f','#fff',66);else if(p>.9)pill('हवा निकल गई',330,'#0f8fb0','#fff',66)}
 if(s==4&&k>.6){pill('सिस्टम जाम',330,Math.sin(t*16)>-.3?'#ff3b24':'#7a140a','#fff',84)}
 if(s==6){pill('डेनमार्क, 2008',320,'rgba(8,12,18,.82)','#fff',72);g.font='800 34px M';txt('एनिमेशन: असली घटना से प्रेरित',540,404,36,'#e6ebf0','#0a0e14',8)}
 if(s==7&&t>31.3){pill('SAFE MODE',330,'#1fa855','#fff',76)}
 // captions
 let i0=0,gr=[];for(let i=0;i<W.length;i++){if(W[i].e){if(t<W[i].b+.03||i==W.length-1){gr=W.slice(i0,i+1);break}i0=i+1}}
 if(gr.length&&t<33.6){const lines=[];let sz=92;const sw=24;g.font=`800 ${sz}px M`;let ws=gr.map(q=>g.measureText(q.w).width);const tot=x=>x.reduce((p,c)=>p+c+sw,-sw);if(tot(ws)<=1010){const f=Math.min(1,860/tot(ws));sz*=f;ws=ws.map(x=>x*f);lines.push([gr.map((q,i)=>[q,ws[i]]),tot(ws)])}else{let bi=1,bv=1e9;for(let i=1;i<gr.length;i++){const m=Math.max(tot(ws.slice(0,i)),tot(ws.slice(i)));if(m<bv){bv=m;bi=i}}for(const[p,q]of[[0,bi],[bi,gr.length]])lines.push([gr.slice(p,q).map((w,i)=>[w,ws[p+i]]),tot(ws.slice(p,q))])}let y=1335-(lines.length-1)*56;for(const[Ln,w]of lines){let x=540-w/2;for(const[q,wd]of Ln){const on=t>=q.a-.03;const cur=on&&t<q.b+.06;g.save();g.translate(x+wd/2,y);if(cur)g.scale(1.08,1.08);txt(q.w,0,0,sz,cur?'#ffd91f':'#ffffff','#090c12',22);g.restore();x+=wd+sw}y+=116}}
}
await document.fonts.load('800 60px M','अ');await document.fonts.load('800 60px M','a');
window.shot=t=>{frame(t);return o.toDataURL('image/jpeg',.92)};window.ready=1;
