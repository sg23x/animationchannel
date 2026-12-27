// Video 5, The count: helpers. import*as X from'./common.js'
export{shot,said,span}from'/library/stage.js';export*from'/library/flat/index.js';export*from'./zoo.js';
import{shot,span}from'/library/stage.js';import{cast,youBack,F,EL,RR,LN,W,D,tone,lit,soft,brush,glow,skinBox,sleeveArm,hand,walk,YOU,SKIN,closeup,WORLD,CAST,pov}from'/library/flat/index.js';import{Room}from'/library/flat/room.js';import{zoo,gus,ruth,girl,put,sultan,lion,lionHead,COAT,CZ,beltKey}from'./zoo.js';
const NAME={gus:'GUS',ruth:'RUTH',girl:'GIRL'};
export const go=(a,b,k)=>a.map((v,i)=>lerp(v,b[i],k)),E=(l,a,b)=>ss(clamp((l-a)/(b-a)));
export const hold=(c,l,a=.005)=>{const x=c.slice();x[0]+=a*sin(l*1.3);x[1]+=a*sin(l*1.9+1);x[3]+=a*1.4*sin(l*1.1+2);x[4]+=a*sin(l*1.6);return x};
export const mv=(a,b,l,d,h)=>hold(go(a,b||a,ss(clamp(l/d))),l,h);
export const talk=(id,who,l)=>{const q=span(id);for(const s of(q&&q.subs)||[])if(s.who==who&&l>s.s-q.t0&&l<s.e-q.t0-.25)return .25+.6*abs(sin(l*9.5)*sin(l*5.3+1));return 0};
export const txt=(c,s,x,y,z,col=W,al='left',f='Oswald')=>{c.font=`700 ${z}px "${f}"`;c.textAlign=al;c.textBaseline='alphabetic';c.fillStyle=col;c.fillText(s,x,y)};
export const dark=(c,a=.5)=>{c.fillStyle=`rgba(4,6,14,${a})`;c.fillRect(0,0,1920,804)};
export const clockTxt=(c,s,l,x=960,y=250,z=200)=>{c.save();c.globalAlpha=E(l,.02,.2);txt(c,s,x+6,y+6,z,'#05070C','center','League Gothic');txt(c,s,x,y,z,'#FFD98A','center','League Gothic');c.restore()};
export const quiet=f=>{const q=WORLD.quiet;WORLD.quiet=1;try{f()}finally{WORLD.quiet=q}};
export const blurAll=(c,px=6)=>{if(!(c.canvas instanceof HTMLCanvasElement))return;const m=c.getTransform();c.save();c.setTransform(1,0,0,1,0,0);c.filter=`blur(${px}px)`;c.drawImage(c.canvas,0,0);c.restore()};
// Z: a shot in the zoo. A, B: camera from, to. o: states of the zoo (or a function of l, d). p: people and lions. ov: on top
// clear:[x,z] = this face stands between two bars: the bars of this shot are moved by a hand's width
const barx=(A,B,q)=>{const a=typeof A=='string'?CZ[A]:A,b=B?(typeof B=='string'?CZ[B]:B):a,X=(a[0]+b[0])/2,Q=(a[2]+b[2])/2,k=(3-Q)/(q[1]-Q);return X+(q[0]-X)*k};
export const Z=(id,A,B,o,p,ov,x)=>shot(id,(c,l,d)=>{if(typeof o!='function'&&o&&o.clear&&o.barx==null)o={...o,barx:barx(A,B,o.clear)};zoo(c,mv(typeof A=='string'?CZ[A]:A,B&&(typeof B=='string'?CZ[B]:B),l,d),{t:l,...(typeof o=='function'?o(l,d):o)},R=>p&&p(R,l,d));ov&&ov(c,l,d)},x);
// a camera that looks at a face: a = angle round the person (0 = from the path, PI = from the hatch), r = distance
export const face=(x,z,a=0,r=1.25,f=40,y=1.52,dy=0,off=0)=>[x+sin(a)*r,y+dy,z+cos(a)*r,x+cos(a)*off,y,z-sin(a)*off,f];
export const P=(R,who,id,l,x,z,o={})=>{R.card(x,0,z,g=>({gus,ruth,girl})[who](g,{t:l,...o,h:{talk:talk(id,NAME[who],l),...o.h}}),{sh:1,...o.c});R.light(x,who=='girl'?1.0:1.5,z,1.7,'#FFE4C4',o.li??.4)};
export const me=(R,l,x,z,o={})=>R.card(x,0,z,g=>youBack(g,{t:l,...o}),{sh:1,...o.c});
export const goer=(R,who,a,b,l,o={},w0={})=>{const s=CAST[who]?.s||1,w=walk(R,a,b,l,{s,...w0});R.card(w.x,0,w.z,g=>who=='you'?youBack(g,{t:l,...w.p,...(w.p.pose=='stand'?{back:1}:{}),...o}):({gus,ruth,girl})[who](g,{t:l,...w.p,...o}),{sh:1,...o.c});R.light(w.x,1.5,w.z,1.7,'#FFE4C4',.36);return w};
export const arm=(c,x,y,x2,y2,kind='fist',r=null,m=1,w=190,col=YOU.sleeve,skin=YOU.skin)=>{sleeveArm(c,x,y,x2,y2,w,col);const a=r??atan2(y2-y,x2-x)-PI/2;hand(c,x2,y2,a,kind,skin,m,w/92)};
export const GS='#587049',GK=SKIN.pale;
// ---- the key, lying along x: bow on the left, bit on the right. 0,0 = middle
export const keyArt=(g,s=1)=>{g.save();g.scale(s,s);lit(g,q=>{q.lineWidth=26;q.strokeStyle='#C9A24A';q.beginPath();q.arc(-190,0,66,0,TAU);q.stroke();RR(q,-128,-17,340,34,10,'#D6B45E');RR(q,140,10,30,60,5,'#D6B45E');RR(q,182,10,30,44,5,'#D6B45E');RR(q,-120,-26,26,52,6,'#B98E3C')},[-300,-100,560,200],{a:.4,b:6});g.restore()};
// ---- a key pulled along the bars. from outside or inside. u: seconds, x goes from left to right. gu 1: it is Gus
export const drag=(c,u,{T=1.25,gu=0,x0=420,x1=1560,y=430,gap=172,rim='#4A4F58'}={})=>{const k=ss(clamp(u/T)),x=lerp(x0,x1,k),mvg=u>0&&u<T,S=gu?GS:YOU.sleeve,K=gu?GK:YOU.skin,hit=mvg?abs(sin(PI*(x-60)/gap)):0;for(let i=-1;i<12;i++){const X=60+i*gap,r=u>0&&x>X?max(0,1-(u-T*clamp((X-x0)/(x1-x0)))*1.6):0,q=3*r*sin(u*95+i);const T0=globalThis.TALL?-1100:-60,T1=globalThis.TALL?3000:930;lit(c,g=>{RR(g,X-33+q,T0,66,T1,30,rim);RR(g,X-24+q,T0,12,T1,6,tone(rim,1.7))},[X-60,T0,120,T1],{a:.5,b:5})}
 const ky=y-10*hit;at(c,x-40,ky,-.12+.09*hit,1.05,()=>keyArt(c));sleeveArm(c,x-760,1010,x-300,ky+90,250,S);at(c,x-250,ky+22,0,1,()=>{skinBox(c,-110,-70,190,170,62,K);[0,1,2,3].forEach(i=>skinBox(c,-34+i*3,-62+i*38,150,40,19,i%2?tone(K,.92):K));skinBox(c,-70,-96,170,46,22,tone(K,1.03))})};
