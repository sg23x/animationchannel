// final pictures, letter M: cards, photo, doorways, the arch
import{shot as reg}from'/library/stage.js';import{door,said,A,B,K}from'./common.js';import*as W from'./w.js';import*as N from'./n_m.js';
const{EL,RR,LN,F,brush,tone,mixc,glow,soft,fade}=K,{vgrad,add,txt,motes,vig}=A,{P,ss}=N,T=globalThis;
for(let n=1;n<=9;n++)reg('card'+n,(c,l,d)=>N.map(c,l,n,d),{});
const O=door(0),D1=door(1),D2=door(2),D3=door(3),D5=door(5),D7=door(7),D8=door(8),D9=door(9);
N.shot();// drawn once before the film starts
// ---------------- opening: nine doors, the photo
const frames=(c,l,d,z,light,n9)=>{c.fillStyle='#070305';c.fillRect(0,0,1920,804);at(c,960,440,0,z,()=>{for(let i=0;i<9;i++){const s=pow(.735,i),w=1120*s,h=1010*s,on=light(i),y=-h/2-20*s;c.fillStyle=mixc('#1E0D0C','#0B0506',i/9);c.fillRect(-w/2-90*s,y-90*s,w+180*s,h+260*s);RR(c,-w/2-44*s,y-44*s,w+88*s,h+200*s,0,mixc('#4A2A1C','#B0702F',on));RR(c,-w/2-44*s,y-44*s,w+88*s,14*s,0,mixc('#6A3E26','#FFDf9A'.toUpperCase(),on));RR(c,-w/2-44*s,y-44*s,14*s,h+200*s,0,mixc('#6A3E26','#FFDF9A',on));c.fillStyle=i==8?'#030102':mixc('#0E0607','#26110B',on);c.fillRect(-w/2,y,w,h+220*s);if(on>.02){}}});vig(c,.45)};
O('o6',(c,l,d)=>frames(c,l,d,1+.10*l/d,i=>{const a=(l-.35)*4.1-i;return i<8?(a<0?0:a<1?outc(a):.45+.55*max(0,1-(a-1)*.8)):0}));
O('o6_2',(c,l,d)=>frames(c,l,d,5.2+1.6*ss(l/d),i=>i<8?.42-.06*l:0));
// the photo so large that the point q of it stands at X,Y
const at2=(q,k,X=960,Y=430,r=-.03)=>{const a=(q[0]-960)*k,e=(q[1]-402)*k;return{x:X-cos(r)*a+sin(r)*e,y:Y-sin(r)*a-cos(r)*e,k,r}};
const back=(c,l,k=1)=>{W.ruin(c,[.2,1.5,3,0,1.1,-2.4,60],{t:l,seed:14,w:2.8,h:2.6,torch:[0,1.3,-2.2,2.4,.8*k]});c.fillStyle='rgba(8,3,5,.45)';c.fillRect(0,0,1920,804)};
O('o7',(c,l,d)=>{back(c,l);const e=outc(P(l,0,.55));N.photo(c,l,{x:940,y:420+(1-e)*620,k:.62+.03*l/d,r:-.03+.05*(1-e)})});
O('o7_2',(c,l,d)=>{back(c,l,.8);N.photo(c,l,{x:760-40*l/d,y:330,k:1.02+.05*l/d,r:-.03,arm:[2300,1500]})});
O('o7_3',(c,l,d)=>{back(c,l,.6);N.photo(c,l,{x:440-40*l/d,y:150-20*l/d,k:1.75+.12*l/d,r:-.03,hold:0})});
O('o8',(c,l,d)=>{back(c,l,.6);N.photo(c,l,{...at2(N.FOOT,2.6+.2*l/d,960,655),hold:0})});
// your watch: the second hand runs
const watch=(c,x,y,r,t)=>{K.LN(c,[[x-r*.5,y+r*.55],[x+r*.5,y-r*.55]],r*1.0,'#1E1614');EL(c,x,y,r*1.12,r*1.12,'#4A4642');EL(c,x,y,r*1.04,r*1.04,'#9A948A');EL(c,x,y,r*.92,r*.92,'#EDE6D2');for(let i=0;i<60;i++){const a=i/60*TAU,b=i%5?.86:.78;LN(c,[[x+cos(a)*r*.9,y+sin(a)*r*.9],[x+cos(a)*r*b,y+sin(a)*r*b]],i%5?r*.012:r*.034,'#2A211E')}
 // five minutes: a red field, it shrinks
 c.save();c.globalAlpha=.32;c.beginPath();c.moveTo(x,y);c.arc(x,y,r*.78,-PI/2,-PI/2+TAU*5/60);c.closePath();c.fillStyle='#B3261F';c.fill();c.restore();const h=(a,k,w,col)=>LN(c,[[x-cos(a)*r*.1,y-sin(a)*r*.1],[x+cos(a)*r*k,y+sin(a)*r*k]],w*r,col);h(-PI/2-1.05,.48,.06,'#1E1614');h(-PI/2+t*.004,.7,.045,'#1E1614');const s=floor(t*2+.001)/2,q=s+min(1,(t*2%1)*6)*.5-.5;h(-PI/2+q/60*TAU*1,.84,.018,'#B3261F');EL(c,x,y,r*.05,r*.05,'#B3261F');c.save();c.globalAlpha=.14;F(c,[[x-r*.6,y-r*.62],[x+r*.1,y-r*.88],[x-r*.3,y+r*.5],[x-r*.8,y+r*.2]],'#fff');c.restore()};
