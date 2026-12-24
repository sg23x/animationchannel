// THE NEW LOOK (mix, 25 December 2026): flat shapes, no lines, dark light. Helpers. core.js must be loaded first (its functions are global).
// how much definition: 0 flat, 1 light and shade, 2 and detail, 3 and thin lines. Set once in a video's common.js: DEFN.lvl=2
export const DEFN={lvl:0};
export const D='#1A1014',W='#F7F1E0';
export const sh=(c,p,fill,{w=0,col=D,cl=true,sm=true}={})=>{(sm?pathS:pathP)(c,p,cl);if(fill){c.fillStyle=fill;c.fill()}if(w){c.lineWidth=w;c.strokeStyle=col;c.lineJoin=c.lineCap='round';c.stroke()}};
export const F=(c,p,col,sm=true)=>sh(c,p,col,{sm});
export const EL=(c,x,y,rx,ry,col,r=0)=>{c.fillStyle=col;c.beginPath();c.ellipse(x,y,max(0,rx),max(0,ry),r,0,TAU);c.fill()};
export const RR=(c,x,y,w,h,r,col)=>{c.fillStyle=col;c.beginPath();c.roundRect(x,y,w,h,r);c.fill()};
export const LN=(c,p,w,col,sm=false)=>sh(c,p,null,{w,col,cl:false,sm});
export const clipTo=(c,p,f,sm=true)=>{c.save();(sm?pathS:pathP)(c,p,true);c.clip();f();c.restore()};
export const clipR=(c,x,y,w,h,r,f)=>{c.save();c.beginPath();c.roundRect(x,y,w,h,r);c.clip();f();c.restore()};
export const brush=(c,p,w,col=D,a=.12,b=.05)=>{const q=samp(p,false,12),n=q.length,L=[],R=[];q.forEach((v,i)=>{const u=i/(n-1),d=q[min(n-1,i+1)],e=q[max(0,i-1)],x=d[0]-e[0],y=d[1]-e[1],l=hypot(x,y)||1,k=w/2*pow(sin(PI*clamp(.06+u*.9)),.7);L.push([v[0]-y/l*k,v[1]+x/l*k]);R.unshift([v[0]+y/l*k,v[1]-x/l*k])});pathP(c,L.concat(R));c.fillStyle=col;c.fill()};
// lighter (k above 1) or darker (below 1) tone of a color
export const tone=(h,k)=>{const n=parseInt(h.slice(1),16),f=v=>round(clamp(v*k,0,255));return'#'+((1<<24)+(f(n>>16)<<16)+(f(n>>8&255)<<8)+f(n&255)).toString(16).slice(1)};
export const mixc=(a,b,k)=>{const p=x=>[1,3,5].map(i=>parseInt(x.slice(i,i+2),16)),A=p(a),B=p(b);return'#'+A.map((v,i)=>round(lerp(v,B[i],k)).toString(16).padStart(2,'0')).join('')};
export const blink=(t,o=0)=>{const x=(t+o)%3.7;return x<.13?1-sin(x/.13*PI):1};
export const rain=(c,x,y,w,h,t,n,col='rgba(180,210,225,.4)',lw=5)=>{c.save();c.beginPath();c.rect(x,y,w,h);c.clip();c.strokeStyle=col;c.lineWidth=lw;c.lineCap='round';c.beginPath();for(let i=0;i<n;i++){const X=x+hsh(i,3)*(w+80),v=900+hsh(i,5)*500,Y=y+((hsh(i,7)*h+t*v)%(h+80))-60;c.moveTo(X,Y);c.lineTo(X-9,Y+38)}c.stroke();c.restore()};
export const glow=(c,x,y,r,col,a=1)=>{const g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,col);g.addColorStop(1,col.slice(0,7)+'00');c.save();c.globalAlpha=a;c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r);c.restore()};
// two-bone limb: shoulder, target, lengths, bend side. Gives the elbow or knee
export const ik=(a,b,l1,l2,side=1)=>{const x=b[0]-a[0],y=b[1]-a[1],d=clamp(hypot(x,y),1,l1+l2-1),k=(l1*l1-l2*l2+d*d)/(2*d),h=sqrt(max(0,l1*l1-k*k)),L=hypot(x,y)||1;return[a[0]+x/L*k-y/L*h*side,a[1]+y/L*k+x/L*h*side]};

