// Video 6, The alert: helpers. import*as X from'./common.js'
export{shot,said,span}from'/library/stage.js';export*from'/library/flat/index.js';export*from'./people.js';export*from'./world6.js';
import{shot,span}from'/library/stage.js';import{F,EL,RR,LN,W,D,tone,lit,soft,brush,glow,skinBox,sleeveArm,hand,walk,youBack,YOU,SKIN,closeup,WORLD,CAST,person,pov}from'/library/flat/index.js';import{mia,anna,rider,folk,star,plain}from'./people.js';import{handPhone,land,rest,auto,T}from'./world6.js';
export const go=(a,b,k)=>a.map((v,i)=>lerp(v,b[i],k)),E=(l,a,b)=>ss(clamp((l-a)/(b-a)));
export const hold=(c,l,a=.005)=>{const x=c.slice();x[0]+=a*sin(l*1.3);x[1]+=a*sin(l*1.9+1);x[3]+=a*1.4*sin(l*1.1+2);x[4]+=a*sin(l*1.6);return x};
let camA=null;
// the order in which people are drawn stays the one of the first picture of a shot, also when the camera drifts
export const nearA=(R,x,z,n=0)=>{const a=camA,e=R.cam||R.e;if(!a)return n;const f=[a[3]-a[0],a[4]-a[1],a[5]-a[2]],m=hypot(...f),d0=((x-a[0])*f[0]+(0-a[1])*f[1]+(z-a[2])*f[2])/m,d1=R.v([x,0,z])[2];return abs(d0-d1)>1.6?n:d1-d0+n};
export const mv=(a,b,l,d,h)=>hold((camA=a,1)&&go(a,b||a,ss(clamp(l/d))),l,h);
export const talk=(id,who,l)=>{const q=span(id);for(const s of(q&&q.subs)||[])if(s.who==who&&l>s.s-q.t0&&l<s.e-q.t0-.25)return .25+.6*abs(sin(l*9.5)*sin(l*5.3+1));return 0};
export const txt=(c,s,x,y,z,col=W,al='left',f='Oswald')=>{c.font=`700 ${z}px "${f}"`;c.textAlign=al;c.textBaseline='alphabetic';c.fillStyle=col;c.fillText(s,x,y)};
export const dark=(c,a=.5)=>{c.fillStyle=`rgba(4,6,14,${a})`;c.fillRect(0,0,1920,804)};
export const quiet=f=>{const q=WORLD.quiet;WORLD.quiet=1;try{f()}finally{WORLD.quiet=q}};
export const blurAll=(c,px=6)=>{if(!(c.canvas instanceof HTMLCanvasElement))return;const m=c.getTransform();c.save();c.setTransform(1,0,0,1,0,0);c.filter=`blur(${px}px)`;c.drawImage(c.canvas,0,0);c.restore()};
export const onto=(R,x,z,p,s=1)=>{const a=R.at(...p),b=R.at(x,0,z);return{x:(a.x-b.x)/b.m*1000/s,y:(a.y-b.y)/b.m*1000/s}};
const WHO={mia,anna,rider},NAME={mia:'MIA',anna:'ANNA',rider:'RIDER'};
// a camera that looks at a face: a = angle round the person (0 = from the front), r = distance
export const face=(x,z,a=0,r=1.25,f=40,y=1.52,dy=0,off=0)=>[x+sin(a)*r,y+dy,z+cos(a)*r,x+cos(a)*off,y,z-sin(a)*off,f];
export const P=(R,who,id,l,x,z,o={})=>R.card(x,0,z,g=>WHO[who](g,{t:l,...o,h:{talk:talk(id,NAME[who],l),...o.h}}),{sh:1,near:nearA(R,x,z),...o.c});
export const crowd=(R,i,l,x,z,o={})=>R.card(x,0,z,g=>folk(g,i,{t:l+i*.7,seed:i,...o}),{sh:1,near:nearA(R,x,z,o.n||0),...o.c});
export const me=(R,l,x,z,o={})=>R.card(x,0,z,g=>youBack(g,{t:l,...o}),{sh:1,near:nearA(R,x,z),...o.c});
export const goer=(R,who,a,b,l,o={},w0={})=>{const s=who=='you'?1:typeof who=='number'?1:CAST[who]?.s||1,w=walk(R,a,b,l,{s,...w0});R.card(w.x,0,w.z,g=>who=='you'?youBack(g,{t:l,...w.p,...(w.p.pose=='stand'?{back:1}:{}),...o}):typeof who=='number'?folk(g,who,{t:l,...w.p,...o}):WHO[who](g,{t:l,...w.p,...o}),{sh:1,...o.c});return w};
export const holdPhone=(k=1,y=-1330)=>[{x:-150,y,k:'fist',f:handPhone()},{}];
export const arm=(c,x,y,x2,y2,kind='fist',r=null,m=1,w=190,col=YOU.sleeve,skin=YOU.skin)=>{sleeveArm(c,x,y,x2,y2,w,col);const a=r??atan2(y2-y,x2-x)-PI/2;hand(c,x2,y2,a,kind,skin,m,w/92)};
// only in the tall films, where more of the body is seen: the own arms of a bust reach to picture points [x,y,kind,turn,f]
export const own=(who,x0,y0,s,H)=>H.map(h=>{if(!h)return{};const q=.46*(CAST[who].h.s||1)/s;return{x:(h[0]-x0)*q,y:(h[1]-y0)*q-1522,k:h[2]||'fist',r:h[3],f:h[4]&&(g=>{g.save();g.scale(q,q);h[4](g);g.restore()})}});
// a head and shoulders without a room: 0,0 = between the eyes, s 1 = a head 640 points high
export const bust=(c,who,x,y,s,l,o={})=>closeup(o.why||who+', close',()=>at(c,x,y,o.r||0,1,()=>{const S=CAST[who].s||1,k=s/(.46*S*(CAST[who].h.s||1));c.translate(0,1522*S*k);c.scale(k,k);WHO[who](c,{t:l,...o,h:{talk:o.id?talk(o.id,NAME[who],l):0,...o.h}})}));
export const rock=(l,a=5)=>a*sin(l*9)+a*.6*sin(l*14.3);