// ---- the lock of the cage door, close. a: the key turned 0..1, inn: the key pushed in 0..1, who: hand
export const lockShot=(c,l,{a=0,inn=1,gu=0,open=0}={})=>{lit(c,g=>{RR(g,560,60,800,690,36,'#B08A3C');RR(g,600,100,720,610,26,'#C9A24A');[[640,140],[1280,140],[640,670],[1280,670]].forEach(([x,y])=>{EL(g,x,y,24,24,'#7E6228');LN(g,[[x-14,y-8],[x+14,y+8]],7,'#4A3814')});EL(g,960,330,92,92,'#2A2016');F(g,[[918,330],[1002,330],[1030,560],[890,560]],'#2A2016',false)},[540,40,840,730],{a:.45,b:8});txt(c,'LIONS',960,196,78,'#6A5020','center','League Gothic');
 const X=lerp(1500,1010,ss(inn)),S=gu?GS:YOU.sleeve,K=gu?GK:YOU.skin;c.save();c.beginPath();c.rect(985,0,1920,804);c.clip();c.translate(X,330);c.scale(1,1-.45*a);at(c,130,0,PI,1.15,()=>keyArt(c));c.restore();
 const hy=lerp(330,300,a),tw=a*.5;sleeveArm(c,1980,980-140*a,X+420,hy+110,260,S);at(c,X+350,hy+18,-tw,1.2,()=>{skinBox(c,-60,-90,200,190,70,K);[0,1,2].forEach(i=>skinBox(c,-120,-20+i*42,150,42,20,i%2?tone(K,.92):K));skinBox(c,-130,-80,170,52,25,tone(K,1.04))})};
