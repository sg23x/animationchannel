// Shorts and Reels: 1080x1920 pictures from the scenes of the wide film. shorts/pN.json (library/shorts.py plan) says which scene, which second and where the tall window looks.
import*as S from'./stage.js';
const N=S.N,TW=1080,TH=1920,CREAM='#FFF3DA',GOLD='#FFC52E',INK='#04071A',CP=CanvasRenderingContext2D.prototype,DI=CP.drawImage,FR=CP.fillRect;
const own={};
// a new tall drawing for one scene: f(c, l, d) on 1080x1920
export const tall=(id,f)=>{own[id]=f};
const key=(v,u)=>{if(v.length==1)return v[0];const x=clamp(u)*(v.length-1),i=min(floor(x),v.length-2);let k=x-i;if(v.length==2)k=ss(k);return v[i]+(v[i+1]-v[i])*k};
let K=null,dom=null,V=null;
// the part of the current drawing plane that the picture shows
const view=c=>{const m=c.getTransform().inverse(),q=[[0,0],[TW,0],[TW,TH],[0,TH]].map(([x,y])=>[m.a*x+m.c*y+m.e,m.b*x+m.d*y+m.f]),X=q.map(p=>p[0]),Y=q.map(p=>p[1]),x=min(...X),y=min(...Y);return[x,y,max(...X)-x,max(...Y)-y]};
export const open=canvas=>{globalThis.TALL=1;canvas.width=TW;canvas.height=TH;K=canvas.getContext('2d');dom=N.setTall();
 CP.drawImage=function(im,...a){if(im===dom){if(this===K&&a.length<6){const w=view(this),dx=a[0],dy=a[1],sx=(a[2]??1920)/1920,sy=(a[3]??804)/804,W=[(w[0]-dx)/sx,(w[1]-dy)/sy,w[2]/sx,w[3]/sy],q=N.paint(W);return DI.call(this,dom,...q,...w)}const q=N.paint(null);if(a.length>5)return DI.call(this,dom,a[0]+q[0],a[1]+q[1],...a.slice(2));return DI.call(this,dom,...q,a[0],a[1],a[2]??1920,a[3]??804)}
  // a soft background that filled the wide picture fills the tall one as well
  if(this===K&&V&&V.z<1&&a.length==2&&im.width>=1900&&im.height>=800&&im.height<1100)a=[a[0],a[1],im.width,im.height];
  if(this===K&&V&&V.z<1&&a.length==4&&a[0]<=4&&a[1]<=4&&a[0]+a[2]>=1916&&a[1]+a[3]>=800){const w=view(this),y=min(a[1],w[1]-20),b=max(a[1]+a[3],w[1]+w[3]+20);return DI.call(this,im,a[0],y,a[2],b-y)}
  return DI.call(this,im,...a)};
 K.fillRect=function(x,y,w,h){if(V&&V.z<1&&x<=0&&y<=0&&x+w>=1920&&y+h>=804){const q=view(this);return FR.call(this,q[0]-9,q[1]-9,q[2]+18,q[3]+18)}return FR.call(this,x,y,w,h)};
 for(const p of['filter','shadowBlur','shadowOffsetX','shadowOffsetY']){const g=Object.getOwnPropertyDescriptor(CP,p);Object.defineProperty(K,p,{get(){return g.get.call(this)},set(v){const k=V?V.k:1;g.set.call(this,p=='filter'?String(v).replace(/([\d.]+)px/g,(m,n)=>n*k+'px'):v*k)}})}
 return K};