// ---------- definition (owner, 25 December 2026: "we can add some more definition")
const RGBA=(h,a)=>{const n=parseInt(h.slice(1,7),16);return`rgba(${n>>16},${n>>8&255},${n&255},${a})`};export{RGBA};
// a soft shade or light from one point to another, painted over what is clipped now
export const fade=(c,x0,y0,x1,y1,col,a0,a1)=>{const g=c.createLinearGradient(x0,y0,x1,y1);g.addColorStop(0,RGBA(col,a0));g.addColorStop(1,RGBA(col,a1));c.fillStyle=g;c.fillRect(-3000,-3000,6000,6000)};
export const soft=(c,x,y,rx,ry,col,a)=>{c.save();c.translate(x,y);c.scale(rx,ry);const g=c.createRadialGradient(0,0,0,0,0,1);g.addColorStop(0,RGBA(col,a));g.addColorStop(.5,RGBA(col,a*.62));g.addColorStop(1,RGBA(col,0));c.fillStyle=g;c.fillRect(-1,-1,2,2);c.restore()};
// hairs, folds, wood: many fine strokes. f(i,u) gives the points of stroke i
export const hairs=(c,n,f,w,cols,a=.5)=>{c.save();c.globalAlpha*=a;for(let i=0;i<n;i++)brush(c,f(i,(i+.5)/n),w*(.7+.6*hsh(i,71)),cols[i%cols.length]);c.restore()};
// the whole picture: more depth inside every shape (big radius), crisper edges (small radius), thin dark lines at level 3
const CV=(w,h)=>{const k=document.createElement('canvas');k.width=w;k.height=h;return k.getContext('2d')};let A1,A2,A3,A4;
export const define=(c,lvl=DEFN.lvl)=>{if(!lvl||!c.canvas||!c.getTransform)return;const m=c.getTransform(),W0=1920,H0=804,src=[c.canvas,m.e,m.f,W0*m.a,H0*m.d,0,0,W0,H0];A1=A1||CV(480,201);A2=A2||CV(W0,H0);const pass=(r,a,mode)=>{A1.filter='none';A1.globalCompositeOperation='copy';A1.filter=`invert(1) blur(${r/4}px)`;A1.drawImage(c.canvas,m.e,m.f,W0*m.a,H0*m.d,0,0,480,201);A2.globalCompositeOperation='copy';A2.globalAlpha=1;A2.filter='none';A2.drawImage(...src);A2.globalCompositeOperation='source-over';A2.globalAlpha=.5;A2.drawImage(A1.canvas,0,0,W0,H0);c.save();c.globalCompositeOperation=mode;c.globalAlpha=a;c.drawImage(A2.canvas,0,0);c.restore()};pass(64,.62,'overlay');pass(16,.42,'overlay');
 if(lvl>2){A3=A3||CV(W0,H0);A4=A4||CV(W0,H0);[[A3,1.5,0],[A4,0,1.5]].forEach(([k,x,y])=>{k.globalCompositeOperation='copy';k.filter='none';k.drawImage(...src);k.globalCompositeOperation='difference';k.drawImage(c.canvas,m.e,m.f,W0*m.a,H0*m.d,x,y,W0,H0)});A3.globalCompositeOperation='lighten';A3.drawImage(A4.canvas,0,0);c.save();c.globalCompositeOperation='multiply';c.globalAlpha=.8;c.filter='grayscale(1) brightness(4.2) invert(1) contrast(1.25)';c.drawImage(A3.canvas,-.7,-.7);c.restore()}};