// ---- Gus's hand: the thumb taps the fingers one after the other. n: which finger the thumb touches (0 none, 1..4), k: how far it is there
export const tapHand=(c,n,k=1,{x=960,y=560,s=1.25,skin=GK,sl=GS,up=[1,1,1,1]}={})=>at(c,x,y,0,s,()=>{sleeveArm(c,40,620,10,250,250,sl);skinBox(c,-150,-60,300,330,110,skin);soft(c,20,130,110,90,tone(skin,.6),.35);const X=[-108,-36,36,106],H=[250,292,276,214];for(let i=3;i>=0;i--){const b=n==i+1?k:0,h=H[i]*(up[i]?1-.6*b:.3);skinBox(c,X[i]-36,-40-h,72,h+70,34,i%2?tone(skin,.95):skin);if(up[i]){c.save();c.globalAlpha=.4;LN(c,[[X[i]-20,-40-h*.48],[X[i]+20,-40-h*.48]],5,'#8A4A3A');c.restore();}}
 const kk=n?k:0,T=n?[X[n-1]-14,-40-H[n-1]*.4+22]:[-250,-120],tp=[lerp(-250,T[0],kk),lerp(-120,T[1],kk)],m=[lerp(-215,T[0]*.55-150,kk),lerp(20,40,kk)];LN(c,[[-110,170],m],86,tone(skin,.9));LN(c,[m,tp],74,skin);EL(c,...tp,37,37,skin);EL(c,tp[0]-4,tp[1]-10,20,18,tone(skin,1.08))});
// tapping: goes through the fingers for ever. v: taps a second
export const tapping=(c,l,v=2.6,o)=>{const q=l*v,n=floor(q)%4+1,u=q%1;tapHand(c,n,u<.35?ss(u/.35):u>.75?1-ss((u-.75)/.25):1,o)};
// ---- Ruth's case. o: lid 0..1, dart 1/0, hi: what shines
export const caseArt=(c,{lid=1,dart=1,pipe=1,hi=''}={})=>{lit(c,g=>{if(lid>.5){const y=250+310*cos(PI*lid);F(g,[[330,250],[1590,250],[1560,y],[360,y]],'#6E767E',false)};RR(g,300,240,1320,500,40,'#7E868E');RR(g,350,290,1220,400,26,'#2A3038');RR(g,370,310,1180,360,20,'#363E48')},[280,-80,1360,840],{a:.4,b:8});
 const slot=(x,y,w,h)=>RR(c,x,y,w,h,h/2,'#20262E');slot(430,350,1060,74);slot(430,470,620,74);slot(430,580,800,60);if(pipe)lit(c,g=>{RR(g,450,364,1020,46,23,'#B9BEC4');RR(g,450,364,30,46,10,'#8A6242');RR(g,1440,364,30,46,10,'#8A6242')},[430,340,1060,90]);
 if(dart)lit(c,g=>{RR(g,560,488,300,40,14,'#D9E4EA');RR(g,600,494,170,28,8,'#E2B437');RR(g,860,500,60,16,5,'#8D929C');LN(g,[[918,508],[1010,508]],6,'#C9D2DA');F(g,[[560,488],[470,462],[486,508],[470,554],[560,528]],'#D8504A',false)},[450,450,580,110]);
 lit(c,g=>{RR(g,640,588,360,42,10,'#DCE6EA');RR(g,700,594,240,30,6,'#9FB4C0');RR(g,560,600,80,18,5,'#B9C2CA');RR(g,540,586,22,46,6,'#B9C2CA');RR(g,1000,598,46,22,5,'#8D929C');LN(g,[[1046,609],[1190,609]],5,'#C9D2DA')},[530,576,680,66]);
 if(lid<=.5){const y=250+480*cos(PI*lid);lit(c,g=>{F(g,[[300,244],[1620,244],[1620+40*lid,y+20],[300-40*lid,y+20]],'#8A929A',false);F(g,[[300-40*lid,y-24],[1620+40*lid,y-24],[1620+40*lid,y+20],[300-40*lid,y+20]],'#6E767E',false);RR(g,860,y-30,200,54,10,'#C9D2DA')},[240,220,1440,560],{a:.4,b:8})}
 if(hi=='dart')glow(c,740,508,420,'#FFE2A0FF',.28);if(hi=='needle')glow(c,860,609,460,'#BFE0FFFF',.3)};
