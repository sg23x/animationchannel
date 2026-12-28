// Depth for places. One vanishing point. Units: a grown-up is 470 high. x right, y up from the floor, z away from the camera. A figure on the floor line 950 stands at z 909 and has its normal size, S.depth makes it smaller further back.
import*as B from'../base.js';
const{INK,poly,sp,rr,ov,mixc,dark,light}=B;
export const HZ=430,CAM=394,F=1200;
export const depth=y=>(y-HZ)/520;                 // size of a figure on floor line y
export const geo=(c,o={})=>{const vx=o.vx??960,X=(x,z)=>vx+x*F/z,Y=(y,z)=>HZ+(CAM-y)*F/z,p=(x,y,z)=>[X(x,z),Y(y,z)],q=(...a)=>poly(a.map(v=>p(...v)));
 const zOf=y=>F*CAM/(y-HZ),xOf=(sx,z)=>(sx-vx)*z/F,lw=(z,k=6)=>max(1.4,k*900/z);
 const G={vx,X,Y,p,q,zOf,xOf,lw,c,
  // a flat piece: 4 corners in space, color or gradient, line k (0 = none)
  face:(a,fill,k=6,col)=>{const Q=q(...a);if(fill){c.fillStyle=fill;c.fill(Q)}if(k){c.strokeStyle=col||INK;c.lineJoin='round';c.lineWidth=lw((a[0][2]+a[2][2])/2,k);c.stroke(Q)}return Q},
  grad:(a,b,...cs)=>{const g=c.createLinearGradient(...p(...a),...p(...b));cs.forEach((v,i)=>g.addColorStop(i/(cs.length-1),v));return g},
  // a box. l: light comes from the left (1) or right (-1)
  box:(x0,x1,y0,y1,z0,z1,col,o={})=>{const l=o.l??1,k=o.k??6,line=o.line||mixc(INK,col,.12);
   if(y1<CAM&&o.top!==0)G.face([[x0,y1,z0],[x1,y1,z0],[x1,y1,z1],[x0,y1,z1]],G.grad([x0,y1,z0],[x1,y1,z0],light(col,l>0?.42:.24),light(col,l>0?.24:.42)),k,line);if(y0>CAM)G.face([[x0,y0,z0],[x1,y0,z0],[x1,y0,z1],[x0,y0,z1]],dark(col,.42),k,line);
   if(X(x0,z0)>X(x0,z1)+.5)G.face([[x0,y0,z0],[x0,y1,z0],[x0,y1,z1],[x0,y0,z1]],G.grad([x0,y1,z0],[x0,y0,z0],l>0?light(col,.22):dark(col,.26),l>0?light(col,.06):dark(col,.4)),k,line);if(X(x1,z0)<X(x1,z1)-.5)G.face([[x1,y0,z0],[x1,y1,z0],[x1,y1,z1],[x1,y0,z1]],G.grad([x1,y1,z0],[x1,y0,z0],l>0?dark(col,.24):light(col,.22),l>0?dark(col,.4):light(col,.06)),k,line);
   return G.face([[x0,y0,z0],[x1,y0,z0],[x1,y1,z0],[x0,y1,z0]],o.front||G.grad([x0,y1,z0],[x0,y0,z0],light(col,.06),dark(col,.14)),k,line)},
  // the shadow of a box on the floor: falls to the right and towards us
  shade:(x0,x1,z0,z1,h,o={})=>{const a=o.a??.26,dx=h*(o.dx??.55),dz=-h*(o.dz??.18);c.save();c.filter=`blur(${o.b??5}px)`;c.fillStyle=`rgba(44,24,104,${a})`;c.fill(q([x0,0,z0],[x0,0,z1],[x1,0,z1],[x1+dx,0,z1+dz],[x1+dx,0,z0+dz],[x0+dx,0,z0+dz]));c.restore()},
  // soft dark where two things meet, a=points of the line in the picture
  dirt:(pts,w,a=.3,col='44,24,104')=>{c.save();c.filter=`blur(${w*.45}px)`;c.strokeStyle=`rgba(${col},${a})`;c.lineWidth=w;c.lineCap='butt';c.lineJoin='round';c.stroke(poly(pts,false));c.restore()},
  // light that falls on the floor or on a wall through a window
  sun:(a,col='255,240,176',al=.55,b=4)=>{c.save();c.globalCompositeOperation='soft-light';c.filter=`blur(${b}px)`;c.fillStyle=`rgba(${col},${al})`;for(let i=0;i<2;i++)c.fill(q(...a));c.globalCompositeOperation='screen';c.fillStyle=`rgba(${col},${al*.3})`;c.fill(q(...a));c.restore()},
  // wooden floor: boards that run away from us, each one a little different
  boards:(W,z0,z1,col,w=92)=>{c.fillStyle=G.grad([0,0,z1],[0,0,z0],dark(col,.10),light(col,.05),dark(col,.10));c.fill(q([-W,0,z0],[W,0,z0],[W,0,z1],[-W,0,z1]));const n=Math.ceil(W/w);for(let i=-n;i<n;i++){let z=z0-hsh(i,5)*300;for(let j=0;z<z1;j++){const zz=z+280+hsh(i,j+9)*260,a=max(z0,z),b=min(z1,zz);if(b>a){const k=hsh(i,j+31);c.fillStyle=k>.5?`rgba(255,226,170,${(k-.5)*.34})`:`rgba(90,42,30,${(.5-k)*.32})`;c.fill(q([i*w,0,a],[(i+1)*w,0,a],[(i+1)*w,0,b],[i*w,0,b]));c.strokeStyle=hex(col);c.lineWidth=max(.8,2.4*900/b);c.beginPath();c.moveTo(...p(i*w,0,b));c.lineTo(...p((i+1)*w,0,b));c.stroke();for(let g=0;g<2;g++){const gx=(i+.25+g*.42+hsh(i*3+g,j)*.14)*w;c.strokeStyle='rgba(90,42,30,.13)';c.lineWidth=max(.6,1.8*900/a);c.beginPath();c.moveTo(...p(gx,0,a+18));c.lineTo(...p(gx+4,0,b-18));c.stroke()}}z=zz}c.strokeStyle=hex(col);c.lineWidth=3;c.beginPath();c.moveTo(...p(i*w,0,z0));c.lineTo(...p(i*w,0,z1));c.stroke()}},
  tiles:(W,z0,z1,A,Bc,w=170)=>{c.fillStyle=A;c.fill(q([-W,0,z0],[W,0,z0],[W,0,z1],[-W,0,z1]));const n=Math.ceil(W/w),m=Math.ceil((z1-z0)/w);for(let j=0;j<m;j++)for(let i=-n;i<n;i++){const a=z1-(j+1)*w,b=z1-j*w,k=hsh(i,j+3);c.fillStyle=(i+j)&1?Bc:A;const s=max(z0,a);c.fill(q([i*w,0,s],[(i+1)*w,0,s],[(i+1)*w,0,b],[i*w,0,b]));c.fillStyle=k>.5?`rgba(255,255,255,${(k-.5)*.28})`:`rgba(60,30,90,${(.5-k)*.14})`;c.fill(q([i*w,0,s],[(i+1)*w,0,s],[(i+1)*w,0,b],[i*w,0,b]))}c.fillStyle=G.grad([0,0,z1],[0,0,z0],'rgba(60,30,90,.12)','rgba(60,30,90,0)','rgba(60,30,90,.12)');c.fill(q([-W,0,z0],[W,0,z0],[W,0,z1],[-W,0,z1]))},
  // a rug, round (r) or long
  rug:(x,z,a,b,cols,o={})=>{const E=(k)=>{const P=[];for(let i=0;i<40;i++){const t=i/40*7*.8976;P.push(o.long?null:p(x+cos(i/40*6.2832)*a*k,1,z+sin(i/40*6.2832)*b*k))}return sp(P)},R=k=>q([x-a*k,1,z-b*k],[x+a*k,1,z-b*k],[x+a*k,1,z+b*k],[x-a*k,1,z+b*k]),H=o.long?R:E;c.save();c.filter='blur(5px)';c.fillStyle='rgba(44,24,104,.28)';c.translate(6,9);c.fill(H(1.01));c.restore();cols.forEach((col,i)=>{const k=1-i*(o.step||.17);const Q=H(k),A=p(x-a,0,z),Bq=p(x+a,0,z),g=c.createLinearGradient(A[0],0,Bq[0],0);g.addColorStop(0,light(col,.12));g.addColorStop(1,dark(col,.12));c.fillStyle=g;c.fill(Q);if(!i){c.strokeStyle=mixc(INK,col,.3);c.lineWidth=lw(z,4);c.stroke(Q)}})}
 };const hex=h=>B.dark(h,.34);return G};
