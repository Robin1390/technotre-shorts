import * as THREE from 'three';await document.fonts.load('800 60px M','a');
const V=(x,y,z)=>new THREE.Vector3(x,y,z),cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)},mix=(a,b,t)=>a+(b-a)*t;
const h=(n)=>{const s=Math.sin(n*127.1+11.7)*43758.5453;return s-Math.floor(s)};
const o=document.getElementById('o'),g=o.getContext('2d');
const R=new THREE.WebGLRenderer({antialias:true});R.setSize(1080,1920,false);R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFShadowMap;R.toneMapping=THREE.ACESFilmicToneMapping;
const S=new THREE.Scene(),C=new THREE.PerspectiveCamera(50,9/16,.3,3000);S.fog=new THREE.Fog(0x8f948c,180,1100);
const tex=await new THREE.TextureLoader().loadAsync('sky.jpg');tex.colorSpace=THREE.SRGBColorSpace;tex.wrapS=THREE.RepeatWrapping;
const sky=new THREE.Mesh(new THREE.SphereGeometry(1500,48,32),new THREE.MeshBasicMaterial({map:tex,side:THREE.BackSide,fog:false}));S.add(sky);
const hemi=new THREE.HemisphereLight(0xcfe0f4,0x8fa0b4,1.5),sun=new THREE.DirectionalLight(0xffe2b4,3.2);S.add(hemi,sun,sun.target);sun.position.set(110,150,120);sun.target.position.set(0,50,0);
sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-95,right:95,top:95,bottom:-95,near:10,far:420});sun.shadow.bias=-.0006;sun.shadow.normalBias=.15;
// ground
const LX=185,LZ=-85,gh=(x,z)=>mix(gh0(LX,LZ),gh0(x,z),ss(28,75,Math.hypot(x-LX,z-LZ)));function gh0(x,z){const r=Math.hypot(x,z);return ss(30,240,r)*(9*Math.sin(x*.011+1)+8*Math.cos(z*.013)+4*Math.sin((x+z)*.03))-ss(200,900,r)*0+ss(300,1000,r)*24*Math.sin(Math.atan2(z,x)*5+1)}
{const G=new THREE.PlaneGeometry(2400,2400,220,220);G.rotateX(-Math.PI/2);const p=G.attributes.position,c=[];for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i);p.setY(i,gh(x,z));const f=Math.sin(x*.02+Math.sin(z*.013)*2)*Math.cos(z*.017)>0.1,n=.8+.4*h(i);const k=f?[.74,.80,.88]:[.84,.88,.93];c.push(k[0]*n,k[1]*n,k[2]*n)}G.setAttribute('color',new THREE.Float32BufferAttribute(c,3));G.computeVertexNormals();const m=new THREE.Mesh(G,new THREE.MeshStandardMaterial({vertexColors:true,roughness:1}));m.receiveShadow=true;S.add(m)}
{const N=420,a=new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1,1),new THREE.MeshStandardMaterial({color:0xffffff,roughness:1,flatShading:true}),N*2),M=new THREE.Matrix4();let k=0;for(let i=0;i<N;i++){const q=h(i)*6.283,r=95+h(i+900)*520,cx=Math.cos(q)*r,cz=Math.sin(q)*r;if((cz>30&&Math.abs(cx)<70)||(cx>0&&cz>-140&&cz<75))continue;const s=3+3.5*h(i+50);for(let j=0;j<2;j++){M.compose(V(cx+j*1.6,gh(cx,cz)+s*(.7+j*.8),cz),new THREE.Quaternion().setFromEuler(new THREE.Euler(i,j,i*2)),V(s*(1-j*.3),s*(1.05-j*.25),s*(1-j*.3)));a.setMatrixAt(k,M);a.setColorAt(k,new THREE.Color().setHSL(.5+.08*h(i),.22,j?.8:.30+.1*h(i+7)));k++}}a.count=k;a.castShadow=true;S.add(a)}
const std=(c,r=.5,m=0)=>new THREE.MeshStandardMaterial({color:c,roughness:r,metalness:m});
const add=(p,geo,mat,x=0,y=0,z=0)=>{const m=new THREE.Mesh(geo,mat);m.position.set(x,y,z);m.castShadow=m.receiveShadow=true;p.add(m);return m};
{const H=new THREE.Group();H.position.set(-60,0,40);H.rotation.y=.5;S.add(H);add(H,new THREE.BoxGeometry(13,5,8),std(0x9c4a35,.9),0,2.5);const r=add(H,new THREE.CylinderGeometry(.01,6,4,4,1),std(0xe8eef4,.9),0,7);r.rotation.y=Math.PI/4;r.scale.set(1.6,1,1);for(const x of[-4,0,4])add(H,new THREE.BoxGeometry(1.5,1.7,.2),new THREE.MeshBasicMaterial({color:0xffd58a}),x,2.7,4.05)}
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
for(let i=0;i<PN;i++)pm.setColorAt(i,new THREE.Color(i%3?0xd4ecfb:0xffffff));
const puff=(()=>{const c=document.createElement('canvas');c.width=c.height=128;const x=c.getContext('2d');for(let i=0;i<26;i++){const a=h(i)*6.28,r=h(i+40)*34,X=64+Math.cos(a)*r,Y=64+Math.sin(a)*r,q=14+h(i+9)*16,gr=x.createRadialGradient(X,Y,0,X,Y,q);gr.addColorStop(0,'rgba(255,255,255,.28)');gr.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=gr;x.fillRect(0,0,128,128)}return new THREE.CanvasTexture(c)})();
const smoke=[...Array(44)].map((_,i)=>{const s=new THREE.Sprite(new THREE.SpriteMaterial({map:puff,transparent:true,depthWrite:false,color:0x2b2d30,rotation:h(i)*6}));S.add(s);return s});
const glow=(()=>{const c=document.createElement('canvas');c.width=c.height=64;const x=c.getContext('2d'),q=x.createRadialGradient(32,32,0,32,32,32);q.addColorStop(0,'rgba(255,255,255,1)');q.addColorStop(.25,'rgba(255,255,255,.4)');q.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=q;x.fillRect(0,0,64,64);const s=new THREE.Sprite(new THREE.SpriteMaterial({map:new THREE.CanvasTexture(c),blending:THREE.AdditiveBlending,depthWrite:false,color:0xff3018}));s.scale.set(7,7,1);S.add(s);return s})();
// wind streaks
const NW=30,NK=22,wm=new THREE.InstancedMesh(new THREE.BoxGeometry(1,1,1),new THREE.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.92,toneMapped:false}),NW*NK);wm.frustumCulled=false;S.add(wm);
for(let i=0;i<NW*NK;i++)wm.setColorAt(i,new THREE.Color(1,1,1));


