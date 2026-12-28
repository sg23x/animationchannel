// THE NEW LOOK (28 December 2026): the same figures, but standing in a place with depth, light and shadow.
// Lit = the stage of ../stage.js with: a place painted once as a big picture (set), soft when the camera is close, every figure with a shade side, a warm edge and a shadow on the floor, things close to the camera (near), light in the air, a last tint over everything.
// The guard sees the same data as before: people, things, solids, camera.
import{Stage,W,LOOK,VIEW}from'../stage.js';import*as B from'../base.js';
const{ov,poly,sp}=B,oc=(w,h)=>new OffscreenCanvas(w,h);
// what the place paints: world x -260..2180, y -320..1680 (the tall window of the Reel and the teaser needs more above and below)
export const WX=-260,WY=-320,WW=2440,WH=2000,RES=1.5;
const SETS=new Map;
const setOf=(key,paint)=>{let s=SETS.get(key);if(s){SETS.delete(key);SETS.set(key,s);return s}const a=oc(WW*RES,WH*RES),c=a.getContext('2d');c.setTransform(RES,0,0,RES,-WX*RES,-WY*RES);paint(c);const w=round(WW/3),h=round(WH/3),b=oc(w,h),d=b.getContext('2d');d.filter='blur(2.2px)';d.drawImage(a,0,0,w,h);const e=oc(w,h),f=e.getContext('2d');f.filter='blur(5px)';f.drawImage(a,0,0,w,h);s={a,b,e};SETS.set(key,s);if(SETS.size>5)SETS.delete(SETS.keys().next().value);return s};
// a second place, laid over the first one with k 0..1 (the snow melts, the water comes): take key and paint from S after setting it
export const layer=(c,key,paint,k)=>{if(W.on||k<=0)return;const s=setOf(key,paint);c.save();c.globalAlpha=min(1,k);c.imageSmoothingQuality='high';c.drawImage(s.a,WX,WY,WW,WH);c.restore()};
let VWP=1920,VHP=1080;   // the picture: 1920x1080, or 1080x1920 for the tall films
const POOL=[];const lay=i=>{while(POOL.length<=i){const k=oc(VWP,VHP);POOL.push([k,k.getContext('2d')])}return POOL[i]};
const T1=[],tmp=(i,w,h)=>{if(!T1[i]){const k=oc(w,h);T1[i]=[k,k.getContext('2d')]}return T1[i]};
// light of a place. dir: where the light comes from (screen), sh: how far a shadow falls (per unit of height: right, down), key: color of the light, dk: color of the shade
export const DAY={key:'#FFF2C4',rim:'#FFF8DA',dk:'#33207A',shade:.31,rimA:.5,warm:.15,dir:[-1,-.75],sh:[.78,.20],sa:.34,tint:[['#FFE2A0',.20],['#5A47B8',.13]],vig:.18,sat:'saturate(1.24) brightness(1.05) contrast(1.03)'};
export class Lit extends Stage{
 constructor(...a){super(...a);this.light=DAY;this.fgs=[];this.airs=[];this.noSh=1;this.soft=null}
 // the place: key = a name for exactly this picture, paint(c) in the world
 set(key,paint,light){this.key=key;this.paint=paint;if(light)this.light={...DAY,...light};return this}
 person(id,x,y,o={}){const r=super.person(id,x,y,o),it=this.items.at(-1);it.fig={x,y,up:o.up||0,s:r.s,H:r.m.H||470,big:(o.as||id)=='reaper'||o.fig=='death',ns:o.noSh,box:o.box};return r}
 // a thing with the same light as the figures: o.lit = [left, up, right, down] around its place
 prop(id,x,y,z,f,o={}){const r=super.prop(id,x,y,z,f,o);if(o.lit){const b=o.lit;this.items.at(-1).fig={box:[x-b[0],y-z-b[1],x+b[2],y-z+b[3]],ns:1}}return r}
 // any drawing that gets the same light as a figure (a big hand, a jar). box [x0,y0,x1,y1] in the world, foot [x,y] = it throws a shadow from there
 glow(y,box,f,o={}){this.item(y,f);const it=this.items.at(-1);it.fig={box,flat:o.flat,ns:!o.foot,x:o.foot?.[0],y:o.foot?.[1],up:0,s:1,H:300};return this}
 // things right in front of the camera, soft. key like set, k: how much more they move than the picture (parallax)
 near(key,paint,k=1.35){this.fgs.push({key,paint,k});return this}
 air(f){this.airs.push(f);return this}          // in the world, added as light
 flush(){this.closer();if(W.on)return super.flush();const{c}=this,L=this.light,[x0,y0,z0]=this.cm,tall=VIEW.tall,vw=VWP=tall?1080:1920,vh=VHP=tall?1920:1080,q4=[vw/4,vh/4],z=tall?1.34*(VIEW.z||1)*max(1,z0**.72):z0,ox=(tall?540:960)+this.sh[0],oy=(tall?880:540)+this.sh[1],x=tall?VIEW.cx??x0:x0,y=tall?y0+(VIEW.up||0):y0;
  const V=g=>g.setTransform(z,0,0,z,ox-x*z,oy-y*z),X=v=>(v-x)*z+ox,Y=v=>(v-y)*z+oy;
  c.save();V(c);
  if(this.paint){const s=setOf(this.key,this.paint),soft=this.soft??ss(P(z0,1.42,2.1));c.imageSmoothingQuality='high';c.drawImage(s.a,WX,WY,WW,WH);if(soft>0){const m=soft>.5?1:soft*2;c.globalAlpha=m;c.drawImage(s.b,WX,WY,WW,WH);if(soft>.5){c.globalAlpha=(soft-.5)*2;c.drawImage(s.e,WX,WY,WW,WH)}c.globalAlpha=1}}
  for(const f of this.back){c.save();f(c);c.restore()}
  this.items.sort((a,b)=>a.y-b.y||a.n-b.n);
  // 1. every figure on its own sheet, with light
  let n=0;const fg=this.items.filter(i=>i.fig);for(const i of fg){const f=i.fig;const S=f.s||1,b=f.box||(f.big?[f.x-430*S,f.y-f.up-830*S,f.x+430*S,f.y-f.up+40*S]:[f.x-300*S,f.y-f.up-f.H*1.5*S,f.x+300*S,f.y-f.up+40*S]);const q=[clamp(Math.floor(X(b[0])),0,vw),clamp(Math.floor(Y(b[1])),0,vh),clamp(Math.ceil(X(b[2])),0,vw),clamp(Math.ceil(Y(b[3])),0,vh)];q[2]-=q[0];q[3]-=q[1];f.q=q;if(q[2]<4||q[3]<4){f.off=1;c.save();c.globalAlpha=0;i.f(c);c.restore();continue}
   const[k,g]=lay(n++);f.k=k;g.setTransform(1,0,0,1,0,0);g.globalCompositeOperation='source-over';g.globalAlpha=1;g.clearRect(0,0,vw,vh);g.save();g.beginPath();g.rect(...q);g.clip();V(g);i.f(g);g.restore();lighten(g,k,q,L,z,f,q4,vw,vh)}
  // 2. their shadows on the floor
  for(const i of fg){const f=i.fig;if(f.off||f.ns)continue;const fx=X(f.x),fy=Y(f.y),[k4,g4]=tmp(0,...q4);g4.setTransform(1,0,0,1,0,0);g4.filter='none';g4.globalCompositeOperation='source-over';g4.clearRect(0,0,...q4);g4.drawImage(f.k,...f.q,f.q[0]/4,f.q[1]/4,f.q[2]/4,f.q[3]/4);g4.globalCompositeOperation='source-in';g4.fillStyle=L.dk;g4.fillRect(0,0,...q4);const[k5,g5]=tmp(1,...q4);g5.filter='none';g5.clearRect(0,0,...q4);g5.filter=`blur(${1+z*.55}px)`;g5.drawImage(k4,0,0);
   c.save();c.setTransform(1,0,0,1,0,0);const up=1-clamp(f.up/400)*.6;c.globalAlpha=L.sa*up;c.translate(fx+f.up*z*L.sh[0],fy+f.up*z*L.sh[1]);c.transform(1,0,-L.sh[0],-L.sh[1],0,0);c.translate(-fx,-(fy-f.up*z));c.drawImage(k5,0,0,vw,vh);c.restore();
   c.save();const r=f.s*(f.big?96:74);const gr=c.createRadialGradient(0,0,2,0,0,1);gr.addColorStop(0,`rgba(28,14,70,${.5*up})`);gr.addColorStop(.6,`rgba(28,14,70,${.26*up})`);gr.addColorStop(1,'rgba(28,14,70,0)');c.translate(f.x,f.y+2);c.scale(r*1.25,r*.3);c.fillStyle=gr;c.beginPath();c.arc(0,0,1,0,7);c.fill();c.restore()}
  // 3. everything from far to near
  for(const i of this.items){if(i.fig){if(!i.fig.off){c.save();c.setTransform(1,0,0,1,0,0);c.drawImage(i.fig.k,...i.fig.q,...i.fig.q);c.restore()}continue}c.save();i.f(c);c.restore()}
  c.globalCompositeOperation='screen';for(const f of this.airs){c.save();f(c,this.l);c.restore()}c.globalCompositeOperation='source-over';
  for(const f of this.ov){c.save();f(c);c.restore()}c.restore();
  // 4. in front of the camera (only in the wide picture)
  if(!tall)for(const f of this.fgs){const s=setOf(f.key,f.paint);c.save();c.setTransform(z*f.k,0,0,z*f.k,960+this.sh[0]*f.k-960*z*f.k-(x-960)*z*f.k*f.k,540+this.sh[1]*f.k-540*z*f.k-(y-540)*z*f.k*f.k);c.drawImage(s.e,WX,WY,WW,WH);c.restore()}
  // 5. a last tint: warm where the light comes from, violet on the other side, darker corners, stronger colors
  c.save();c.setTransform(1,0,0,1,0,0);if(L.tint){c.globalCompositeOperation='soft-light';const g=c.createLinearGradient(L.dir[0]<0?0:vw,0,L.dir[0]<0?vw:0,vh);g.addColorStop(0,B8(L.tint[0]));g.addColorStop(1,B8(L.tint[1]));c.fillStyle=g;c.fillRect(0,0,vw,vh);c.globalCompositeOperation='source-over'}
  if(L.vig){const g=c.createRadialGradient(vw/2,vh*.46,560,vw/2,vh/2,1180);g.addColorStop(0,'rgba(20,10,60,0)');g.addColorStop(1,`rgba(20,10,60,${L.vig})`);c.fillStyle=g;c.fillRect(0,0,vw,vh)}if(L.sat){c.filter=L.sat;c.drawImage(c.canvas,0,0);c.filter='none'}c.restore();
  for(const f of this.hd){c.save();f(c);c.restore()}}
}
const hex=(h,a)=>`rgba(${parseInt(h.slice(1,3),16)},${parseInt(h.slice(3,5),16)},${parseInt(h.slice(5,7),16)},${a})`,B8=([h,a])=>hex(h,a);export{hex};
// the light on one figure: a soft shade side, a thin warm edge towards the light, darker towards the feet
const lighten=(g,k,q,L,z,f,q4,vw,vh)=>{const[qx,qy,qw,qh]=q,d=L.dir,D=26*z*(f.s||1)/1.32*(L.depth||1);g.save();g.setTransform(1,0,0,1,0,0);g.beginPath();g.rect(...q);g.clip();
 // shade: the outline minus the outline moved towards the light, small and blurred
 const[a,A]=tmp(2,...q4),[b,Bb]=tmp(3,...q4);A.filter='none';A.globalCompositeOperation='source-over';A.clearRect(0,0,...q4);A.drawImage(k,...q,qx/4,qy/4,qw/4,qh/4);A.globalCompositeOperation='source-in';A.fillStyle=L.dk;A.fillRect(0,0,...q4);A.globalCompositeOperation='destination-out';A.drawImage(k,...q,(qx+d[0]*D)/4,(qy+d[1]*D)/4,qw/4,qh/4);Bb.filter='none';Bb.clearRect(0,0,...q4);Bb.filter=`blur(${clamp(D/11,1,7)}px)`;Bb.drawImage(a,0,0);
 g.globalCompositeOperation='source-atop';g.globalAlpha=L.shade*1.5>1?1:L.shade*1.5;g.drawImage(b,0,0,vw,vh);g.globalAlpha=1;
 // a side of light, a side of shade
 if(!f.flat){const x0=d[0]<0?qx+qw*.25:qx+qw*.75,x1=d[0]<0?qx+qw*.78:qx+qw*.22,G=g.createLinearGradient(x0,qy,x1,qy+qh*.5);G.addColorStop(0,hex(L.key,L.warm));G.addColorStop(.45,hex(L.key,0));G.addColorStop(.55,hex(L.dk,0));G.addColorStop(1,hex(L.dk,L.shade*.45));g.fillStyle=G;g.fillRect(...q);
 const H=g.createLinearGradient(0,qy+qh*.45,0,qy+qh);H.addColorStop(0,hex(L.dk,0));H.addColorStop(1,hex(L.dk,L.shade*.38));g.fillStyle=H;g.fillRect(...q)}
 if(L.amb){g.fillStyle=hex(L.amb[0],L.amb[1]);g.fillRect(...q)}
 // the edge
 if(L.rimA){const[r,R]=tmp(4,vw,vh),e=4.6*Math.sqrt(z)*((f.s||1)/1.32)**.5*(L.rimW||1);R.globalCompositeOperation='source-over';R.clearRect(...q);R.drawImage(k,...q,...q);R.globalCompositeOperation='source-in';R.fillStyle=L.rim;R.save();R.beginPath();R.rect(...q);R.clip();R.fillRect(...q);R.globalCompositeOperation='destination-out';R.drawImage(k,...q,qx-d[0]*e,qy-d[1]*e,qw,qh);R.restore();g.globalAlpha=L.rimA;g.drawImage(r,...q,...q);g.globalAlpha=1}
 g.restore()};