const fnt=(c,s)=>{c.font=`${s}px "League Gothic"`;c.letterSpacing=s*.012+'px'};
// words side by side in the middle, each with its color, dark edge around
const words=(c,y,ws,size,cols,edge=18,mx=940)=>{fnt(c,size);let sp=c.measureText(' ').width*1.12,W=ws.map(w=>c.measureText(w).width),tot=W.reduce((a,b)=>a+b,0)+sp*(ws.length-1);if(tot>mx){size*=mx/tot;fnt(c,size);sp=c.measureText(' ').width*1.12;W=ws.map(w=>c.measureText(w).width);tot=W.reduce((a,b)=>a+b,0)+sp*(ws.length-1)}c.textAlign='left';c.textBaseline='middle';c.lineJoin='round';let x=TW/2-tot/2;c.strokeStyle=INK;c.lineWidth=edge;ws.forEach((w,i)=>{c.strokeText(w,x,y);x+=W[i]+sp});x=TW/2-tot/2;ws.forEach((w,i)=>{c.fillStyle=cols[i];c.fillText(w,x,y);x+=W[i]+sp});return tot};
// the small follow button that pops up once in the story: P.cue=[from,to]. It is pressed after a second
const cue=(c,k,d,ver)=>{const u=back(P_(k,0,.35))*(1-ss(P_(k,d-.25,d))),pr=P_(k,1.25,1.4)*(1-P_(k,1.4,1.6)),on=k>1.42;if(u<=0)return;const T=on?(ver=='ig'?'FOLLOWING':'SUBSCRIBED'):(ver=='ig'?'FOLLOW':'SUBSCRIBE');
 c.save();c.translate(TW/2,1455);c.scale(u,u);c.textBaseline='middle';c.textAlign='left';fnt(c,62);const a=c.measureText(S.handle()).width;fnt(c,66);const b=c.measureText(ver=='ig'?'FOLLOWING':'SUBSCRIBED').width+(76),w=a+b+92,h=124;
 c.fillStyle='rgba(4,7,26,.88)';c.beginPath();c.roundRect(-w/2,-h/2,w,h,62);c.fill();c.strokeStyle='rgba(255,243,218,.9)';c.lineWidth=4;c.stroke();fnt(c,62);c.fillStyle=CREAM;c.fillText(S.handle(),-w/2+44,4);
 c.translate(w/2-18-b/2,0);c.scale(1-.09*pr,1-.09*pr);c.fillStyle=on?'#3A4160':'#EE3B32';c.beginPath();c.roundRect(-b/2,-46,b,92,46);c.fill();fnt(c,66);c.textAlign='center';c.fillStyle='#FFFFFF';c.fillText(T,0,5);c.restore()};
const star=(c,x,y,r)=>{c.lineCap='round';c.lineWidth=r*.42;for(let k=0;k<3;k++){const a=PI/2+k*PI/3;c.beginPath();c.moveTo(x-cos(a)*r,y-sin(a)*r);c.lineTo(x+cos(a)*r,y+sin(a)*r);c.stroke()}};
// the secret word, one box a letter, as in the long film (stage.js)
const boxes=(c,b,t,col)=>{const W=106,bw=92,bh=128,Y=1250,D=max(.3,b.b-b.a),o=P_(t,b.s,b.s+.2)*(1-P_(t,b.e-.15,b.e)),f=S.faceOf(b.who);c.save();c.globalAlpha=o;c.fillStyle='rgba(4,7,26,.62)';c.beginPath();c.roundRect(TW/2-W*b.n/2-22,Y-bh/2-24,W*b.n+44,bh+(b.kind=='fill'?128:48),26);c.fill();
 c.textAlign='center';c.textBaseline='middle';if(b.kind=='fill'){fnt(c,74);c.letterSpacing='9px';c.fillStyle=col;c.fillText('SECRET WORD',TW/2+4,Y+bh/2+54);c.letterSpacing='0px'}
 fnt(c,112);for(let i=0;i<b.n;i++){const x=TW/2+(i-(b.n-1)/2)*W,a=b.a+i/b.n*D*.88,u=outc(P_(t,a-.03,a+.14));c.globalAlpha=o;c.fillStyle='#0E1218';c.strokeStyle=col;c.lineWidth=6;c.beginPath();c.roundRect(x-bw/2,Y-bh/2,bw,bh,13);c.fill();c.stroke();const st=b.kind=='fill'?u:1-u;if(st>0){c.globalAlpha=o*st;star(c,x,Y,b.kind=='fill'?25*(1.5-.5*u):25)}if(b.word&&u>0){c.globalAlpha=o*u;c.fillStyle=col;c.fillText(b.word[i],x,Y+6-(1-u)*12)}}
 c.globalAlpha=o;const y=1052;if(f){c.fillStyle='#000';c.beginPath();c.arc(TW/2,y,78,0,TAU);c.fill();c.save();c.beginPath();c.arc(TW/2,y,78,0,TAU);c.clip();c.drawImage(f,TW/2-78,y-78,156,156);c.restore();c.strokeStyle=col;c.lineWidth=8;c.beginPath();c.arc(TW/2,y,78,0,TAU);c.stroke()}
 c.font='700 36px "Oswald"';c.letterSpacing='0px';c.textBaseline='alphabetic';const w=c.measureText(b.who).width;c.fillStyle=col;c.beginPath();c.roundRect(TW/2-w/2-17,1112,w+34,48,8);c.fill();c.fillStyle='#0C0814';c.fillText(b.who,TW/2,1149);c.restore()};
