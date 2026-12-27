// Small effects and things of the cartoon look.
import{INK,sp,poly,rr,ov,ink,line,tube,text,dark,light,put}from'./base.js';
// all of these are drawn at 0,0; t = seconds since it began
export const dust=(c,t,s=1)=>{const k=clamp(t/.7);if(t<0||k>=1)return;for(let i=0;i<7;i++){const a=i/6*Math.PI,r=(40+90*outc(k))*s;c.globalAlpha=(1-k)*.8;c.fillStyle='#EFE3D0';c.fill(ov(cos(a)*r,-sin(a)*r*.35-10*s,(26-14*k)*s))}c.globalAlpha=1};
export const pow=(c,t,w,s=1,col='#FFD93B')=>{const u=back(clamp(t/.16)),o=1-clamp((t-.75)/.2);if(t<0||o<=0)return;c.globalAlpha=o;put(c,0,0,-.08,u*s,c=>{const p=[];for(let i=0;i<22;i++){const a=i/22*Math.PI*2,r=i&1?104:158+hsh(i)*26;p.push([cos(a)*r*1.35,sin(a)*r])}ink(c,poly(p),col,{sh:0});if(w)text(c,w,0,4,w.length>5?74:92,'#fff',{f:'Lucky',edge:20})});c.globalAlpha=1};
export const crack=(c,k,s=1)=>{if(k<=0)return;for(let i=0;i<8;i++){const a=(i/8)*Math.PI*2+.3,p=[[0,0]];for(let j=1;j<4;j++)p.push([cos(a+hsh(i,j)*.7-.35)*j*46*s*k,sin(a+hsh(i,j)*.7-.35)*j*17*s*k]);line(c,p,(8-i%3*2)*s,INK,0)}};
export const speed=(c,l,dir=1,col='rgba(255,255,255,.85)')=>{for(let i=0;i<7;i++){const x=-dir*(90+((l*900+i*137)%260)),y=-60-i*52;line(c,[[x,y],[x-dir*(90+hsh(i)*70),y]],8,col,0)}};
export const bang=(c,t,s=1,w='!')=>{const u=back(clamp(t/.18));if(t<0||u<=0)return;put(c,0,-20*u,.06*sin(t*14)*Math.exp(-t*3),u*s,c=>text(c,w,0,0,150,'#FFD93B',{f:'Lucky',edge:26}))};
export const bubble=(c,w,o={})=>{c.font=`800 ${o.size||58}px "Baloo"`;const L=[].concat(w),b=Math.max(...L.map(x=>c.measureText(x).width))+76,h=L.length*(o.size||58)*1.12+44,d=o.d??-1;ink(c,poly([[d*20,h/2-8],[d*66,h/2+54],[d*70,h/2-8]]),'#fff',{sh:0});ink(c,rr(-b/2,-h/2,b,h,38),'#fff',{sh:0});c.fillStyle='#fff';c.fill(poly([[d*22,h/2-14],[d*62,h/2+34],[d*66,h/2-14]]));L.forEach((x,i)=>text(c,x,0,-h/2+46+i*(o.size||58)*1.12,o.size||58,o.col||INK,{edge:0}))};
export const shine=(c,t,r=60,col='#fff')=>{for(let i=0;i<4;i++){const k=(t*1.2+i*.25)%1,a=i*1.7+floor(t*1.2+i*.25)*2.1;put(c,cos(a)*r,sin(a)*r,0,sin(k*Math.PI)*1.1,c=>{c.fillStyle=col;c.fill(poly([[0,-20],[5,-5],[20,0],[5,5],[0,20],[-5,5],[-20,0],[-5,-5]]))})}};
export const notes=(c,l,s=1)=>{for(let i=0;i<3;i++){const k=(l*.6+i*.33)%1;c.globalAlpha=sin(k*Math.PI);put(c,30+i*34+k*30,-k*120,sin(l*3+i)*.2,s,c=>{ink(c,ov(0,0,13,10,-.3),INK,{lw:0,sh:0});line(c,[[11,0],[11,-44],[30,-38]],6,INK,0)})}c.globalAlpha=1};
export const stars=(c,l,r=80)=>{for(let i=0;i<4;i++){const a=l*4+i*1.57;put(c,cos(a)*r,sin(a)*r*.3,l*3,1,c=>{const p=[];for(let j=0;j<10;j++){const b=j/10*Math.PI*2-1.57,q=j&1?9:20;p.push([cos(b)*q,sin(b)*q])}ink(c,poly(p),'#FFD93B',{lw:4,sh:0})})}};
// a flash of a phone or camera over the whole picture
export const flash=(S,t0)=>S.hud(c=>{const k=1-clamp((S.l-t0)/.22);if(S.l>=t0&&k>0){c.fillStyle=`rgba(255,255,255,${k*.9})`;c.fillRect(0,0,1920,1920)}});
export const arrow=(c,l,col='#FFD93B')=>{const y=sin(l*8)*8;put(c,0,y,0,1,c=>ink(c,poly([[-20,-130],[20,-130],[20,-56],[52,-56],[0,0],[-52,-56],[-20,-56]]),col,{hi:.2}))};
// a phone that films or shows something; screen(c) draws on -70..70 x -130..130
export const phone=(c,screen,s=1)=>put(c,0,0,0,s,c=>{ink(c,rr(-40,-76,80,152,14),'#2C3154');c.save();c.clip(rr(-33,-66,66,132,6));c.fillStyle='#BFE6F7';c.fillRect(-40,-80,80,160);screen&&screen(c);c.restore()});
export const book=(c,col='#8A4B2F',s=1)=>put(c,0,0,0,s,c=>{ink(c,rr(-52,-66,104,132,8),col,{hi:.12});ink(c,rr(-38,-46,76,40,4),'#FFF0C9',{lw:4,sh:0});line(c,[[-40,-66],[-40,66]],5)});
// an open notebook with written lines, big in the picture
export const page=(c,L,o={})=>{ink(c,rr(-430,-260,860,520,18),o.cover||'#8A4B2F');ink(c,rr(-410,-244,408,488,6),'#FFF9EA',{lw:5});ink(c,rr(2,-244,408,488,6),'#FFF9EA',{lw:5});for(const s of[-1,1])for(let i=0;i<8;i++)line(c,[[s*206-180,-180+i*54],[s*206+180,-180+i*54]],3,'#C9DAF0',0);L.forEach((q,i)=>{const n=o.per||4,s=i<n?-1:1,j=i%n;text(c,q,s*206,-190+j*104,o.size||44,o.cols?.[i]||'#2E3A78',{edge:0})})};
