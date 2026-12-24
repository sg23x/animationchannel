// THE NEW LOOK (mix, 25 December 2026): flat shapes, no lines, dark light. Helpers. core.js must be loaded first (its functions are global).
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