O('o8_2',(c,l,d)=>{back(c,l,.7);const hb=3*sin(l*1.7);K.sleeveArm(c,-40,1010,178,742+hb,168,K.YOU.sleeve);at(c,232,676+hb,.55,.56,()=>K.skinBox(c,-150,-130,300,330,110,'#64201A'));N.photo(c,l,{x:560,y:300,k:.56,r:-.09,hold:0});at(c,268,632+hb,.95,.56,()=>{K.skinBox(c,-58,-190,116,300,56,'#8A2E22');RR(c,4,-160,30,120,14,'rgba(255,200,170,.16)')});const e=outc(P(l,0,.5)),y=(1-e)*520+3*sin(l*1.7);c.save();c.translate(0,y);const J=K.YOU.sleeve;K.sleeveArm(c,2050,1120,1290,470,330,J);N.glove(()=>at(c,1130,330,-.72,1.5,()=>{K.skinBox(c,-108,-196,216,250,80,K.YOU.skin);for(let i=0;i<4;i++)K.skinBox(c,-104+i*52,-330+[34,6,0,22][i],48,190,23,tone(K.YOU.skin,i%2?.92:1));at(c,120,-90,.75,1,()=>K.skinBox(c,-28,-130,56,170,27,K.YOU.skin))}));watch(c,1330,500,150+6*l/d,l);c.restore()});
O('o9',(c,l,d)=>{back(c,l,.5);const k=3.1+.3*l/d;N.photo(c,l,{...at2(N.LAMP,k,960,190),hold:0});add(c,()=>{glow(c,960,190,520+40*sin(l*2),'#FFE9C0',.5);glow(c,960,190,160,'#FFFFFF',.85)})});
// ---------------- the doorway
const lamp=(c,l,o={})=>{const y=o.ay||400;W.beam(c,1360,660,930,y,22,290,.10);N.glove(()=>K.pov.torch(c,{t:l,ax:930,ay:400,on:0,...o}))};
// he stands with his back to us, and on "looks back" his head turns over his shoulder
const lk=(l,t)=>.54*ss(P(l,t,t+.42));
D3('c4',(c,l,d)=>N.doorway(c,l,d,0,{hb:lk(l,said('c4','LOOKS')-.12)}));
D3('c4_2',(c,l,d)=>{N.doorway(c,l,d,0,{z:.12,mine:.5,hb:.54*(1-ss(P(l,d-.55,d-.1)))});lamp(c,l)});
D5('e10',(c,l,d)=>N.doorway(c,l,d,1,{hb:lk(l,said('e10','LOOKS')-.12)}));
D5('e10_2',(c,l,d)=>{N.doorway(c,l,d,1,{z:.12,mine:.5,hb:.54*(1-ss(P(l,d-.55,d-.1)))});lamp(c,l)});
D7('g8',(c,l,d)=>N.doorway(c,l,d,2,{hb:lk(l,said('g8','LOOKS')-.12)}));
D7('g8_2',(c,l,d)=>{const e=ss(P(l,.45,1.5)),a=[lerp(300,355,e),lerp(-740,-1290,e)],b=[lerp(420,760,e),lerp(-300,-2100,e)];N.doorway(c,l,d,2,{z:.1,hb:.54*(1-ss(P(l,.05,.45))),rh:{x:a[0],y:a[1],k:'fist',f:q=>at(q,0,16,atan2(b[1]-a[1],b[0]-a[0]),.62,()=>K.torch(q))},torch:[lerp(.1,.45,e),lerp(1.3,2.0,e),-2.4,2.9+.4*e,.74+.12*e],f:R=>R.over(()=>{const q=R.at(.05+a[0]/1000+.05*e,-a[1]/1000+.10*e,-2.9);W.beam(c,q.x,q.y,lerp(q.x+60,q.x+330,e),lerp(q.y+260,q.y-420,e),8,150,.05+.24*e);add(c,()=>glow(c,q.x,q.y,60,'#FFDFA8',.5*e))})})});
D9('i1',(c,l,d)=>N.doorway(c,l,d,2,{he:0,mine:.7,dust:34,da:.45}));
D9('i1_2',(c,l,d)=>{N.doorway(c,l,d,2,{he:0,mine:.8,z:.95,dust:40,da:.55,torch:[.1,1.35,-2.4,2.2,1.15]});lamp(c,l,{ay:430})});
D9('i6',(c,l,d)=>{N.doorway(c,l,d,2,{he:0,z:1.05,mine:.8,dust:36,torch:[0,1.4,-2.5,2.1,.9]});c.fillStyle=`rgba(8,3,5,${.10+.10*sin(l*1.1)**2})`;c.fillRect(0,0,1920,804)});
D9('i6_2',(c,l,d)=>{const e=ss(P(l,.05,1.6));N.doorway(c,l,d,2,{he:0,z:1.75,mine:.9,dust:30,torch:[0,1.4,-2.5,2.1,.95]});N.glove(()=>K.pov.reach(c,{t:l,x:1060-46*P(l,1.6,d),y:440-30*P(l,1.6,d),k:e,kind:'open',from:1560}))});
// from the other side: your light stands in the doorway and does not come closer
const other=(c,l,d,z,k)=>{W.ruin(c,[-.12,1.35,2.6-z,0,1.12,-2.4,52],{t:l,seed:23,w:2.6,d:7,h:2.4,wall:'#5A4636',rubble:1,amb:'#0E0A0B',deep:(q,R)=>{R.poly([[-1.4,0,-4.6],[1.4,0,-4.6],[1.4,2.8,-4.6],[-1.4,2.8,-4.6]],'#2A1B14')}},R=>{R.light(.1,1.1,-2.9,1.9,'#FFD49A',.72*k);R.light(.2,.3,-1.0,2.0,'#FFD49A',.34*k);R.card(0,0,-3.3,g=>K.person(g,{who:'you',t:l,out:'hoodie',col:'#7A2A20',pants:'#1E1B24',shoes:'#A8997E',hands:[null,{x:250,y:-960,k:'fist',f:q=>at(q,0,6,-1.15,.62,()=>K.torch(q))}],h:{skin:'#74261C',hair:'hood',capCol:'#7A2A20'},face:c=>{F(c,[[-300,330],[-322,0],[-280,-290],[-116,-420],[116,-420],[280,-290],[322,0],[300,330],[0,390]],'#6A231B');F(c,[[-206,250],[-226,10],[-190,-210],[-80,-300],[80,-300],[190,-210],[226,10],[206,250],[0,320]],'#080405');brush(c,[[-250,-240],[-290,0],[-262,260]],16,'#A8452F')}}),{sh:1});R.over(()=>{const q=R.at(.33,1.02,-3.15),f=(.92+.08*sin(l*5))*k;add(c,()=>{glow(c,q.x,q.y,260,'#FFD79A',.42*f);glow(c,q.x,q.y,34,'#FFFFFF',.95*f)});W.beam(c,q.x,q.y,q.x+150,760,10,330,.12*k)})});N.dust(c,l,30,.4*k)};
D9('i12',(c,l,d)=>other(c,l,d,.18*l/d,1));D9('i12_2',(c,l,d)=>other(c,l,d,.18+.12*l/d,1-.28*ss(P(l,.6,d))));
// ---------------- the room of the photo
D7('g11',(c,l,d)=>N.room7(c,{t:l,cam:[0,1.45,2.5-.12*l/d,.35,.75,-2,56],torch:[-.7,1.3,-.6,2.9,1.25]}));
D7('g11_2',(c,l,d)=>{N.room7(c,{t:l,cam:[0,1.45,2.48-.1*l/d,.3,.92,-2,58],torch:[-.8,1.3,-.8,2.9,1.0]},R=>R.base.push(()=>{const v=P(l,.1,.9),u=v*v*(3-2*v),x=-1.2,a=R.at(x,.02,-2.68),k=a.m/1000*(1.16-.14*u);c.save();c.globalAlpha=.75*u;c.translate(a.x,a.y);c.scale(k,k);K.youShadow(c,{t:l,hands:[null,{x:240,y:-900,k:'fist'}]},.85);c.restore()}))});
D8('h7',(c,l,d)=>N.room7(c,{t:l,cam:[0,1.45,2.5-.2*l/d,.35-.5*l/d,.8,-2,56-5*l/d],torch:[-1.1,1.4,-.9,2.6,1.25],foot:{dull:.8}}));
D8('h8',(c,l,d)=>{N.room7(c,{t:l,cam:[.05,1.45,2.2,.45,.75,-2,58],torch:[.2,1.3,-.6,2.8,1.1],foot:{dull:.8}});c.fillStyle='rgba(8,3,5,.28)';c.fillRect(0,0,1920,804);const e=outc(P(l,0,.5));N.photo(c,l,{x:760,y:400+(1-e)*640,k:.5+.02*l/d,r:-.04})});
D8('h8_2',(c,l,d)=>{N.room7(c,{t:l,cam:[.05,1.45,2.2,.45,.75,-2,58],torch:[.2,1.3,-.6,2.8,1.1],foot:{dull:.8}});c.fillStyle='rgba(8,3,5,.28)';c.fillRect(0,0,1920,804);const u=P(l,.05,.55),e=ss(u),sx=max(.03,abs(cos(e*PI)));N.photo(c,l,{x:760+60*sin(e*PI),y:400,k:.52+.10*ss(P(l,.55,1.4)),r:-.04+.06*sin(e*PI),sx,back:e>.5?1:0})});
// ---------------- the arch
const tw=(o={})=>g=>K.person(g,{...o});
const HI='#E8E4DA',VE='#C96A1E';
const worker=(l,i,o={})=>g=>K.person(g,{who:'worker',t:l+i*1.7,out:'overall',back:1,col:o.col||['#3E5468','#5A4A3E','#46584E','#6A4A34'][i%4],pants:'#2E333B',...o,h:{hair:'cap',capCol:HI,hairCol:'#2A211C',skin:K.SKIN.light,...o.h}});
const truck=(R,x,z,col='#B3261F')=>{const b=(a,y,e,w,h,d,q)=>R.box(x+a,y,z+e,w,h,d,q,{id:'truck',sh:0});R.one('truck',()=>{b(0,.9,-1.4,2.5,2.6,6,tone('#8A8E8C',1));b(0,.7,2.7,2.4,2.4,2,col)})};
const birch=(c,x,y,h,s,col='#2A2624')=>{const br=(a,b,l,r,w,n)=>{const e=a+cos(r)*l,f=b+sin(r)*l;LN(c,[[a,b],[e,f]],w,col);if(n>0)for(let i=0;i<3;i++)br(lerp(a,e,.45+.25*i),lerp(b,f,.45+.25*i),l*lerp(.42,.62,hsh(i*3+n,s)),r+(i%2?1:-1)*lerp(.35,.8,hsh(i+n*5,s+1)),w*.55,n-1)};br(x,y,h*.55,-PI/2+(hsh(s,2)-.5)*.12,h*.035,3);br(x,y-h*.5,h*.45,-PI/2+(hsh(s,3)-.5)*.3,h*.022,3)};
const DAY={sky:['#77828A','#C4C6BE'],ground:'#5E594E'};
D1('a6',(c,l,d)=>{const u=l/d;N.arch(c,[0,1.75,980-10*u,40,58,0,30],{t:l,...DAY,treeK:1.6,vig:.4,ruin:0,norails:1,before:R=>{R.poly([[-4.2,.02,990],[4.2,.02,990],[4.2,.02,200],[-4.2,.02,200]],'#48464A');for(let i=0;i<40;i++){const z=975-i*9-hsh(i,2)*4,x=lerp(-3.8,3.2,hsh(i,3));R.poly([[x,.03,z],[x+lerp(.3,1.4,hsh(i,4)),.03,z-.2],[x+.6,.03,z-1.2]],'#2E2C2C',.8)}}});
 for(const[x,h,s]of[[140,780,3],[420,560,5],[1530,600,8],[1800,820,11],[640,300,13],[1300,330,15],[1180,220,17],[735,215,19]])birch(c,x-(x-960)*-.03*u,640+h*.06,h,s,h>500?'#1E1918':'#3A3532')});
