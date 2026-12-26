const W=1920,H=1080,TAU=Math.PI*2,{sin,cos,abs,min,max,PI,exp,floor,hypot,sqrt,atan2,pow,sign,round}=Math;
const clamp=(x,a=0,b=1)=>max(a,min(b,x)),P=(t,a,b)=>clamp((t-a)/(b-a)),ss=x=>{x=clamp(x);return x*x*(3-2*x)},lerp=(a,b,k)=>a+(b-a)*k,mix=(p,q,k)=>[lerp(p[0],q[0],k),lerp(p[1],q[1],k)];
const outc=x=>1-pow(1-clamp(x),3),inc=x=>pow(clamp(x),3),back=(x,s=1.7)=>{x=clamp(x)-1;return 1+(s+1)*x*x*x+s*x*x},elas=x=>{x=clamp(x);return x==0?0:x==1?1:pow(2,-9*x)*sin((x*9-.75)*TAU/3)+1},pulse=(t,a,d)=>{const x=(t-a)/d;return x>0&&x<1?sin(PI*x):0},decay=(t,a,k)=>t>a?exp(-(t-a)*k):0;
const bounce=x=>{x=clamp(x);const n=7.5625,d=2.75;return x<1/d?n*x*x:x<2/d?n*(x-=1.5/d)*x+.75:x<2.5/d?n*(x-=2.25/d)*x+.9375:n*(x-=2.625/d)*x+.984375};
function rng(s){s=(s*2654435761)>>>0||1;return()=>{s^=s<<13;s>>>=0;s^=s>>>17;s^=s<<5;s>>>=0;return s/4294967296}}
const hsh=(a,b=0)=>{const x=sin(a*127.1+b*311.7)*43758.5453;return x-floor(x)},nz=(x,y=0)=>{const i=floor(x),f=x-i,u=f*f*(3-2*f);return lerp(hsh(i,y),hsh(i+1,y),u)*2-1};
const pathP=(c,p,cl=true)=>{c.beginPath();p.forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]));if(cl)c.closePath()};
const pathS=(c,p,cl=true)=>{const n=p.length,g=i=>cl?p[(i+n*2)%n]:p[clamp(i,0,n-1)];c.beginPath();c.moveTo(p[0][0],p[0][1]);for(let i=0;i<(cl?n:n-1);i++){const a=g(i-1),b=g(i),d=g(i+1),e=g(i+2);c.bezierCurveTo(b[0]+(d[0]-a[0])/6,b[1]+(d[1]-a[1])/6,d[0]-(e[0]-b[0])/6,d[1]-(e[1]-b[1])/6,d[0],d[1])}if(cl)c.closePath()};
const samp=(p,cl=false,k=10)=>{const o=[],n=p.length,g=i=>cl?p[(i+n*2)%n]:p[clamp(i,0,n-1)];for(let i=0;i<(cl?n:n-1);i++){const a=g(i-1),b=g(i),d=g(i+1),e=g(i+2);for(let j=0;j<k;j++){const u=j/k,f=m=>.5*(2*b[m]+(d[m]-a[m])*u+(2*a[m]-5*b[m]+4*d[m]-e[m])*u*u+(3*b[m]-a[m]-3*d[m]+e[m])*u*u*u);o.push([f(0),f(1)])}}if(!cl)o.push(p[n-1]);return o};
const el=(x,y,rx,ry=rx,n=12,r=0)=>Array.from({length:n},(_,i)=>{const a=i/n*TAU,X=cos(a)*rx,Y=sin(a)*ry;return[x+X*cos(r)-Y*sin(r),y+X*sin(r)+Y*cos(r)]});
const xf=(p,{x=0,y=0,s=1,sx=s,sy=s,r=0})=>{const c=cos(r),n=sin(r);return p.map(([a,b])=>[x+a*sx*c-b*sy*n,y+a*sx*n+b*sy*c])};
const at=(c,x,y,r,s,f)=>{c.save();c.translate(x,y);if(r)c.rotate(r);if(Array.isArray(s))c.scale(s[0],s[1]);else if(s!==1)c.scale(s,s);f();c.restore()};
const cvs=(w,h,f)=>{const k=document.createElement('canvas');k.width=w;k.height=h;f(k.getContext('2d'),w,h);return k};
const D={};
