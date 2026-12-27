// M: the steel arch over the ruin, in real metres (257 wide, 108 high, 162 long), the cards, the photo, the doorway, your gloves. Everybody may use it.
import{A,B,K,said}from'./common.js';import*as W from'./w.js';const{EL,RR,LN,F,brush,tone,mixc,glow,soft,fade}=K,{vgrad,add,txt,motes,vig,memo}=A,GOLD='#FFC14D',LITE='#FFE7A8';
const P=(t,a,b)=>clamp((t-a)/((b-a)||1)),ss=x=>x*x*(3-2*x);export{P,ss};
const SP=128,HT=108,L2=81,NS=30,pr=(i,k=1)=>{const a=PI*i/NS;return[-cos(a)*SP*k,pow(sin(a),.8)*HT*k]};
const box=(R,L,x0,x1,y0,y1,z0,z1,col,o={})=>L.push({d:hypot(R.e[0]-(x0+x1)/2,R.e[1]-(y0+y1)/2,R.e[2]-(z0+z1)/2)+(o.far||0),f:()=>{const[ex,ey,ez]=R.e,s=(p,k)=>R.poly(p,tone(col,k));
 if(ez<z0)s([[x0,y0,z0],[x1,y0,z0],[x1,y1,z0],[x0,y1,z0]],.6);if(ex<x0)s([[x0,y0,z0],[x0,y0,z1],[x0,y1,z1],[x0,y1,z0]],o.l||.72);if(ex>x1)s([[x1,y0,z0],[x1,y0,z1],[x1,y1,z1],[x1,y1,z0]],o.r||.6);if(ez>z1){s([[x0,y0,z1],[x1,y0,z1],[x1,y1,z1],[x0,y1,z1]],o.fr||1);o.front&&o.front((a,b,w,h,c2,al)=>R.poly([[a,b,z1+.05],[a+w,b,z1+.05],[a+w,b+h,z1+.05],[a,b+h,z1+.05]],c2,al))}if(ey>y1)s([[x0,y1,z0],[x1,y1,z0],[x1,y1,z1],[x0,y1,z1]],o.top||1.18)}});
// the old ruin: steps of steel and concrete, rust runs down
export const ruinBoxes=(R,L,o={})=>{const c1=o.col||'#7C6F62',rust=(x0,x1,y0,y1,s)=>r=>{for(let i=0;i<18;i++){const x=lerp(x0+1,x1-3,hsh(i,s)),h=lerp(.2,.85,hsh(i,s+1))*(y1-y0);r(x,y1-h,lerp(.6,2.6,hsh(i,s+2)),h,hsh(i,s+3)>.45?'#6E3E26':'#3E342E',.34)}for(let x=x0+9;x<x1;x+=9)r(x,y0,.5,y1-y0,'#3A322D',.7);r(x0,y1-1.4,x1-x0,1.4,'#A89A86',.6)};
 box(R,L,-52,50,0,26,-34,26,c1,{front:rust(-52,50,0,26,3),far:20});box(R,L,-44,40,26,42,-30,18,tone(c1,.92),{front:rust(-44,40,26,42,9),far:10});box(R,L,-30,24,42,56,-26,8,'#66706F',{front:rust(-30,24,42,56,15)});box(R,L,-12,10,56,61,-20,-4,'#59605E');
 for(let i=0;i<9;i++){const x=-48+i*11.4;box(R,L,x,x+4.4,0,[34,40,43,46,46,44,40,36,30][i],26,31,tone(c1,1.12),{front:r=>{r(x,0,.9,[34,40,43,46,46,44,40,36,30][i],'#4A3F37',.6)}})}
 box(R,L,50,78,0,18,-26,14,tone(c1,.8),{front:rust(50,78,0,18,21)});
 if(o.hole)L.push({d:0,f:()=>{const J=(k,n,s,z)=>Array.from({length:n},(_,i)=>{const a=i/n*TAU,q=k*(1+.34*(hsh(i,s)-.5)*2*(i%2?1:.4));return[25+cos(a)*10.5*q,21+sin(a)*7.6*q,z]});R.poly(J(1.22,22,5,31.2),'#5A4A3E');R.poly(J(1.12,22,5,31.25),'#2A201B');R.poly(J(1,22,5,31.3),'#060405');
  for(let i=0;i<7;i++){const a=.4+i*.86,x=25+cos(a)*10.4,y=21+sin(a)*7.4,k=lerp(.25,.6,hsh(i,8)),q=[25+cos(a+.3*(hsh(i,9)-.5))*10.4*(1-k),21+sin(a)*7.4*(1-k)-1.2];R.poly([[x-.3,y,31.35],[x+.3,y,31.35],[q[0]+.2,q[1],31.35],[q[0]-.2,q[1],31.35]],i%2?'#7A4A33':'#8A8278')}}})};
