// Pressure cooker Short. t = voice time (words: w_cooker.json, script: scripts/pressure_cooker.md). Room from cooker_test.js
import {THREE,G,V,cl,ss,mix,back,rnd,paint,add,inst,flat,canvasTex,stage,title,showCaps,arrowG} from './inkkit.js';
const {box,cyl,ball,tube,cap}=G,PI=Math.PI;
await Promise.all([document.fonts.load('800 60px Poppins','a'),document.fonts.load('900 60px Poppins','a')]);const W=await (await fetch('w_cooker.json')).json();
const {g,S,C,L,draw,o}=stage({fov:30});const grp=(p=S,x=0,y=0,z=0)=>{const q=new THREE.Group();q.position.set(x,y,z);p.add(q);return q};
const al={shine:.75,b:.16},dabs=(x,w,h,cols,n,s,a=.25)=>{for(let i=0;i<n;i++){x.globalAlpha=a*(.4+.6*rnd(i+7));x.fillStyle=cols[i%cols.length];x.beginPath();x.ellipse(rnd(i)*w,rnd(i+500)*h,s*(1+2*rnd(i+3)),s*(.35+.4*rnd(i+4)),(rnd(i+5)-.5)*1.4,0,7);x.fill()}x.globalAlpha=1};
// ---- room
const tiles=canvasTex(2048,1024,(x,w,h)=>{x.fillStyle='#d9cdb4';x.fillRect(0,0,w,h);const n=16,s=w/n;for(let i=0;i<n;i++)for(let j=0;j<8;j++){const v=rnd(i*13+j*7),blue=(i+j*3)%7==0;x.fillStyle=blue?'#6fa5b8':`hsl(${40+v*8},${38+v*14}%,${84+v*8}%)`;x.beginPath();x.roundRect(i*s+4,j*s+4,s-8,s-8,8);x.fill();x.fillStyle='rgba(255,255,255,.35)';x.beginPath();x.roundRect(i*s+10,j*s+9,s*.5,9,5);x.fill();x.fillStyle='rgba(120,90,60,.13)';x.fillRect(i*s+6,j*s+s-20,s-12,13);if(blue){x.strokeStyle='#e9f3f2';x.lineWidth=5;x.beginPath();for(let k=0;k<4;k++){const a=k*PI/2,c=i*s+s/2,d=j*s+s/2;x.moveTo(c,d);x.quadraticCurveTo(c+Math.cos(a+.5)*34,d+Math.sin(a+.5)*34,c+Math.cos(a)*48,d+Math.sin(a)*48);x.quadraticCurveTo(c+Math.cos(a-.5)*34,d+Math.sin(a-.5)*34,c,d)}x.stroke()}}dabs(x,w,h,['#b99a6a','#fff7e6','#cdb58c'],260,26,.10)});
const view=canvasTex(1024,1024,(x,w,h)=>{const q=x.createLinearGradient(0,0,0,h);q.addColorStop(0,'#7dbfe8');q.addColorStop(1,'#d8edf2');x.fillStyle=q;x.fillRect(0,0,w,h);dabs(x,w,500,['#fff','#e8f5fb'],34,60,.5);const B=(X,Y,a,b,c)=>{x.fillStyle=c;x.fillRect(X,Y,a,b);x.fillStyle='rgba(70,50,60,.18)';x.fillRect(X+a*.8,Y,a*.2,b);for(let i=0;i<4;i++)for(let j=0;j<6;j++){x.fillStyle=rnd(i+j*5+X)>.7?'#f3d68b':'#6d8ba0';x.fillRect(X+a*(.1+.22*i),Y+40+j*85,a*.13,48)}};B(40,380,270,700,'#d79f86');B(330,300,240,800,'#e4d2a6');B(610,440,300,700,'#a9c0a4');x.fillStyle='#3c4a55';x.fillRect(390,235,100,65);x.fillRect(720,390,80,50);for(let i=0;i<150;i++){x.fillStyle=['#3f8a45','#55a34c','#2f7340','#79b85a'][i%4];x.beginPath();x.ellipse(700+rnd(i)*420,760+rnd(i+60)*330,52,34,rnd(i)*3,0,7);x.fill()}});
const wall=add(S,new THREE.PlaneGeometry(40,10),0xffffff,0,2.6,-5.2,.0,{map:tiles,b:.1});tiles.wrapS=THREE.RepeatWrapping;tiles.repeat.set(2,1);add(S,new THREE.PlaneGeometry(40,14),0xb9d3bd,0,14.6,-5.25,0,{b:.14,s:.5});add(S,box(40,.35,.3,.06),0xe9dcc0,0,7.7,-5.1,.35);
const ceil=add(S,box(40,.4,24,.05),0xf1ead9,0,14.2,3,.35,{b:.1,s:.5});for(let i=-2;i<3;i++)add(S,box(.5,.35,24,.05),0xd9c9a8,i*5.4+1.2,13.95,3,.35);
{const w=grp(S,-5.1,8.9,-5.05);add(w,new THREE.PlaneGeometry(5,5),flat(0xffffff,{map:view}),0,0,.03,0).userData.noaux=true;for(const[a,b,c,d]of[[5.7,.35,0,2.6],[5.7,.35,0,-2.6],[.35,5.4,2.65,0],[.35,5.4,-2.65,0],[.22,5,0,0],[5,.2,0,.4]])add(w,box(a,b,.35,.05),0x9a5f34,c,d,.1,.5);add(w,box(6.3,.25,.9,.05),0xb9764a,0,-2.85,.35,.5);
 for(const s of[-1,1]){const p=[];for(let i=0;i<=16;i++)p.push(V(s*(2.9-1.2*i/16*1.0),2.75,.45+.13*Math.sin(i*1.7)));const c=new THREE.BufferGeometry(),P=[],I=[];for(let j=0;j<=10;j++)p.forEach((q,i)=>P.push(mix(q.x,s*2.75,.55*Math.sin(PI*Math.min(1,j/7)*.5)*(i/16)),2.75-j*.5,q.z));for(let j=0;j<10;j++)for(let i=0;i<16;i++){const a=j*17+i;I.push(a,a+1,a+17,a+1,a+18,a+17)}c.setAttribute('position',new THREE.Float32BufferAttribute(P,3));c.setIndex(I);c.computeVertexNormals();add(w,c,0xe58a3c,0,0,.1,.4,{b:.3})}const r=add(w,cyl(.08,7),0xc79a3a,0,2.8,.55,.5);r.rotation.z=PI/2;
 for(const[x,c]of[[-1.3,0xc4552d],[.9,0xb84a2a]]){add(w,cyl(.36,.62,20,.45),c,x,-2.4,.55,.6);inst(w,new THREE.SphereGeometry(1,8,6),0,26,(q,i)=>{const a=i*2.4;q.position.set(x+Math.cos(a)*.42*rnd(i),-1.9+.75*rnd(i+3),.55+Math.sin(a)*.3*rnd(i+1));q.scale.set(.2,.09,.13);q.rotation.set(rnd(i)*3,rnd(i+1)*3,rnd(i+2)*3);return[0x3f8a45,0x5aa94e,0x2f7340][i%3]},.4)}}
