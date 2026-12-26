// The stage: shot registry, timeline, subtitles. A video's scene files call shot(id, fn, opts).
import{DEFN,define}from'./flat/base.js';import*as N from'./kit.js';export{N};export const T=N.T;export*from'./old/scenes.js';
export*from'./old/places.js';
export*from'./old/lobby.js';export*from'./old/building.js';export*from'./old/guards.js';
export*from'./old/boss.js';
const R={};
// shot(id, (c, l, d) => …, {fi, fo}) — c: 1920x804 canvas, l: seconds since the shot began, d: its length. fi/fo: fade from/to black in seconds
export const shot=(id,f,o={})=>{for(const i of[].concat(id))R[i]={f,o,i}};
// draw an old scene inside a new shot: l in the old scene's own seconds
export const old=(id,c,l)=>{const o=OL.find(a=>a.id==id);R[id].f(c,l,o.t1-o.t0)};
// another new shot again, at its own second l
export const replay=(id,c,l)=>{const q=span(id);R[id].f(c,l,q.t1-q.t0)};
export const has=()=>Object.keys(R);
let TL=[],OL=[],TG=null;export const setTimeline=x=>{TL=x};export const total=()=>TL.length?TL[TL.length-1].t1:0;export const span=id=>TL.find(q=>q.id==id)||OL.find(q=>q.id==id);
// a second version of a video: the first film's timeline (numbers as ids) and the name tags of cut.py. A shot with "src" and no drawing of its own shows that old scene, from u[0] to u[1], at its own words' pace
export const setOld=x=>{OL=x||[]};export const setTags=x=>{TG=x};
const PF={},PC={};
// tag('RAY', (g, t) => …): the face in the name tag, drawn once on 420x420
export const tag=(who,f,from=null)=>{(PF[who]=PF[who]||[]).push({f,from})};   // from: the shot in which this face begins
const missing=(c,id,s)=>{c.fillStyle='#301020';c.fillRect(0,0,1920,804);c.fillStyle='#fff';c.font='60px "League Gothic"';c.textAlign='center';c.fillText('MISSING '+id+'  '+(s||''),960,410)};
let GR;const grain=(c,t,ga=.09)=>{GR=GR||cvs(512,512,g=>{const d=g.createImageData(512,512),r=rng(9);for(let i=0;i<d.data.length;i+=4){const v=r()*255;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}g.putImageData(d,0,0)});const f=floor(t*8);c.save();c.globalCompositeOperation='overlay';c.globalAlpha=ga;for(let x=-(hsh(f)*512|0);x<1920;x+=512)for(let y=-(hsh(f,2)*512|0);y<804;y+=512)c.drawImage(GR,x,y);c.restore()};
// picture band only
export const band=(c,q,l)=>{let d=q.t1-q.t0,s=R[q.id];if(!s&&q.src!=null&&R[q.src]){const o=OL.find(a=>a.id==q.src);s=R[q.src];if(o){const D=o.t1-o.t0,[a,b]=q.u||[0,1],v=min(1.35,D*(b-a)/d);l=min(D-.002,D*a+l*v);d=D}}c.save();c.beginPath();c.rect(0,0,1920,804);c.clip();if(s){c.save();s.f(c,l,d);c.restore();c.globalAlpha=1;c.globalCompositeOperation='source-over';c.filter='none';if(!s.o.plain)define(c);const f=max(s.o.fi?1-P(l,0,s.o.fi):0,s.o.fo?P(l,d-s.o.fo,d-.04):0);grain(c,q.t0+l,DEFN.lvl?.035:.09);if(f>0){c.fillStyle=`rgba(0,0,0,${f})`;c.fillRect(0,0,1920,804)}}else missing(c,q.id,q.see);c.restore()};
// one line in the lower bar, each word arrives as it is spoken. k.who: said by a person, in the color of the person
const sub=(c,q,t)=>{const k=(q.subs||[]).find((s,i,a)=>t>=s.s-.05&&t<(a[i+1]?a[i+1].s-.05:s.e));if(!k)return;const col=TG&&k.who&&TG.cast[k.who];c.save();c.font=(col?68:58)+'px "League Gothic"';c.letterSpacing='3.2px';c.textBaseline='alphabetic';c.textAlign='left';const sp=17,wd=k.w.map(w=>c.measureText(w.t).width),tot=wd.reduce((a,b)=>a+b,0)+sp*(wd.length-1),z=min(1,(col?1260:1720)/tot);c.translate(960-tot*z/2,1034);c.scale(z,z);let x=0;k.w.forEach((w,i)=>{const u=outc(P(t,w.s-.05,w.s+.16));if(u>0){c.globalAlpha=u*(1-P(t,k.e-.1,k.e));c.fillStyle=col||(w.k?'#EE3B32':w.q?'#FFD27A':'#F4E9D2');c.fillText(w.t,x,(1-u)*8)}x+=wd[i]+sp});c.restore()};
// who is talking: round portrait with the name under it, its ring moves with the voice
const tagD=(c,t)=>{if(!TG)return;const k=TG.talk.find(a=>t>=a.s&&t<a.e);if(!k)return;const u=outc(P(t,k.s,k.s+.2))*(1-P(t,k.e-.1,k.e)),v=(+TG.pulse[min(TG.pulse.length-1,floor(t*24))]||0)/9,col=TG.cast[k.who],X=192,Y=885,r=105;const L=(PF[k.who]||[]).filter(a=>a.from==null||t>=(span(a.from)?.t0??1e9)),i=L.length-1,ck=k.who+i;if(i>=0&&!PC[ck])PC[ck]=cvs(420,420,g=>L[i].f(g,0));
 c.save();c.translate(X,Y);c.save();c.scale(.86+.14*u,.86+.14*u);c.globalAlpha=.28*u*v;c.fillStyle=col;c.beginPath();c.arc(0,0,r+12+30*v,0,TAU);c.fill();c.globalAlpha=u;c.fillStyle='#000';c.beginPath();c.arc(0,0,r+8,0,TAU);c.fill();c.save();c.beginPath();c.arc(0,0,r,0,TAU);c.clip();if(PC[ck])c.drawImage(PC[ck],-r,-r,2*r,2*r);c.restore();c.strokeStyle=col;c.lineWidth=10;c.beginPath();c.arc(0,0,r,0,TAU);c.stroke();c.restore();
 c.globalAlpha=u;c.font='700 37px "Oswald"';c.textAlign='center';c.textBaseline='alphabetic';const w=c.measureText(k.who).width;c.fillStyle=col;c.beginPath();c.roundRect(-w/2-19,119,w+38,50,8);c.fill();c.fillStyle='#0C0814';c.fillText(k.who,0,158);c.restore()};
