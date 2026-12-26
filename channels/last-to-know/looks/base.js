// Helpers for the three test looks. Uses ../library/core.js (el, pathS, pathP, samp, hsh, nz, at, lerp, clamp ...). Every picture is 1920x1080 and a function of t (seconds).
let BOIL=0;                                                  // changes 6 times a second in look 1: the hand-drawn line "breathes"
const jt=(p,a,s)=>a?p.map((q,i)=>[q[0]+(hsh(i+s*13.7,BOIL+1.3)-.5)*a,q[1]+(hsh(i+s*7.3,BOIL+9.1)-.5)*a]):p;
const box=(x,y,w,h,n=3)=>{const o=[],e=(a,b)=>{for(let i=0;i<n;i++)o.push([lerp(a[0],b[0],i/n),lerp(a[1],b[1],i/n)])};e([x,y],[x+w,y]);e([x+w,y],[x+w,y+h]);e([x+w,y+h],[x,y+h]);e([x,y+h],[x,y]);return o};
// one shape: fill and outline. sm: smooth curve or straight lines
const sh=(c,p,fill,{w=8,col='#14110F',cl=true,sm=true,j=0,s=1,a=1}={})=>{const q=jt(p,j,s);(sm?pathS:pathP)(c,q,cl);if(fill){c.save();c.globalAlpha*=a;c.fillStyle=fill;c.fill();c.restore()}if(w){c.lineWidth=w;c.strokeStyle=col;c.lineJoin=c.lineCap='round';c.stroke()}return q};
const ln=(c,p,o={})=>sh(c,p,null,{cl:false,...o});
const clipTo=(c,p,f,sm=true)=>{c.save();(sm?pathS:pathP)(c,p,true);c.clip();f();c.restore()};
// brush stroke, thin at both ends
const brush=(c,p,w,col='#000',a=.12,b=.05)=>{const q=samp(p,false,12),n=q.length,L=[],R=[];q.forEach((v,i)=>{const u=i/(n-1),d=q[min(n-1,i+1)],e=q[max(0,i-1)],x=d[0]-e[0],y=d[1]-e[1],l=hypot(x,y)||1,k=w/2*pow(sin(PI*clamp(.06+u*.9)),.7);L.push([v[0]-y/l*k,v[1]+x/l*k]);R.unshift([v[0]+y/l*k,v[1]-x/l*k])});pathP(c,L.concat(R));c.fillStyle=col;c.fill()};
const glow=(c,x,y,r,col,a)=>{const g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,col);g.addColorStop(1,col.slice(0,7)+'00');c.save();c.globalAlpha=a;c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r);c.restore()};
const HS=[[-20,-120],[30,-122],[56,-92],[64,0],[56,92],[30,122],[-20,120],[-32,86],[-4,70],[22,48],[26,0],[22,-48],[-4,-70],[-32,-86]];       // phone receiver, upright, open to the left
const curl=(a,b,n,r)=>{const o=[],m=n*8;for(let i=0;i<=m;i++){const u=i/m,x=lerp(a[0],b[0],u),y=lerp(a[1],b[1],u)+sin(u*PI)*60;o.push([x+cos(u*n*TAU)*r,y+sin(u*n*TAU)*r])}return o};
const blink=(t,o=0)=>{const x=(t+o)%3.1;return x<.13?1-sin(x/.13*PI):1};
const rain=(c,x,y,w,h,t,n,col,lw)=>{c.save();c.beginPath();c.rect(x,y,w,h);c.clip();c.strokeStyle=col;c.lineWidth=lw;c.lineCap='round';c.beginPath();for(let i=0;i<n;i++){const X=x+hsh(i,3)*(w+80),v=900+hsh(i,5)*500,Y=y+((hsh(i,7)*h+t*v)%(h+80))-60;c.moveTo(X,Y);c.lineTo(X-9,Y+38)}c.stroke();c.restore()};
const HIT=1.3,here=t=>t>=HIT,fl=t=>t<HIT?0:max(0,1-(t-HIT)/.28),seen=t=>ss(P(t,1.75,2)),fear=t=>ss(P(t,1.4,1.65));
