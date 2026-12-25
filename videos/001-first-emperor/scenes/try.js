import*as A from'./art.js';import*as B from'./place.js';import*as Q from'./place2.js';import*as R from'./place3.js';import*as X from'./place4.js';
export const SHEETS={
 dig:(c,t)=>{A.vgrad(c,0,0,1920,804,[[0,'#C98A4A'],[1,'#7E4A2A']]);A.vgrad(c,0,740,1920,64,[[0,'#5E3620'],[1,'#3E2014']]);[0,.3,.5,.6,.7].forEach((p,i)=>at(c,160+i*340,740,0,.95,()=>X.digger(c,p,i>2?{skin:'#C98E66',col:'#2E4A5E',rim:0}:{})))},
 men:(c,t)=>X.photo(c,t,()=>{A.vgrad(c,0,0,1920,804,[[0,'#8A8A7A'],[1,'#5E564A']]);[0,1,2,3,4].forEach(i=>X.man(c,i,300+i*330,900,.46,{t,back:i==3}))}),
 room:(c,t)=>R.chamber(c,t),room2:(c,t)=>{R.chamber(c,t,{lamp:0,glowK:.3});A.torch(c,960,460,820)},
 crown:(c,t)=>{A.vgrad(c,0,0,1920,804,[[0,'#3A2A20'],[1,'#5E4430']]);at(c,560,420,0,1.2,()=>X.crown(c,t));at(c,1400,860,0,.7,()=>X.warlord(c,t,{back:1}))},
 crowd:(c,t)=>{A.vgrad(c,0,0,1920,804,[[0,'#2A0E10'],[1,'#E0662A']]);for(let i=0;i<7;i++)X.shape(c,200+i*250,800,1.3+.3*hsh(i,1),'#12060A',{rim:i<3?1:-1})}
};
