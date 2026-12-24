// "YOU". The face is NEVER shown, not even in glass (owner, 25 December 2026). Four ways to show you:
// 1 your own eyes: hands come into the picture from below (pov…)   2 from behind (youBack)   3 your shadow (youShadow)   4 your feet (youFeet)
import{D,W,F,EL,RR,LN,clipTo,clipR,brush,tone,glow}from'./base.js';import{person,hand,SKIN,HAIR}from'./people.js';import{cell,paper,torch}from'./things.js';import{WORLD}from'./world.js';
// one outfit a video. The story says who "you" are: change skin, hair, clothes here for each video
export const YOU={skin:SKIN.light,sleeve:'#3E6E8C',out:'hoodie',col:'#3E6E8C',pants:'#2B3240',shoes:'#D8D2C2',h:{skin:SKIN.light,hair:'short',hairCol:HAIR.brown}};
// the guard of video 2: call youAre('guard') at the top of the scene file
export const HEROES={guard:{skin:SKIN.light,sleeve:'#2C5A49',out:'shirt',col:'#2C5A49',pants:'#262A33',shoes:'#1B1A20',word:'SECURITY',wordZ:'700 96px',radio:1,h:{skin:SKIN.light,hair:'short',hairCol:HAIR.black}}};export const youAre=n=>Object.assign(YOU,HEROES[n]);
export const youBack=(c,o={})=>person(c,{...YOU,...o,back:1,h:{...YOU.h,...o.h}});
// a dark shape of anybody: on a wall, on the floor, behind a curtain. a: how dark
const TM=document.createElement('canvas');TM.width=1400;TM.height=2100;const tm=TM.getContext('2d');
export const shadowOf=(c,f,a=.5,col='#05070C')=>{tm.setTransform(1,0,0,1,0,0);tm.globalCompositeOperation='source-over';tm.clearRect(0,0,1400,2100);tm.save();tm.translate(700,2000);const q0=WORLD.quiet;WORLD.quiet=1;f(tm);WORLD.quiet=q0;tm.restore();tm.setTransform(1,0,0,1,0,0);tm.globalCompositeOperation='source-in';tm.fillStyle=col;tm.fillRect(0,0,1400,2100);c.save();c.globalAlpha*=a;c.drawImage(TM,-700,-2000);c.restore()};
export const youShadow=(c,o={},a=.5)=>shadowOf(c,g=>youBack(g,o),a);
// ---------- your own eyes, in picture coordinates 1920x804
const arm=(c,x,y,x2,y2,w=150,col=YOU.sleeve,dk=0)=>{const k=dk?tone(col,.72):col;LN(c,[[x,y],[x2,y2]],w,k);const l=hypot(x2-x,y2-y)||1;LN(c,[[x2-(x2-x)/l*8,y2-(y2-y)/l*8],[x2,y2]],w*.86,tone(k,.72))};
const big=(c,x,y,r,kind,dk=0,m=1,s=1.7)=>hand(c,x,y,r,kind,dk?tone(YOU.skin,.8):YOU.skin,m,s);
export const pov={
 // your phone in your hand. screen(g) draws on 360x700. type: the other thumb taps
 phone(c,{t=0,x=960,y=420,s=1,screen,type=0,light=1}={}){const b=4*sin(t*2);if(light)glow(c,x,y+b,760*s,'#9CC8E8FF',.35);arm(c,x+300*s,940,x+130*s,y+390*s+b,170*s);RR(c,x+20*s,y+150*s+b,200*s,250*s,80*s,tone(YOU.skin,.72));at(c,x,y+b,-.03,s,()=>cell(c,{screen,t}));at(c,x+196*s,y+190*s+b,-.5,s,()=>{RR(c,-46,-170,92,240,46,tone(YOU.skin,.92));RR(c,-26,-156,52,58,22,'#F1CBAA')});at(c,x-196*s,y+190*s+b,.5+(type?.12*sin(t*14):0),s,()=>{RR(c,-46,-170,92,240,46,YOU.skin);RR(c,-26,-156,52,58,22,'#F1CBAA')});arm(c,x-420*s,960,x-230*s,y+330*s+b,170*s,YOU.sleeve,1);RR(c,x-290*s,y+210*s+b,150*s,190*s,60*s,tone(YOU.skin,.9))},
 // reaching for something at x,y: a handle, a switch. k 0 far to 1 touches
 reach(c,{t=0,x=900,y=400,k=1,kind='open',from=1500}={}){const X=lerp(x+260,x,k),Y=lerp(y+330,y,k)+3*sin(t*2.3),r=atan2(Y-980,X-from)-PI/2;arm(c,from,1000,X-cos(r+PI/2)*20,Y-sin(r+PI/2)*20,170);big(c,X,Y,r,kind,0,-1,1.75)},
 // torch in the lower right. aim: where the light goes
 // light the target too: give the place amb:'#1C2436' and in its (R)=>{…} R.light(x,y,z,1.6,'#FFF0C4',1)
 torch(c,{t=0,ax=800,ay=360,on=1}={}){const X=1420+6*sin(t*1.7),Y=700+5*sin(t*2.2);if(on){c.save();c.globalCompositeOperation='screen';glow(c,ax,ay,330,'#FFF0C4FF',.16);c.globalAlpha=.07;const a=atan2(ay-Y,ax-X);F(c,[[X-40*sin(a),Y+40*cos(a)],[ax-300*sin(a),ay+300*cos(a)],[ax+300*sin(a),ay-300*cos(a)],[X+40*sin(a),Y-40*cos(a)]],'#FFF0C4',false);c.restore()}arm(c,1760,1000,X+130,Y+120,180);at(c,X,Y,atan2(ay-Y,ax-X),1.5,()=>torch(c));at(c,X+74,Y+66,-.76,1.75,()=>{RR(c,-52,-44,104,92,40,YOU.skin);[0,1,2,3].forEach(i=>RR(c,-56,-42+i*22,74,19,9,i%2?tone(YOU.skin,.86):tone(YOU.skin,.94)))})},
 // both hands hold a page. draw(g) writes on 620x760
 page(c,{t=0,draw,x=960,y=440}={}){const b=4*sin(t*1.9),sk=1.2*sin(t*23);arm(c,240,1000,x-330,y+250+b,170);arm(c,1680,1000,x+330,y+250+b,170,YOU.sleeve,1);RR(c,x-400,y+60+b,150,220,66,tone(YOU.skin,.8));RR(c,x+250,y+60+b,150,220,66,tone(YOU.skin,.66));at(c,x+sk,y+b,.01,1,()=>paper(c,{draw}));at(c,x-300,y+130+b,1.05,1,()=>{RR(c,-40,-120,80,190,40,YOU.skin);RR(c,-22,-108,44,46,18,'#F1CBAA')});at(c,x+300,y+130+b,-1.05,1,()=>{RR(c,-40,-120,80,190,40,tone(YOU.skin,.82));RR(c,-22,-108,44,46,18,YOU.skin)})},
 // hands up
 up(c,{t=0}={}){const k=3*sin(t*19);arm(c,120,1000,470,560,180);arm(c,1800,1000,1450,560,180,YOU.sleeve,1);big(c,480+k,550,PI-.28,'open',0,1,2.1);big(c,1440-k,550,PI+.28,'open',1,-1,2.1)},
 // hands on a steering wheel
 wheel(c,{t=0,turn=0,x=960,y=860}={}){c.save();c.translate(x,y);c.rotate(turn);c.lineWidth=54;c.strokeStyle='#17161C';c.beginPath();c.arc(0,0,390,0,TAU);c.stroke();c.lineWidth=12;c.strokeStyle='#33323C';c.beginPath();c.arc(0,0,404,PI*1.05,PI*1.95);c.stroke();RR(c,-150,-90,300,190,60,'#1F1E26');LN(c,[[-380,-10],[380,-10]],50,'#17161C');[-1,1].forEach(m=>{at(c,m*372,-150,m*.42,1.75,()=>{RR(c,-52,-50,104,100,40,m<0?YOU.skin:tone(YOU.skin,.8));[0,1,2,3].forEach(i=>RR(c,m<0?-24:-50,-48+i*24,74,21,10,m<0?(i%2?tone(YOU.skin,.86):tone(YOU.skin,.94)):(i%2?tone(YOU.skin,.68):tone(YOU.skin,.74))))});arm(c,m*760,330,m*462,-60,170,YOU.sleeve,m>0)});c.restore()}};
// looking down at your own shoes. The floor or the thing in front of them is drawn before
export const youFeet=(c,{t=0,x=960,step=0}={})=>{const p=YOU.pants;[-1,1].forEach(m=>{const y=560-(m*step>0?abs(step)*150:0)+2*sin(t*2),X=x+m*124;c.save();c.globalAlpha=.35;EL(c,X+26,y+16,112,150,'#05070C');c.restore();F(c,[[X-78,y+80],[X-82,y-70],[X-46,y-150],[X+6,y-166],[X+56,y-150],[X+82,y-70],[X+78,y+80]],m>0?tone(YOU.shoes,.76):YOU.shoes);[0,1,2].forEach(i=>LN(c,[[X-34,y-50+i*32],[X+34,y-42+i*32]],9,tone(YOU.shoes,.55)));F(c,[[X-96,y+40],[X,y+22],[X+96,y+40],[X+150,960],[X-150,960]],m>0?tone(p,.74):p)})};