// ---- the lion house from inside: straw, a small window, dim
export const den=(c,cam,o={},f)=>{const{t=0}=o,R=new Room(c,cam);R.amb=o.amb||'#7A6E74';R.shell({w:7,d:6,h:3,floor:'#8E744E',wall:'#8A5646',skirt:'#5E3A30'});R.floor(q=>{for(let i=0;i<170;i++){const x=(hsh(i,1)-.5)*6.6,y=(hsh(i,2)-.5)*5.6,a=hsh(i,3)*PI;q.line(x,y,x+cos(a)*.3,y+sin(a)*.3,.022,['#D9B96A','#B8924A','#EBD08A'][i%3])}});
 R.on('back',q=>{for(let j=1;j<11;j++)q.rect(-3.5,j*.27,7,.018,'#6E4236');q.rect(-1.1,1.55,1.0,.74,'#3A2A24');q.rect(-1.02,1.63,.84,.58,'#F0B984');q.rect(-.62,1.63,.04,.58,'#3A2A24')});R.on('left',q=>{q.rect(-.9,0,1.8,1.7,'#2C3036');q.rect(-.8,0,1.6,1.56,'#6B747C');for(let i=0;i<8;i++)q.rect(-.8,.1+i*.19,1.6,.03,'#4C545C')});R.light(-.6,1.9,-2.6,3.4,'#FFC48A',.8);R.light(0,1.4,1.2,5,'#FFD9B0',.34);if(f)f(R);R.draw({vig:.4});return R};
export const FOUR=[['lioness',-1.6,-.9],['male',.1,-1.5],['lioness2',1.6,-.7],['lioness',.5,.5]];
// ---- small things
export const bread=(c,x,y,s=1)=>at(c,x,y,-.1,s,()=>lit(c,g=>{F(g,[[-210,40],[-220,-60],[-120,-130],[80,-130],[190,-70],[200,50],[120,90],[-140,90]],'#B9783E');F(g,[[-170,30],[-176,-40],[-100,-92],[70,-92],[150,-50],[158,34],[100,56],[-110,56]],'#EBCB98');[[-60,-20],[30,10],[90,-40],[-20,-60]].forEach(([a,b])=>EL(g,a,b,13,9,'#D3A972'))},[-230,-150,450,260],{a:.35,b:6}));
export const lunch=(c,x,y,s=1)=>at(c,x,y,0,s,()=>{lit(c,g=>{RR(g,-260,-150,520,300,40,'#C9564A');RR(g,-260,-30,520,18,0,'#8E3A32');RR(g,-90,-40,60,40,8,'#E2B437');RR(g,40,-40,60,40,8,'#E2B437');g.lineWidth=22;g.strokeStyle='#8E3A32';g.beginPath();g.arc(0,-150,80,PI,TAU);g.stroke()},[-280,-260,560,420],{a:.4,b:7});lit(c,g=>{RR(g,300,-220,120,370,30,'#4B6A82');RR(g,310,-280,100,80,20,'#D9E0E2')},[290,-290,140,450],{a:.4,b:6})});
// a big lion head over a real picture of the zoo
export const bigHead=(c,who,x,y,s,o={})=>quiet(()=>at(c,x,y,o.r||0,s,()=>lionHead(c,COAT[who],o)));
// Ruth's case, closed, hanging from her hand
export const caseBag=g=>{lit(g,q=>{q.lineWidth=20;q.strokeStyle='#4A5058';q.beginPath();q.arc(0,40,52,PI,TAU);q.stroke();RR(q,-190,40,380,250,26,'#7E868E');RR(q,-190,150,380,14,0,'#4A5058');RR(q,-110,136,44,40,6,'#C9D2DA');RR(q,66,136,44,40,6,'#C9D2DA')},[-210,-30,420,340],{a:.4,b:6})};
// three fingers up, the thumb over the last one. 0,0 = the wrist
export const three=g=>{const S=GK;skinBox(g,-62,-70,124,140,46,S);[[-44,150],[-14,172],[16,154]].forEach(([x,h],i)=>skinBox(g,x-15,-60-h,30,h+20,14,i%2?tone(S,.95):S));skinBox(g,30,-92,32,60,15,tone(S,.9));LN(g,[[-50,20],[-8,-30],[44,-44]],32,tone(S,1.02))};