// o: sky ['top','bottom'] · ground · amb · snow 0..1 · zs where the arch is on its rails (0 = over the ruin) · end 1 front wall · ruin 1 · inside 1 the camera is under the arch · crane · stars · trees · road · lampRow · before(R) after(R) · hole
export const arch=(c,cam,o={},f)=>{const{t=0,sky=['#8E9AA2','#C9CDC8'],ground='#6E6A60',amb='#FFFFFF',zs=0,end=1,ruin=1,inside=0,crane=0,stars=0,trees=1,hull=1,k0='#59656E',k1='#DCE3E4',vig:v=.35}=o,R=new K.Room(c,cam),[ex,ey,ez]=R.e;R.amb=amb;const z0=zs-L2,z1=zs+L2;
 const nrm=i=>{const a=pr(i-.02),b=pr(i+1.02),d=[b[0]-a[0],b[1]-a[1]],l=hypot(...d);return[-d[1]/l,d[0]/l]},SUN=o.sun||[-.55,.83];
 R.base.push(()=>{const hz=clamp(R.at(ex+R.f[0]*5000,0,ez+R.f[2]*5000).y,-50,900);if(!inside){vgrad(c,0,-2,1920,hz+4,[[0,sky[0]],[1,sky[1]]]);if(stars)for(let i=0;i<150;i++){const x=hsh(i,1)*1920,y=pow(hsh(i,2),1.2)*hz*.96;c.globalAlpha=(.25+.75*hsh(i,3))*stars*(.8+.2*sin(t*1.3+i*2));EL(c,x,y,hsh(i,4)>.93?2.6:1.5,hsh(i,4)>.93?2.6:1.5,'#F4F0E2')}c.globalAlpha=1;
   if(trees){const h=hz;for(let j=0;j<2;j++)for(let i=0;i<150;i++){const x=(i+hsh(i,7+j))*13-20,b=lerp(10,34,hsh(i,9+j))*(j?.8:1.2)*(o.treeK||1);F(c,[[x-9,h+6],[x-2,h-b],[x+2,h-b],[x+10,h+6]],tone(j?'#4A4A46':'#5E605C',o.treeT||1),false)}}
   vgrad(c,0,hz,1920,806-hz,[[0,mixc(ground,sky[1],.35)],[.25,ground],[1,tone(ground,.72)]])}else c.fillStyle=ground,c.fillRect(0,0,1920,804)});
 if(o.before)R.base.push(()=>o.before(R));
 R.base.push(()=>{const gp=(p,col,a)=>R.poly(p,col,a);
  if(!o.norails)for(const x of[-SP+4,SP-4]){gp([[x-3,.02,-420],[x+3,.02,-420],[x+3,.02,170],[x-3,.02,170]],'#54504A',.8);for(const d of[-1.4,1.4])gp([[x+d-.3,.04,-420],[x+d+.3,.04,-420],[x+d+.3,.04,170],[x+d-.3,.04,170]],'#A9AFB0',.8)}
  if(hull){ // what is seen from inside
   const far=ez>z1||inside;if(inside||!end){const FAR=inside?z0:z0;const p=[];for(let i=0;i<=NS;i++){const q=pr(i);p.push([q[0],q[1],FAR])}gp(p,inside?(o.wallCol||'#8F969A'):tone(k0,.55));if(inside){for(let x=-120;x<=120;x+=12){const y=pow(max(0,1-(x/SP)**2),.4)*HT;gp([[x,0,FAR+.2],[x+.9,0,FAR+.2],[x+.9,y,FAR+.2],[x,y,FAR+.2]],'#5E666B',.5)}for(let y=16;y<100;y+=16){const x=SP*pow(max(0,1-pow(y/HT,2.5)),.5);gp([[-x,y,FAR+.2],[x,y,FAR+.2],[x,y+.8,FAR+.2],[-x,y+.8,FAR+.2]],'#5E666B',.4)}}
    const c0=inside?(o.in0||'#6A7176'):tone(k0,.6),c1=inside?(o.in1||'#C3C8C6'):tone(k0,1.05);
    for(let i=0;i<NS;i++){const a=pr(i-.02),b=pr(i+1.02),n=nrm(i);if(n[0]*(ex-a[0])+n[1]*(ey-a[1])<0||inside){const s=.25+.75*pow((a[1]+b[1])/2/HT,1.3);gp([[a[0],a[1],z0],[b[0],b[1],z0],[b[0],b[1],z1],[a[0],a[1],z1]],mixc(c0,c1,s));for(let z=z0+9;z<z1;z+=18){const e=.965;gp([[a[0]*e,a[1]*e,z],[b[0]*e,b[1]*e,z],[b[0]*e,b[1]*e,z+1.6],[a[0]*e,a[1]*e,z+1.6]],inside?'#4E565B':'#2E363B',.75);if(i%2==0)gp([[a[0]*.985,a[1]*.985,z],[b[0]*.985,b[1]*.985,z+18],[b[0]*.985,b[1]*.985,z+18.7],[a[0]*.985,a[1]*.985,z+.7]],'#59626A',.38)}}}}
  }});
 const L=[];if(ruin)ruinBoxes(R,L,o);if(o.boxes)o.boxes(q=>box(R,L,...q));
 R.base.push(()=>{if(ruin)R.poly([[-60,.05,36],[84,.05,36],[90,.05,-40],[-60,.05,-40]],'#2A2523',.4);L.sort((a,b)=>b.d-a.d).forEach(q=>q.f())});
 if(crane)R.base.push(()=>{const y=crane.h||78,z=24,Y='#E3A92E',r=(x0,x1,y0,y1,col,zz=z)=>R.poly([[x0,y0,zz],[x1,y0,zz],[x1,y1,zz],[x0,y1,zz]],col);r(-92,92,y,y+5,tone(Y,.6),z-6);r(-96,96,y,y+5.4,Y);r(-96,96,y+4.4,y+5.4,'#FFD67A');for(let x=-90;x<90;x+=9)R.poly([[x,y+.6,z+.1],[x+1,y+.6,z+.1],[x+9,y+4.4,z+.1],[x+8,y+4.4,z+.1]],'#9A6C18',.8);r(crane.x-6,crane.x+6,y-4,y+1,tone(Y,.82),z+.2);const h=crane.y;r(crane.x-.5,crane.x+.5,h+3,y-4,'#2C2A28',z+.2);r(crane.x-2.4,crane.x+2.4,h,h+4,Y,z+.3);const q=R.at(crane.x,h,z);c.save();c.lineWidth=max(3,1.2*q.m);c.strokeStyle='#2C2A28';c.lineCap='round';c.beginPath();c.arc(q.x,q.y+2.6*q.m,2.2*q.m,-PI/2,PI*.8);c.stroke();c.restore()});
 if(hull&&!inside)R.base.push(()=>{for(let i=0;i<NS;i++){const a=pr(i-.03),b=pr(i+1.03),n=nrm(i);if(n[0]*(ex-a[0])+n[1]*(ey-a[1])>0){const s=clamp(.18+.82*max(0,n[0]*SUN[0]+n[1]*SUN[1]));R.poly([[a[0],a[1],z0],[b[0],b[1],z0],[b[0],b[1],z1],[a[0],a[1],z1]],mixc(k0,k1,s));for(let z=z0+9;z<z1;z+=9)R.poly([[a[0],a[1],z],[b[0],b[1],z],[b[0],b[1],z+.5],[a[0],a[1],z+.5]],tone(k0,.8),.45)}}
  if(ez>z1){if(end){const p=[];for(let i=0;i<=NS;i++)p.push([...pr(i),z1]);const e1=o.endCol||mixc(k0,k1,.42);R.poly(p,e1);for(let x=-120;x<=120;x+=8){const y=pow(max(0,1-(x/SP)**2),.4)*HT;R.poly([[x,0,z1+.1],[x+.5,0,z1+.1],[x+.5,y,z1+.1],[x,y,z1+.1]],tone(e1,.78),.6)}for(const y of[28,56,82]){const x=SP*pow(max(0,1-pow(y/HT,2.5)),.5);R.poly([[-x,y,z1+.1],[x,y,z1+.1],[x,y+.7,z1+.1],[-x,y+.7,z1+.1]],tone(e1,.78),.6)}
    R.poly([[-50,0,z1+.2],[46,0,z1+.2],[46,30,z1+.2],[24,30,z1+.2],[24,44,z1+.2],[-30,44,z1+.2],[-30,34,z1+.2],[-50,34,z1+.2]],tone(e1,.55));R.poly([[-7,0,z1+.3],[7,0,z1+.3],[7,14,z1+.3],[-7,14,z1+.3]],tone(e1,.36))}
   for(let i=0;i<NS;i++){const a=pr(i-.03),b=pr(i+1.03),e=.955;R.poly([[a[0],a[1],z1+.2],[b[0],b[1],z1+.2],[b[0]*e,b[1]*e,z1+.2],[a[0]*e,a[1]*e,z1+.2]],mixc(k0,k1,.62+.3*sin(PI*i/NS)))}}});
 if(o.after)R.base.push(()=>o.after(R));if(f)f(R);R.draw({vig:v});return R};
