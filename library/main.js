import*as N from'./kit.js';import{kitchen}from'./kitchen.js';import{draw}from'./scenes.js';
N.init();const K=document.getElementById('k').getContext('2d');
for(const n in FN){const f=new FontFace(n,`url(fonts/${FN[n]}.woff2)`);await f.load();document.fonts.add(f)}
const A={};
A.kn=t=>{const S=A._kn=A._kn||(()=>{const S=kitchen(1);S.s.add(new N.T.AmbientLight(0x3E62B8,1.0));N.sun(S.s,0x8FC4FF,3.0,[-7,4.3,1.2],[0,.3,-.55],4);N.spot(S.s,0xFFB65A,2.2,[.77,1.72,-2.34],[.77,.9,-2.3],1.25,{decay:1.2});return S})();return N.render(S.s,N.cam(40,1.75,1.65,3.1,-.35,1.05,-.7),{con:1.1,sat:1.1})};
A.kd=t=>{const S=A._kd=A._kd||(()=>{const S=kitchen(0);S.s.add(new N.T.AmbientLight(0xC9A5C0,1.55));N.sun(S.s,0xFFE2A8,2.6,[-7,4.6,1.5],[0,.5,-.6],4);return S})();return N.render(S.s,N.cam(40,.15,1.45,2.3,.1,1.2,-1),{con:1.05})};
const fig=(bg,f)=>t=>{const k=cvs(1920,804,c=>{c.fillStyle=bg;c.fillRect(0,0,1920,804);f(c,t)});return k};
A.f1=fig('#E9C48C',(c,t)=>{at(c,300,360,0,1.7,()=>face(c,DAY,{cap:1,smile:1,look:-.3}));at(c,960,420,0,1.7,()=>face(c,NIGHT,{brow:1,open:.7,look:.6}));at(c,1580,440,0,1.6,()=>face(c,YOUNG,{fed:1,tash:0,brow:.7,open:.8,look:0}))});
A.f2=fig('#E9C48C',(c,t)=>{at(c,800,250,0,.62,()=>{const p=dadFront(c,{t});pancake(c,p[0],p[1],p[2])});at(c,1250,0,0,.75,()=>youBack(c,{t}))});
A.f3=fig('#E9C48C',(c,t)=>{at(c,560,1000,0,.5,()=>dadBack(c,{t,reach:1,rim:.0}));at(c,240,1000,0,.5,()=>dadBack(c,{t,off:1,rim:1}));at(c,820,250,0,.62,()=>dadFront(c,{t}));at(c,1500,330,0,.6,()=>victor(c))});
A.f4=fig('#D8A878',(c,t)=>mugHand(c,{t,cuff:.02}));A.f5=fig('#D8A878',(c,t)=>mugHand(c,{t:2,cuff:1}));
window.shot=(i,t)=>{if(i=='dna'){draw(K,t);return K.canvas.toDataURL('image/jpeg',.94)}K.setTransform(1,0,0,1,0,0);K.fillStyle='#000';K.fillRect(0,0,W,H);K.drawImage(A[i](t),0,138);return K.canvas.toDataURL('image/jpeg',.94)};window.ok=1;
