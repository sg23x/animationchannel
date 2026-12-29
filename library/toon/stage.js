// The stage of the cartoon look: shots, camera, who stands where, subtitles, counter, closing frame. Everything that stands or moves goes through S.person / S.prop / S.solid, so that guard.js can check every frame.
import*as B from'./base.js';import*as Pp from'./people.js';import{death,measureD,strideD}from'./death.js';
const{INK,LW,sp,poly,rr,ov,ink,line,text,put,dark,light,vgrad}=B,{CAST,person,baby,measure,stride}=Pp;
export*from'./base.js';export*from'./people.js';
// ---- what the guard sees
export const W={on:0,people:[],props:[],solids:[],cam:null,place:null,notes:[],floor:null,sh:[0,0],cw:null,marks:[],does:[],still:null};
const reset=()=>Object.assign(W,{people:[],props:[],solids:[],cam:null,place:null,notes:[],floor:null,sh:[0,0],cw:null,marks:[],does:[],still:null});
const NO=()=>{},blind=()=>{const s={canvas:{width:1920,height:1080}};return new Proxy(s,{get:(o,k)=>k in o?o[k]:k=='measureText'?t=>({width:String(t).length*30}):/^create/.test(String(k))?()=>({addColorStop:NO}):k=='getTransform'?()=>new DOMMatrix:NO,set:(o,k,v)=>(o[k]=v,true)})};
export const VIEW={tall:0,cx:null,z:1,up:0};   // tall picture: where the tall window looks (short.py writes it)
export class Stage{
 constructor(c,l,d,id){Object.assign(this,{c,l,d,id,items:[],ov:[],hd:[],cm:[960,540,1],sh:[0,0],size:1.32,floor:[640,1010],n:0,back:[],cw:null,marks:[],last:{}})}
 // camera from a to b: [x,y,zoom] of the middle of the picture
 cam(a,b,o={}){const k=b?(o.ease==='lin'?P(this.l,o.t0||0,o.t1??this.d):ss(P(this.l,o.t0||0,o.t1??this.d))):0;this.cm=b?a.map((v,i)=>i==2?Math.exp(lerp(Math.log(v),Math.log(b[2]),k)):lerp(v,b[i],k)):a;return this}
 // THE CAMERA OF A NEW PICTURE (30 December 2026) says what it is for. Old pictures keep S.cam.
 // lock: stands still from the first to the last frame; the guard stops when it moves after all, also through a shake
 lock(x,y,z,why=''){this.cam([x,y,z]);this.cw={kind:'lock',why};return this}
 // move: a camera with a reason, from a to b between t0 and t1, before and after it stands. why = one phrase
 move(a,b,why,o={}){this.cam(a,b,o);this.cw={kind:'move',why:why||''};if(!why)this.note('ERR S.move without a reason: S.move(a,b,"why",{t0,t1}). No reason? Then S.lock');return this}
 // reveal: stands on a, opens to b at second t in T seconds and stands there, so that the thing can be read
 reveal(a,b,t,T=.45,why=''){this.cam(a,b,{t0:t,t1:t+T});this.cw={kind:'reveal',why};this.marks.push(t,t+T);return this}
 // a shake that dies away
 shake(t0,amp=16,k=6){if(this.l>=t0){const e=amp*Math.exp(-(this.l-t0)*k);if(e>.4)this.sh=[this.sh[0]+e*sin((this.l-t0)*71),this.sh[1]+e*cos((this.l-t0)*83)]}return this}
 k(y){return this.depth?this.depth(y):1}
 bg(f){this.back.push(f)}
 item(y,f){this.items.push({y,n:this.n++,f})}
 // a thing that stands there all the time: x0..x1 on the floor line y, dep = how deep, h = height. top: things and people may stand on it
 solid(id,x0,x1,y,h,f,o={}){W.on&&W.solids.push({id,x0,x1,y,h,dep:o.dep??26,soft:o.soft});if(f)this.item(o.zy??y,f);return this}
 // o: everything person() knows, and: eye [x,y] = a place in the world he looks at (from where his head really is), grip = things in his hand, r/l_: ACT.at(x,y) = a place in the world, and: s (size), up (height above the floor in px, only while hopping or standing on something), on: id of the solid he stands on, ok:'why' the guard shall not check
 person(id,x,y,o={}){const cs={...(CAST[o.as||id]||CAST.you),...o},s=(o.s||1)*this.size*this.k(y),up=o.up||0;let H=null;const seat=o.pose=='sit'?(o.seat?o.seat/s:null):null;if(seat)cs.seat=seat;
  const sf=s*(o.flipX?-1:1),cr=cos(o.rot||0),sr=sin(o.rot||0),out=([a,b])=>[x+cr*a*sf-sr*b*s,y-up+sr*a*sf+cr*b*s],into=(a,b)=>{const u=a-x,v=b-y+up;return[(cr*u+sr*v)/sf,(-sr*u+cr*v)/s]},touch=[];
  const dth=cs.fig=='death',m=dth?measureD:measure(cs),rec=W.on?{id,x,y,s,up,pose:o.pose||'stand',ph:o.ph||0,t:o.t||0,back:!!o.back,seat:o.seat,on:o.on,ok:o.ok,st:(dth?strideD:stride(cs))*s,w:m.W*s,lean:o.lean||0,dip:o.dip||0,look:o.look,pitch:o.pitch||0,mood:o.mood,touch,H:m.H*s,baby:!!o.baby,ride:o.ride}:null;
  if(!dth&&!o.baby){if(o.eye){const b=Pp.bodyOf(cs,m),h=out(b.map([0,-b.B.hy])),a=o.eye[0]-h[0],e=o.eye[1]-h[1],n=max(1,hypot(a,e)),k=min(1,n/240);cs.look=[a/n*k*(o.flipX?-1:1),e/n*k];if(rec){rec.look=cs.look;rec.eye=o.eye}}
   const BO=Pp.bodyOf(cs,m),fix=(g,sd,on)=>{if(!g||typeof g=='string'||Array.isArray(g))return g;if(g.w){if(on)touch.push({sd,to:g.to,w:g.w});const q=BO.inv(into(...g.w)),a=(g.ang??(g.kind=='grip'?sd>0?-.3:3.44:sd>0?-1.2:-1.94))-(o.rot||0);return[q[0],q[1],(o.flipX?Math.PI-a:a)-BO.lean,g.kind||'fist',...(g.el!=null?[g.el]:[])]}return g.k!=null?{...g,a:fix(g.a,sd,0),b:fix(g.b,sd,0)}:g};
   for(const k of['r','l_'])if(cs[k]&&typeof cs[k]=='object')cs[k]=fix(cs[k],k=='r'?1:-1,1);this.last[id]={cs,out,x,y,s};
   // grip: things in a hand. They sit exactly on the hand that is drawn, whatever the body does, upright unless rot says something else; f draws in pixels of the world. sq 0..1 = how much it is squeezed (for acts.py)
   if(o.grip){cs.held=[...(cs.held||[])];for(const u of [].concat(o.grip)){const sd=u.h=='l'?-1:1,[hx,hy]=out(Pp.handAt(cs,this.l,sd));cs.held.push({h:u.h,front:u.front,f:(c,l)=>{c.rotate(-BO.lean);c.scale(1/s*(o.flipX?-1:1),1/s);c.rotate(-(o.rot||0));c.translate(u.dx||0,u.dy||0);if(u.rot)c.rotate(u.rot);u.f(c,l)}});if(W.on)W.props.push({id:u.id,x:hx+(u.dx||0),y:y+1,z:y+1-hy-(u.dy||0),mv:'held',by:id,sq:u.sq,rot:u.rot||0,r:u.r,grip:1})}}}
  this.item(o.zy??y,c=>{if(!o.noSh&&!this.noSh){c.fillStyle='rgba(27,25,80,.17)';c.fill(ov(x,y+4,m.W*s*(.86-min(.4,up/700)),15*s))}c.save();c.translate(x,y-up);if(o.rot)c.rotate(o.rot);c.scale(s*(o.flipX?-1:1),s);if(o.baby)baby(c,cs,this.l);else H=(dth?death:person)(c,cs,this.l);c.restore();if(rec&&H){const mp=dth?q=>q:H.map,z=q=>q&&out(mp(q));rec.h={r:z(H.H2.r),l:z(H.H2.l),er:z(H.H2.er),el:z(H.H2.el)};if(H.B&&H.B.hy){rec.hd=[...z([0,-H.B.hy]),H.B.R*s];rec.hip=z([0,-H.B.hip])}if(H.F)rec.f={r:out(H.F.r),l:out(H.F.l)}}});
  if(rec)W.people.push(rec);return{x,y,s,m}}
 // a thing that can move. z: height above the floor. o.mv: held (by: who) | falls | flies | rolls | slides (by: who pushes) | hangs; on: id of what it lies on; pop:'why' it may come or go in the middle of a shot
 prop(id,x,y,z,f,o={}){if(W.on)W.props.push({id,x,y,z,mv:o.mv,by:o.by,on:o.on,pop:o.pop,ok:o.ok,sq:o.sq,rot:o.rot||0,r:o.r});this.item(o.zy??y+.5,c=>{c.save();c.translate(x,y-z);if(o.rot)c.rotate(o.rot);const s=o.s||1;c.scale(s,s);f(c,this.l);c.restore()});return this}
 // where a hand of somebody who already stands there is, in the world: S.hand('you','r')
 hand(id,h='r'){const q=this.last[id];return q?q.out(Pp.handAt(q.cs,this.l,h=='l'?-1:1)):null}
 head(id){const q=this.last[id];if(!q)return null;const b=Pp.bodyOf(q.cs);return[...q.out(b.map([0,-b.B.hy])),b.B.R*q.s]}
 // what this picture promises, for the review (acts.py): S.does('bend',{who:'you'}) · S.still('why nobody moves here')
 does(v,o={}){W.on&&W.does.push({v,...o})}
 still(why){W.on&&(W.still=why)}
 over(f){this.ov.push(f)}            // on top of everything, in the world
 hud(f){this.hd.push(f)}             // on the screen, not moved by the camera
 note(s){W.on&&W.notes.push(s)}
 // a name in big letters beside somebody who is new
 name(t,x,y,t0=.15,col='#FFD93B'){const u=back(P(this.l,t0,t0+.3)),o=1-P(this.l,this.d-.15,this.d);if(u>0)this.ov.push(c=>{c.globalAlpha=o;put(c,x,y,-.05,u,c=>text(c,t,0,0,92,col,{f:'Lucky',edge:20}));c.globalAlpha=1})}
 // LOOK.frame: this picture is drawn closer (frame.py)
 closer(){const F=LOOK.frame&&LOOK.frame[this.id];if(F&&F[0]!=1&&!VIEW.tall&&!this.near1){const[x,y,z]=this.cm;this.near1=1;this.cm=[F[1]+(x-F[1])/F[0]+(F[3]||0),F[2]+(y-F[2])/F[0]+(F[4]||0),z*F[0]]}}
 flush(){this.closer();const{c}=this,[x,y,z]=this.cm;if(W.on){W.cam=[x,y,z];W.sh=this.sh;W.cw=this.cw;W.marks=this.marks;W.floor=this.floor;W.place=this.place}
  c.save();if(VIEW.tall){const k=1.34*(VIEW.z||1)*max(1,z**.72),cx=VIEW.cx!=null?VIEW.cx:x;c.translate(540+this.sh[0],880+this.sh[1]);c.scale(k,k);c.translate(-cx,-(y+(VIEW.up||0)))}else{c.translate(960+this.sh[0],540+this.sh[1]);c.scale(z,z);c.translate(-x,-y)}
  for(const f of this.back)f(c);this.items.sort((a,b)=>a.y-b.y||a.n-b.n);for(const i of this.items){c.save();i.f(c);c.restore()}for(const f of this.ov){c.save();f(c);c.restore()}c.restore();for(const f of this.hd){c.save();f(c);c.restore()}}
}
// the new look with light and depth (lit/): lit/light.js puts its own stage here. subs 0 = no words burned into the long film (owner, 28 December 2026)
// frame = {shot:[zoom,x,y,dx,dy]}: a picture drawn closer (frame.py)
export const LOOK={cls:null,subs:1,frame:null};
// ---- walking: from point to point, never sliding. Gives x, y, pose, ph, t for S.person(id, w.x, w.y, {...w.p, …})
export const walk=(S,o,pts,{t0=0,speed,run,s}={})=>{const cs={...(CAST[o.as||o.id]||CAST.you),...o,pose:run?'run':'walk'},sz=(s||o.s||1)*S.size,v=speed||(run?760:330),L=[];let D=0;for(let i=1;i<pts.length;i++){const q=hypot(pts[i][0]-pts[i-1][0],(pts[i][1]-pts[i-1][1])*1.6);L.push(q);D+=q}const g=clamp((S.l-t0)*v,0,D);let r=g,i=0;while(i<L.length-1&&r>L[i]){r-=L[i];i++}const a=pts[i],b=pts[i+1],k=L[i]?r/L[i]:0,x=lerp(a[0],b[0],k),y=lerp(a[1],b[1],k),go=S.l>=t0&&g<D,dx=b[0]-a[0],side=abs(dx)>abs(b[1]-a[1])*1.1,st=(cs.fig=='death'?strideD:stride(cs))*sz*S.k(y);
 return{x,y,go,done:g>=D,at:D/v+t0,p:go?{pose:run?'run':'walk',ph:g/(4*st)+(o.ph0||0),t:side?sign(dx)*.8:0,back:!side&&b[1]<a[1]}:{t:side?sign(dx)*(o.end??.5):0,back:!side&&b[1]<a[1]&&!(g>=D)}}};
