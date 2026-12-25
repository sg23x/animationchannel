import*as A from'./art.js';import*as B from'./place.js';import*as Q from'./place2.js';import*as R from'./place3.js';import*as X from'./place4.js';import{youBack}from'/library/flat/index.js';
export const SHEETS={
 wmap:(c,t)=>R.waterMap(c,t,1),
 emp0:(c,t)=>X.empire(c,t,0),emp:(c,t)=>X.empire(c,t,3.4),
 dig:(c,t)=>{A.vgrad(c,0,0,1920,804,[[0,'#C98A4A'],[1,'#7E4A2A']]);[0,.2,.45,.55,.8].forEach((p,i)=>at(c,300+i*330,740,0,1,()=>X.digger(c,p)))},
 weap:(c,t)=>{A.vgrad(c,0,0,1920,804,[[0,'#120608'],[1,'#3A1E16']]);X.points(c,t,1);at(c,300,300,0,1,()=>X.sword(c));at(c,1500,300,.2,1,()=>X.spear(c))},
 host:(c,t)=>{A.vgrad(c,0,0,1920,804,[[0,'#120608'],[1,'#B34A1F']]);X.host(c,t);at(c,960,860,0,.8,()=>X.warlord(c,t))},
 giant:(c,t)=>{X.giant(c,t,4);X.soul(c,t,960,460)},
 men:(c,t)=>X.photo(c,t,()=>{A.vgrad(c,0,0,1920,804,[[0,'#8A8A7A'],[1,'#5E564A']]);[0,1,2,3,4].forEach(i=>X.man(c,i,300+i*330,900,.42,{t}))}),
 pap:(c,t)=>{A.vgrad(c,0,0,1920,804,[[0,'#3A2A20'],[1,'#5E4430']]);X.paper(c,960,430,-.03,1,()=>{X.lines(c,-230,-230,460,9);X.stamp(c,1,'APPROVED',0,180)})},
 vault:(c,t)=>X.vault(c,t),crown:(c,t)=>{A.vgrad(c,0,0,1920,804,[[0,'#3A2A20'],[1,'#5E4430']]);at(c,960,420,0,1,()=>X.crown(c,t))},
 you:(c,t)=>{A.army(c,0);at(c,960,1000,0,.42,()=>youBack(c,{t,dark:0}));A.torch(c,960,380,700)}
};