const over=(c,P,t,ver)=>{const bx=(P.boxes||[]).find(b=>t>=b.s&&t<b.e);if(bx&&t<P.card)boxes(c,bx,t,S.cast()[bx.who]);if(P.cue&&t>=P.cue[0]&&t<P.cue[1])cue(c,t-P.cue[0],P.cue[1]-P.cue[0],ver);const C=S.cast();
 if(t<P.card&&(P.top||P.of>1)){c.fillStyle='rgba(4,7,26,.62)';c.beginPath();const hw=P.of>1?296:150;c.roundRect(TW/2-hw,192,2*hw,66,16);c.fill()}if(t<P.card&&(P.top||P.of>1))words(c,226,[P.of>1?'PART '+P.n+' OF '+P.of+'  ·  '+P.top:P.top],50,[CREAM],12);
 for(const q of P.tops||[])if(t>=q.s&&t<q.e){c.save();c.globalAlpha=(q.s>0?P_(t,q.s,q.s+.15):1)*(1-P_(t,q.e-.2,q.e));q.t.forEach((w,i)=>words(c,(q.y||330)+i*96,[w],q.size||92,[GOLD],20));c.restore()}   // short lines at the top: what the viewer must know at once, or when a picture is a memory
 if(P.recap&&t<3){c.save();c.globalAlpha=P_(t,0,.15)*(1-P_(t,2.8,3));words(c,314,[P.recap],72,[GOLD],16);c.restore()}
 const q=P.groups.find(x=>x.s<=t&&t<x.e);
 if(q&&t<P.card){const col=q.who?C[q.who]:CREAM;let act=0;q.w.forEach((w,i)=>{if(w.s<=t+.03)act=i});const u=outc(P_(t,q.s,q.s+.12));c.save();c.translate(0,(q.sy||1235)-1235);c.save();c.translate(TW/2,1235);c.scale(.9+.1*u,.9+.1*u);c.translate(-TW/2,-1235);words(c,1235,q.w.map(w=>w.t),124,q.w.map((w,i)=>i==act?(q.who?'#FFFFFF':GOLD):col));c.restore();
  if(q.who){if(!q.face){const f=S.faceOf(q.who);c.save();c.fillStyle='#000';c.beginPath();c.arc(TW/2,1052,84,0,TAU);c.fill();c.beginPath();c.arc(TW/2,1052,78,0,TAU);c.clip();if(f)c.drawImage(f,TW/2-78,1052-78,156,156);c.restore();c.strokeStyle=col;c.lineWidth=8;c.beginPath();c.arc(TW/2,1052,78,0,TAU);c.stroke()}
   c.font='700 36px "Oswald"';c.letterSpacing='0px';c.textAlign='center';c.textBaseline='alphabetic';const w=c.measureText(q.who).width;c.fillStyle=col;c.beginPath();c.roundRect(TW/2-w/2-17,1112,w+34,48,8);c.fill();c.fillStyle='#0C0814';c.fillText(q.who,TW/2,1149)}c.restore()}
 if(t>=P.card){const k=t-P.card,e=P.end_[ver],u=outc(P_(k,.12,.4)),b=back(P_(k,.45,.8));c.save();c.globalAlpha=u;words(c,770+20*(1-u),[e[0]],e[0].length>8?210:270,[GOLD],24);words(c,955+20*(1-u),[e[1]],120,[CREAM],18);c.restore();if(b>0){c.save();c.translate(TW/2,1130);c.scale(b,b);fnt(c,92);c.textAlign='center';c.textBaseline='middle';const w=c.measureText(e[2]).width;c.fillStyle=INK;c.beginPath();c.roundRect(-w/2-52,-76,w+104,152,26);c.fill();c.fillStyle='#EE3B32';c.beginPath();c.roundRect(-w/2-42,-66,w+84,132,20);c.fill();c.fillStyle='#FFFFFF';c.fillText(e[2],0,5);c.restore()}}};
