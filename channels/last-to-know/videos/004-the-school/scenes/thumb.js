// drawings only for the thumbnail (thumb.html), 1920x1080
import*as X from'./common.js';import*as S from'/library/stage.js';import{youBack}from'/library/flat/index.js';
export const T={};const RR=(c,x,y,w,h,r,f)=>{c.beginPath();c.roundRect(x,y,w,h,r);c.fillStyle=f;c.fill()};
const cctv=(c,id,l,d,x,y,w,h,zoom,cx,cy)=>{c.save();c.beginPath();c.roundRect(x,y,w,h,14);c.clip();c.filter='brightness(1.24) saturate(1.12)';c.translate(x+w/2,y+h/2);c.scale(zoom,zoom);c.translate(-cx,-cy);const[r,L,D]=S.raw(id,l,d);r.f(c,L,D);c.restore()};
const over=(c,x,y,w,h,k=1,rec=1)=>{c.save();c.beginPath();c.roundRect(x,y,w,h,14);c.clip();const g=c.createRadialGradient(x+w/2,y+h/2,h*.35,x+w/2,y+h/2,w*.75);g.addColorStop(0,'rgba(4,8,20,0)');g.addColorStop(1,'rgba(4,8,20,.72)');c.fillStyle=g;c.fillRect(x,y,w,h);c.fillStyle='rgba(10,16,24,.13)';for(let i=0;i<h;i+=9)c.fillRect(x,y+i,w,3);c.fillStyle='#FFFFFF';c.font=`700 ${62*k}px "Oswald"`;c.textBaseline='alphabetic';c.textAlign='right';c.fillText('4:30 PM',x+w-34*k,y+82*k);if(!rec){c.restore();return}c.fillStyle='#EE3B32';c.beginPath();c.arc(x+52*k,y+62*k,17*k,0,TAU);c.fill();c.fillStyle='#FFFFFF';c.textAlign='left';c.font=`700 ${44*k}px "Oswald"`;c.fillText('REC',x+84*k,y+78*k);c.restore()};
// 1. you stand in front of the screen, and you are on it
T.two=(c)=>{const g=c.createLinearGradient(0,0,1920,0);g.addColorStop(0,'#070B1E');g.addColorStop(1,'#141B36');c.fillStyle=g;c.fillRect(0,0,1920,1080);const x=640,y=64,w=1230,h=800;c.save();c.shadowColor='rgba(120,170,220,.55)';c.shadowBlur=120;RR(c,x-26,y-26,w+52,h+52,26,'#0B0D14');c.restore();RR(c,x-26,y-26,w+52,h+52,26,'#15171D');RR(c,x+w/2-70,y+h+20,140,300,0,'#15171D');cctv(c,'s4',3.55,4.3,x,y,w,h,1.5,965,535);over(c,x,y,w,h,1.1);
 c.save();c.translate(350,1690);c.scale(.93,.93);c.filter='brightness(.86)';youBack(c,{t:0});c.filter='none';c.restore();c.save();c.globalCompositeOperation='source-over';const e=c.createLinearGradient(470,0,700,0);c.restore()};
// 2. only the picture of the camera
T.cam=(c)=>{cctv(c,'s4',3.3,4.3,0,0,1920,1080,2.05,960,538);over(c,0,0,1920,1080,1.5);c.strokeStyle='#EE3B32';c.lineWidth=22;c.beginPath();c.ellipse(808,350,235,325,0,0,TAU);c.stroke()};
// 3. right half: the same picture of the camera, the man and the girl large
T.half=(c)=>{cctv(c,'s4',3.55,4.3,860,0,1060,1080,2.05,965,538);over(c,860,0,1060,1080,1.25,0)};