// up and down like a ball: height at second l for a hop that starts at t0, takes T seconds and goes h high
export const hop=(l,t0,T,h)=>{const u=(l-t0)/T;return u>0&&u<1?4*h*u*(1-u):0};
// a thing thrown from a to b (x,z): gives [x,z] with an arc
export const arc=(l,t0,T,a,b,h=160)=>{const u=clamp((l-t0)/T);return[lerp(a[0],b[0],u),lerp(a[1],b[1],u)+4*h*u*(1-u)]};
// ---- shots
const R={};let TL=[],CN='';export const shot=(id,f,o={})=>{for(const i of[].concat(id))R[i]={f,o}};
export const setTL=x=>{TL=x},total=()=>TL.length?TL.at(-1).t1:0,span=id=>TL.find(q=>q.id==id),has=()=>Object.keys(R),setName=x=>{CN=x},lines=()=>TL;
// the second (from the start of the shot) in which a word is spoken. n: which one if it comes twice
export const said=(S,w,n=0)=>{const q=span(S.id),k=s=>s.toLowerCase().replace(/[^a-z0-9]/g,'');if(!q)return 0;const m=(q.words||[]).filter(x=>k(x.t)==k(w));return m.length?m[min(n,m.length-1)].s-q.t0:(W.on&&W.notes.push('ERR word not in this shot: '+w),0)};
// does the narrator speak right now: 0..1, for moving mouths
// Only words inside quotation marks move a mouth: the narrator has none. Gives {o: how far open 0..1, w: how wide, r: how round, k: M closed | F teeth on the lip | S teeth | L | K | A | E | O}, out of q.say (cut.py): the loudness of the real voice and the letters of the words
const VS={A:[1,.82,0],E:[.55,1.06,0],O:[.76,.5,1],M:[0,.62,0],F:[.14,.74,0],L:[.42,.78,0],S:[.2,.9,0],K:[.42,.76,0],'-':[0,.66,0]};
export const voice=S=>{const q=span(S.id),t=(q?.t0||0)+S.l,g=(q?.say||[]).find(g=>t>g.s-.2&&t<g.s+g.v.length/60+.25);if(!g)return 0;const n=g.v.length,i=(t-g.s)*60+1.5,at=j=>clamp(Math.round(j),0,n-1),lv=j=>j<-.5||j>n?0:+g.v[at(j)]/9;let a=0,e=n;while(a<n-1&&g.m[a]=='-')a++;while(e>a+1&&g.m[e-1]=='-')e--;if(i<a-4)return i>a-10?{back:(a-4-i)/6}:0;if(i>e+5)return i<e+14?{back:(i-e-5)/9}:0;
 const Q=[[-3,.1],[-1.5,.22],[0,.36],[1.5,.22],[3,.1]],m=x=>Q.reduce((p,[d,w])=>p+w*(VS[g.m[at(i+d)]]||VS['-'])[x],0),l=(lv(i-1.5)+lv(i)*1.6+lv(i+1.5))/3.6;return{o:clamp(m(0)*(.22+.88*l)*clamp((i-a+4)/4)*clamp((e+5-i)/5)),w:m(1),r:m(2),k:g.m[at(i)]}};
