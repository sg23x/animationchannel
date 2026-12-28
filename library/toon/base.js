// The bright cartoon look of Last to Know (since ltk-008). Basics: thick ink outlines, flat color with one soft shade. Uses the short math helpers of ../core.js (clamp, P, ss, lerp, outc, back, hsh …)
export let INK='#1B1F3B',LW=7;export const T2=Math.PI*2;
// a look (frizzo.js) may set the ink once, before a film loads its kit
// tint 0..1: how much of the color of a thing is in its line (soft, more natural lines)
let HI=0,TINT=0;export const setInk=(col,lw,hi,tint)=>{INK=col;if(lw)LW=lw;if(hi!=null)HI=hi;TINT=tint||0};
export const inkOf=(fill,k=TINT)=>k&&typeof fill=='string'&&/^#([0-9a-f]{3}|[0-9a-f]{6})$/i.test(fill)?mixc(INK,fill,k):INK;
const M=(x,y)=>new DOMMatrix([1,0,0,1,x,y]);
// smooth closed (or open) shape through points
export const sp=(p,cl=true)=>{const q=new Path2D,n=p.length,g=i=>cl?p[(i+n*2)%n]:p[clamp(i,0,n-1)];q.moveTo(p[0][0],p[0][1]);for(let i=0;i<(cl?n:n-1);i++){const a=g(i-1),b=g(i),d=g(i+1),e=g(i+2);q.bezierCurveTo(b[0]+(d[0]-a[0])/6,b[1]+(d[1]-a[1])/6,d[0]-(e[0]-b[0])/6,d[1]-(e[1]-b[1])/6,d[0],d[1])}if(cl)q.closePath();return q};
export const poly=(p,cl=true)=>{const q=new Path2D;p.forEach((a,i)=>i?q.lineTo(a[0],a[1]):q.moveTo(a[0],a[1]));if(cl)q.closePath();return q};
export const rr=(x,y,w,h,r=12)=>{const q=new Path2D;q.roundRect(x,y,w,h,r);return q};
export const ov=(x,y,a,b=a,r=0)=>{const q=new Path2D;q.ellipse(x,y,Math.max(.1,a),Math.max(.1,b),r,0,T2);return q};
export const join=(...Q)=>{const q=new Path2D;Q.forEach(a=>q.addPath(a));return q};
// a shape: color, soft shade on the lower right, light on the upper left, ink around. o: lw (0 = none), sh, hi, d (how far the shade reaches), col of the line
export const ink=(c,q,fill,o={})=>{const lw=o.lw??LW,sh=o.sh??.14,hi=o.hi??(o.sh===0?0:HI),d=o.d??13;
 if(fill){c.fillStyle=fill;c.fill(q);if(sh||hi){c.save();c.clip(q);if(sh){const z=new Path2D;z.rect(-4e3,-4e3,9e3,9e3);z.addPath(q,M(-d,-d*.8));c.fillStyle=`rgba(27,25,80,${sh})`;c.fill(z,'evenodd')}if(hi){const z=new Path2D;z.rect(-4e3,-4e3,9e3,9e3);z.addPath(q,M(d*.6,d*.6));c.fillStyle=`rgba(255,255,255,${hi})`;c.fill(z,'evenodd')}c.restore()}}
 if(lw){c.strokeStyle=o.col||inkOf(fill);c.lineWidth=lw;c.lineJoin='round';c.lineCap='round';c.stroke(q)}};
export const line=(c,p,w=LW,col=INK,smooth=1)=>{c.strokeStyle=col;c.lineWidth=w;c.lineCap='round';c.lineJoin='round';c.stroke(smooth?sp(p,false):poly(p,false))};
// a tube (arm, leg, rope): ink outside, color inside
export const tube=(c,p,w,col,o={})=>{const q=sp(p,false),lw=o.lw??LW;c.lineCap=o.cap||'round';c.lineJoin='round';c.strokeStyle=inkOf(col);c.lineWidth=w+lw*2;c.stroke(q);c.strokeStyle=col;c.lineWidth=w;c.stroke(q);if(o.sh!==0){c.save();c.translate(w*.2,w*.1);c.strokeStyle='rgba(27,25,80,.12)';c.lineWidth=w*.45;c.stroke(q);c.restore()}};
export const text=(c,s,x,y,size,col='#fff',o={})=>{c.save();c.font=`${o.w||''} ${size}px "${o.f||'Baloo'}"`;c.textAlign=o.a||'center';c.textBaseline='middle';c.lineJoin='round';if(o.edge!==0){c.strokeStyle=o.ec||INK;c.lineWidth=o.edge??size*.2;c.strokeText(s,x,y)}c.fillStyle=col;c.fillText(s,x,y);c.restore()};
export const mixc=(a,b,k)=>{const h=s=>(s.length==4&&(s='#'+s[1]+s[1]+s[2]+s[2]+s[3]+s[3]),[1,3,5].map(i=>parseInt(s.slice(i,i+2),16))),A=h(a),B=h(b);return'#'+A.map((v,i)=>Math.round(v+(B[i]-v)*k).toString(16).padStart(2,'0')).join('')};
export const dark=(a,k=.2)=>mixc(a,'#1B1940',k),light=(a,k=.25)=>mixc(a,'#FFFFFF',k);
export const vgrad=(c,y0,y1,...cs)=>{const g=c.createLinearGradient(0,y0,0,y1);cs.forEach((a,i)=>g.addColorStop(i/(cs.length-1),a));return g};
export const put=(c,x,y,r,s,f)=>{c.save();c.translate(x,y);if(r)c.rotate(r);if(Array.isArray(s))c.scale(s[0],s[1]);else if(s!==1)c.scale(s,s);f(c);c.restore()};