// your red gloves on every hand that the library draws
export const glove=f=>{const Y=K.YOU,q=Y.skin;Y.skin='#74261C';f();Y.skin=q};
// ---------------- the ruin in torch light, the DOORWAY that comes back four times
export const DEEP=[{seed:14,w:2.8,h:2.6},{seed:9,w:2.5,h:2.4,wall:'#7A6A58'},{seed:5,w:2.2,h:2.25,wall:'#86694C'}];
export const guide=(l,o={})=>g=>W.suit(g,{t:l,guide:1,back:1,...o});
export const doorway=(c,l,d,deep,o={})=>{const k=ss(l/d),z=o.z||0;W.ruin(c,o.cam||[0,1.5,3.1-.14*k-z,0,1.12,-2.4,56],{t:l,...DEEP[deep],torch:o.torch||[.1,1.3,-2.5,3.0,.74],...o.ruin},R=>{R.light(-.4,1.4,-.6,2.8,'#FFCF96',(o.mine??.55)*.6);if(o.he!==0)R.card(.05,0,-2.95,guide(l,{back:0,torch:o.th||[300,-740],aim:o.aim||[420,-300],head:{turn:-.3,look:-.45,...o.head}}),{sh:1});o.f&&o.f(R)});dust(c,l,o.dust??26,o.da??.35)};
export const dust=(c,l,n=26,a=.35,x=960,y=380,w=900,h=560)=>{motes(c,l,n,{x:x-w/2,y:y-h/2,w,h,col:'#FFE9C2',a})};
// ---------------- the room of the photo and the photo itself
export const ROOM={seed:5,door:0,w:4.2,d:5.4,h:2.3},VIEW=[0,1.45,2.6,.3,.92,-2,58];
export const room7=(c,o={},f)=>W.ruin(c,o.cam||VIEW,{t:o.t||0,...ROOM,torch:o.torch||[-.9,1.2,-.4,2.9,1.2],...o.ruin},R=>{if(o.foot!==0)R.card(.5,0,-1.6,g=>W.foot(g,{light:1,...o.foot}),{});f&&f(R)});
const FLAT=[[-1190,0],[-1010,-120],[-800,-330],[-650,-590],[-480,-820],[-150,-905],[220,-850],[505,-545],[800,-262],[1060,-100],[1215,0]];
export const LAMP=(()=>{const R=new K.Room(document.createElement('canvas').getContext('2d'),VIEW),a=R.at(-1.15,1.72,-1.5);return[a.x+31,a.y+21]})(),FOOT=(()=>{const R=new K.Room(document.createElement('canvas').getContext('2d'),VIEW),a=R.at(-1.05,.12,-1.5),b=R.at(-.55,.1,-1.6);return[(a.x+b.x)/2,(a.y+b.y)/2]})();
export const shot=(k=1)=>memo('photo'+k,1920,804,g=>{W.ruin(g,VIEW,{t:0,...ROOM,torch:[-1.1,1.5,-1.6,2.6,1.2]},R=>{R.light(.6,1.2,-1.8,2.2,'#FFD49A',.6);R.card(.5,0,-1.6,q=>{brush(q,FLAT.map(p=>[p[0]*.985,p[1]*.99]),40,'#070405');F(q,FLAT,'#070405')},{});R.card(-1.15,0,-1.5,q=>W.shape(q,{t:0}),{sh:1})});g.save();g.globalCompositeOperation='screen';glow(g,LAMP[0],LAMP[1],260,'#FFE9C0',.55);g.restore();g.save();g.globalAlpha=.05;g.fillStyle='#C9A060';g.fillRect(0,0,1920,804);g.restore()});
// at x,y, scale k, turn r. back:1 the white back with the year. hold: your glove
export const photo=(c,l,{x=960,y=402,k=.6,r=-.03,back=0,sx=1,hold=1,year=1,arm=[1700,980]}={})=>{const b=3*sin(l*1.7);y+=b;const w=1920*k,h=804*k,pt=(a,e)=>[x+cos(r)*a*sx-sin(r)*e,y+sin(r)*a*sx+cos(r)*e],q=pt(w/2-10*k,h/2-60*k);
 if(hold){K.sleeveArm(c,...arm,q[0]+110*k,q[1]+250*k,300*k,K.YOU.sleeve);at(c,q[0]+30*k,q[1]+110*k,-.5,k,()=>K.skinBox(c,-150,-130,300,330,110,'#64201A'))}
 c.save();c.translate(x,y);c.rotate(r);c.save();c.globalAlpha=.4;RR(c,-w/2*sx-40*k+14,-h/2-40*k+22,(w+80*k)*sx,h+150*k,8,'#000');c.restore();c.scale(sx*k,k);RR(c,-1000,-442,2000,994,10,'#EFE8D8');
 if(back){vgrad(c,-1000,-442,2000,994,[[0,'#EDE4D0'],[1,'#CFC2A6']]);for(let i=0;i<9;i++)soft(c,lerp(-900,900,hsh(i,2)),lerp(-380,460,hsh(i,3)),140,90,'#B59A6E',.16);if(year)A.LG?0:0;if(year){c.save();c.rotate(-.05);c.lineCap='round';for(const[p,w2]of DIG)LN(c,p.map(([a,e])=>[a,e]),w2||30,'#33405E',true);c.restore()}}
 else{c.drawImage(shot(),-960,-402)}c.restore();
 if(hold)at(c,q[0]-10*k,q[1]+30*k,-.95,k,()=>{K.skinBox(c,-58,-190,116,300,56,'#8A2E22');RR(c,-34,-160,30,120,14,'rgba(255,200,170,.16)')})};
