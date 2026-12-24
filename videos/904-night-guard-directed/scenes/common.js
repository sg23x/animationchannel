// for all three scene files: import{…}from'./common.js'
export{shot,said,span}from'/library/stage.js';export*from'/library/flat/index.js';
import{rules,youAre,CAM_B,youBack,shadowOf,cast,handset,deskPhone,YOU,radio,waves,glow,talkK,EL,RR,LN,F,tone,DEFN}from'/library/flat/index.js';import{span}from'/library/stage.js';youAre('guard');DEFN.lvl=1;
export const go=(a,b,k)=>a.map((v,i)=>lerp(v,b[i],k));                 // slow camera move from camera a to camera b
export const push=(a,k,s=.12)=>{const x=a.slice();for(const i of[0,1,2])x[i]=lerp(a[i],a[i+3],k*s);return x};   // push in towards what the camera looks at
export const C=CAM_B;
export const RAYP=[.55,-4.62];      // Ray behind the glass, s4 to s33

// ---------- from the opening (d.js): use these everywhere
export const E=(l,a,b)=>ss(clamp((l-a)/(b-a))),night={clock:[5,2]};
export const tk=(id,who,l)=>{const q=span(id);let v=0;for(const s of q.subs||[])if(s.who==who)v=max(v,talkK(l,s.s-q.t0,s.e-q.t0));return v};
export const hold=(c,l,a=.006)=>{const x=c.slice();x[0]+=a*sin(l*1.3);x[1]+=a*sin(l*1.9+1);x[3]+=a*1.4*sin(l*1.1+2);x[4]+=a*sin(l*1.6);return x};   // a camera in somebody's hands
export const cellF=g=>{RR(g,-34,-170,68,190,16,'#14161C');RR(g,-26,-160,14,170,6,'#2E3240');if(DEFN.lvl){RR(g,-34,-170,4,190,2,'#5A6478');RR(g,-8,-158,34,30,9,'#20242E');EL(g,2,-143,8,8,'#0A0B0F');EL(g,2,-143,4,4,'#3A5470');EL(g,18,-143,5,5,'#0A0B0F');RR(g,30,-110,4,34,2,'#4A5264')}},atEar={x:168,y:-1420,k:'fist',f:cellF};
export const hisEar=[{},atEar],hisEarBack=[{x:-168,y:-1420,k:'fist',f:cellF},{}];
// a black figure with a thin edge of light
export const sil=(g,f,{col='#05070D',rim='#6F93C4',a=1,dx=9,dy=-5}={})=>{at(g,dx,dy,0,1,()=>shadowOf(g,f,a,rim));shadowOf(g,f,1,col)};
export const armTo=(c,x,y,x2,y2,w=190)=>{const J=YOU.sleeve;LN(c,[[x,y],[x2,y2]],w,J);const l=hypot(x2-x,y2-y)||1;LN(c,[[x2-(x2-x)/l*10,y2-(y2-y)/l*10],[x2,y2]],w*.86,tone(J,.72))};
export const cam2=(c,x,y,s,r,f)=>{c.save();c.translate(960,402);c.scale(s,s);c.rotate(r);c.translate(-x,-y);f();c.restore()};      // a camera over a flat picture
export const grab=(c,x,y,r,s,k,arm)=>{if(k>0)armTo(c,...arm,x+60*s,y+150*s,215*s);if(k>0)at(c,x,y,r,s,()=>RR(c,-118,-34,236,150,60,tone(YOU.skin,.74)));at(c,x,y,r,s,()=>handset(c));if(k>0)at(c,x,y,r,s,()=>[0,1,2,3].forEach(i=>RR(c,-116+i*59,-74,54,168,26,i%2?tone(YOU.skin,.9):YOU.skin)))};
export const PH=[.62,1.18],onDesk=(R,x,z,f,s=.5,near=.6)=>R.card(x,.79,z,g=>at(g,0,-228*s,0,s,()=>f(g)),{near});   // a close thing that stands on the desk in the real lobby
// a page (700 x 900, drawn by o.draw or the rules) lying flat on the desk at its place, for R.over(c=>lying(c,R,{hi:5,hk:1})). Camera x near -.1 or it looks cut
const PG=document.createElement('canvas');PG.width=700;PG.height=900;const pg=PG.getContext('2d');
export const lying=(c,R,o)=>{pg.setTransform(1,0,0,1,0,0);pg.clearRect(0,0,700,900);pg.translate(350,450);(o.draw?o.draw(pg):rules(pg,o));const x=-.1,y=.797,w=.24,z0=1.21,z1=1.51,N=300;let a=R.at(x-w/2,y,z0),b=R.at(x+w/2,y,z0);for(let i=0;i<N;i++){const z=lerp(z0,z1,(i+1)/N),p=R.at(x-w/2,y,z),q=R.at(x+w/2,y,z);if(p.z<.06)break;c.drawImage(PG,0,i*3,700,3,a.x,a.y,b.x-a.x,p.y-a.y+1.2);a=p;b=q}};
// your legs when you sit at the desk: thighs under the desk top, shoes in front of the chair. Use with youBack legs:0
export const sitLegs=R=>R.one('your legs',()=>[-.11,.11].forEach(x=>{R.box(x,.42,1.7,.15,.13,.52,'#262A33',{sh:0,hang:1,id:'leg',ok:'part of you'});R.box(x,.07,1.47,.12,.36,.13,'#20242C',{sh:0,hang:1,id:'leg',ok:'part of you'});R.box(x,0,1.41,.11,.08,.27,'#14141A',{sh:0,id:'shoe',ok:'part of you'})}));
