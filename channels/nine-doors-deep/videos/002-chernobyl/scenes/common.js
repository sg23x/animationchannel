// what every scene file of video 2 uses
import{shot as reg,said}from'/library/stage.js';import*as A from'/channels/nine-doors-deep/videos/001-first-emperor/scenes/art.js';import*as B from'/channels/nine-doors-deep/videos/001-first-emperor/scenes/place.js';import*as K from'/library/flat/index.js';
export{said,A,B,K};K.DEFN.lvl=1;
Object.assign(K.YOU,{sleeve:'#8E2F22',out:'hoodie',col:'#8E2F22',pants:'#2A2630',shoes:'#C9B79A'});K.YOU.h={skin:K.SKIN.light,hair:'hood',hairCol:K.HAIR.brown,capCol:'#8E2F22'};
export const door=n=>(id,f,o={})=>reg(id,(c,l,d)=>{f(c,l,d,(w,k=0)=>said(id,w,k));if(n>0&&n<10&&!o.nochip&&!globalThis.TALL)B.chip(c,n,l,l)},o);
export const cards=(n,name)=>reg('card'+n,(c,l,d)=>B.card(c,l,n,name,d),{});
// ---- the rough film: pictures of the library, and plain cards that say what will be seen
const P=K.places||K;
export const wrap=(c,s,w,size)=>{A.LG(c,size,2);const o=[''];for(const x of s.split(' ')){if(c.measureText(o[o.length-1]+' '+x).width>w)o.push('');o[o.length-1]=(o[o.length-1]+' '+x).trim()}return o};
const BG={dark:['#12080C','#2A1210'],night:['#0B1220','#1D2A3A'],flat:['#2A1A20','#4A2E26'],stone:['#0C0A0C','#2E2622'],gold:['#160A08','#5A3210'],snow:['#1E2428','#4E5A5E'],red:['#180508','#4E1512']};
// a plain card: label, one sentence, a slow light behind it
export const plain=(c,l,d,text,{bg='dark',label='PICTURE TO COME',big=0}={})=>{const q=BG[bg]||BG.dark;A.vgrad(c,0,0,1920,804,[[0,q[0]],[1,q[1]]]);A.add(c,()=>K.glow(c,960+260*Math.sin(l*.25),470,760,bg=='gold'?'#FFB04A':bg=='night'||bg=='snow'?'#8FB2D8':'#B3521F',.20));A.motes(c,l,26,{a:.25});
 const a=Math.min(1,l/.35);c.save();c.globalAlpha=a;K.RR(c,960-170,150,340,54,6,'#C88A4A');A.txt(c,label,960,192,38,'#12060A',{sp:5,shd:0});const size=big||(text.length>95?74:text.length>60?84:96),L=wrap(c,text,1500,size);L.forEach((s,i)=>A.txt(c,s,960,430+(i-(L.length-1)/2)*size*1.18,size,'#F4E9D2',{sp:2}));c.restore();A.vig(c,.5)};
// black and quiet
export const black=(c,l,d,k=1)=>{c.fillStyle='#050206';c.fillRect(-100,-100,2120,1004)};
