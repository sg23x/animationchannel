// Artist C, repairs of door 5 after the check of the finished film (26 December 2026). Loaded after n_b.js, before n_z.js
import{said,A,B,Q,R,X,K,door,cards,cross,num,you,stands,dark,rainy}from'./common.js';import*as N from'./r_b.js';
const{cam,vgrad,torch,vig,add,flick,motes}=A,{glow,EL,RR,LN,F,brush,tone,mixc}=K,S5=door(5);import{front3,DW,DH}from'./r_m.js';import{inside as treasure}from'./n_m.js';
const mix=(a,b,k)=>a.map((v,i)=>lerp(v,b[i],k));
// the carriage on its way, nothing fades in over it
S5('e7',(c,l)=>{c.fillStyle='#E8A44A';c.fillRect(0,0,1920,402);c.fillStyle='#8A5228';c.fillRect(0,402,1920,402);at(c,960,540,0,.5,()=>{c.translate(-960,-560);R.travel(c,l+9,{x:1300})});c.fillStyle='rgba(30,12,16,.45)';c.fillRect(0,0,1920,804);vig(c,.6)});
// two men pull the red door shut, a hand on each ring, their backs to us
S5('e9',(c,l,d,w)=>{const k=ss(P(l,w('closed')-.35,w('door')+.30)),op=lerp(.76,0,k),X=DW/2-DW/2*(1-op*.9)+.2,Z=-3.02,man=(R,m)=>{const x=m*1.24,p=R.at(x,0,Z),q=R.at(m*X,1.36,-3.98),h=[(q.x-p.x)/p.m*1000,(q.y-p.y)/p.m*1000],hd={x:h[0],y:h[1],k:'fist'},H=m<0?[undefined,hd]:[hd,undefined];
 R.card(x,0,Z,g=>N.man(g,{who:m<0?'left man':'right man',t:l,seed:m+3,back:1,hat:'official',col:m<0?'#4A2844':'#33384E',trim:'#8A6A3A',lean:m*-.03*k,h:{turn:-m*.35},hands:H}),{sh:1})};
 front3(c,mix([.35,1.35,3.1,0,1.5,-4,60],[.12,1.45,1.7,0,1.5,-4,60],ss(l/d)),{t:l,open:op,inside:treasure(),amb:mixc('#5E3A30','#38222A',k)},R=>{R.light(0,1.7,-3.4,lerp(5.5,1.2,k),'#FFC060',1.15*(1-k)+.12);R.light(-2.9,1.7,-1.8,3,'#FFB060',.65);R.light(2.9,1.7,-1.8,3,'#FFB060',.65);man(R,-1);man(R,1)});motes(c,l,40,{a:.4});vig(c,.55)});
