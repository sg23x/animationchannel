// channel art of Nine Doors Deep: nine door frames, one inside the other, a keyhole at the end. No fonts and no files needed.
const mix=(a,b,k)=>{const p=x=>[1,3,5].map(i=>parseInt(x.slice(i,i+2),16)),A=p(a),B=p(b);return'#'+A.map((v,i)=>Math.round(v+(B[i]-v)*k).toString(16).padStart(2,'0')).join('')};
const RAMP=k=>k<.55?mix('#1B0A12','#B3261F',k/.55):mix('#B3261F','#FFC14D',(k-.55)/.45);
// cx,cy centre of the first door, H its height, n doors, s how much smaller each one is, dx,dy where the way bends
const doors=(c,cx,cy,H,{n=9,s=.79,dx=0,dy=0,key=1}={})=>{let h=H,x=cx,y=cy;for(let i=0;i<n;i++){const w=h*.66,k=i/(n-1),f=RAMP(k),b=h*.052;
  c.fillStyle='rgba(0,0,0,.45)';c.fillRect(x-w/2-b*.9,y-h/2-b*.9,w+b*1.8,h+b*1.8);
  c.fillStyle=mix(f,'#FFE9C0',.30);c.fillRect(x-w/2-b*.35,y-h/2-b*.35,w+b*.35,h+b*.35);
  c.fillStyle=mix(f,'#000000',.45);c.fillRect(x-w/2,y-h/2,w+b*.35,h+b*.35);
  c.fillStyle=f;c.fillRect(x-w/2,y-h/2,w,h);
  if(i==n-1&&key){const r=h*.15;c.fillStyle='#FFE7A8';c.fillRect(x-w/2,y-h/2,w,h);c.fillStyle='#14070C';c.beginPath();c.arc(x,y-r*.75,r,0,7);c.fill();c.beginPath();c.moveTo(x-r*.42,y-r*.3);c.lineTo(x+r*.42,y-r*.3);c.lineTo(x+r*.85,y+r*2.1);c.lineTo(x-r*.85,y+r*2.1);c.closePath();c.fill()}
  x+=dx*h;y+=dy*h;h*=s}return[x,y]};
const glow=(c,x,y,r,a)=>{const g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,`rgba(255,190,80,${a})`);g.addColorStop(1,'rgba(255,120,40,0)');c.save();c.globalCompositeOperation='screen';c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r);c.restore()};
const words=(c,G,t,cx,y,h,col,sp)=>{const k=h/G.cap,w=[...t].reduce((s,q)=>s+G.g[q][0]+sp,-sp);let x=cx-w*k/2;c.fillStyle=col;for(const q of t){c.save();c.translate(x,y);c.scale(k,-k);c.fill(new Path2D(G.g[q][1]));c.restore();x+=(G.g[q][0]+sp)*k}};
const icon=(c,S)=>{c.fillStyle='#0E0509';c.fillRect(0,0,S,S);doors(c,S/2,S/2,S*1.16,{s:.785});glow(c,S/2,S/2,S*.42,.30)};
const banner=(c,W,H,G)=>{c.fillStyle='#0E0509';c.fillRect(0,0,W,H);const u=W/2560;for(const e of[-1,1]){doors(c,W/2+e*985*u,H/2,1500*u,{s:.80});glow(c,W/2+e*985*u,H/2,420*u,.28)}
  const g=c.createLinearGradient(W/2-885*u,0,W/2+885*u,0);g.addColorStop(0,'rgba(10,4,8,0)');g.addColorStop(.12,'rgba(10,4,8,.97)');g.addColorStop(.88,'rgba(10,4,8,.97)');g.addColorStop(1,'rgba(10,4,8,0)');c.fillStyle=g;c.fillRect(0,0,W,H);
  words(c,G,'NINE DOORS DEEP',W/2,H/2+42*u,196*u,'#FFF1D0',40);words(c,G,'PLACES NOBODY GETS INTO. ONE DOOR AT A TIME.',W/2,H/2+140*u,52*u,'#FFC14D',34)};