D1('a6_2',(c,l,d)=>{N.arch(c,[1.0,.55,905,.1,3.2,862,36],{t:l,...DAY,treeK:1.5,vig:.4,ruin:0,norails:1,before:R=>{R.poly([[-4.2,.02,915],[4.2,.02,915],[4.2,.02,200],[-4.2,.02,200]],'#4A484B');for(let i=0;i<46;i++){const z=902-i*.9-hsh(i,2)*.4,x=lerp(-3.8,3.6,hsh(i,3)),k=.5;R.poly([[x,.03,z],[x+lerp(.3,1.8,hsh(i,4))*k,.03,z-.1],[x+.5*k,.03,z-.5*k]],'#262425',.85)}for(let i=0;i<30;i++){const x=(i%2?1:-1)*(4.2+hsh(i,5)*1.4),z=902-i*1.1,q=R.at(x,0,z);if(q.z>.4)for(let j=0;j<6;j++)LN(c,[[q.x+(j-3)*q.m*.05,q.y],[q.x+(j-3)*q.m*.09,q.y-q.m*lerp(.12,.4,hsh(j,i))]],max(1.5,q.m*.012),'#6E6844')}},after:R=>{for(const[x,z,h,s]of[[-8,850,11,3],[8.5,846,12,8],[-10,826,12,5],[11,820,13,11],[7.2,872,10,15],[-7.4,876,10,13]]){const q=R.at(x,0,z);birch(c,q.x,q.y+4,h*q.m,s,z>860?'#1E1918':'#3A3532')}}},R=>{const w=K.walk(R,[.2,898.2],[.2,890],l,{speed:1.15});R.card(w.x,0,w.z,g=>K.youBack(g,{t:l,...w.p,h:{skin:'#74261C'}}),{sh:1})})});
D2('b1',(c,l,d)=>N.arch(c,[-150+4*l/d,2.2,330-6*l/d,-10,62,40,62],{t:l,...DAY,vig:.4},R=>truck(R,-78,140)));
// the statue as a pale flat shape: only for its size (93 m with the pedestal)
const statue=(c,x,y,m,a)=>{c.save();c.globalAlpha=a;c.translate(x,y);c.scale(m,-m);c.fillStyle='#EFE9D8';c.strokeStyle='#EFE9D8';const f=p=>{c.beginPath();p.forEach((q,i)=>i?c.lineTo(...q):c.moveTo(...q));c.closePath();c.fill()};f([[-14,0],[14,0],[12,18],[9,18],[8,44],[10,47],[-10,47],[-8,44],[-9,18],[-12,18]]);f([[-6.5,47],[6.5,47],[5.6,64],[4.6,74],[2,78],[-2.4,78],[-4.4,72],[-6,60]]);f([[2,76],[4.6,74],[7.4,86],[5.6,87]]);f([[5.2,86.4],[8,86.4],[7.4,88.4],[5.8,88.4]]);f([[6.6,93],[5.5,90],[6.2,88.4],[7.2,88.4],[7.8,90.2]]);f([[-4,74],[-1,73],[-3,62],[-6.4,63]]);c.beginPath();c.arc(-.3,80.4,2.3,0,TAU);c.fill();for(let i=0;i<7;i++){const q=PI*(.12+.76*i/6);f([[-.3+cos(q-.1)*2.2,81+sin(q-.1)*1.8],[-.3+cos(q+.1)*2.2,81+sin(q+.1)*1.8],[-.3+cos(q)*4.8,81+sin(q)*4.4]])}c.restore()};
D2('b1_2',(c,l,d)=>{const cam=[-30,26,560-4*l/d,-34,56,0,42];N.arch(c,cam,{t:l,...DAY,vig:.4},R=>{R.over(()=>{const q=R.at(-172,0,84);statue(c,q.x,q.y,q.m,.35+.6*ss(P(l,0,.3)));const y=R.at(0,93,84).y;c.save();c.setLineDash([16,12]);c.globalAlpha=.8*ss(P(l,.35,.8));c.strokeStyle='#F2D9A0';c.lineWidth=4;c.beginPath();c.moveTo(q.x-40,y);c.lineTo(R.at(110,93,84).x,y);c.stroke();c.restore()})})});
D2('b2',(c,l,d)=>N.arch(c,[-9,1.8,170-1.2*l/d,-6,6.6,128,70],{t:l,...DAY,hull:0,norails:1,treeK:1.4,vig:.45,hole:1},R=>{for(let i=0;i<4;i++){const x0=[-9.4,-5.6,-2.2,-7.2][i],z0=[150,154,147,139][i],w=K.walk(R,[x0,z0],[x0+[-.4,2.6,5.2,.6][i],z0+26],l+.2,{speed:1.5,run:1});R.card(w.x,0,w.z,g=>W.suit(g,{t:l+i,cap:1,who:'runner '+i,...w.p}),{sh:1})}R.card(-10.6,0,164.6,g=>{W.suit(g,{t:l,cap:1,who:'the one with the watch',hands:[{x:-30,y:-1130,k:'fist'},null],head:{ly:1,look:-.1,turn:-.1}});RR(g,-150,-1158,34,76,10,'#2A2422');EL(g,-133,-1120,44,44,'#D8D2C4');EL(g,-133,-1120,34,34,'#F6F1E4');LN(g,[[-133,-1120],[-133,-1144]],6,'#1E1614');LN(g,[[-133,-1120],[-116,-1112]],6,'#B3261F')},{sh:1})}));
D2('b2_2',(c,l,d)=>{const r=said('b2_2','ROLLED');const e=ss(P(l,min(.8,r-.5),d-.02));N.arch(c,[-250+8*l/d,74,300-8*l/d,-10,24,-40,58],{t:l,...DAY,zs:lerp(-300,-22,e),end:0,vig:.4,trees:1})});
const IN={hole:1,inside:1,ground:'#5A564F',norails:0};
D2('b3',(c,l,d)=>N.arch(c,[-46+5*l/d,14,150-8*l/d,4,40,-20,74],{t:l,...IN,vig:.4}));
D2('b3_2',(c,l,d)=>N.arch(c,[34-4*l/d,5,92-4*l/d,6,44,0,70],{t:l,...IN,vig:.4}));
D9('i8',(c,l,d)=>N.arch(c,[-7.4,2.1,190.4-.7*l/d,-2,17,0,74],{t:l,...IN,crane:{x:-30,y:36,h:66},hole:1,vig:.4},R=>[[-9.4,184.6,0],[-7.7,184,1],[-6.2,184.4,2]].forEach(([x,z,i])=>R.card(x,0,z,worker(l,i,{h:{hair:'cap',capCol:HI,look:.2,ly:-.6}}),{sh:1}))));
D9('i8_2',(c,l,d)=>N.arch(c,[25-1.2*l/d,17.5,63-4.5*l/d,25,18.6,20,50],{t:l,...IN,hole:1,vig:.5}));
// a row of workers: the first ones solid, the last ones only an outline
const OC=document.createElement('canvas');OC.width=700;OC.height=1100;const og=OC.getContext('2d');
const chalk=(g,f,a)=>{og.setTransform(1,0,0,1,0,0);og.globalCompositeOperation='source-over';og.clearRect(0,0,700,1100);const w=K.WORLD?K.WORLD.quiet:0;for(let k=0;k<12;k++){const q=k/12*TAU;og.save();og.translate(350+cos(q)*7,1040+sin(q)*7);og.scale(.5,.5);K.shadowOf(og,f,1,'#F2EDE0');og.restore()}og.globalCompositeOperation='destination-out';og.save();og.translate(350,1040);og.scale(.5,.5);K.shadowOf(og,f,1,'#000');og.restore();g.save();g.globalAlpha*=a;g.drawImage(OC,-700,-2080,1400,2200);g.restore()};
const crew=(c,l,cam,o={})=>N.arch(c,cam,{t:l,...IN,vig:.4},R=>{for(let i=0;i<15;i++){const x=-7.4+i*.95,z=176.6+(i%2)*.3,s=i<9?1:0;R.card(x,0,z,g=>{const f=worker(l,i);if(s){g.save();if(s<1)g.globalAlpha=1;f(g);g.restore()}else chalk(g,f,i<12?.95:.7)},s?{sh:1}:{})}});
D9('i9',(c,l,d)=>crew(c,l,[-4.7,1.95,181.8-.5*l/d,-1,7,80,66]));
D9('i9_2',(c,l,d)=>crew(c,l,[1.0,1.85,181.4-.4*l/d,5,6,100,62]));
// one picture that does not move: snow, grass, snow again
const SE=[{sky:['#8A949C','#D4D8D6'],ground:'#E4E6E2',k1:'#E9EEEE'},{sky:['#7F9CAE','#D2DAD0'],ground:'#66743F',k1:'#E4EAEA',treeT:.8},{sky:['#8A949C','#D4D8D6'],ground:'#E4E6E2',k1:'#E9EEEE'}];
const sea=i=>A.memo('season'+i,1920,804,g=>{N.arch(g,[-210,16,520,-20,40,0,44],{...SE[i],vig:.35});if(i!=1)for(let k=0;k<140;k++)EL(g,hsh(k,1)*1920,hsh(k,2)*804,2+2.4*hsh(k,3),2+2.4*hsh(k,3),'rgba(255,255,255,.8)')});
[0,1,2].forEach(sea);
D9('i7',(c,l,d)=>{c.drawImage(sea(0),0,0);const a=ss(P(l,d*.24,d*.42)),b=ss(P(l,d*.62,d*.80));if(a){c.save();c.globalAlpha=a;c.drawImage(sea(1),0,0);c.restore()}if(b){c.save();c.globalAlpha=b;c.drawImage(sea(2),0,0);c.restore()}});
// the last picture
O('z11',(c,l,d)=>{const e=said('z10','XX')||0,u=P(l,0,d),end=P(l,d-2.1,d-.5);N.arch(c,[-190,2.4,625-40*u,-10,52,0,40],{t:l,sky:['#04060C','#1B1A22'],ground:'#17161A',k0:'#1A1D24',k1:'#6E7480',stars:1,treeT:.25,vig:.55,sun:[-.7,.71],after:R=>{for(const x of[-104,-60,64,106]){const q=R.at(x,3,82);add(c,()=>{glow(c,q.x,q.y,70,'#FFC879',.7);glow(c,q.x,q.y,14,'#FFF3D0',.9)})}}});if(end){c.fillStyle=`rgba(3,2,4,${end})`;c.fillRect(0,0,1920,804)}});
// ---------------- the steel door
// inside, looking back at the heavy steel door. a: how far the leaf stands open, 0 shut … 1.75 wide open. Its hinge is on the left.
const steel=(c,l,cam,a)=>{const DW=1.5,DH=2.25,H=-DW/2,Z=-3.5,k=clamp((1-cos(min(a,PI/2)))/1),lit=a<.02?0:lerp(.12,1,min(1,a/1.2));
 W.ruin(c,cam,{t:l,seed:23,w:3.4,d:7,h:2.7,door:0,lamps:0,rubble:0,amb:'#121318',deep:undefined},R=>{
  R.light(0,1.2,-2.4,3.2,'#DCE8EE',.85*lit);R.light(0,.2,-.4,2.6,'#DCE8EE',.5*lit);R.light(0,1.4,1.4,3,'#8FA2AE',.12+.10*lit);
  R.on('back',q=>{q.rect(H-.16,0,DW+.32,DH+.16,'#2E3136');q.rect(H-.10,0,DW+.20,DH+.10,'#4A4F55')});
  R.opening('back',0,0,DW,DH,{id:'the way in',bg:()=>{const z=-9;R.poly([[-5,0,z],[5,0,z],[5,6,z],[-5,6,z]],'#DCE3E2');R.poly([[-5,0,z],[5,0,z],[5,1.1,z],[-5,1.1,z]],'#A9B0AC');R.poly([[-5,0,-3.5],[5,0,-3.5],[5,0,z],[-5,0,z]],'#B9BDB6')}});
  // the light on the floor: from the free edge of the leaf to the right post
  if(a>.02){const ex=H+cos(a)*DW,ez=Z+sin(a)*DW,x0=a<PI/2?min(DW/2,ex):H,L=(x,z)=>x+(x-0)*.34*(z-Z)/3;R.floor(q=>{for(const[e,al]of[[.10,.10],[.05,.14],[0,.22]]){const z1=2.6;q.poly([[max(H,x0)-e,3.5],[DW/2+e,3.5],[L(DW/2,z1)+e*2,-z1],[L(max(H,x0),z1)-e*2,-z1]],'#DDE6E6',al)}})}
  // you, one step inside, against the light: only a dark shape
  if(a>.02)R.card(.16,0,-1.95,g=>K.shadowOf(g,q=>K.person(q,{who:'you',t:l,back:1,out:'hoodie',h:{hair:'hood'}}),1,'#0C0B0E'),{sh:0});
  if(a<.02)R.card(.16,0,-1.95,g=>K.shadowOf(g,q=>K.person(q,{who:'you',t:l,back:1,out:'hoodie',h:{hair:'hood'}}),1,'#08070A'),{sh:0});
  // the leaf
  const ca=cos(a),sa=sin(a),pt=(u,y,o=0)=>[H+ca*u*DW-sa*o,y,Z+.03+sa*u*DW+ca*o],face=(u0,u1,y0,y1,col,al)=>R.poly([pt(u0,y0,.07),pt(u1,y0,.07),pt(u1,y1,.07),pt(u0,y1,.07)],col,al),sh=lerp(.42,1,clamp(sa*.9));R.obj.push({k:R.v([H+ca*DW/2,1.1,Z+sa*DW/2])[2],f:()=>{
   R.poly([pt(1,0,0),pt(1,0,.07),pt(1,DH,.07),pt(1,DH,0)],tone('#8A949C',.5+.6*lit));R.poly([pt(0,0,0),pt(1,0,0),pt(1,DH,0),pt(0,DH,0)],tone('#7E8890',.55));face(0,1,0,DH,tone('#5E6870',sh));face(.06,.94,.08,DH-.08,tone('#6E7982',sh));for(const y of[.55,1.12,1.70])face(.06,.94,y,y+.07,tone('#4A535A',sh));for(let i=0;i<7;i++)for(const u of[.03,.97])R.poly([pt(u-.012,.12+i*.33,.075),pt(u+.012,.12+i*.33,.075),pt(u+.012,.17+i*.33,.075),pt(u-.012,.17+i*.33,.075)],tone('#A5AEB4',sh));face(.84,.88,.95,1.42,tone('#C98A3A',sh))}});
  R.solid('steel door',[[H,Z],[H+ca*DW,Z+sa*DW],[H+ca*DW-sa*.07,Z+sa*DW+ca*.07],[H-sa*.07,Z+ca*.07]],0,DH,{});
 })};