// 1996, written by hand with a pen
const arcs=(x,y,rx,ry,a,b,n=16)=>Array.from({length:n+1},(_,i)=>{const u=lerp(a,b,i/n);return[x+cos(u)*rx,y+sin(u)*ry]});
const nine=x=>[[arcs(x,-60,72,84,.1,TAU+.1,22),26],[[[x+72,-60],[x+66,40],[x+34,150]],26]],DIG=[[[[-430,-90],[-376,-144],[-376,150]],26],...nine(-180),...nine(60),[[[360,-140],[286,-10],[268,70]],26],[arcs(334,76,68,78,0,TAU,22),26],[[[-450,214],[-60,204],[430,218]],10]];
// ---------------- the map: where you are. outside (1, 2) and the cut model (3 to 9)
const N0=['THE EMPTY\nCITY','THE LID','THE DARK',"THE THING YOU\nCAN'T FEEL",'THE LIMIT','THE HEART','THE ROOM','THE STONE','?'];
const S=W.SPOT,WAY=[[S.top[0]-.2,S.top[1],.4],[-2.3,2.4,1.5],S.meter,[-1.4,1.05,1.4],S.rule,[-.75,1.95,1.0]];
const words=(c,t,n,d)=>{const f=1-P(t,d-.22,d),q=min(outc(P(t,.05,.4)),1);c.save();c.globalAlpha=q;txt(c,'DOOR '+n,110,300,170,GOLD,{al:'left',sp:6});const L=N0[n-1].split('\n');L.forEach((s,i)=>txt(c,s,s=='?'?120:114,s=='?'?560:440+i*118,s=='?'?250:108,LITE,{al:'left',sp:3}));B.row(c,n,t,302,716,1,1);c.restore()};
const you=(c,x,y,t,k=1,s=1)=>{const f=.88+.12*sin(t*7);add(c,()=>{glow(c,x,y,170*s,'#FFDFA0',.6*f*k);glow(c,x,y,40*s,'#FFFFFF',.95*k)});EL(c,x,y,9*s,9*s,'#FFF6DC')};
export const map=(c,t,n,d)=>{const e=ss(P(t,.35,1.35));
 if(n<3){const z=n==1?0:1,cam=n==1?[-330,330,960,-150,0,190,48]:[-300,250,740,-110,14,40,46];c.save();{const z=1+.05*t/d;c.translate(1100,402);c.scale(z,z);c.translate(-1100,-402)}arch(c,cam,{t,sky:['#0C0408','#3A1512'],ground:'#4A2A22',amb:'#8A4A3A',trees:0,norails:1,k0:'#7A4A3C',k1:'#F0B98C',vig:.4,end:1,boxes:q=>{for(let i=0;i<21;i++){if(i==10||i==3||i==17)continue;const x=-330+(i%7)*84+hsh(i,4)*18,zz=370+floor(i/7)*88+hsh(i,5)*16;q([x,x+48+hsh(i,6)*14,0,26+26*hsh(i,7),zz,zz+16,'#A86A50',{front:(b,...k)=>0}])}},after:R=>{const W1=[[-46,0,560],[-46,0,432],[-46,0,330],[-30,0,220],[0,0,122]].map(q=>R.at(...q)),A0=n==1?0:2,A1=n==1?1.2:4,u=lerp(A0,A1,e),i=min(3,floor(u)),x=lerp(W1[i].x,W1[i+1].x,u-i),y=lerp(W1[i].y,W1[i+1].y,u-i);R._y=[x,y];for(let j=0;j<=u*6;j++){const v=j/6,a=min(3,floor(v));EL(c,lerp(W1[a].x,W1[a+1].x,v-a),lerp(W1[a].y,W1[a+1].y,v-a),4,3,'#FFC14D')}}},R=>R.over(()=>you(c,...R._y,t)));c.restore()}
 else{const pts={3:[WAY[0]],4:[WAY[0],WAY[1],WAY[2]],5:[WAY[2],WAY[3],WAY[4]],6:[WAY[4],WAY[5]],7:[WAY[5],[-.75,1.2,1.2],[-.2,.95,1.35]],8:[[-.2,.95,1.35],[.5,.5,1.3],[1.1,.18,1.35]],9:[[1.1,.18,1.35]]}[n],Z=[0,0,0,1.06,1.08,1.12,1.16,1.2,1.26,1.3][n]+.03*t/d,cx=[0,0,0,700,700,720,740,760,800,800][n],cy=[0,0,0,330,340,350,360,430,480,480][n];
  vgrad(c,0,0,1920,804,[[0,'#0C0508'],[1,'#21100F']]);W.cutaway(c,t,{lights:[],footK:n>=8?1:0,lids:n<5?1:0,cam:[cx-260/Z,cy+0,Z]});const p2=q=>{const R=p2.R||(p2.R=new K.Room(c,[9.4,5.3,12.6,.25,1.88,0,42])),a=R.at(...q);return[960+(a.x-(cx-260/Z))*Z,402+(a.y-cy)*Z]};
  // what is in the shaft: nobody knows yet
  if(n<7){const ring=Y=>Array.from({length:36},(_,k)=>p2([.55+cos(k/36*TAU)*.99,Y,-.1+sin(k/36*TAU)*.99])),a=ring(1.84),b=ring(4.05),ex=(L,g)=>L.reduce((q,v)=>g*v[0]>g*q[0]?v:q);F(c,a,'#070406',false);F(c,[ex(a,-1),ex(b,-1),ex(b,1),ex(a,1)],'#070406',false);F(c,b,'#120A0B',false)}
  // the dark over everything, open only around your light
  const m=pts.length-1,u=m*e,i=min(max(0,m-1),floor(u)),q=m?pts[i].map((v,j)=>lerp(v,pts[i+1][j],u-i)):pts[0],[x,y]=p2(q),D=n==9?.9:.62;
  const g=c.createRadialGradient(x,y,60,x,y,n==9?420:640);g.addColorStop(0,'rgba(8,3,5,0)');g.addColorStop(1,`rgba(8,3,5,${D})`);c.fillStyle=g;c.fillRect(0,0,1920,804);fade(c,860,0,360,0,'#0C0508',0,1);c.fillStyle='#0C0508';c.fillRect(0,0,362,804);
  for(let j=0;j<=u*7;j++){const v=j/7,a=min(max(0,m-1),floor(v)),s=m?pts[a].map((w,k)=>lerp(w,pts[a+1][k],v-a)):pts[0],r=p2(s);EL(c,r[0],r[1],4,4,'#FFC14D')}
  if(n<9)you(c,x+30,y-6,t,.8,.7);you(c,x,y,t)}
 words(c,t,n,d)};
