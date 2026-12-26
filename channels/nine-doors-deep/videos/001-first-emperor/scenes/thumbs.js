// Three thumbnails, 1920 x 1080, saved as 1280 x 720. python3 library/tools/thumbs.py 001
import*as A from'./art.js';import*as B from'./place.js';import*as Q from'./place2.js';import*as R from'./place3.js';import*as X from'./place4.js';import{K}from'./common.js';
const{vgrad,add,GOLD,LITE,motes}=A,{glow,EL,RR,LN,F,brush,tone,soft}=K;
const word=(c,s,x,y,z,col,o={})=>{c.save();A.LG(c,z,o.sp??2);c.textAlign=o.al||'left';c.lineJoin='round';c.shadowColor='rgba(0,0,0,.9)';c.shadowBlur=60;c.strokeStyle='#0B0306';c.lineWidth=z*.10;c.strokeText(s,x,y);c.strokeText(s,x,y);c.shadowBlur=0;c.fillStyle=col;c.fillText(s,x,y);c.restore()};
const dim=(c,x,y,r0,r1,a)=>{const g=c.createRadialGradient(x,y,r0,x,y,r1);g.addColorStop(0,'rgba(5,2,6,0)');g.addColorStop(1,`rgba(5,2,6,${a})`);c.fillStyle=g;c.fillRect(0,0,1920,1080)};
export const SHEETS={
 // 3: the hill cut open. You on top, the clay army under you, his room at the bottom
 3:(c)=>{const t=2.3;c.save();c.translate(1240,34);c.scale(1.5,1.5);c.translate(-960,-14);B.site(c,t,{you:0,moon:0});c.restore();
  // everything outside is cold and dark
  c.save();c.globalCompositeOperation='multiply';c.fillStyle='#A596D0';c.fillRect(0,0,1920,1080);c.restore();add(c,()=>{glow(c,1240,430,900,'#5A3E8C',.42)});
  vgrad(c,0,508,1920,572,[[0,'#4A2A28'],[.06,'#2E1719'],[.5,'#1B0D13'],[1,'#0D0509']]);for(let i=0;i<130;i++)EL(c,hsh(i,1)*1920,530+hsh(i,2)*550,4+12*hsh(i,3),3+8*hsh(i,4),i%2?'rgba(120,80,80,.28)':'rgba(4,1,3,.5)');
  // the army in its pit
  RR(c,-20,536,1960,150,0,'#070205');c.save();c.beginPath();c.rect(0,542,1920,138);c.clip();vgrad(c,0,536,1920,150,[[0,'#0C0508'],[1,'#3A1C18']]);for(let r=0;r<2;r++)for(let i=-1;i<23;i++){const q=r?.185:.15,x=20+i*88+(r?44:0),y=r?738:706;at(c,x,y,0,q,()=>{c.drawImage(A.spr((i+r*3+9)%6),-230,-1060);c.globalAlpha=r?.34:.66;c.drawImage(A.spr((i+r*3+9)%6,0,'dark'),-230,-1060)})}add(c,()=>glow(c,960,740,760,'#FF9A3A',.26));c.restore();
  // his room
  add(c,()=>glow(c,960,900,1000,'#FFA83A',.62));RR(c,470,722,980,340,14,'#12060A');c.save();c.beginPath();c.rect(484,736,952,312);c.clip();c.translate(484,736-52);c.scale(952/1920,952/1920);R.chamber(c,t,{lamp:1,glowK:1.7});c.restore();add(c,()=>{glow(c,960,900,560,'#FFC45A',.62);glow(c,960,930,230,'#FFF0C0',.5)});
  dim(c,1040,620,780,1300,.5);
  // you
  const Y=(180-14)*1.5+40,YX=1250;add(c,()=>{glow(c,YX+45,Y-190,210,'#FFB45A',.8);glow(c,YX,Y+20,300,'#FF9A3A',.35)});K.closeup('you on the hill',()=>at(c,YX,Y+4,0,.150,()=>K.youBack(c,{t:0,hands:[null,{x:330,y:-1250,k:'fist'}]})));at(c,YX+50,Y+4-187,0,1,()=>{LN(c,[[0,22],[0,-30]],10,'#5A3418');A.flame(c,0,-28,.62,t)});
  word(c,'SEALED',64,230,240,'#FFFFFF');word(c,'2,200 YEARS',64,452,226,GOLD)},
 // 1: the red door is open. He stands in the light, your hand is on the ring
 1:(c)=>{const t=1.4,gx=1290,gw=205;vgrad(c,0,0,1920,1080,[[0,'#FFF6DC'],[.5,'#FFC95A'],[1,'#C9641F']]);add(c,()=>glow(c,gx,430,620,'#FFFFFF',.8));{const k=new OffscreenCanvas(1920,1080),g=k.getContext('2d');at(g,gx-4,1235,0,1.30,()=>A.emperor(g,{col:'#12050A',rim:'#8A4A22'}));g.globalCompositeOperation='source-atop';const q=g.createLinearGradient(0,100,0,420);q.addColorStop(0,'rgba(18,4,8,0)');q.addColorStop(.2,'rgba(18,4,8,.72)');q.addColorStop(1,'rgba(18,4,8,.92)');g.fillStyle=q;g.fillRect(gx-73,150,138,270);c.drawImage(k,0,0)};
  const leaf=(x0,x1,s)=>{c.save();c.beginPath();c.rect(x0,0,x1-x0,1080);c.clip();vgrad(c,x0,0,x1-x0,1080,[[0,'#6A1F1C'],[1,'#3A0F12']]);for(let i=0;i<9;i++){c.fillStyle='rgba(0,0,0,.22)';c.fillRect(0,i*152-20,1920,6)}for(let r=0;r<8;r++)for(let i=0;i<9;i++){const x=s<0?gx-gw-92-i*172:gx+gw+92+i*172,y=64+r*152;EL(c,x+4,y+8,48,48,'rgba(0,0,0,.4)');EL(c,x,y,46,46,'#7A5426');EL(c,x-6,y-8,31,31,'#E0A84A');EL(c,x-13,y-16,11,11,'#FFF0C4')}const e=s<0?x1:x0,g=c.createLinearGradient(e,0,e+s*620,0);g.addColorStop(0,'rgba(255,190,90,.42)');g.addColorStop(.35,'rgba(60,14,10,.0)');g.addColorStop(1,'rgba(5,1,4,.78)');c.fillStyle=g;c.fillRect(x0,0,x1-x0,1080);c.fillStyle='#FFD98A';c.fillRect(s<0?x1-12:x0,0,12,1080);c.restore()};leaf(0,gx-gw,-1);leaf(gx+gw,1920,1);
  add(c,()=>{for(const[a,b,o]of[[-1.05,-3.0,.13],[.35,2.4,.13]]){c.save();c.beginPath();c.rect(0,0,gx-gw,1080);c.rect(gx+gw,0,1920,1080);c.clip();F(c,[[gx+a*gw,200],[gx+(a+.7)*gw,200],[gx+(b+1.1)*gw*1.6,1080],[gx+b*gw*1.6,1080]],`rgba(255,226,160,${o})`,false);c.restore()};for(let i=0;i<60;i++){const u=(hsh(i,1)-.5)*2;soft(c,gx+u*620,1120-(1-u*u)*190*hsh(i,2),210+90*hsh(i,3),95,'#C8DCE8',.085)}});
  // colours flying off
  for(let i=0;i<34;i++){const u=hsh(i,5)-.5,x=gx+(u<0?-1:1)*(130+Math.abs(u)*760*(.4+hsh(i,6))),y=90+hsh(i,7)*720,s=9+17*hsh(i,8);at(c,x,y,hsh(i,9)*6,1,()=>F(c,[[-s,-s*.5],[s*.6,-s*.8],[s,s*.4],[-s*.3,s*.8]],['#C8382E','#2E8E70','#A85A94','#F0B040','#3E7AA8'][i%5],false))}
  // the ring and the hand
  EL(c,gx-gw-92,560,62,62,'#8A5A2A');c.strokeStyle='#F0C060';c.lineWidth=20;c.beginPath();c.arc(gx-gw-92,640,68,0,TAU);c.stroke();
  c.save();c.translate(-86,190);c.scale(1.16,1.16);K.pov.reach(c,{t:0,x:905,y:470,k:1,kind:'open',from:430});c.restore();
  dim(c,gx-60,520,640,1360,.55);word(c,"DON'T.",56,420,450,'#FFFFFF',{sp:0})},
 // 2: between the rows. At the end one door with light
 2:(c)=>{const t=1.1;c.save();c.translate(960,0);c.scale(1.36,1.36);c.translate(-960,20);A.army(c,.55,{far:19,eye:1.62,f:900,hor:392,light:.62,cols:6,lane:1.2});c.restore();
  c.save();c.globalCompositeOperation='multiply';{const g=c.createRadialGradient(960,560,120,960,640,1150);g.addColorStop(0,'#FFF0D8');g.addColorStop(.30,'#DDB79C');g.addColorStop(.62,'#7E6478');g.addColorStop(1,'#33264A');c.fillStyle=g;c.fillRect(0,0,1920,1080)}c.restore();const x=960,y=688;add(c,()=>{glow(c,x,y-110,760,'#FFA83A',.70);glow(c,x,y-110,330,'#FFE3A0',.55)});RR(c,x-104,y-262,208,270,4,'#5A1F1E');F(c,[[x-168,y-256],[x-110,y-316],[x+110,y-316],[x+168,y-256]],'#2A0E12',false);RR(c,x-112,y-322,224,10,4,GOLD);vgrad(c,x-78,y-232,156,240,[[0,'#FFF6DC'],[1,'#FFB83A']]);add(c,()=>{glow(c,x,y-110,240,'#FFF0C0',.9);F(c,[[x-78,y+8],[x+78,y+8],[x+430,1080],[x-430,1080]],'rgba(255,196,100,.34)',false)});
  c.save();c.globalAlpha=.5;EL(c,960,1010,150,22,'#0A0406');c.restore();K.closeup('you between the rows',()=>at(c,960,1012,0,.30,()=>K.youBack(c,{t:0})));
  const g=c.createLinearGradient(0,0,0,330);g.addColorStop(0,'rgba(8,2,5,.95)');g.addColorStop(.72,'rgba(8,2,5,.80)');g.addColorStop(1,'rgba(8,2,5,0)');c.fillStyle=g;c.fillRect(0,0,1920,330);dim(c,960,640,720,1280,.6);word(c,"HE'S STILL INSIDE",960,252,262,'#FFFFFF',{al:'center',sp:4})}
};
