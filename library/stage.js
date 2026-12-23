// The stage: shot registry, timeline, subtitles. A video's scene files call shot(id, fn, opts).
import*as N from'./kit.js';export{N};export const T=N.T;export*from'./scenes.js';
export*from'./places.js';
export*from'./lobby.js';export*from'./building.js';export*from'./guards.js';
const R={};
// shot(id, (c, l, d) => …, {fi, fo}) — c: 1920x804 canvas, l: seconds since the shot began, d: its length. fi/fo: fade from/to black in seconds
export const shot=(id,f,o={})=>{for(const i of[].concat(id))R[i]={f,o,i}};
export const has=()=>Object.keys(R).map(Number).sort((a,b)=>a-b);
let TL=[];export const setTimeline=x=>{TL=x};export const total=()=>TL.length?TL[TL.length-1].t1:0;export const span=id=>TL.find(q=>q.id==id);
const missing=(c,id,s)=>{c.fillStyle='#301020';c.fillRect(0,0,1920,804);c.fillStyle='#fff';c.font='60px "League Gothic"';c.textAlign='center';c.fillText('MISSING '+id+'  '+(s||''),960,410)};
let GR;const grain=(c,t)=>{GR=GR||cvs(512,512,g=>{const d=g.createImageData(512,512),r=rng(9);for(let i=0;i<d.data.length;i+=4){const v=r()*255;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}g.putImageData(d,0,0)});const f=floor(t*8);c.save();c.globalCompositeOperation='overlay';c.globalAlpha=.09;for(let x=-(hsh(f)*512|0);x<1920;x+=512)for(let y=-(hsh(f,2)*512|0);y<804;y+=512)c.drawImage(GR,x,y);c.restore()};
// picture band only
export const band=(c,q,l)=>{const d=q.t1-q.t0,s=R[q.id];c.save();c.beginPath();c.rect(0,0,1920,804);c.clip();if(s){c.save();s.f(c,l,d);c.restore();c.globalAlpha=1;c.globalCompositeOperation='source-over';c.filter='none';const f=max(s.o.fi?1-P(l,0,s.o.fi):0,s.o.fo?P(l,d-s.o.fo,d-.04):0);grain(c,q.t0+l);if(f>0){c.fillStyle=`rgba(0,0,0,${f})`;c.fillRect(0,0,1920,804)}}else missing(c,q.id,q.see);c.restore()};
// one line in the lower bar, each word arrives as it is spoken
const sub=(c,q,t)=>{const k=(q.subs||[]).find((s,i,a)=>t>=s.s-.05&&t<(a[i+1]?a[i+1].s-.05:s.e));if(!k)return;c.save();c.font='58px "League Gothic"';c.letterSpacing='3.2px';c.textBaseline='alphabetic';c.textAlign='left';const sp=17,wd=k.w.map(w=>c.measureText(w.t).width),tot=wd.reduce((a,b)=>a+b,0)+sp*(wd.length-1),z=min(1,1720/tot);c.translate(960-tot*z/2,1032);c.scale(z,z);let x=0;k.w.forEach((w,i)=>{const u=outc(P(t,w.s-.05,w.s+.16));if(u>0){c.globalAlpha=u*(1-P(t,k.e-.12,k.e));c.fillStyle=w.k?'#EE3B32':w.q?'#FFD27A':'#F4E9D2';c.fillText(w.t,x,(1-u)*8)}x+=wd[i]+sp});c.restore()};
// only the lower bar, for swapping subtitles without drawing the pictures again: K is 1920x138
export const bar=(K,t)=>{const q=TL.find(a=>t<a.t1)||TL[TL.length-1];K.setTransform(1,0,0,1,0,0);K.globalAlpha=1;K.fillStyle='#000';K.fillRect(0,0,1920,138);K.save();K.translate(0,-942);sub(K,q,t);K.restore()};
export const draw=(K,t)=>{const q=TL.find((a,i)=>t<a.t1)||TL[TL.length-1];K.setTransform(1,0,0,1,0,0);K.globalAlpha=1;K.fillStyle='#000';K.fillRect(0,0,1920,1080);K.save();K.translate(0,138);band(K,q,clamp(t-q.t0,0,q.t1-q.t0-.001));K.restore();sub(K,q,t)};
// when a word is spoken, in seconds from the start of the shot (n: which one if it comes twice). Time the picture to it
export const said=(id,w,n=0)=>{const q=span(id),k=s=>s.toLowerCase().replace(/[^a-z0-9]/g,'');if(!q)return 0;const m=(q.subs||[]).flatMap(s=>s.w).filter(x=>k(x.t)==k(w));return m.length?m[min(n,m.length-1)].s-q.t0:0};