// shelf with tins, jars and hanging spoons
{const s=grp(S,4.9,9.2,-4.4);for(const y of[0,2.7]){add(s,box(6.2,.24,1.5,.05),0xa9683a,0,y,0,.55);for(const x of[-2.5,2.5])add(s,box(.16,.8,1.1,.04),0x7a4726,x,y-.45,-.1,.5)}
 for(let i=0;i<5;i++){const r=.52-.02*i,h=1.75-.17*i,x=-2.45+i*1.22;add(s,cyl(r,h,30),0xb8c2c8,x,.12+h/2,0,.6,al);add(s,cyl(r*1.05,.2,30),0xcdd5d9,x,.2+h,0,.6,al);add(s,ball(.09,10),0xcdd5d9,x,.38+h,0,.5,al)}
 [0xd8342a,0xe8a21c,0x6b3f22,0x8fae3c,0xc9561f,0xf0d9a0].forEach((c,i)=>{const x=-2.5+i*1.0;add(s,cyl(.36,.85,24),c,x,3.25,.1,.6);add(s,cyl(.38,.25,24),0x4a5a66,x,3.8,.1,.6);add(s,box(.5,.34,.02,.01),0xfff3d6,x,3.22,.47,.35)});
 const r=add(s,cyl(.06,6),0xb8c2c8,0,-.95,.35,.5,al);r.rotation.z=PI/2;for(let i=1;i<5;i++){const x=-2.2+i*1.1,h=grp(s,x,-1,.42);add(h,cyl(.05,1.7),[0xb8c2c8,0xa9683a][i%2],0,-.9,0,.6);if(i%2)add(h,box(.5,.75,.08,.12),0xb9764a,0,-2.0,0,.6);else{const b=add(h,new THREE.SphereGeometry(.38,20,10,0,7,0,PI/2),0xb8c2c8,0,-1.8,0,.6,al);b.rotation.x=PI*.9}}}
{const c=grp(S,.1,9.9,-5.05);add(c,box(2.2,3,.06,.03),0xfdf4df,0,0,0,.5);add(c,box(2.2,1.3,.08,.03),0xd9482f,0,.85,.02,.5);add(c,ball(.42),0xffcf3a,0,.85,.05,.3).scale.z=.2;inst(c,box(.17,.14,.03,.02),0,28,(q,i)=>{q.position.set(-.8+.27*(i%7),-.1-.28*Math.floor(i/7),.05);return i%7==6?0xd9482f:0x59636b},0)}
// counter and stove
const gran=canvasTex(1024,512,(x,w,h)=>{x.fillStyle='#3d4a4c';x.fillRect(0,0,w,h);for(let i=0;i<2600;i++){x.fillStyle=['#5f6f70','#222b2d','#8a9896','#4c5a5b'][i%4];x.globalAlpha=.55;x.beginPath();x.ellipse(rnd(i)*w,rnd(i+9e3)*h,2+4*rnd(i+3),2+3*rnd(i+4),rnd(i),0,7);x.fill()}});
add(S,box(40,.55,9.4,.12),0xffffff,0,-.95,-.6,.8,{b:.12});{const t=add(S,new THREE.PlaneGeometry(40,9.2),0xffffff,0,-.665,-.6,0,{map:gran,b:.06});t.rotation.x=-PI/2;gran.wrapS=THREE.RepeatWrapping;gran.repeat.set(3,1);t.userData.id=.5;t.userData.ink=.8}
add(S,box(40,.5,.3,.1),0x55656a,0,-.95,4.15,.7);for(let i=-3;i<4;i++){add(S,box(4.5,7,.4,.1),0x2f8f86,i*4.7,-4.9,3.7,.8);add(S,box(3.7,6,.2,.08),0x3ba196,i*4.7,-4.9,3.95,.7);const h=add(S,cyl(.09,1.2),0xd9a53a,i*4.7+1.5,-2.9,4.25,.8)}
const ST=grp(S,1.3,-.62,.2);add(ST,box(9.4,.6,4.9,.18),0x8f9da6,0,.35,0,1,al);add(ST,box(9.0,.1,4.4,.04),0x2b3036,0,.7,-.1,1,{shine:.4,b:.15});for(const x of[-2.9,-1.0,1.9]){const k=add(ST,cyl(.33,.3,26),0x22262b,x+.6,.35,2.6,1);k.rotation.x=PI/2;add(ST,box(.1,.5,.1,.03),0xe8e2d2,x+.6,.35,2.8,.8)}
const FL=[];for(const[x,s]of[[-1.3,1],[2.9,.72]]){const b=grp(ST,x,.78,0);add(b,cyl(.85*s,.2,36),0x8d6a35,0,.05,0,1);add(b,cyl(.6*s,.16,36),0x3a3f45,0,.2,0,1);for(let i=0;i<4;i++){const a=i*PI/2+PI/4,m=add(b,box(1.5*s,.16,.16,.04),0x23272c,Math.cos(a)*1.45*s,.42,Math.sin(a)*1.45*s,1);m.rotation.y=-a;add(b,box(.16,.5,.16,.04),0x23272c,Math.cos(a)*2.05*s,.2,Math.sin(a)*2.05*s,1)}
 for(let i=0;i<18;i++){const a=i/18*2*PI,f=grp(b,Math.cos(a)*.95*s,.22,Math.sin(a)*.95*s);f.rotation.y=-a;const k=add(f,new THREE.ConeGeometry(.2*s,.85*s,8),flat(0x3f8fe8),.1,.18,0,.35),q=add(f,new THREE.ConeGeometry(.1*s,.5*s,8),flat(0xbfe9ff),.13,.1,.02,0);k.rotation.z=q.rotation.z=-.7;k.castShadow=q.castShadow=false;FL.push(f)}}
{const k=grp(ST,2.9,1.28,0);add(k,cyl(1.0,1.15,36,1.12),0x9aa9b3,0,.58,0,1,al);const t=add(k,new THREE.CircleGeometry(1.06,36),0xb9743c,0,1.06,0,.5);t.rotation.x=-PI/2;const h=add(k,box(2,.2,.32,.08),0x23272c,1.9,.95,.3,1);h.rotation.y=-.2;h.rotation.z=.14}
{const m=grp(S,-5.1,-.62,.6);add(m,cyl(.75,.16,30),0xc58a4c,0,.08,0,1);[[0,0xd8342a],[.62,0xe04a35],[-.35,0xc92e25]].forEach(([x,c],i)=>{const b=add(m,ball(.48),c,x,.42,i*.5-.2,1,{shine:.6});b.scale.y=.85;add(m,new THREE.ConeGeometry(.16,.12,5),0x3f8a45,x,.85,i*.5-.2,.8)});const n=add(m,cap(.16,.95),0x4f9d3f,-1.0,.17,1.4,1);n.rotation.z=1.4;n.rotation.y=.5}// ---- pot, lid and all parts. Every part is cut at +-A so its front can come off
const END=53.65,A=.98,GN=0x2f9e62,BR=0xd9a53a,DALC=0xe9b02f,Y0=.62;
const lat=(p,prof,c,a,b,ink=1,o={},capc=0x8c979e,fn)=>{const q=grp(p),D=G2=>{if(fn){const P=G2.attributes.position;for(let i=0;i<P.count;i++){const v=fn(P.getX(i),P.getY(i),P.getZ(i));P.setXYZ(i,...v)}G2.computeVertexNormals()}return G2};add(q,D(new THREE.LatheGeometry([...prof,prof[0]].map(([r,y])=>new THREE.Vector2(r,y)),Math.max(8,Math.ceil((b-a)*14)),a,b-a)),c,0,0,0,ink,o);if(b-a<6.2)for(const f of[a,b]){const s=new THREE.ShapeGeometry(new THREE.Shape(prof.map(([r,y])=>new THREE.Vector2(r,y))));s.rotateY(f-PI/2);add(q,D(s),capc,0,0,0,ink)}return q};
const two=(p,f,prof,c,ink,o,capc,fn)=>[lat(p,prof,c,A,2*PI-A,ink,o,capc,fn),lat(f,prof,c,-A,A,ink,o,capc,fn)];
const PT=grp(S,0,Y0,.2),FR=grp(PT),body=[[0,0],[1.75,0],[1.95,.12],[2.02,.35],[2.02,2.75],[2.2,2.8],[2.24,2.95],[2.2,3.08],[1.88,3.08],[1.86,2.8],[1.84,.4],[1.72,.22],[0,.2]];
two(PT,FR,body,0x93a4b0,1,al,0xaab7bf);lat(PT,[[1.86,2.75],[1.84,.4],[1.72,.21],[1.7,.215],[1.82,.42],[1.835,2.75]],0x6d7a83,A,2*PI-A,0,{b:.2});
for(const y of[.75,2.35])for(const[a,b,p]of[[A,2*PI-A,PT],[-A,A,FR]])add(p,new THREE.TorusGeometry(2.03,.035,8,60,b-a),0x98a4ab,0,y,0,.7).rotation.set(-PI/2,0,-(PI/2-a),'XYZ');
const HD=[-1,1].map(s=>{const h=grp(PT,s*2.2,2.35,0);add(h,box(.5,.5,.8,.08),0x98a4ab,0,0,0,1,al);add(h,box(1.15,.36,.62,.14),0x25282d,s*.72,.05,0,1,{shine:.35});return h});
// long body handle of the last cooker
const LH=grp(PT,2.15,2.55,0);add(LH,box(.5,.5,.6,.08),0x98a4ab,.1,-.05,0,1,al);add(LH,box(2.2,.34,.56,.14),0x25282d,1.35,.0,0,1,{shine:.35});
const hc=new THREE.Color(0xf04a14),wc=new THREE.Color(0x79b9d6),wb=new THREE.Color(0x5a9fc4),dc=new THREE.Color(0xf2bf45),db=new THREE.Color(0xdf9f26);
const mT=paint(0x79b9d6,{b:.2501,shine:.3}),mB=paint(0x5a9fc4,{b:.2502}),mC=paint(0x6fb2d2,{b:.2503});
const WA=grp(PT),WT=add(WA,cyl(1.83,.12,48),mT,0,1.55,0,.8),WB=lat(WA,[[0,.24],[1.7,.24],[1.8,.45],[1.8,1.5],[0,1.5]],mB,A,2*PI-A,.6,{},mC);
const FM={b:.06,emissive:0xffffff,emissiveIntensity:.32};
const BU=inst(PT,ball(.16,14),0xd8f1fb,34,q=>{},.6),PF=inst(PT,ball(.5,18),0xffffff,46,q=>{},.3,FM),P2=inst(S,ball(.5,18),0xffffff,70,q=>{},.3,FM),JT=inst(S,ball(.5,16),0xffffff,60,q=>{},.3,FM),CH=inst(S,box(.34,.22,.3,.03),0xefe6d2,56,q=>{},1);
const GRN=inst(S,new THREE.SphereGeometry(.13,12,8),0,90,(q,i)=>[0xf6c23c,0xe89a22,0xf8d470][i%3],.8);
// ---- outer lid (vent hole in the middle)
const lidP=[[.16,.61],[.9,.56],[1.7,.34],[2.05,.16],[2.32,.12],[2.36,-.02],[2.3,-.12],[1.8,-.12],[1.76,.05],[.9,.4],[.16,.45]],LC=0xa3b2bc,lidC=[[.31,.6],...lidP.slice(1,-1),[.31,.45]];
const LD=grp(S),LW=lat(LD,lidP,LC,0,2*PI,1,al),LBk=lat(LD,lidC,LC,A,2*PI-A,1,al,0xc3cdd3),LF=grp(LD),LFm=lat(LF,lidC,LC,-A,A,1,al,0xc3cdd3);
for(const r of[1.2,1.75])for(const[a,b,p]of[[A,2*PI-A,LD],[-A,A,LF]])add(p,new THREE.TorusGeometry(r,.03,8,60,b-a),0xa7b2b8,0,r<1.5?.49:.33,0,.6).rotation.set(-PI/2,0,-(PI/2-a),'XYZ');
const KN=grp(LD);add(KN,cyl(.32,.3,26),0x25282d,0,.78,0,1,{shine:.4});add(KN,ball(.42),0x25282d,0,1.08,0,1,{shine:.5}).scale.y=.62;
const CLP=[...Array(6)].map((_,i)=>{const a=i*PI/3+PI/6,p=grp(i==0||i==5?LF:LD);p.rotation.y=a;const h=grp(p,0,-.02,2.36);add(h,box(.5,.34,.24,.06),0xd9482f,0,0,.06,1,{shine:.3});const q=grp(h,0,.0,.14);add(q,box(.3,.75,.16,.05),0xe25a3c,0,-.4,0,1,{shine:.3});add(q,box(.4,.16,.4,.05),0xe25a3c,0,-.72,-.12,1);return q});
const ventP=[[.16,.4],[.16,1.12],[.27,1.12],[.31,.88],[.5,.82],[.5,.615],[.3,.615],[.3,.4]];
const VT=grp(LD),VF=grp(LF);two(VT,VF,ventP,BR,1,{shine:.5,b:.16},0xf0c45c);
const mkW=p=>{const w=grp(p);add(w,cyl(.5,.5,30,.46),0xc3ccd2,0,.25,0,1,al);add(w,cyl(.56,.13,30),0xaab5bc,0,.07,0,1,al);add(w,cyl(.46,.3,30,.4),0x25282d,0,.65,0,1,{shine:.5});for(let i=0;i<4;i++){const a=i*PI/2+.5;add(w,box(.14,.2,.06,.02),0x2a2f38,Math.sin(a)*.485,.3,Math.cos(a)*.485,.6).rotation.y=a}add(w,ball(.2,20),0xd9482f,0,.86,0,1,{shine:.6});return w};
const WG=mkW(LD);
// rubber ring between lid and pot
const gP=[[1.9,-.29],[1.86,-.2],[1.9,-.12],[2.2,-.12],[2.25,-.2],[2.2,-.29]],GK=grp(LD),GF=grp(GK);two(GK,GF,gP,GN,1,{shine:.35,b:.2},0x49c47f);
// safety valve: half of it, seen on the cut face of the lid
const sr=1.2,SV=grp(LD,Math.sin(A)*sr,.47,Math.cos(A)*sr),sN=V(-Math.cos(A),0,Math.sin(A)).multiplyScalar(.02);SV.position.add(sN);
const svP=[[.13,-.16],[.13,.3],[.24,.3],[.24,.16],[.38,.16],[.38,.02],[.25,.02],[.25,-.16]];lat(SV,svP,BR,A,A+PI,1,{shine:.5,b:.16},0xf0c45c);
const mM=paint(0xdfe8ee,{b:.1204}),CO=lat(SV,[[0,-.14],[.13,-.14],[.13,.26],[0,.26]],mM,A,A+PI,1,{},mM);
const H2=add(SV,box(.3,.2,.02,.01),0x23272c,0,-.02,0,0);H2.rotation.y=A-PI/2;H2.position.copy(sN).multiplyScalar(-.3);
const DRP=inst(S,ball(.1,12),0xf0581e,16,q=>{},1);
// ---- the last cooker: inward rim and inner lid
const IR=1.62,el=(x,y,z)=>{const r=Math.hypot(x,z);return[x,y,z*(1-.12*cl((2.0-r)/(2.0-IR)))]};
const LP=grp(PT),LPF=grp(FR);{const p=[[IR,3.02],[IR-.03,3.1],[IR,3.18],[1.95,3.25],[2.22,3.2],[2.31,3.05],[2.3,2.84],[2.24,2.84],[2.24,3.09],[1.9,3.09]];two(LP,LPF,p,0x9fb0bc,1,al,0xc3cdd3,el)}
const IL=grp(PT);IL.rotation.order='YZX';const ILs=(r,y,z)=>[r,y,z*.889];
{lat(IL,[[.16,.42],[1.0,.40],[1.36,.33],[1.48,.06],[1.78,.02],[1.8,-.03],[1.78,-.1],[1.42,-.1],[1.3,.2],[.98,.28],[.16,.3]],0xaebcc5,0,2*PI,1,al,0,ILs);lat(IL,[[1.5,.04],[1.5,.16],[1.76,.16],[1.8,.1],[1.76,.03]],GN,0,2*PI,1,{shine:.35,b:.2},0,ILs);lat(IL,[[.16,.28],[.16,.95],[.27,.95],[.31,.7],[.46,.64],[.46,.41]],BR,0,2*PI,1,{shine:.5,b:.16});
 add(IL,cyl(.2,.2,6),BR,-.85,.46,0,1,{shine:.5});add(IL,cyl(.11,.12,16),0xdfe8ee,-.85,.6,0,.8);
 add(IL,box(.5,.2,.5,.05),0x98a4ab,.72,.5,0,1,al);add(IL,box(3.35,.3,.5,.13),0x25282d,2.55,.72,0,1,{shine:.4});add(IL,box(.5,.06,.2,.02),0xd9482f,3.5,.89,0,.8)}