const rock=(sd)=>{const G=new THREE.IcosahedronGeometry(1,1),p=G.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),q=.75+.5*h(Math.round(x*31+y*57+z*83)+sd);p.setXYZ(i,x*q,y*q*.62,z*q*.5)}G.computeVertexNormals();return G};
const iceM=new THREE.MeshStandardMaterial({color:0xc4e6fb,roughness:.12,metalness:.05,emissive:0x2c6c98,emissiveIntensity:.28,flatShading:true});
const M=new THREE.Matrix4(),Q=new THREE.Quaternion(),col=new THREE.Color();const E3=(a,b,c)=>Q.setFromEuler(new THREE.Euler(a,b,c));
deform(full,0,0);deform(G0,0,0);
{const L=rock(3),cn=new THREE.ConeGeometry(.13,1,6);cn.translate(0,.5,0);blades.forEach((b,bi)=>{const n=230,m=new THREE.InstancedMesh(L,iceM,n),c=new THREE.InstancedMesh(cn,iceM,90);for(let i=0;i<n;i++){const u=.3+.69*(i/n),[ch]=prof(u),tw=.22*(1-u)*(1-u),x=ch*(.6-.13*h(i+bi)),sz=.24+.3*h(i+9+bi)*(.5+u);M.compose(V(x*Math.cos(tw),u*BL+1.2,x*Math.sin(tw)+(h(i+4)-.5)*.35),E3(h(i)*6,h(i+1)*6,h(i+2)*6),V(sz,sz,sz));m.setMatrixAt(i,M)}for(let i=0;i<90;i++){const u=.34+.65*(i+h(i))/91,[ch]=prof(u),x=ch*.57;M.compose(V(x,u*BL+1.2,(h(i)-.5)*.3),E3(0,(h(i+3)-.5)*.8,-1.25+.7*h(i+5)),V(1,.5+1.1*h(i+6),1));c.setMatrixAt(i,M)}m.castShadow=true;b.add(m,c)})}
const chunk=add(S,rock(8),iceM);const frag=[...Array(7)].map((_,i)=>add(rot,rock(20+i),iceM));
const PH=Math.atan2(LZ,LX),Lp=(a,b,c)=>V(LX+Math.cos(PH)*a-Math.sin(PH)*c,LY+b,LZ+Math.sin(PH)*a+Math.cos(PH)*c),LY=gh(LX,LZ),P0=V(-28,98,ZR),PL=V(LX,LY,LZ);
const arc=s=>V(mix(P0.x,PL.x,s),mix(P0.y,PL.y,s)+4*34*s*(1-s),mix(P0.z,PL.z,s));
// warning sign
const sg=new THREE.Group();{const c=document.createElement('canvas');c.width=512;c.height=640;const x=c.getContext('2d');x.fillStyle='#ffc91a';x.beginPath();x.roundRect(6,6,500,628,36);x.fill();x.lineWidth=16;x.strokeStyle='#15181c';x.beginPath();x.roundRect(24,24,464,592,24);x.stroke();x.fillStyle='#15181c';x.beginPath();x.moveTo(256,70);x.lineTo(430,370);x.lineTo(82,370);x.closePath();x.fill();x.fillStyle='#ffc91a';x.font='800 230px M';x.textAlign='center';x.fillText('!',256,350);x.fillStyle='#15181c';x.font='800 96px M';x.fillText('DANGER',256,478);x.font='800 76px M';x.fillText('ICE THROW',256,566);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;const f=add(sg,new THREE.BoxGeometry(1.5,1.88,.06),[0,0,0,0,1,1].map((q,i)=>i>=4?new THREE.MeshStandardMaterial({map:t,roughness:.6,emissiveMap:t,emissive:0xffffff,emissiveIntensity:.35}):std(0x8d949b)),0,2.25);add(sg,new THREE.CylinderGeometry(.06,.06,3.2,12),std(0x8d949b,.4,.6),0,1.3,-.08);const w=add(sg,new THREE.SphereGeometry(1,24,14),std(0xf6faff,.95),0,3.2,0);w.scale.set(.76,.17,.16);const b=add(sg,new THREE.SphereGeometry(1,32,16),std(0xeef4fb,.95),0,-.05,0);b.scale.set(.8,.28,.8);b.castShadow=false}S.add(sg);
sg.position.copy(Lp(6,-.05,1.9));sg.rotation.y=Math.PI/2-PH-.12;
const crater=add(S,rock(11),std(0xb9cfe2,1),LX,LY-.1,LZ);crater.scale.set(1.7,.2,2.2);
const ring=[100,200].map(d=>{const G=new THREE.BufferGeometry(),p=[],ix=[];for(let i=0;i<=60;i++){const a=(i/60-.5)*1.5-.25;for(const q of[d-1,d+1]){const x=q*Math.cos(a),z=q*Math.sin(a);p.push(x,gh(x,z)+.9,z)}if(i<60){const k=i*2;ix.push(k,k+1,k+2,k+1,k+3,k+2)}}G.setAttribute('position',new THREE.Float32BufferAttribute(p,3));G.setIndex(ix);const m=new THREE.Mesh(G,new THREE.MeshBasicMaterial({color:0xe52a18,side:THREE.DoubleSide}));S.add(m);return m});
tip.visible=false;glow.visible=true;wm.visible=true;
const cuts=[0,2.4,5.2,8.8,99],IMP=.62,TT=12;
function frame(t){let s=0;while(t>=cuts[s+1])s++;const k=t-cuts[s],D=(s==3?TT:cuts[s+1])-cuts[s];
 const om=s==1?1.7:2.6;let ang=t*2.6+.4,shake=0,cp,ct,upv=V(0,1,0);C.fov=50;let cs=-1,spin=t*7;
 pm.count=PN;
 if(s==0){const f=cl(k/IMP);if(k<IMP)cs=mix(.90,1,f);shake=k>IMP?1.6*Math.exp(-(k-IMP)*4):0;cp=Lp(14.5-.5*k,2,1);ct=Lp(-40,13.5,-.5);C.fov=56}
 else if(s==1){ang=k*1.7-.9;rot.rotation.z=-ang;rot.updateWorldMatrix(true,false);cp=rot.localToWorld(V(mix(10.5,8.5,k/D),mix(27,30,k/D),mix(13,11,k/D)));ct=rot.localToWorld(V(.6,mix(28.5,32.5,k/D),0));upv=V(Math.sin(ang),Math.cos(ang),0).applyAxisAngle(V(0,0,1),.35);C.fov=52;shake=k>1.45?.7*Math.exp(-(k-1.45)*3):0}
 else if(s==2){cs=ss(-.1,1.08,k/D)*1.0;cs=cl((k-.15)/(D-.55));cp=V(mix(338,322,k/D),mix(98,84,k/D),mix(-28,-44,k/D));ct=V(90,34,-49);C.fov=54}
 else{const f=k/D;cs=mix(.5,.955,f*(1.25-.25*f));const p=arc(cs),v=arc(cs+.01).sub(arc(cs-.01)).normalize();cp=p.clone().addScaledVector(v,-3.4).add(V(0,1.5,0)).add(V(-Math.sin(PH),0,Math.cos(PH)).multiplyScalar(.7));ct=p.clone().addScaledVector(v,9).add(V(0,3.4,0));C.fov=62;shake=.25;spin=t*4}
 const sh=shake*(s==1?.12:s==3?.1:.16);cp.x+=sh*Math.sin(t*43);cp.y+=sh*Math.sin(t*57+1);C.position.copy(cp);C.up.copy(upv);C.lookAt(ct);C.updateProjectionMatrix();C.updateMatrixWorld();
 hemi.intensity=1.55;sun.intensity=2.7;sun.color.set(0xfff0d8);sky.material.color.setRGB(1.75,1.9,2.1);sky.rotation.y=t*.006+2.3;S.fog.color.set(0xb9c6d4);S.fog.near=160;S.fog.far=1000;
 rot.rotation.z=-ang;ghosts.forEach((q,i)=>{q.visible=s!=1;q.rotation.z=-ang+om*(i+1)/5*.05});smoke.forEach(q=>q.visible=false);sp.visible=false;
 ring.forEach(q=>q.visible=s==2||s==3);crater.visible=s==0&&k>=IMP;
 // chunk
 const big=s==2?2.6:s==3?.62:.6;chunk.visible=cs>=0&&cs<=1;if(chunk.visible){chunk.position.copy(arc(cs));chunk.scale.setScalar(big);chunk.rotation.set(spin,spin*.6,spin*.3)}
 frag.forEach((q,i)=>{q.visible=s==1;const d=Math.max(0,k-1.45-i*.13),u=.62+.045*i,[ch]=prof(u);const f=.55+.35*h(i);q.scale.set(f,f,f);q.position.set(ch*.66+d*(2.2+2*h(i))-d*d*1.5,u*BL+1.2+d*d*7+d*3,.35+d*(2.5+3*h(i+2)));q.rotation.set(d*5*h(i)+i,d*4+i,d*3)});
 // shards
 for(let i=0;i<PN;i++){let on=false,x,y,z,z0=.05+.14*h(i)*h(i+3);if(s==0&&k>IMP){const d=k-IMP,a=h(i+1)*6.283,v=2+8*h(i+2);on=true;x=LX+Math.cos(a)*v*d;z=LZ+Math.sin(a)*v*d;y=LY+.1+(3+8.5*h(i+4))*d-9.8*d*d*.75;if(y<LY+.06){y=LY+.06;const te=(3+8.5*h(i+4))/7.35;x=LX+Math.cos(a)*v*te;z=LZ+Math.sin(a)*v*te}}
  if(s==1&&k>1.45&&i<120){const d=k-1.45-h(i)*.5;if(d>0){const p=rot.localToWorld(V(1.6+(h(i+1)-.2)*5*d,BL*(.6+.34*h(i+2))+d*d*7,(h(i+3)-.2)*7*d));on=true;x=p.x;y=p.y;z=p.z;z0*=1.1}}
  if(s==3){const q=(i/PN);if(i<70){const p=arc(cs-.004-.03*h(i));on=true;x=p.x+(h(i+1)-.5)*3;y=p.y+(h(i+2)-.5)*3;z=p.z+(h(i+3)-.5)*3;z0*=.55}}
  on?M.compose(V(x,y,z),E3(i+t*6*h(i),i*2+t*5,i),V(z0*1.5,z0*.8,z0)):M.makeScale(0,0,0);pm.setMatrixAt(i,M)}pm.instanceMatrix.needsUpdate=true;
 if(s==0&&k>IMP)smoke.forEach((q,i)=>{const d=k-IMP,a=h(i)*6.283;q.visible=true;q.position.set(LX+Math.cos(a)*d*4*h(i+2),LY+.4+h(i+3)*5*(1-Math.exp(-d*3)),LZ+Math.sin(a)*d*4*h(i+5));q.scale.setScalar(.8+4.5*(1-Math.exp(-d*3.2)));q.material.opacity=.62*Math.exp(-d*1.9);q.material.color.set(0xf4f9ff)});
 // trail
 for(let i=0;i<NW*NK;i++){const u=i/220;if(s==2&&i<220&&u<cs&&i%4!=3){const p=arc(u),d=arc(u+.004).sub(p).normalize();M.compose(p,Q.setFromUnitVectors(V(1,0,0),d),V(1.25,.62,.62));col.setRGB(1,mix(.75,.12,u),mix(.1,.05,u));wm.setColorAt(i,col)}else M.makeScale(0,0,0);wm.setMatrixAt(i,M)}wm.instanceMatrix.needsUpdate=true;wm.instanceColor.needsUpdate=true;
 nac.updateWorldMatrix(true,true);beacon.getWorldPosition(glow.position);const bl=.5+.5*Math.sin(t*2*Math.PI);glow.material.opacity=bl*.7;glow.visible=s!=1;
 R.toneMappingExposure=.92;R.render(S,C);g.globalAlpha=1;g.drawImage(R.domElement,0,0);
 if(s==3||(s==0&&k<IMP)){g.strokeStyle='#fff';const n=s==3?46:20;for(let i=0;i<n;i++){const a=h(i)*6.283,q=((t*2.2+h(i+3))%1),r0=330+q*760,l=60+150*q;g.globalAlpha=.34*q;g.lineWidth=2+3*q;g.beginPath();g.moveTo(540+Math.cos(a)*r0,1000+Math.sin(a)*r0*1.4);g.lineTo(540+Math.cos(a)*(r0+l),1000+Math.sin(a)*(r0+l)*1.4);g.stroke()}g.globalAlpha=1}
 // snow
 g.fillStyle='#fff';for(let i=0;i<210;i++){const dp=.3+h(i),v=330*dp,x=((h(i+9)*1300+t*260*dp+30*Math.sin(t*2+i))%1300)-110,y=((h(i+5)*2050+t*v)%2050)-60;g.globalAlpha=.3+.45*dp*.8;g.beginPath();g.arc(x,y,1.5+4.2*dp*dp,0,7);g.fill()}g.globalAlpha=1;
 let v=g.createRadialGradient(540,900,620,540,960,1260);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(8,20,40,.5)');g.fillStyle=v;g.fillRect(0,0,1080,1920);
 if(s==0&&k>=IMP&&k<IMP+.1){g.fillStyle=`rgba(255,255,255,${.7*(1-(k-IMP)/.1)})`;g.fillRect(0,0,1080,1920)}
 g.textAlign='center';g.textBaseline='alphabetic';g.lineJoin='round';
 const txt=(q,y,sz,f='#fff',st='#0a1420',x=540)=>{g.font=`800 ${sz}px M`;g.strokeStyle=st;g.lineWidth=sz*.2;g.strokeText(q,x,y);g.fillStyle=f;g.fillText(q,x,y)};
 const pop=d=>1+.12*Math.exp(-Math.max(0,d)*9);const at=(y,z,fn)=>{g.save();g.translate(540,y);g.scale(z,z);g.translate(-540,-y);fn();g.restore()};
 if(s==0)at(400,1,()=>{txt('NEVER',330,190,'#ff3b24','#fff');txt('STAND HERE',470,140)});
 if(s==1){if(k<1.45)at(1400,pop(k),()=>{txt('ICE BUILDS UP',1370,118);txt('ON THE BLADES',1490,118,'#8fdcff')});else at(1400,pop(k-1.45),()=>{txt('THEN IT',1370,118);txt('BREAKS OFF',1500,140,'#ff3b24','#fff')})}
 if(s==2){const d=arc(cs).x<0?0:Math.round(Math.hypot(arc(cs).x,arc(cs).z)/5)*5;at(420,1,()=>{txt(Math.min(d,200)+(d>=200?'+':'')+' m',430,230,d>=200?'#ff3b24':'#ffd91f',d>=200?'#fff':'#0a1420')});txt(d>=200?'FROM THE TURBINE':'ICE CAN FLY...',545,84);
  for(const q of[100,200]){const p=V(q*Math.cos(-.2),gh(q*Math.cos(-.2),q*Math.sin(-.2))+6,q*Math.sin(-.2)).project(C);txt(q+' m',(1-p.y)*960,q==100?46:62,'#fff','#c01d0e',(p.x+1)*540)}}
 if(s==3)at(400,pop(k),()=>{txt('SEE ICE?',340,150,'#8fdcff');txt('STAY FAR AWAY',480,122)});
}
await document.fonts.load('800 60px M','a');
window.shot=t=>{frame(t);return o.toDataURL('image/jpeg',.92)};window.ready=1;