// somebody talks in the picture, but we do not hear him (the narrator tells it): a calm mouth of its own
export const babble=(S,o=.7)=>{const t=S.l*5.2,K=['L','A','S','O','M','E','K','A','L','O','M','E'],i=floor(t),f=ss(t-i),a=K[i%12],b=K[(i+1)%12],A=VS[a],B=VS[b];return{o:lerp(A[0],B[0],f)*o,w:lerp(A[1],B[1],f),r:lerp(A[2],B[2],f),k:f<.5?a:b}};
// a picture that is not drawn yet: a plain card with the sentence of shots.md. Only for the rough film (film.py … cards=1), every other film stops
const card=(c,q)=>{const X=VIEW.tall?1080:1920,Y=VIEW.tall?1920:1080,m=X-320;c.save();c.setTransform(1,0,0,1,0,0);c.fillStyle='#343A78';c.fillRect(0,0,X,Y);c.font='800 62px "Baloo"';const L=[''];for(const w of(q.see||'picture '+q.id).split(' ')){if(L.at(-1)&&c.measureText(L.at(-1)+' '+w).width>m)L.push('');L[L.length-1]+=(L.at(-1)?' ':'')+w}text(c,'PICTURE '+q.id+', NOT DRAWN YET',X/2,Y/2-90-L.length*42,38,'#FFD93B',{edge:0,w:800});L.forEach((l,i)=>text(c,l,X/2,Y/2+(i-(L.length-1)/2)*84,62,'#fff',{edge:0,w:800}));c.restore()};
export const drawShot=(c,q,l)=>{const S=new(LOOK.cls||Stage)(c,l,q.t1-q.t0,q.id),r=R[q.id];if(!r){card(c,q);return S}r.f(S,l,q.t1-q.t0);S.flush();return S};
const counter=(c,q,t)=>{if(!q.count)return;const n=q.count[0],a=q.count[1]??0,u=back(P(t,a,a+.3)),s=VIEW.tall?1.25:1,x=VIEW.tall?540:0;c.save();c.font='800 50px "Baloo"';const w=c.measureText(n).width+70;c.translate(VIEW.tall?540-w*s/2:44,VIEW.tall?170:40);c.scale(s,s);c.translate(w/2,42);c.scale(u,u);c.translate(-w/2,-42);ink(c,rr(0,0,w,84,26),INK,{lw:0,sh:0});c.fillStyle='#FFD93B';c.beginPath();c.roundRect(7,7,w-14,70,20);c.fill();text(c,n,w/2,47,50,INK,{edge:0,w:800});c.restore()};
// subtitles: 3 to 7 words, the spoken one in yellow
export const subs=(c,q,t)=>{const g=(q.subs||[]).find((s,i,a)=>t>=s.s-.04&&t<(a[i+1]?a[i+1].s-.04:s.e));if(!g)return;const T=VIEW.tall,sz=T?104:66,f='800 '+sz+'px "Baloo"',mx=T?940:1560;c.save();c.font=f;c.textBaseline='middle';c.lineJoin='round';c.textAlign='left';const sp_=c.measureText(' ').width,L=[[]];let w=0;for(const x of g.w){const b=c.measureText(x.t).width;if(L.at(-1).length&&w+b>mx){L.push([]);w=0}L.at(-1).push([x,b]);w+=b+sp_}const u=outc(P(t,g.s-.04,g.s+.08)),y0=T?1395:988-(L.length-1)*38;L.forEach((r,i)=>{const tot=r.reduce((a,b)=>a+b[1],0)+sp_*(r.length-1);let x=(T?540:960)-tot/2;const y=y0+i*(T?116:76)+(1-u)*10;c.globalAlpha=u;c.strokeStyle='#12152E';c.lineWidth=T?26:18;for(const[a,b]of r){c.strokeText(a.t,x,y);x+=b+sp_}x=(T?540:960)-tot/2;for(const[a,b]of r){c.fillStyle=t>=a.s-.03&&t<a.e+.05?'#FFD93B':'#fff';c.fillText(a.t,x,y);x+=b+sp_}});c.restore()};
// the closing frame (all videos): the last picture stays, soft, and the words come
let LAST=null;export const clearLast=()=>{LAST=null};
export const closing=(c,q,l,pv,w=['SUBSCRIBE FOR MORE'])=>{const X=VIEW.tall?1080:1920,Y=VIEW.tall?1920:1080;if(!LAST){LAST=new OffscreenCanvas(X/4,Y/4);const g=LAST.getContext('2d'),k=new OffscreenCanvas(X,Y),h=k.getContext('2d');drawShot(h,pv,pv.t1-pv.t0-.002);g.filter='blur(5px)';g.drawImage(k,-8,-8,X/4+16,Y/4+16)}c.drawImage(LAST,0,0,X,Y);c.fillStyle=`rgba(27,31,59,${.55*P(l,0,.25)})`;c.fillRect(0,0,X,Y);const u=back(P(l,.12,.42)),v=back(P(l,.3,.6)),m=X/2,n=VIEW.tall?820:430;if(u>0)put(c,m,n,-.02,u,c=>Pp.SKIN.word?Pp.SKIN.word(c,CN,0,0,VIEW.tall?150:190):text(c,CN,0,0,VIEW.tall?118:120,'#fff',{f:'Lucky',edge:26}));if(v>0)put(c,m,n+(VIEW.tall?210:190),0,v,c=>{c.font='800 84px "Baloo"';const b=c.measureText(w[0]).width+120;ink(c,rr(-b/2,-74,b,148,44),'#E8463A',{hi:.15});text(c,w[0],0,6,84,'#fff',{edge:0,w:800})})};
export const frame=(c,t)=>{const X=VIEW.tall?1080:1920,Y=VIEW.tall?1920:1080,i=max(0,TL.findIndex(a=>t<a.t1)),q=TL[t>=total()?TL.length-1:i],l=clamp(t-q.t0,0,q.t1-q.t0-.0005);c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.fillStyle='#8FD3F4';c.fillRect(0,0,X,Y);if(q.id=='close'){closing(c,q,l,TL[TL.indexOf(q)-1]);return}drawShot(c,q,l);const o=R[q.id]?.o||{},d=q.t1-q.t0,f=max(o.fi?1-P(l,0,o.fi):0,o.fo?P(l,d-o.fo,d-.03):0);if(o.flash)c.globalAlpha=1;if(f>0){c.fillStyle=`rgba(18,21,46,${f})`;c.fillRect(0,0,X,Y)}counter(c,q,l);if(LOOK.subs||VIEW.tall)subs(c,q,t)};
// one frame as data, nothing is painted
export const look=(q,l)=>{reset();W.on=1;try{drawShot(blind(),q,l)}finally{W.on=0}return{people:W.people,props:W.props,solids:W.solids,cam:W.cam,sh:W.sh,cw:W.cw,marks:W.marks,does:W.does,still:W.still,place:W.place,floor:W.floor,notes:W.notes}};
export const missing=id=>!R[id];