D2('b4',(c,l,d)=>steel(c,l,[.55,1.5,2.1-.25*l/d,.02,1.18,-3.4,58],1.62));
D2('b4_2',(c,l,d)=>{const r=said('b4_2','SHUT')+.30,e=P(l,.10,r)**2.2;steel(c,l,[.55,1.5,1.85-.08*l/d,.02,1.18,-3.4,58],1.62*(1-e));const b=P(l,r-.02,r+.05);if(b){c.fillStyle=`rgba(4,3,5,${.5*b})`;c.fillRect(0,0,1920,804)}});
D2('b6',(c,l,d)=>{c.fillStyle='#050406';c.fillRect(0,0,1920,804);const k=1.04+.05*l/d;at(c,960,470,0,k,()=>{add(c,()=>{glow(c,0,150,520,'#BFD0D8',.13);RR(c,-300,146,600,7,3,'#EAF2F2');c.save();c.translate(0,150);c.scale(3.4,.5);glow(c,0,0,130,'#DCE8EC',.4);c.restore()});F(c,[[-330,156],[330,156],[520,330],[-520,330]],'rgba(190,206,212,.10)');RR(c,-352,-420,8,560,2,'rgba(150,165,172,.10)');RR(c,344,-420,8,560,2,'rgba(150,165,172,.10)')})});
D2('b6_2',(c,l,d)=>W.ruin(c,[.1,1.6,6.6,0,1.3,-4,46],{t:l,seed:14,w:2.8,d:14,h:2.6,amb:'#070608',door:0},R=>{const w=K.walk(R,[.05,-3.2],[.05,-6.2],l,{speed:.8});R.light(w.x+.15,.7,w.z-1.1,1.7,W.PAL.warm,.75);R.card(w.x,0,w.z,N.guide(l,{...w.p}),{sh:1});R.over(()=>{const q=R.at(w.x+.24,.8,w.z-.2),b=.8+.2*sin(l*9);add(c,()=>{glow(c,q.x,q.y,130,'#FFDFA8',.5*b);glow(c,q.x,q.y,22,'#FFFFFF',.9*b)})})}));