// ---- a room: back wall, two side walls, ceiling, floor. W half width, D depth of the back wall, H height
export const room=(c,o)=>{const G=geo(c,o),{W=860,D=1500,H=780,wall='#CDEBE3',panel,ph=235}=o,Z=300,{p,q,face,grad}=G,L=o.left??light(wall,.10),R=o.right??dark(wall,.20),l=o.l??1;
 c.fillStyle=dark(wall,.4);c.fillRect(-400,-400,2800,2000);
 // ceiling
 c.fillStyle=grad([0,H,D],[0,H,Z*1.8],dark(o.ceil||'#FFF6E4',.16),light(o.ceil||'#FFF6E4',.2));c.fill(q([-W,H,Z],[W,H,Z],[W,H,D],[-W,H,D]));
 // walls
 c.fillStyle=grad([-W,0,D],[W,0,D],light(wall,.20),wall,dark(wall,.10));c.fill(q([-W,0,D],[W,0,D],[W,H,D],[-W,H,D]));
 const S=(s,col)=>{const g=c.createLinearGradient(p(s*W,0,D)[0],0,p(s*W,0,700)[0],0);g.addColorStop(0,dark(col,.10));g.addColorStop(1,light(col,.06));c.fillStyle=g;c.fill(q([s*W,0,Z],[s*W,H,Z],[s*W,H,D],[s*W,0,D]))};S(-1,l>0?R:L);S(1,l>0?L:R);
 // pattern of the wallpaper
 if(o.pat=='stripe'){c.fillStyle='rgba(255,255,255,.16)';for(let i=0;i<W/60;i++){const x=-W+i*120;c.fill(q([x,0,D],[x+60,0,D],[x+60,H,D],[x,H,D]))}for(const s of[-1,1])for(let z=D;z>Z+120;z-=120)c.fill(q([s*W,0,z],[s*W,0,z-60],[s*W,H,z-60],[s*W,H,z]))}
 if(o.pat=='dots'){c.fillStyle='rgba(255,255,255,.30)';for(let i=0;i<W/50;i++)for(let j=0;j<H/90;j++){const a=p(-W+50+i*100+(j&1)*50,j*90+40,D);c.fill(ov(a[0],a[1],7))}for(const s of[-1,1])for(let i=0;i<11;i++)for(let j=0;j<H/90;j++){const z=D-50-i*100+(j&1)*50;if(z<Z)continue;const a=p(s*W,j*90+40,z);c.fill(ov(a[0],a[1],4*900/z,8.4*900/z))}}
 // wooden panel below
 if(panel){const pc=(s)=>s==0?panel:s*l<0?dark(panel,.18):light(panel,.06);c.fillStyle=grad([0,ph,D],[0,0,D],light(panel,.08),dark(panel,.10));c.fill(q([-W,0,D],[W,0,D],[W,ph,D],[-W,ph,D]));for(const s of[-1,1]){c.fillStyle=pc(s);c.fill(q([s*W,0,Z],[s*W,ph,Z],[s*W,ph,D],[s*W,0,D]))}
  c.lineWidth=3;for(let x=-W+20;x<W-60;x+=172){const a=q([x+18,46,D],[x+154,46,D],[x+154,ph-34,D],[x+18,ph-34,D]);c.strokeStyle=dark(panel,.24);c.stroke(a);c.save();c.translate(1.5,2.5);c.strokeStyle=light(panel,.4);c.lineWidth=2;c.stroke(a);c.restore()}for(const s of[-1,1])for(let z=D-20;z>520;z-=172){c.strokeStyle=dark(pc(s),.2);c.lineWidth=3*900/z;c.stroke(q([s*W,46,z-18],[s*W,46,z-154],[s*W,ph-34,z-154],[s*W,ph-34,z-18]))}
  const R1=(y0,y1,col)=>{c.fillStyle=light(col,.2);c.fill(q([-W,y0,D-14],[W,y0,D-14],[W,y1,D-14],[-W,y1,D-14]));for(const s of[-1,1]){c.fillStyle=light(pc(s),.3);c.fill(q([s*(W-12),y0,Z],[s*(W-12),y1,Z],[s*(W-12),y1,D-14],[s*(W-12),y0,D-14]))}c.strokeStyle=dark(panel,.5);c.lineWidth=2.6;c.beginPath();for(const y of[y0,y1]){c.moveTo(...p(-(W-12),y,Z));c.lineTo(...p(-(W-12),y,D-14));c.lineTo(...p(W-12,y,D-14));c.lineTo(...p(W-12,y,Z))}c.stroke()};R1(ph,ph+20,panel)}
 // floor
 if(o.floor=='tile')G.tiles(W,Z,D,o.f1||'#F3E2C4',o.f2||'#E2C59B');else G.boards(W,Z,D,o.f1||'#D9A56B');
 // skirting board
 const sk=o.skirt||'#FFFDF6';for(const s of[-1,1]){c.fillStyle=s*l<0?dark(sk,.22):sk;c.fill(q([s*(W-10),0,Z],[s*(W-10),30,Z],[s*(W-10),30,D-12],[s*(W-10),0,D-12]))}c.fillStyle=dark(sk,.06);c.fill(q([-W,0,D-12],[W,0,D-12],[W,30,D-12],[-W,30,D-12]));c.strokeStyle=mixc(INK,wall,.35);c.lineWidth=2.6;c.beginPath();for(const y of[0,30]){c.moveTo(...p(-(W-10),y,Z));c.lineTo(...p(-(W-10),y,D-12));c.lineTo(...p(W-10,y,D-12));c.lineTo(...p(W-10,y,Z))}c.stroke();
 // cornice and corners
 if(o.corn!==0){c.fillStyle=dark(sk,.08);c.fill(q([-W,H-26,D-14],[W,H-26,D-14],[W,H,D-14],[-W,H,D-14]));for(const s of[-1,1]){c.fillStyle=s*l<0?dark(sk,.24):sk;c.fill(q([s*(W-12),H-26,Z],[s*(W-12),H,Z],[s*(W-12),H,D-14],[s*(W-12),H-26,D-14]))}}
 c.strokeStyle=mixc(INK,wall,.4);c.lineWidth=3.4;c.beginPath();for(const s of[-1,1]){c.moveTo(...p(s*W,34,D));c.lineTo(...p(s*W,H-26,D))}c.stroke();
 for(const s of[-1,1])G.dirt([p(s*W,0,D),p(s*W,H,D)],46,.22);G.dirt([p(-W,0,D),p(W,0,D)],40,.24);G.dirt([p(-W,H-26,D),p(W,H-26,D)],50,.16);for(const s of[-1,1])G.dirt([p(s*W,0,Z),p(s*W,0,D)],40,.22);
 return G};
