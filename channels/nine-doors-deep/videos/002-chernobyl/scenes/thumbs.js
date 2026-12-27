// Three thumbnails, 1920 x 1080, saved as 1280 x 720. python3 library/tools/thumbs.py ndd-002
import{A,B,K}from'./common.js';import*as W from'./w.js';import*as N from'./n_m.js';import*as H from'./n_a.js';import{glove}from'./n_b.js';
const{F,EL,RR,LN,brush,tone,mixc,glow,fade,soft,clipTo}=K,{vgrad,add,motes,GOLD,LITE}=A;
const word=(c,s,x,y,z,col,o={})=>{c.save();A.LG(c,z,o.sp??2);c.textAlign=o.al||'left';c.lineJoin='round';c.shadowColor='rgba(0,0,0,.9)';c.shadowBlur=60;c.strokeStyle='#0B0306';c.lineWidth=z*.10;c.strokeText(s,x,y);c.strokeText(s,x,y);c.shadowBlur=0;c.fillStyle=col;c.fillText(s,x,y);c.restore()};
const dim=(c,x,y,r0,r1,a)=>{const g=c.createRadialGradient(x,y,r0,x,y,r1);g.addColorStop(0,'rgba(5,2,6,0)');g.addColorStop(1,`rgba(5,2,6,${a})`);c.fillStyle=g;c.fillRect(0,0,1920,1080)};
const poly=(c,p,col)=>F(c,p,col,false);
// a room with its front wall taken away: the opening fills x,y,w,h of the picture
const open=(c,x,y,w,h,o,f)=>{const D=o.dist||5.2,ey=o.ey||1.15,cam=[o.ex||0,ey,o.d/2+D,o.ex||0,ey,-o.d/2,40],q=new K.Room(c,cam),a=q.at(-o.w/2,o.h,o.d/2),b=q.at(o.w/2,0,o.d/2),s=w/(b.x-a.x);c.save();c.beginPath();c.rect(x,y,w,h);c.clip();c.translate(x-a.x*s,y-a.y*(h/(b.y-a.y)));c.scale(s,h/(b.y-a.y));W.ruin(c,cam,{...o,v:0},f);c.restore()};
const GO=[[1.0,-17.0],[2.4,-19.6],[2.4,-27]];
export const SHEETS={
 // 1: the ruin cut open. Deep inside one gold room: the dark man with the lamp, beside him the black stone, half as tall as he is
 1:(c)=>{
  // the sky: deep red behind the black ruin
  vgrad(c,0,0,1920,1080,[[0,'#0A0307'],[.22,'#350C11'],[.42,'#8A231B'],[.46,'#1A090C'],[1,'#0A0407']]);add(c,()=>{glow(c,1240,420,900,'#B3261F',.40);glow(c,1300,430,420,'#FF6A3A',.20)});
  // earth
  vgrad(c,0,462,1920,618,[[0,'#30141A'],[.06,'#1C0B10'],[1,'#080306']]);for(let i=0;i<120;i++)EL(c,hsh(i,1)*1920,490+hsh(i,2)*580,4+13*hsh(i,3),3+8*hsh(i,4),i%2?'rgba(120,60,54,.20)':'rgba(3,1,2,.5)');
  // the chimney with its rings
  poly(c,[[1392,-30],[1464,-30],[1480,300],[1376,300]],'#A07E72');poly(c,[[1424,-30],[1464,-30],[1480,300],[1424,300]],'#5C4240');for(let i=0;i<4;i++){const y=-24+i*76,w=37+i*3.4;poly(c,[[1428-w,y],[1428+w,y],[1428+w+1.5,y+38],[1428-w-1.5,y+38]],'#C23A2C');poly(c,[[1428-w*.1,y],[1428+w,y],[1428+w+1.5,y+38],[1428-w*.1,y+38]],'#6A1C1A')}
  // the building: black, broken above, cut open in front
  // steel that sticks out of the broken roof
  for(const[a,b,d,e,w]of[[1010,250,948,150,10],[1096,214,1130,104,9],[1240,220,1318,128,10],[1560,240,1660,168,9],[820,300,770,214,9],[1300,214,1250,120,7]])LN(c,[[a,b],[d,e]],w,'#0D0508');
  const OUT=[[300,1080],[300,430],[600,430],[600,372],[760,360],[760,296],[930,286],[956,226],[1036,250],[1086,186],[1150,212],[1206,150],[1262,222],[1350,196],[1520,206],[1584,262],[1640,254],[1640,392],[1760,402],[1760,1080]];poly(c,OUT,'#0D0508');
  clipTo(c,OUT,()=>{
   const S='#A2362A',cell=(x,y,w,h,k)=>{vgrad(c,x,y,w,h,[[0,mixc('#080306','#1E0C10',k)],[1,mixc('#0C0407','#34151A',k)]]);poly(c,[[x,y],[x+34,y+12],[x+34,y+h-10],[x,y+h]],'rgba(4,1,3,.6)')};
   const rows=[[214,286,[[770,210],[990,270],[1270,350]]],[306,374,[[610,320],[940,330],[1280,340]]],[394,484,[[310,340],[660,270],[940,390],[1340,400]]]];
   rows.forEach(([y0,y1,L],j)=>L.forEach(([x,w])=>cell(x,y0,w,y1-y0,.3+.3*j)));
   for(const[y,x0,x1]of[[288,760,1640],[376,600,1640],[486,300,1760]]){RR(c,x0,y,x1-x0,12,0,S);RR(c,x0,y+10,x1-x0,7,0,'#3E1013')}
  });
  LN(c,OUT.slice(1,-1),6,'#B2402E');
  // the room
  const X=420,Y=536,WW=1190,HH=490;add(c,()=>{glow(c,X+WW*.5,Y+HH*.5,860,'#C8401E',.34);glow(c,X+WW*.42,Y+HH*.5,700,'#FF9A3A',.26)});RR(c,X-24,Y-24,WW+48,HH+48,4,'#B2402E');RR(c,X-13,Y-13,WW+26,HH+26,2,'#14060A');
  open(c,X,Y,WW,HH,{w:5.35,d:2.6,h:2.2,dist:4.6,seed:5,door:0,rubble:0,lamps:0,pipes:0,amb:'#6A3A14',wall:'#E8A646',floor:'#A8682C',torch:[-.2,1.3,-1.2,3.6,1.5,'#FFD890']});
  c.save();c.beginPath();c.rect(X,Y,WW,HH);c.clip();add(c,()=>{glow(c,X+WW*.5,Y+HH*.5,700,'#FF9A2A',.40);glow(c,X+WW*.44,Y+HH*.42,540,'#FFB03A',.60);glow(c,X+WW*.37,Y+HH*.34,300,'#FFF0C0',.72)});
  const fl=Y+HH-52,m=.222;soft(c,1090,fl+16,330,26,'#1A0A06',.75);at(c,1130,fl+14,0,m,()=>W.foot(c,{light:.74,lx:-.7}));
  soft(c,770,fl+8,120,16,'#1A0A06',.8);at(c,770,fl+8,0,m,()=>W.shape(c,{t:0,lamp:1,rim:0}));c.restore();
  dim(c,1000,700,760,1300,.55);
  word(c,'NOBODY',60,262,258,'#FFFFFF');word(c,'CAN STAY',60,500,258,GOLD)},
 // 2: the night of the last shift: the black plant, one lit door, a man who goes in
 2:(c)=>{vgrad(c,0,0,1920,1080,[[0,'#090307'],[.35,'#3A0D12'],[.80,'#A03022'],[.81,'#1C0B0E'],[1,'#0A0406']]);add(c,()=>glow(c,700,800,800,'#FF6A3A',.22));
  // far: the long roofs of the plant and the chimney
  const C=(y)=>40+y*.032;add(c,()=>{glow(c,880,330,420,'#B3261F',.30)});poly(c,[[880-C(0),-20],[880+C(0),-20],[880+C(800),800],[880-C(800),800]],'#A07E72');poly(c,[[882,-20],[880+C(0),-20],[880+C(800),800],[883,800]],'#5C4240');for(let i=0;i<6;i++){const y=-10+i*124,a=C(y),b=C(y+62);poly(c,[[880-a,y],[880+a,y],[880+b,y+62],[880-b,y+62]],'#C23A2C');poly(c,[[880+a*.05,y],[880+a,y],[880+b,y+62],[880+b*.05,y+62]],'#6A1C1A')}
  poly(c,[[0,868],[0,742],[210,742],[210,700],[470,700],[470,640],[730,640],[730,712],[1010,712],[1010,868]],'#17080C');for(let i=0;i<22;i++)RR(c,30+i*44,784+(i%3)*4,15,11,0,i%4==1?'#D9893A':'#3A1416');
  // near: the wall of the plant, seen from below
  const top=x=>330-(x-1010)*.42;poly(c,[[1010,900],[1010,330],[1920,top(1920)],[1920,900]],'#10060A');poly(c,[[1010,330],[1920,top(1920)],[1920,top(1920)+26],[1010,346]],'#7A241E');RR(c,1002,330,14,570,0,'#5A1A18');
  for(let j=0;j<2;j++)for(let i=0;i<6;i++){const x0=1060+i*150,x1=x0+96,k=(x,v)=>{const t=top(x)+40;return t+(620-t)*v};poly(c,[[x0,k(x0,.10+j*.42)],[x1,k(x1,.10+j*.42)],[x1,k(x1,.36+j*.42)],[x0,k(x0,.36+j*.42)]],'#1E0B10')}
  // ground
  vgrad(c,0,868,1920,212,[[0,'#2A1012'],[.4,'#160A0C'],[1,'#080305']]);
  // the door
  const x=1340,w=300,y=396,b=944;add(c,()=>{glow(c,x,(y+b)/2,760,'#B8391C',.50);glow(c,x,(y+b)/2,440,'#FFA83A',.62)});RR(c,x-w/2-26,y-26,w+52,b-y+26,4,'#3A1416');vgrad(c,x-w/2,y,w,b-y,[[0,'#FFF2CC'],[.6,'#FFD070'],[1,'#FFB23A']]);poly(c,[[x-w/2,b],[x-w/2,y],[x-w/2+30,y+18],[x-w/2+30,b-14]],'rgba(190,100,30,.45)');
  add(c,()=>{glow(c,x,y+190,330,'#FFF0C0',.8);poly(c,[[x-w/2,b],[x+w/2,b],[x+w/2+60,1080],[x-w/2-330,1080]],'rgba(255,190,90,.55)')});
  // he, from behind, with his bag
  const R=new K.Room(c,[0,1.5,6,0,1,0,50]),q=K.walk(R,GO,null,1.62,{speed:1.12}).p;
  poly(c,[[x-46,b+14],[x+46,b+14],[x-40,1080],[x-200,1080]],'rgba(20,6,8,.62)');
  {const k=new OffscreenCanvas(560,680),g=k.getContext('2d');at(g,280,640,0,.292,()=>{H.him(g,{t:.4,...q,back:1,hands:[null,{x:262,y:-740,k:'fist',f:H.satchel}]})});/* two loose threads at the hem of the coat */for(const u of[208,351])g.clearRect(u-10,525,20,18);c.drawImage(k,x-280,b+14-640)}
  dim(c,1250,640,760,1350,.6);
  word(c,'HE',64,268,262,'#FFFFFF');word(c,'PROMISED',64,512,262,GOLD)},
 // 3: the last doorway: black, open. Your glove stops in front of it
3:(c)=>{const cam=[-.52,1.42,2.6,-.74,1.10,-2.4,58],k=1080/804,ox=-240,R=new K.Room(c,cam),P=(a,b)=>{const q=R.at(a,b,-3.5);return[(q.x+ox)*k,q.y*k]},D=[P(-.575,0),P(-.575,2.1),P(.575,2.1),P(.575,0)],cx=(D[0][0]+D[2][0])/2,cy=(D[0][1]+D[2][1])/2;
  c.save();c.scale(k,k);c.translate(ox,0);N.doorway(c,0,1,2,{he:0,dust:0,torch:[-.2,1.4,-2.4,3.0,1.7,'#FFD890'],mine:1.6,cam,ruin:{amb:'#5A3216',wall:'#CE9040',floor:'#94602E',rubble:0,lamps:0}});c.restore();
  c.save();c.globalCompositeOperation='multiply';{const g=c.createRadialGradient(cx,cy,260,cx,cy+40,1240);g.addColorStop(0,'#FFFFFF');g.addColorStop(.40,'#E09A60');g.addColorStop(.72,'#7A2E22');g.addColorStop(1,'#260C12');c.fillStyle=g;c.fillRect(0,0,1920,1080)}c.restore();
  // the light lies on the wall round the doorway, inside there is none
  c.save();c.beginPath();c.rect(0,0,1920,1080);D.forEach(([x,y],i)=>i?c.lineTo(x,y):c.moveTo(x,y));c.closePath();c.clip('evenodd');add(c,()=>{glow(c,cx,cy,760,'#FF9A2A',.50);glow(c,cx,cy-40,470,'#FFC860',.62)});c.restore();
  poly(c,[[D[0][0],D[0][1]],[D[1][0],D[1][1]],[D[1][0]+15,D[1][1]+10],[D[0][0]+15,D[0][1]-4]],'#FFE09A');poly(c,[[D[0][0]+15,D[0][1]],[D[1][0]+15,D[1][1]+10],[D[2][0],D[2][1]+10],D[3]],'#030102');
  c.save();c.beginPath();D.forEach(([x,y],i)=>i?c.lineTo(x,y):c.moveTo(x,y));c.clip();soft(c,cx-60,D[0][1]+10,260,70,'#8A5A2A',.55);c.restore();
  // your glove, stopped at the threshold
  {const X=1160,Y=880,a=.42;K.lit(c,g=>{K.sleeveArm(g,X-330,1330,X-22,Y+44,226,K.YOU.sleeve)},[X-520,Y-120,800,560],{a:.4,b:6,l:.05});at(c,X,Y,a,1.12,()=>glove(c,{m:1,col:'#A8382A',cuff:'#5E1D18',spread:1.15}))}
  word(c,"IT'S",64,290,290,'#FFFFFF');word(c,'OPEN',64,560,290,GOLD)}
};