// only the lower bar, for swapping subtitles without drawing the pictures again: K is 1920x138
export const bar=(K,t)=>{const q=TL.find(a=>t<a.t1)||TL[TL.length-1];K.setTransform(1,0,0,1,0,0);K.globalAlpha=1;K.fillStyle='#000';K.fillRect(0,0,1920,138);K.save();K.translate(0,-942);tagD(K,t);sub(K,q,t);K.restore()};
export const draw=(K,t)=>{const q=TL.find((a,i)=>t<a.t1)||TL[TL.length-1];K.setTransform(1,0,0,1,0,0);K.globalAlpha=1;K.fillStyle='#000';K.fillRect(0,0,1920,1080);K.save();K.translate(0,138);band(K,q,clamp(t-q.t0,0,q.t1-q.t0-.001));K.restore();tagD(K,t);sub(K,q,t)};
// when a word is spoken, in seconds from the start of the shot (n: which one if it comes twice). Time the picture to it
export const said=(id,w,n=0)=>{const q=typeof id=='number'&&OL.length?OL.find(a=>a.id==id):span(id),k=s=>s.toLowerCase().replace(/[^a-z0-9]/g,'');if(!q)return 0;const m=(q.subs||[]).flatMap(s=>s.w).filter(x=>k(x.t)==k(w));return m.length?m[min(n,m.length-1)].s-q.t0:0};
// for the tall pictures: a scene's own function, and the face in a name tag (the first one of a person)
export const raw=(id,l,d)=>{const q=span(id);let s=R[id];if(!s&&q.src!=null&&R[q.src]){const o=OL.find(a=>a.id==q.src);s=R[q.src];if(o){const D=o.t1-o.t0,[a,b]=q.u||[0,1],v=min(1.35,D*(b-a)/d);l=min(D-.002,D*a+l*v);d=D}}return[s,l,d]};export const faceOf=who=>{const L=PF[who]||[];if(!L.length)return null;return PC[who+0]=PC[who+0]||cvs(420,420,g=>L[0].f(g,0))};export const grainOn=grain;export const cast=()=>TG&&TG.cast;