// ---- hands that really hold something. onto: a point of the room as a place on somebody's card (person at x,z, size s)
export const onto=(R,x,z,p,s=1)=>{const a=R.at(...p),b=R.at(x,0,z);return{x:(a.x-b.x)/b.m*1000/s,y:(a.y-b.y)/b.m*1000/s}};
export const doorPt=(d,u=.9,y=1.14)=>{const a=-d*1.45;return[2.02+u*cos(a),y,3+u*sin(a)]};
// both hands round two bars. near 1: the bars stand between us and the person (the fingers come round the bar)
export const grips=(R,x,z,{w=.3,y=1.2,s=1,skin=GK,near=1}={})=>[-1,1].map(m=>{let best=null;for(let X=R.B0;X<4;X+=.24){if(X>1.95&&X<3.05)continue;const q=onto(R,x,z,[X,y,3],s),d=abs(q.x-m*w*1000);if(!best||d<best.d)best={d,X,q}}for(let u=.02;u<1&&!R.doorK;u+=.235){const X=2.02+u,q=onto(R,x,z,[X,y,3],s),d=abs(q.x-m*w*1000);if(d<best.d)best={d,X,q}}if(near)R.card(best.X,y,3,g=>{for(let i=0;i<4;i++)skinBox(g,-54,-52+i*25,104,24,11,i%2?tone(skin,.93):skin)},{near:.25});return{...best.q,k:'fist',r:m*PI/2,behind:near?0:1}});
// a forearm lying between (x,y) and the edge of the picture, in one line with its hand: 0,0 = the middle of the palm, the fingers point to the left
export const reach=(c,x,y,a,s,f,{skin=GK,sl=GS,u=0,m=1}={})=>at(c,x,y,a,[s*m,s],()=>{sleeveArm(c,1500,45,250,45,215,sl);skinBox(c,-120,-50,350,190,80,skin);f&&f();[0,1,2,3].forEach(i=>skinBox(c,lerp(-330,-150,u),-52+i*46,lerp(250,190,u),44,21,i%2?tone(skin,.93):skin));LN(c,[[120,-20],[10,-74],[lerp(-110,-60,u),lerp(-92,-40,u)]],58,tone(skin,1.03))});
// somebody's hand on your arm: your arm comes from the left, the fingers lie across the sleeve
export const armHeld=(c,{x=620,y=640,k='fist',grip=1,dx=0}={})=>{sleeveArm(c,-60,y+190,x-60,y+10,210,YOU.sleeve);hand(c,x-70,y+8,-1.75,k,YOU.skin,1,2.0);sleeveArm(c,2000,1010,x+60+dx,y+130+grip*0,215,GS);at(c,x-190+dx,y+60,-.12,1.15,()=>{skinBox(c,-20,30,250,120,56,GK);[0,1,2,3].forEach(i=>skinBox(c,-40+i*50,lerp(-20,-128,grip),47,lerp(120,190,grip),23,i%2?tone(GK,.93):GK))})};