const P_=(t,a,b)=>clamp((t-a)/(b-a));
// the wide scene, seen through the tall window. cx: its middle 0..1, z: 1 = full height, under 1 shows more, up: how much of the extra height is above
export const part=(c,id,l,d,{cx=.5,z=1,up=.4}={})=>{const h=804/z,w=h*TW/TH,x0=clamp(cx*1920-w/2,0,1920-w),y0=-(h-804)*up,k=TW/w,[r,L,D_]=S.raw(id,l,d);c.save();V={z,k};c.setTransform(k,0,0,k,-x0*k,-y0*k);r.f(c,L,D_);V=null;c.setTransform(1,0,0,1,0,0);c.restore();c.globalAlpha=1;c.globalCompositeOperation='source-over';c.filter='none'};
// one picture of part P at second t. ver: yt or ig (only the last card is different)
export const frame=(P,t,ver='yt')=>{const c=K,s=P.shots.find(x=>x.p0<=t&&t<x.p1)||P.shots[P.shots.length-1],u=(t-s.p0)/(s.p1-s.p0),ft=s.span?lerp(s.f0,s.f1,clamp(u)):min(s.f0+t-s.p0,s.f1),q=S.span(s.q),l=clamp(ft-q.t0,0,q.t1-q.t0-.001),d=q.t1-q.t0;
 V=null;c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';c.filter='none';c.fillStyle='#000';FR.call(c,0,0,TW,TH);c.save();
 if(own[s.q])own[s.q](c,l,d,{t,u,s});else{const j=s.jump&&u>=s.jump[0];part(c,s.q,l,d,{cx:j?key(s.jump[1],(u-s.jump[0])/(1-s.jump[0])):key(s.cx,s.jump?u/s.jump[0]:u),z:j&&s.jump[2]||key(s.z,u),up:Array.isArray(s.up)?key(s.up,u):s.up})}
 c.restore();V=null;c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';c.filter='none';c.save();c.translate(0,0);S.grainOn(c,ft);c.translate(0,804);S.grainOn(c,ft+.3);c.translate(0,804);S.grainOn(c,ft+.6);c.restore();
 for(const[y,up]of[[s.dim,0],[s.dimt,1]])if(y){const g=c.createLinearGradient(0,y,0,up?y-190:y+190);g.addColorStop(0,'rgba(8,5,14,0)');g.addColorStop(1,'rgba(8,5,14,1)');c.fillStyle=g;up?FR.call(c,0,0,TW,y+1):FR.call(c,0,y,TW,TH-y)}   // "dim": where the wide drawing ends at the bottom ("dimt": at the top)
 if(t>=P.card){c.fillStyle=`rgba(4,6,20,${.8*P_(t,P.card,P.card+.25)})`;FR.call(c,0,0,TW,TH)}over(c,P,t,ver)};
// all frames of the job, one file: part 1, its last card for YouTube, its last card for Instagram, the follow button for Instagram if there is one, part 2 …
export const list=(Ps,fps=24)=>{const L=[],cut=new Set;for(const P of Ps){const c=round(P.card*fps),e=round(P.end*fps);const add=(a,b,v)=>{cut.add(L.length);for(let i=a;i<b;i++)L.push([P,i/fps+1e-4,v])};add(0,c,'yt');add(c,e,'yt');add(c,e,'ig');if(P.cue){const o=L.length-(c+2*(e-c)),a=round(P.cue[0]*fps),b=round(P.cue[1]*fps);cut.add(o+a);cut.add(o+b)}for(const s of P.shots){const f=round(s.p0*fps);if(f<c)cut.add(L.length-(c+2*(e-c))+f)}if(P.cue)add(round(P.cue[0]*fps),round(P.cue[1]*fps),'ig')}return{L,cut}};
