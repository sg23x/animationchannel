// Video 7, Don't tell my wife: helpers. import*as X from'./common.js'
export{shot,said,span}from'/library/stage.js';export*from'/library/flat/index.js';export*from'./people.js';export*from'./road.js';export*from'./world7.js';
import{shot,span}from'/library/stage.js';import{F,EL,RR,LN,W,D,tone,lit,soft,brush,glow,skinBox,sleeveArm as sa0,hand,walk,youBack as yb0,YOU,SKIN,closeup,WORLD,CAST,cell,RGBA}from'/library/flat/index.js';import{ben,webb,webbN,leo,folk,GOLD,fixUp}from'./people.js';import{T}from'./road.js';
// in the tall film an arm goes on until it leaves the picture
export const sleeveArm=(c,x,y,x2,y2,w,J)=>{const k=globalThis.TALL?2.6:1;return sa0(c,x2+(x-x2)*k,y2+(y-y2)*k,x2,y2,w,J)};
export const youBack=(g,o={})=>yb0(g,fixUp(o,YOU.skin));
export const go=(a,b,k)=>a.map((v,i)=>lerp(v,b[i],k)),E=(l,a,b)=>ss(clamp((l-a)/(b-a)));
export const hold=(c,l,a=.005)=>{const x=c.slice();x[0]+=a*sin(l*1.3);x[1]+=a*sin(l*1.9+1);x[3]+=a*1.4*sin(l*1.1+2);x[4]+=a*sin(l*1.6);return x};
let camA=null;
export const nearA=(R,x,z,n=0)=>{const a=camA;if(!a)return n;const f=[a[3]-a[0],a[4]-a[1],a[5]-a[2]],m=hypot(...f),d0=((x-a[0])*f[0]+(0-a[1])*f[1]+(z-a[2])*f[2])/m,d1=R.v([x,0,z])[2];return abs(d0-d1)>1.6?n:d1-d0+n};
export const mv=(a,b,l,d,h)=>hold((camA=a,1)&&go(a,b||a,ss(clamp(l/d))),l,h);
export const talk=(id,who,l)=>{const q=span(id);for(const s of(q&&q.subs)||[])if(s.who==who&&l>s.s-q.t0&&l<s.e-q.t0-.25)return .25+.6*abs(sin(l*9.5)*sin(l*5.3+1));return 0};
export const dark=(c,a=.5)=>{c.fillStyle=`rgba(4,6,14,${a})`;c.fillRect(-900,-1400,3800,3600)};
export const tint=(c,col,a)=>{c.fillStyle=RGBA(col,a);c.fillRect(-900,-1400,3800,3600)};
export const quiet=f=>{const q=WORLD.quiet;WORLD.quiet=1;try{f()}finally{WORLD.quiet=q}};
export const blurAll=(c,px=6)=>{if(!(c.canvas instanceof HTMLCanvasElement))return;const m=c.getTransform();c.save();c.setTransform(1,0,0,1,0,0);c.filter=`blur(${px}px)`;c.drawImage(c.canvas,0,0);c.restore()};
export const WHO={ben,webb,webbN,leo},NAME={ben:'BEN',webb:'DR. WEBB',webbN:'DR. WEBB',leo:'LEO'};
export const P=(R,who,id,l,x,z,o={})=>R.card(x,0,z,g=>WHO[who](g,{t:l,...o,h:{talk:talk(id,NAME[who],l),...o.h}}),{sh:1,near:nearA(R,x,z),...o.c});
export const me=(R,l,x,z,o={})=>R.card(x,0,z,g=>youBack(g,{t:l,...o}),{sh:1,near:nearA(R,x,z),...o.c});
export const crowd=(R,i,l,x,z,o={})=>R.card(x,0,z,g=>folk(g,i,{t:l+i*.7,seed:i,...o}),{sh:1,near:nearA(R,x,z),...o.c});
export const goer=(R,who,a,b,l,o={},w0={})=>{const s=who=='you'?1:CAST[who=='webbN'?'webb':who]?.s||1,w=walk(R,a,b,l,{s,...w0});R.card(w.x,0,w.z,g=>who=='you'?youBack(g,{t:l,...w.p,...(w.p.pose=='stand'?{back:1}:{}),...o}):WHO[who](g,{t:l,...w.p,...o}),{sh:1,...o.c});return w};
export const arm=(c,x,y,x2,y2,kind='fist',r=null,m=1,w=190,col=YOU.sleeve,skin=YOU.skin)=>{sleeveArm(c,x,y,x2,y2,w,col);const a=r??atan2(y2-y,x2-x)-PI/2;hand(c,x2,y2,a,kind,skin,m,w/92)};
// a camera that looks at a face
export const face=(x,z,a=0,r=1.25,f=40,y=1.52,dy=0,off=0)=>[x+sin(a)*r,y+dy,z+cos(a)*r,x+cos(a)*off,y,z-sin(a)*off,f];
// head and shoulders without a room: x,y = between the eyes, s 1 = a head 640 points high
export const bust=(c,who,x,y,s,l,o={})=>closeup(o.why||who+', close',()=>at(c,x,y,o.r||0,1,()=>{const q=who=='webbN'?'webb':who,S=CAST[q].s||1,k=s/(.46*S*(CAST[q].h.s||1));c.translate(0,1522*S*k);c.scale(k,k);WHO[who](c,{t:l,...o,h:{talk:o.id?talk(o.id,NAME[who],l):0,...o.h}})}));
export const rock=(l,a=5)=>a*sin(l*9)+a*.6*sin(l*14.3);
export const waveR=(c,x,y,k,col='#FFE0A0',s=1)=>{if(k<=0)return;[0,1,2].forEach(i=>{const a=clamp(k*1.7-i*.35);if(a<=0||a>=1)return;c.save();c.globalAlpha=(1-a)*.9;c.lineWidth=10*s;c.strokeStyle=col;c.beginPath();c.arc(x,y,(60+a*190)*s,0,TAU);c.stroke();c.restore()})};
// your ring hand, or his. Back of a hand with a gold ring: 0,0 = middle of the back
export const ringHand=(c,x,y,s=1,r=0,{skin=YOU.skin,col=YOU.sleeve,ring=1,m=1,nail=null,w=230,from=[-420,560]}={})=>at(c,x,y,r,[s*m,s],()=>{sleeveArm(c,from[0],from[1],-90,150,w,col);LN(c,[[-70,130],[0,20]],170,skin);LN(c,[[100,46],[172,-28]],58,tone(skin,1.02));RR(c,-120,-110,250,230,90,skin);[0,1,2,3].forEach(i=>{const d=[34,8,16,48][i];skinBox(c,-114+i*61,-222+d,55,180-d*.4,27,i%2?tone(skin,.95):skin);RR(c,-114+i*61+13,-215+d,29,34,13,nail||'#F6D3B6');if(nail)RR(c,-114+i*61+16,-212+d,23,24,10,'#E9C0A0');if(ring&&i==1){RR(c,-57,-128,63,22,9,GOLD);RR(c,-52,-126,30,7,4,'#FFE9A8')}});soft(c,20,60,90,50,tone(skin,.6),.25)});
export const cellIn=(c,x,y,s,r,screen,t)=>at(c,x,y,r,s,()=>cell(c,{screen,t}));