// ---- light in the air
// a beam from a window: four corners at the window side and the floor side
const BM=new Map;
export const beam=(S,p,col='#FFE9A8',a=.2)=>S.air((c,l)=>{const key=col+a+p.join();let k=BM.get(key);if(!k){k=oc(WW/4,WH/4);const g=k.getContext('2d');g.setTransform(.25,0,0,.25,-WX/4,-WY/4);const x0=(p[0][0]+p[1][0])/2,y0=(p[0][1]+p[1][1])/2,x1=(p[2][0]+p[3][0])/2,y1=(p[2][1]+p[3][1])/2;g.filter='blur(9px)';for(let i=0;i<5;i++){const u=i/5+.02,v=(i+1)/5-.02-.06*hsh(i,7),m=(q,r,t)=>[lerp(q[0],r[0],t),lerp(q[1],r[1],t)],G=g.createLinearGradient(x0,y0,x1,y1);G.addColorStop(0,hex(col,a*(.6+.6*hsh(i,3))));G.addColorStop(.8,hex(col,a*.25));G.addColorStop(1,hex(col,0));g.fillStyle=G;g.fill(poly([m(p[0],p[1],u),m(p[0],p[1],v),m(p[3],p[2],v),m(p[3],p[2],u)]))}BM.set(key,k)}c.globalAlpha=.9+.1*sin(l*.8);c.imageSmoothingQuality='high';c.drawImage(k,WX,WY,WW,WH)});
// dust that shines in the light
export const motes=(S,x0,y0,x1,y1,n=34,col='#FFF3C8',v=1)=>S.air((c,l)=>{for(let i=0;i<n;i++){const u=(hsh(i,41)+l*.012*v*(1+hsh(i,42)))%1,w=(hsh(i,43)+l*.02*v*(hsh(i,44)-.3)+2)%1;c.globalAlpha=(.25+.6*hsh(i,45))*(.5+.5*sin(l*1.3+i*2.1))*min(1,6*u,6*(1-u));c.fillStyle=col;c.fill(ov(x0+(x1-x0)*w,y1+(y0-y1)*u,1.4+hsh(i,46)*3))}});
LOOK.cls=Lit;LOOK.subs=0;
