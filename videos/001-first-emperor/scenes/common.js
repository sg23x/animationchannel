// what every scene file of this video uses
import{shot as reg,said,tag}from'/library/stage.js';import*as A from'./art.js';import*as B from'./place.js';import*as Q from'./place2.js';import*as R from'./place3.js';import*as X from'./place4.js';import*as K from'/library/flat/index.js';
export{said,tag,A,B,Q,R,X,K};K.DEFN.lvl=1;
// "you" on this channel: a dark red jacket with the hood up. The face is never seen
Object.assign(K.YOU,{sleeve:'#8E2F22',out:'hoodie',col:'#8E2F22',pants:'#2A2630',shoes:'#C9B79A'});K.YOU.h={skin:K.SKIN.light,hair:'hood',hairCol:K.HAIR.brown,capCol:'#8E2F22'};
export const door=n=>(id,f,o={})=>reg(id,(c,l,d)=>{f(c,l,d,(w,k=0)=>said(id,w,k));if(n>0&&n<10&&!o.nochip&&!globalThis.TALL)B.chip(c,n,l,l)},o);
export const cards=(n,name)=>reg('card'+n,(c,l,d)=>B.card(c,l,n,name,d),{});
// one picture turns into the next. k 0..1
const OFF=[0,1].map(()=>cvs(1920,804,()=>{}));let dp=0;
export const cross=(c,k,a,b)=>{if(k<=0)return a(c);if(k>=1)return b(c);a(c);const o=OFF[dp%2],g=o.getContext('2d');dp++;g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.clearRect(0,0,1920,804);g.save();b(g);g.restore();dp--;c.save();c.globalAlpha=ss(k);c.drawImage(o,0,0);c.restore()};
export const num=(c,s,x,y,z,a=1,o={})=>A.txt(c,s,x,y,z,o.col||A.GOLD,{a,sp:4,...o});
// people who stand still in front of a painted picture (no room behind them). why: said to the guard
export const stands=(why,f)=>K.closeup(why,f);
export const you=(c,x,y,s,t,o={})=>stands('you stand still and look',()=>at(c,x,y,0,s,()=>K.youBack(c,{t,...o})));
export const dark=(c,a)=>{if(a>0){c.fillStyle=`rgba(5,2,6,${a})`;c.fillRect(0,0,1920,804)}};
export const rainy=(c,t,n=90,a=.35)=>K.rain(c,-40,-40,2000,880,t,n,`rgba(190,214,226,${a})`,3);