const W2=mkW(IL);
// ---- props: drill, thermometer, clock, plate, splashes, planks
const DR=grp(S);{add(DR,cyl(.13,1.5,14),0xaab5bc,0,.75,0,1,al);add(DR,new THREE.ConeGeometry(.13,.25,14),0xaab5bc,0,-.1,0,1).rotation.x=PI;DR.userData.s=grp(DR);for(let i=0;i<7;i++){const m=add(DR.userData.s,box(.3,.05,.08,.02),0x7d8995,0,.1+i*.2,0,.7);m.rotation.y=i*.9;m.rotation.z=.4}add(DR,cyl(.3,.5,20,.38),0x2a2f38,0,1.75,0,1);add(DR,cyl(.55,1.5,28),0xe07a1f,0,2.75,0,1,{shine:.5});add(DR,cyl(.57,.2,28),0x2a2f38,0,2.3,0,1);add(DR,cyl(.45,.4,28,.3),0x2a2f38,0,3.65,0,1);const h=add(DR,box(2.0,.6,.55,.2),0xe07a1f,1.3,3.0,0,1,{shine:.4});add(DR,box(.75,1.1,.8,.12),0x2a2f38,2.5,3.0,0,1);add(DR,box(.2,.3,.3,.06),0x2a2f38,.95,2.6,0,1)}
const lab=(w,h,f)=>flat(0xffffff,{map:canvasTex(w,h,f)}),TM=grp(S);let RC;{add(TM,box(1.75,5.2,.3,.1),0xf6ecd0,0,2.7,0,1);add(TM,box(2.4,.35,1.3,.1),0xa9683a,0,.17,0,1);const m=add(TM,new THREE.PlaneGeometry(1.6,5),lab(640,2000,(x,w,h)=>{x.fillStyle='#f6ecd0';x.fillRect(0,0,w,h);x.fillStyle='#2a2f38';for(let i=0;i<=26;i++){const y=1550-i*50;x.fillRect(215,y-4,i%5?40:75,8)}x.font='900 140px Poppins';x.textBaseline='middle';x.fillText('100°',270,800);x.fillStyle='#d8342a';x.fillText('120°',270,400);x.strokeStyle='rgba(120,90,50,.35)';x.lineWidth=14;x.beginPath();x.roundRect(20,20,w-40,h-40,60);x.stroke()}),0,2.7,.17,0);m.userData.noaux=true;add(TM,cyl(.13,3.8,18),0xe3eef0,-.42,3.1,.24,.8);add(TM,ball(.34,22),0xd8342a,-.42,1.05,.28,1,{shine:.6});RC=add(TM,cyl(.09,1,14),0xe03a2a,-.42,1.2,.36,.4,{emissive:0x801000,emissiveIntensity:.4})}
const CK2=grp(S,2.15,6.2,-4.95);let SEC,H1,HM;{const r=add(CK2,cyl(1.35,.3,48),0xd9482f,0,0,0,.8,{shine:.4});r.rotation.x=PI/2;const f=add(CK2,new THREE.CircleGeometry(1.15,48),lab(512,512,(x,w,h)=>{x.fillStyle='#fdf6e2';x.fillRect(0,0,w,h);x.fillStyle='#2a2f38';for(let i=0;i<12;i++){x.save();x.translate(256,256);x.rotate(i*PI/6);x.fillRect(-8,-238,16,i%3?30:58);x.restore()}}),0,0,.16,0);f.userData.noaux=true;SEC=add(CK2,new THREE.CircleGeometry(1.0,40,-PI/2,PI),flat(0x35c06a),0,0,.18,.4);H1=grp(CK2,0,0,.22);add(H1,box(.11,.62,.05,.02),0x2a2f38,0,.27,0,.5);HM=grp(CK2,0,0,.27);add(HM,box(.08,.98,.05,.02),0x2a2f38,0,.44,0,.5);add(CK2,ball(.1,14),0xd9482f,0,0,.28,.5)}
const PL=grp(S);{lat(PL,[[0,.05],[1.2,.05],[1.45,.3],[1.55,.3],[1.5,.2],[1.25,-.03],[0,-.03]],0xc9d3d8,0,2*PI,1,al);for(const[x,z,c]of[[-.5,-.35,0x5aa94e],[.5,-.4,0xd8602a]]){lat(PL,[[0,.1],[.32,.1],[.42,.45],[.47,.45],[.36,.04],[0,.04]],0xc9d3d8,0,2*PI,1,al).position.set(x,0,z);const f=add(PL,cyl(.38,.06,24),c,x,.36,z,.6,{b:.4})}add(PL,new THREE.SphereGeometry(.55,24,12,0,7,0,PI/2),0xfffaf0,.1,.06,.55,.9,{b:.12}).scale.y=.75;}
const SPL=inst(S,ball(1,18),0,26,(q,i)=>[0xf2bf45,0xe9a82f,0xf6cf66][i%3],.7,{shine:.3});
const CK=add(S,new THREE.ShapeGeometry((()=>{const s=new THREE.Shape();for(let i=0;i<26;i++){const a=i/26*2*PI,r=i%2?1.9+.5*rnd(i):2.7+1.9*rnd(i+9);s[i?'lineTo':'moveTo'](Math.cos(a)*r,Math.sin(a)*r)}return s})()),0x6b5a48,.3,13.96,.6,.8);CK.rotation.x=PI/2;
const PK=grp(S,.3,13.8,.6);for(const[a,z]of[[.5,0],[-.6,-.12]]){const b=grp(PK,0,z,0);b.rotation.y=a;add(b,box(8.6,.12,1.15,.03),0xc08a50,0,0,0,1,{b:.4});for(const s of[-1,1])for(const q of[-.3,.3])add(b,ball(.13,12),0x59636b,s*3.9,-.08,q,1)}
const mkA=(p,L2,w,c)=>{const m=add(p,arrowG(L2,w),c,0,0,0,1);m.castShadow=false;return m},AR=[-1,0,1].map(()=>mkA(PT,1.25,.46,0xf0522d)),AG=[-1,0,1].map(()=>mkA(PT,1.1,.42,0x35c06a)),sA=(m,k)=>{m.visible=k>.02;m.scale.setScalar(Math.max(.01,k))};
// ---- helpers
const M=new THREE.Matrix4(),Q=new THREE.Quaternion(),Q0=new THREE.Quaternion(),set=(m,i,p,s,q=Q0)=>{s=Math.max(.0001,s);M.compose(p,q,V(s,s,s));m.setMatrixAt(i,M)},FAR=V(0,-60,0);
const pulse=(a,b,t,w=.25)=>ss(a,a+w,t)*(1-ss(b-w,b,t)),pop=(a,t,d=.25)=>back((t-a)/d);
const bounce=x=>{x=cl(x);return x<.6?(x/.6)**2:1-.16*Math.sin((x-.6)/.4*PI)};
const K=[[0,-14,10,25,3.5,0],[1.3,-10,8,20.5,2.9,0],[2.9,6,9,19.5,3.0,.1],[4.4,9,8,20.5,3.1,.1],[5.4,3,7.5,16,2.8,0],[6.8,-3,6,15.5,3.1,0],[7.3,-6,-12,19,10.7,.1],[7.95,-7,-11,19.5,10.9,.2],[8.75,-9,17,20,4.4,.1],[9.6,-14,22,14.5,4.6,.1],[11.0,-10,18,13.5,4.5,.1],[12.2,-3,9,14.5,3.6,0],[13.3,6,7,13,4.5,.1],[15.4,14,10,15.5,4.4,.1],[17.2,20,6,17,3.9,.2],[18.8,24,5,15.5,3.8,.3],[20.0,14,14,18,4.0,.1],[21.4,4,15,17.5,3.8,0],[22.8,-4,9,19.5,3.4,-.6],[24.3,-7,6,27,3.6,-.55],[26.4,-4,5,26.5,3.7,-.5],[28.0,3,4,24,4.3,.1],[29.6,1,7,17,3.6,0],[30.9,-4,9,8.6,4.3,.0],[31.7,-5,7,9.5,4.4,0],[32.35,-4,-13,18.5,11.1,.3],[33.4,2,-12,17.5,11.0,.3],[34.3,-14,14,13.5,4.8,.7],[36.0,-20,11,8.6,4.25,.8],[37.9,-18,10,9.0,4.3,.8],[39.9,-10,10,17,4.0,.2],[41.1,-6,13,24,3.0,-.95],[42.0,-2,9,23,3.9,-.6],[43.3,4,8,24,4.8,0],[44.6,-4,19,22.5,3.9,.2],[45.8,-12,16,18.5,3.3,.3],[47.2,-8,7,15.5,3.2,.2],[49.4,-3,9,17,3.3,.3],[51.4,-22,12,23,3.5,.9],[52.6,-18,11,24.5,3.5,.4],[END,-14,10,25,3.5,0]];
const cam=t=>{let n=0;while(n<K.length-2&&t>=K[n+1][0])n++;const p=K[Math.max(0,n-1)],a=K[n],b=K[n+1],q=K[Math.min(K.length-1,n+2)],h=b[0]-a[0],u=cl((t-a[0])/h);return a.map((x,i)=>{if(!i)return t;const d=(p1,p2,p3)=>{const s1=(p2[i]-p1[i])/((p2[0]-p1[0])||1),s2=(p3[i]-p2[i])/((p3[0]-p2[0])||1);return s1*s2<=0?0:2*s1*s2/(s1+s2)};const m0=n?d(p,a,b):0,m1=n<K.length-2?d(a,b,q):0;return(2*u**3-3*u*u+1)*x+(u**3-2*u*u+u)*h*m0+(-2*u**3+3*u*u)*b[i]+(u**3-u*u)*h*m1})};
// captions never join two sentences: SE = last word of each sentence or clause
const SE=new Set([8, 13, 20, 28, 37, 43, 49, 55, 58, 66, 73, 76, 82, 84, 92, 95, 100, 105, 111, 124, 128, 132, 139, 147, 155, 159, 166]);const caps=[];for(let i=0;i<W.length;){let q=W[i][0],n=1;const b=W[i+1];if(b&&!SE.has(i)&&(q+' '+b[0]).length<=13&&b[1]-W[i][2]<.2){q+=' '+b[0];n=2}caps.push([W[i][1],q]);i+=n}caps.forEach((c,k)=>c.splice(1,0,caps[k+1]?.[0]??c[0]+1));
const TB=6.76,TC=7.2,BO=42.15; // lid blows off, hits the ceiling, second burst
function frame(t){
 // pressure 0..1 (shakes everything)
 const pr=t<TB?ss(4.6,TB,t):t<9?0:t<16.4?.45*ss(11.6,13.2,t)*(1-ss(15.6,16.6,t)):t<30?0:t<37.4?ss(30.8,33,t)*(1-.35*ss(33.6,34.2,t)):t<38?1-ss(37.4,37.9,t):t<BO?.5*ss(41.2,BO,t):0;
 const s1=.055*pr*pr;PT.position.set(s1*Math.sin(t*61),Y0+Math.abs(s1*Math.sin(t*47)),.2+s1*Math.cos(t*53));
 // fronts: pot and lid
 const oP=Math.max(pulse(4.5,7.6,t,.6),pulse(11.7,17.2,t,.55),pulse(22.9,40.7,t,.6),pulse(44.35,50.6,t,.6)),oL=Math.max(pulse(11.7,17.2,t,.55),pulse(22.9,40.7,t,.6));
 FR.position.set(-8.5*oP*oP,-1.0*oP*oP,3.0*Math.min(1,oP*2.2));FR.rotation.y=-.9*oP;FR.visible=oP<.97;
 LF.position.set(-7.5*oL*oL,2.6*oL*oL,3.0*Math.min(1,oL*2));LF.rotation.y=-.8*oL;const lf=oL<.97;LFm.visible=oL>.001&&lf;LBk.visible=oL>.001;LW.visible=oL<=.001;LF.children.forEach(c=>{if(c!==LFm)c.visible=lf});GF.position.copy(LF.position);GF.rotation.copy(LF.rotation);GF.visible=lf;
 // outer lid
 const gk=t>19.4,seat=3.1+(t>20.9?.17:0),lk=i=>back((t-1.2-i*.1)/.2);let ly=seat,lx=0,lz=0,rx=0,ry=0,rz=0,sit=1;
 if(t<1.2){const d=ss(.0,1.1,t);ly=mix(8.2,3.1,d);rx=.22*(1-d)*Math.sin(t*3+1.6);rz=.16*(1-d)}
 else if(t>TB&&t<TC){const u=(t-TB)/(TC-TB);ly=mix(3.1,12.18,1-Math.pow(1-u,1.3));lx=.3*u;lz=.4*u;rx=-.3*u;ry=u*1.2;rz=.24*u}
 else if(t>=TC&&t<8.15){const j=Math.exp(-(t-TC)*6)*Math.sin((t-TC)*46)*.06;ly=12.18;lx=.3;lz=.4;rx=-.3+j;ry=1.2;rz=.24+j}
 else if(t>=8.15&&t<8.85){const u=bounce((t-8.15)/.7),v=ss(0,.6,(t-8.15)/.7);ly=mix(12.18,3.1,u);lx=.3*(1-v);lz=.4*(1-v);rx=-.3*(1-v);ry=1.2*(1-v);rz=.24*(1-v)}
 else if(t>19.3&&t<21.1){const u=ss(19.3,19.75,t)*(1-ss(20.75,20.98,t));ly=mix(t<20.4?3.1:3.27,5.0,u);rx=.1*u*Math.sin(t*3)}
 else if(t>=BO&&t<END-1.4){const u=(t-BO)/.55;ly=3.27+14*u;rx=-1.2*u;rz=1.4*u;lx=1.6*u;ry=2*u}
 else if(t>=END-1.4){const d=1-ss(END-1.15,END,t);ly=8.2+9*d;rx=.22*Math.sin(1.6);rz=.16}
 LD.position.set(PT.position.x*sit+lx,ly+PT.position.y+.13+s1*1.2*Math.abs(Math.sin(t*70)),PT.position.z+lz);LD.rotation.set(rx,ry,rz+s1*.45*Math.sin(t*66));LD.visible=t<BO+.7||t>END-1.3;
 CLP.forEach((q,i)=>{let a=t<TB?mix(-1.75,0,lk(i)):t<8.8?-1.5-rnd(i):mix(-1.6,0,back((t-9.0-i*.05)/.2));if(t>19.0&&t<21.4)a=mix(0,-1.6,ss(19.0+i*.03,19.25+i*.03,t)*(1-ss(20.95+i*.05,21.15+i*.05,t)));if(t>41.6)a=mix(0,-1.75,back((t-41.62-i*.08)/.15));if(t>END-2)a=-1.75;q.rotation.x=a});
 // knob, drill, vent, weight
 const kn=ss(8.7,9.15,t);KN.visible=kn<.98||t>BO+1;const k0=t>BO+1?0:kn;KN.position.set(3.5*k0,7*k0,1.5*k0);KN.rotation.set(0,k0*9,-k0*3);
 const dr=t<20?pulse(8.95,10.35,t,.3):pulse(33.85,35.25,t,.3),D2=t>20;DR.visible=dr>.01;const by=LD.position.y+(D2?.55:.62)-.35*ss(D2?34.35:9.35,D2?34.7:9.75,t);DR.position.set(D2?SV.position.x:0,by+9*(1-dr),D2?SV.position.z+.2:.2);DR.userData.s.rotation.y=t*40;DR.rotation.y=-.5;DR.position.x+=.02*Math.sin(t*90)*dr;
 const vt=ss(10.0,10.25,t),vv=t>10&&t<BO+1;VT.visible=VF.visible=vv;VF.visible=vv&&lf;VT.position.y=(1-vt)*4;if(oL<.001)VF.position.y=VT.position.y;else VF.position.y=0;
 const wh=ss(13.25,13.45,t)*(1-ss(16.2,16.5,t)),wd=bounce((t-10.4)/.45);WG.visible=t>10.4&&t<BO+1;const wb2=t>28.9?0:pulse(25.2,28.9,t,.3)*(Math.sin(t*5)>.1?.7:0),lift=Math.max(wh,wb2);WG.position.set(.03*Math.sin(t*77)*lift,1.02+7*(1-wd)+lift*(.36+.07*Math.sin(t*57))+.05*pr*Math.abs(Math.sin(t*60))*(t>31?1:0),.03*Math.cos(t*63)*lift);WG.rotation.set(.1*lift*Math.sin(t*49),t*.0+lift*t*3%6.28,.1*lift*Math.cos(t*43));
 // gasket
 const gi=ss(19.75,20.35,t);GK.visible=t>19.7&&t<BO+1;const dn=ss(20.75,20.98,t);{const Yp=PT.position.y+3.08+.3,wx=6.5*(1-gi);GK.position.set(wx,t<21?Yp-LD.position.y+.6*(1-gi):0,0);GK.rotation.set(0,0,-.5*(1-gi));GK.scale.y=t<20.75?1.35:mix(1.35,1,dn);if(t>=20.98)GK.position.y=0}
 // safety valve
 const sv=ss(35.0,35.3,t);SV.visible=t>34.6&&t<BO+1;SV.children.forEach((c,i)=>c.visible=c===H2?t>34.6&&t<35.3:t>35);const sy=(1-bounce((t-35.0)/.4))*4;SV.position.set(Math.sin(A)*sr+sN.x,.47+sy,Math.cos(A)*sr+sN.z);H2.position.y=-.02-sy;
 const hot=ss(36.6,37.4,t),ml=ss(37.35,37.75,t);mM.color.set(0xdfe8ee).lerp(hc,hot);CO.visible=t>35.3&&ml<.97&&t<BO;CO.position.y=mix(2.2*(1-bounce((t-35.3)/.35)),-.25,ml);CO.scale.y=1-.8*ml;if(t<35.35)CO.visible=false;
 const svw=LD.localToWorld(V(SV.position.x,.5,SV.position.z));for(let i=0;i<16;i++){const k=t-37.4-i*.045,y=svw.y-.3-7*k*k;set(DRP,i,k>0&&y>PT.position.y+1.6?V(svw.x+(rnd(i)-.5)*.12,y,svw.z+(rnd(i+3)-.5)*.12):FAR,.45+.65*rnd(i))}DRP.instanceMatrix.needsUpdate=true;
 // water turns into dal
 const dl=ss(26.4,27.1,t)*(1-ss(50.7,51.0,t));mT.color.copy(wc).lerp(dc,dl);mB.color.copy(wb).lerp(db,dl);mC.color.copy(mT.color).multiplyScalar(.93);const lev=mix(1,.55,ss(BO,BO+.5,t)*(1-ss(50.7,51.2,t)));WA.scale.y=lev;WA.position.y=.24*(1-lev);const wy=1.55*lev+.24*(1-lev);
 for(let i=0;i<34;i++){const a=rnd(i)*6.28,r=1.62*Math.sqrt(rnd(i+40)),p=(t*(1.4+rnd(i+3))+rnd(i+8))%1;set(BU,i,V(Math.cos(a)*r,wy+.06+.1*Math.sin(p*3.1),Math.sin(a)*r),Math.sin(p*PI)*(.6+.7*rnd(i+2))*(1-.6*dl))}BU.instanceMatrix.needsUpdate=true;
 // dal grains: swim in the pot, some plug the vent, some fly at the burst
 const blk=ss(30.2,30.75,t)*(t<BO?1:0);for(let i=0;i<90;i++){let p=FAR,s=0;if(i<50){const a=rnd(i+11)*6.28+t*.5*(rnd(i)-.5),r=1.6*Math.sqrt(rnd(i+90)),y=wy+.08+.07*Math.sin(t*5+i);p=V(PT.position.x+Math.cos(a)*r,PT.position.y+mix(y+2.2*(1-ss(26.4+rnd(i)*.3,26.9+rnd(i)*.3,t)),y,1),PT.position.z+Math.sin(a)*r);s=dl*(.7+.5*rnd(i+4))}
  else if(i<62){const j=i-50,u=ss(30.15+j*.04,30.65+j*.04,t),q=LD.localToWorld(V((rnd(j+3)-.5)*.14,.46+.6*(1-j/12),.06+.03*(j%2)));if(t>30.1&&t<BO){p=V(PT.position.x+(rnd(j)-.5)*1.4,PT.position.y+1.7,PT.position.z+rnd(j+5)*.9).lerp(q,u);p.x+=Math.sin(u*PI)*.3*(rnd(j+8)-.5);s=1.05*ss(30.1,30.2,t)}}
  else{const k=t-BO,a=rnd(i)*6.28,v=2+4*rnd(i+1);if(k>0&&k<1.6){p=V(Math.cos(a)*v*k,4+(9+6*rnd(i+2))*k-11*k*k,.2+Math.sin(a)*v*k);s=1.6*(p.y>-.5?1:0)}}
  M.compose(p,Q.setFromEuler(new THREE.Euler(i,i*2+t*(i<50?.6:0),0)),V(Math.max(.0001,s),Math.max(.0001,s*.6),Math.max(.0001,s)));GRN.setMatrixAt(i,M)}GRN.instanceMatrix.needsUpdate=true;
 // steam inside
 const inS=t<TB?ss(1.3,5.6,t)*Math.max(.3,pr):t<9?0:t<BO?ss(9.8,12.4,t)*(.5+.5*Math.max(pr,ss(23,24,t)))*(1-ss(19.2,19.4,t)*(1-ss(21.1,21.8,t))):ss(46,46.8,t)*.85*(1-ss(50.6,51,t)),top=t>BO?2.75-wy:1.2+1.55*0;
 for(let i=0;i<46;i++){const a=rnd(i+70)*6.28,p=(t*mix(.55,1.5,pr)+rnd(i))%1,R=1.25*Math.sqrt(rnd(i+20));set(PF,i,V(Math.cos(a+t*1.5)*R,wy+.25+(2.85-wy-.35)*.9*p,Math.sin(a+t*1.5)*R),i<46*inS?Math.sin(p*PI)*(.45+.35*rnd(i+5)):0)}PF.instanceMatrix.needsUpdate=true;
 // steam outside: open pot, bursts, edge leak
 const open=t<1.2?1-ss(.95,1.2,t):t>19.3&&t<21?pulse(19.4,20.95,t,.3):t>43?pulse(43.1,45.3,t,.4)*.8+ss(END-1.3,END-.3,t):0;
 for(let i=0;i<70;i++){let q=FAR,s=0;const kb=t>=BO?t-BO:t-TB,bu=t>TB&&kb>0&&kb<2.2;
  if(bu){const p=cl(kb/(1.1+.7*rnd(i))),a=rnd(i)*6.28,r=(.4+2.6*rnd(i+3))*Math.pow(p,.6);q=V(Math.cos(a)*r,3.8+(2.5+(t>BO?5:7)*rnd(i+6))*Math.pow(p,.55),.2+Math.sin(a)*r*.6);s=Math.sin(Math.min(1,p*3)*PI/2)*(1.5-.9*p)*(1-ss(.65,1,p));if(i>50&&t<BO)s=0}
  else if(open>.01){const p=(t*.75+rnd(i)+.0)%1;const tt=(t+(t>END-1.5?-END:0));const p2=((tt*.75+rnd(i))%1+1)%1;const lo=t>19&&t<21.2;q=V((rnd(i+4)-.5)*2.4*(1+p2),(lo?3.75:4.2)+p2*(lo?.75:3.2),(rnd(i+5)-.5)*2+.2);s=i<20?open*Math.sin(p2*PI)*(lo?.5:.6+.9*p2):0}
  else if(t>16.7&&t<19.5){const a=i*2.4,p=(t*1.7+rnd(i))%1,r=2.35+1.5*p;q=V(Math.sin(a)*r,LD.position.y-.12+.5*p*p+.1*(rnd(i+2)-.5),.2+Math.cos(a)*r);s=pulse(17.2,19.5,t,.3)*Math.sin(Math.pow(p,.6)*PI)*(.45+.55*p)}
  set(P2,i,q,s)}P2.instanceMatrix.needsUpdate=true;
 // jets: whistle and safety valve
 const jw=Math.max(wh,wb2*.8),js=t>37.45&&t<40.6?pulse(37.45,40.6,t,.4):0,je=pulse(50.9,52.3,t,.25);const w2=je>0?IL.localToWorld(V(0,1.0,0)):0;for(let i=0;i<60;i++){let q=FAR,s=0;const p=(t*2.1+rnd(i))%1;if(js>0){q=V(svw.x+(rnd(i+1)-.5)*(.1+1.3*p),svw.y+.35+3.6*p,svw.z+(rnd(i+2)-.5)*(.1+1.0*p));s=js*Math.sin(Math.pow(p,.55)*PI)*(.3+1.0*p)}
  else if(jw>.02||je>0){const a=i*2.4,r=.45+1.7*p,c=je>0?w2:LD.localToWorld(V(0,1.14,0));q=V(c.x+Math.sin(a)*r,c.y+.1+(.3+1.5*rnd(i+6))*p,c.z+Math.cos(a)*r);s=(je>0?je:jw)*Math.sin(Math.pow(p,.55)*PI)*(.22+.75*p)}set(JT,i,q,s)}JT.instanceMatrix.needsUpdate=true;
 // ceiling: chips, hole, planks, nervous dust
 CK.visible=t>TC&&t<END-1.5;CK.scale.setScalar(Math.max(.01,back((t-TC)/.12)));PK.visible=t>20&&t<END-1.5;const nv=pulse(31.7,33.9,t,.3);PK.position.set(.3+.06*nv*Math.sin(t*50),13.8-.07*nv*Math.abs(Math.sin(t*37)),.6);PK.rotation.z=.012*nv*Math.sin(t*44);
 for(let i=0;i<56;i++){const k=t<20?t-TC:0;if(t<20&&i<40){const a=rnd(i+9)*6.28,v=1.2+3*rnd(i);if(k<0||k>2)set(CH,i,FAR,0);else set(CH,i,V(.3+Math.cos(a)*(2.3+v*k),13.4-1.2*k-6.5*k*k*(.6+.6*rnd(i+2)),.8+Math.sin(a)*(2.0+v*k*.7)),.5+1.0*rnd(i+4),Q.setFromEuler(new THREE.Euler(k*7*rnd(i),k*6*rnd(i+1),i)))}else if(nv>0){const p=((t-31.7)*.9+rnd(i))%1,a=rnd(i+9)*6.28;set(CH,i,V(.3+Math.cos(a)*(1.5+2.8*rnd(i+3)),13.7-7*p*p-.4*p,.7+Math.sin(a)*2.4),nv*(.18+.4*rnd(i+4)),Q.setFromEuler(new THREE.Euler(p*5,i,p*4)))}else set(CH,i,FAR,0)}CH.instanceMatrix.needsUpdate=true;
 // arrows
 AR.forEach((m,i)=>{const k=t<TB?pop(5.05+i*.1,t):t>12.2&&t<13.4?pop(12.25+i*.08,t)*(1-ss(13.1,13.35,t)):t>30.9&&t<37.5?pop(31.0+i*.08,t)*(1-ss(37.3,37.5,t)):0;m.position.set((i-1)*.95,1.75+.14*Math.sin(t*16+i*1.3),1.05);sA(m,cl(k,0,1.2)*(t>30?.72:1)*(1+.07*Math.sin(t*20+i)))});
 AG.forEach((m,i)=>{const k=t>46.3&&t<49.6?pop(46.4+i*.1,t)*(1-ss(49.3,49.6,t)):0;m.position.set((i-1)*.95,wy+.42+.1*Math.sin(t*14+i*1.3),1.0);sA(m,k)});
 // thermometer, clock
 const tm=bounce((t-23.0)/.5)*(t>23?1:0),to=ss(28.6,29.2,t);TM.visible=t>23&&to<.98;TM.position.set(-3.05-7*to,-.62+11*(1-tm),1.7);TM.rotation.set(0,.22,0);const lv=mix(.6,2.1,ss(23.3,23.9,t))+ss(24.0,24.8,t)*1.0+.03*Math.sin(t*30)*(t>24.9?1:0);RC.scale.y=lv-.0;RC.position.y=1.1+lv/2;
 const cs=t>27.3&&t<29.6?1:0,ca=cs*ss(27.4,28.5,t)*PI;HM.rotation.z=-ca-.0;H1.rotation.z=-1.05-ca/12;const sc=pop(27.75,t,.35)*(1-ss(29.3,29.6,t));SEC.visible=sc>.02;SEC.scale.setScalar(Math.max(.01,sc));{const z=1+.16*pulse(27.3,29.3,t,.3);CK2.scale.setScalar(z)}
 // plate, splashes
 const pi=ss(40.45,41.1,t),pu=ss(50.4,51.0,t);PL.visible=t>40.4&&pu<.98;PL.position.set(-3.0-7*(1-pi)-8*pu,-.55+(t>BO?.25*Math.abs(Math.sin((t-BO)*12))*Math.exp(-(t-BO)*4):0),2.4);
 for(let i=0;i<26;i++){const d=.25+.3*rnd(i),k=pop(BO+d,t,.12)*(1-ss(50.6,51.4,t)),x=(rnd(i+2)-.5)*11,y=3.4+7.5*rnd(i+31);M.compose(k>.01?V(x,y-.25*ss(BO+.6,BO+5,t)*rnd(i+5),-5.13):FAR,Q0,V(Math.max(.001,k*(.16+.42*rnd(i+7))),Math.max(.001,k*(.2+.5*rnd(i+8))),Math.max(.001,.07*k)));SPL.setMatrixAt(i,M)}SPL.instanceMatrix.needsUpdate=true;
 // the last cooker: rim drops on, lid goes in tilted, turns, comes up under the rim
 const lp=bounce((t-43.55)/.5),out=ss(52.35,53.0,t);LP.visible=t>43.5&&out<.98;LPF.visible=LP.visible;LP.position.y=9*(1-lp)+11*out;LPF.position.y=LP.position.y;
 HD[1].visible=t<43.5||t>END-1.3;HD[1].position.y=2.35;HD[1].position.x=2.2+6*(t>END-1.3?1-ss(END-1.2,END-.4,t):0);LH.visible=t>43.5&&out<.98;LH.position.x=2.15+7*(1-ss(43.55,44.0,t))+7*out;
 IL.visible=t>44&&out<.98;const a1=ss(44.05,44.95,t),a2=ss(44.95,45.45,t),a3=ss(45.3,45.8,t),up=ss(46.0,46.5,t);const th=mix(1.32,mix(.72,0,a2),a1);IL.rotation.set(0,PI/2*(1-a3),th);IL.position.set(0,mix(7.5,mix(1.95,2.3,a2),a1)+(2.86-2.3)*up*(t>45.4?1:0)+11*out,0);
 const w3=bounce((t-50.35)/.4);W2.visible=t>50.3;W2.position.set(0,.86+7*(1-w3)+je*(.3+.06*Math.sin(t*57)),0);W2.rotation.z=.08*je*Math.sin(t*49);
 FL.forEach((f,i)=>f.scale.setScalar(.85+.28*Math.sin(t*23+i*1.9)*Math.sin(t*13+i)));
 // camera
 const k=cam(t),a=k[1]*PI/180,e=k[2]*PI/180,ex=(T,q,d)=>t>T?q*Math.exp(-(t-T)*d):0,bs=ex(TB,.3,7)+ex(TC,.3,8)+ex(BO,.35,5)+ex(8.6,t<9.4?.1:0,9)+s1*.5+.05*nv;
 C.position.set(k[5]+k[3]*Math.sin(a)*Math.cos(e)+bs*Math.sin(t*71),k[4]+k[3]*Math.sin(e)+bs*Math.sin(t*83),k[3]*Math.cos(a)*Math.cos(e));C.lookAt(k[5],k[4],0);L.position.set(-8,k[4]+8.5,15);L.target.position.set(0,k[4],0);draw();
 title(g,['PRESSURE','COOKER'],t<8?t-2.94:-1,'#ffc21c',235,165,1.2);title(g,['WHISTLE'],t-15.72,'#ffc21c',290,180,1.05);title(g,['GASKET'],t-21.82,'#ffc21c',290,190,1.0);title(g,['SAFETY','VALVE'],t-38.7,'#ffc21c',240,175,1.2);title(g,['INNER','LID'],t-48.68,'#ffc21c',240,180,1.1);showCaps(g,caps,t);
}
window.shot=t=>{frame(t);return o.toDataURL('image/jpeg',.93)};window.ready=1;
