// ltk-009, part c: lines 75 to 111. Read BRIEF.md first
import*as K from'./kit.js';const{shot,D,DP,DN,N,CO,LA,MA,voice,moods,arms,walk,said,hop,put,ink,line,tube,rr,ov,poly,sp,text,INK,dark,light,ALL,BELOW,BIRD,BLOW,BLUELIGHT,BOAT,CAPS,CARD,CASE,CASECH,CC,CLAP,CROWD,DADK,DOG,DUO,EATS,FEET,FIGHT,FOLK,GIANT,GOAT,INBED,INWATER,LADDER,LADY2,LIVE,LR,MAP,MITT,NB,NIGHT,NIGHTBED,OLD4,RAFT,ROOF,SIDEPOOL,SILL,SITD,SMALL,SPLASH,SUNH,SUNH2,SUNLIGHT,SUNM,THIEF,THUMB,TORN,TOWER,TOWER2,TOWERS,TVF,TW,TWO,TWR,WIND,Y,bowP,cam,cardP,cl,cornerP,dark2,flake,goat,lockers,mapP,pool,raft,rain,snowF,studio,suitcase,tcloud,town,tsun,tube2,tube3,waterfall,whistleP,windowView}=K;
const{lg,rg,winB,pic3,books3,plant3,cloud3,sky3,winS,tree3}=K.T;
// ==================== what only this part needs ====================
const NL={key:'#BFD4FF',rim:'#BFE4FF',dk:'#120A4A',shade:.5,rimA:.7,warm:.06,amb:['#1B1560',.3],sa:.4,tint:[['#4A6BFF',.25],['#1A0B5A',.35]],vig:.42};
// the light of the little sun at x,y in the dark room. dir = the side of the figures that gets it
const WARM=(S,x,y,o={})=>{SUNLIGHT(S,x,y,o.k??1,o.R??900);S.light={...S.light,dir:o.dir||[0,-1],amb:['#3A1D66',o.amb??.1],warm:.24,shade:o.shade??.24,vig:.4}};
// ---------- Dad's pajamas: little suns, wooden slippers. gl:{l:angle,r:angle} = oven gloves on the hands (angle: where the finger tips go, 0 = up)
const clog=(c,s)=>put(c,0,0,0,[s,1],c=>{ink(c,sp([[-27,1],[-31,-20],[-14,-34],[10,-33],[34,-19],[43,-5],[36,2]]),'#D9A062',{lw:6,hi:.22});ink(c,sp([[-22,-24],[-8,-35],[9,-32],[2,-23],[-12,-19]]),'#7A4A2C',{lw:4,sh:0});line(c,[[6,-12],[30,-9]],3,'#A06A3C')});
const PJS=[[-33,-34],[30,-40],[-26,16],[33,10],[-40,54],[22,52]];
const suns=(c,m)=>{for(const[x,y]of PJS)put(c,x+m,y,x,.17,c=>{for(let i=0;i<8;i++){const a=i*.785;line(c,[[cos(a)*50,sin(a)*50],[cos(a)*78,sin(a)*78]],16,'#FFD93B')}c.fillStyle='#FFD93B';c.fill(ov(0,0,40))})};
const GL=(h,a=0,s=.86)=>({h,front:1,f:c=>put(c,0,0,a,[h=='l'?-s:s,s],c=>{c.translate(0,-52);MITT(c)})});
const PJ=(S,x,y,o={})=>{const t=o.t||0,sit=o.pose=='sit',tq=ss(clamp((abs(t)-.08)/.24)),dr=t>=0?1:-1,g=o.gl||{};return DP(S,x,y,{mood:'ok',...o,held:[{h:'b',f:c=>suns(c,t*22)},...(o.pose=='walk'?[]:[{h:'b',y:0,f:c=>{for(const s of[-1,1])put(c,s*(sit?32:33+(o.pose=='crouch'?9:0))+(sit?dr*tq*98:0),-(o.feetUp||0),0,1,c=>clog(c,tq>.5?dr:s))}}]),...(g.l!==undefined?[GL('l',g.l)]:[]),...(g.r!==undefined?[GL('r',g.r)]:[]),...(o.held||[])]})};
const hnd=(S,x,y,px,py,a=-1.2,k='fist',s)=>[...K.toHand(S,x,y,px,py,{s}),a,k];
// ---------- your room, the window side. o.night, o.flood. Window x 700 to 1220, y 140 to 530, behind it a hill far away with the house of the mailman
const HILL=[1064,478];
const RW=(S,o={})=>{S.place='bedroom';S.floor=[750,1060];S.depth=null;const n=!!o.night;S.set('c_rw'+[n?1:0,o.flood?1:0],c=>{const G=K.room(c,{W:900,D:1500,H:800,wall:n?'#5C74B8':'#9CD0F2',panel:null,floor:'wood',f1:n?'#7A6590':'#D9A26C',pat:null,vx:960,...(n?{ceil:'#55619A',skirt:'#8E9AD0'}:{})}),p=G.p,k=q=>n?dark(q,.34):q;
 for(let i=0;i<34;i++){const a=p(-860+hsh(i,4)*1720,70+hsh(i,6)*680,1500);put(c,a[0],a[1],hsh(i)*6,.55+hsh(i,9)*.35,c=>{c.fillStyle='rgba(255,255,255,.42)';c.fill(poly([[0,-15],[4,-4],[15,0],[4,4],[0,15],[-4,4],[-15,0],[-4,-4]]))})}
 G.rug(0,1000,520,240,n?['#4C5FA0','#7E8FC8','#4C5FA0','#93A2D6']:['#F2B636','#FFF0C9','#F2B636','#FFFBEA'],{step:.14});
 const x=700,y=140,w=520,h=390,fr=n?'#C9D2F2':'#FFFDF6';c.save();c.filter='blur(9px)';c.fillStyle='rgba(44,24,104,.3)';c.fill(rr(x-20,y-10,w+54,h+50,6));c.restore();ink(c,rr(x-20,y-20,w+40,h+40,6),fr,{lw:7});c.save();c.clip(rr(x,y,w,h,3));c.fillStyle=lg(c,0,y,0,y+h*.8,...(n?['#0E1440','#25306F','#4A5AA0']:['#3E93E6','#86C8F7','#DDF2FF']));c.fillRect(x,y,w,h);if(n){for(let i=0;i<34;i++){c.fillStyle=`rgba(255,255,255,${.4+.6*hsh(i,3)})`;c.fill(ov(x+hsh(i,71)*w,y+hsh(i,72)*220,1.6+hsh(i,5)*2.4))}}else{c.fillStyle=rg(c,x+60,y+50,4,300,'rgba(255,250,215,.95)','rgba(255,240,190,0)');c.fillRect(x,y,w,h)}
  put(c,x-34,y+6,0,.40,c=>bowP(c));if(n){c.fillStyle='rgba(20,26,84,.62)';c.fillRect(x,y,w,h);for(let i=0;i<26;i++){c.fillStyle=`rgba(255,255,255,${.3+.6*hsh(i,3)})`;c.fill(ov(x+hsh(i,71)*w,y+hsh(i,72)*150,1.6+hsh(i,5)*2))}}
  c.fillStyle=n?'#2B3A70':'#A9D3C4';c.fill(sp([[x-60,y+h+60],[x-60,y+260],[x+120,y+236],[x+260,y+270],[x+430,y+240],[x+600,y+262],[x+600,y+h+60]]));if(o.flood){c.fillStyle=n?'#2F5A9E':'#5DBDEE';c.fillRect(x,y+300,w,h);for(let i=0;i<14;i++){const a=x+hsh(i,8)*w,b=y+318+hsh(i,9)*70;line(c,[[a,b],[a+22,b-5],[a+46,b]],4,n?'rgba(190,215,255,.5)':'#fff')}}else{c.fillStyle=n?'#26466A':'#86C96A';c.fill(sp([[x-60,y+h+60],[x-60,y+320],[x+200,y+296],[x+600,y+316],[x+600,y+h+60]]));for(let i=0;i<7;i++)put(c,x+20+i*38,y+338+hsh(i)*30,0,.3,c=>{ink(c,rr(-50,-70,100,70,3),k('#FFF1D6'),{lw:8});ink(c,poly([[-66,-66],[0,-120],[66,-66]]),k(['#D2553B','#4F7FC2','#8E5BC0'][i%3]),{lw:8})})}
  ink(c,sp([[HILL[0]-240,y+h+30],[HILL[0]-150,HILL[1]+22],[HILL[0]-30,HILL[1]-8],[HILL[0]+120,HILL[1]],[HILL[0]+260,HILL[1]+30],[HILL[0]+300,y+h+30]]),n?'#26466A':'#7CC65C',{lw:5});c.restore();
  for(const[a,b]of[[[x+152,y],[x+152,y+h]]]){line(c,[a,b],20,INK,0);line(c,[a,b],11,fr,0)}c.strokeStyle=INK;c.lineWidth=5;c.stroke(rr(x,y,w,h,3));ink(c,rr(x-44,y+h+14,w+88,24,5),fr,{lw:6});
 // left: a chest with a globe, right: shelf with books and a plant
 G.shade(-900,-560,1000,1400,280);G.box(-900,-660,0,300,1000,1420,k('#F6F1FA'),{});for(let j=0;j<2;j++)for(let i=0;i<2;i++){const z=1015+j*204,yy=22+i*138,f=G.q([-659,yy,z],[-659,yy+122,z],[-659,yy+122,z+186],[-659,yy,z+186]);c.fillStyle=k(['#FFC531','#5BB5E8','#E8705F','#6FC28A'][i*2+j]);c.fill(f);c.strokeStyle=INK;c.lineWidth=4;c.stroke(f)}
 const g=p(-780,300,1150);put(c,g[0],g[1],0,.7,c=>{tube(c,[[0,0],[0,-26]],12,'#C08A52',{lw:5});const Q=ov(0,-92,66);ink(c,Q,k('#4FA3E8'),{lw:7,hi:.2});c.save();c.clip(Q);c.fillStyle=k('#6FC28A');c.fill(sp([[-60,-120],[-20,-140],[0,-100],[-30,-70],[-62,-84]]));c.fill(sp([[10,-90],[50,-110],[70,-70],[30,-40]]));c.restore()});
 for(const[q,yy]of[[0,470],[1,300]]){const a=p(480,yy,1500),b=p(830,yy,1500);line(c,[a,b],18,INK,0);line(c,[a,b],10,k('#C98A4F'),0);if(q)plant3(c,b[0]-46,b[1]-6,.42,{pot:k('#E8705F'),seed:4,...(n?{g:['#16304A','#1D3D55','#285062','#356072','#4A7A85']}:{})});books3(c,a[0]+8,(q?b[0]-110:b[0]-30),a[1]-7,84,5+q)}},n?NL:undefined);if(!n)K.motes(S,220,200,1700,980,30)};
// the house of the mailman on the hill: k 0 = he sleeps, 1 = he sits up
const MAILH=(S,k,n)=>S.item(3,c=>{const f=q=>n?dark(q,.4):q;c.beginPath();c.rect(700,140,520,390);c.clip();put(c,HILL[0]+14,HILL[1]+6,0,1,c=>{ink(c,rr(-128,-176,256,180,4),f('#FFE0B0'),{lw:6});ink(c,poly([[-152,-170],[-92,-246],[92,-246],[152,-170]]),f('#D2553B'),{lw:6});const W=rr(-108,-152,216,128,5);ink(c,W,'#FFDB8A',{lw:6,sh:0});c.save();c.clip(W);c.fillStyle=rg(c,30,-130,4,150,'#FFF3C0','rgba(255,214,120,0)');c.fillRect(-110,-154,220,130);ink(c,rr(-106,-86,14,66,3),'#A8683C',{lw:4});ink(c,rr(-94,-50,200,40,6),'#FFFDF2',{lw:5});ink(c,rr(-90,-66,50,22,10),'#fff',{lw:4});
  const a=lerp(3.02,-1.45+6.283,ss(k)),px=-22,py=-54,hx=px+cos(a)*lerp(44,50,k),hy=py+sin(a)*lerp(44,50,k)-lerp(8,0,k);tube(c,[[px,py],[lerp(px,hx,.55),lerp(py,hy,.55)]],30,'#7FA8E8',{lw:4});
  c.save();c.translate(hx,hy);c.rotate(lerp(-1.25,0,ss(k)));ink(c,ov(0,0,23,24),'#F0C49A',{lw:5});for(const s of[-1,1])if(k>.5){c.fillStyle='#fff';c.fill(ov(s*8,-1,6.5,8));c.lineWidth=2.5;c.strokeStyle=INK;c.stroke(ov(s*8,-1,6.5,8));c.fillStyle=INK;c.fill(ov(s*8,-1,2.6))}else line(c,[[s*8-5,1],[s*8,4],[s*8+5,1]],3);if(k>.5)ink(c,ov(0,14,4,5),'#8C2638',{lw:2.5,sh:0});ink(c,sp([[-24,-9],[-22,-26],[0,-34],[22,-26],[24,-9],[0,-14]]),'#3F62B5',{lw:4});ink(c,sp([[-18,-12],[0,-17],[26,-12],[30,-6],[0,-9]]),'#2C4688',{lw:3});c.restore();
  ink(c,sp([[-34,-60],[10,-68],[60,-62],[104,-58],[106,-14],[-30,-14]]),'#4FA9E2',{lw:5});if(k<.3)text(c,'z',-52+sin(S.l*3)*4,-112,30,'#fff',{edge:7});c.restore();c.strokeStyle=INK;c.lineWidth=6;c.stroke(W)})});
// the two curtains. w 0..1 = the wind blows them to the right
const CURT=(S,n,w=0)=>S.item(4,c=>{const col=n?'#8A7440':'#F2B636',l=S.l;line(c,[[600,104],[1320,104]],20,INK,0);line(c,[[600,104],[1320,104]],11,'#C08A52',0);for(const a of[598,1322])ink(c,ov(a,104,15),'#E2AE6C',{lw:5});for(const s of[-1,1]){const x0=s<0?618:1196,W=106,P=(u,v)=>{const b=w*v*v*(250+34*sin(l*13+v*4+s))+w*sin(l*17-v*7)*13*v;return[x0+W*u*(1-.12*sin(v*3.1))+b+(1-w)*sin(l*1.1+v*2)*3*v,112+v*(492-w*150*v)]};const q=[];for(let i=0;i<=8;i++)q.push(P(0,i/8));for(let i=0;i<=3;i++)q.push([P(i/3,1)[0],P(i/3,1)[1]+(i%2?8:0)]);for(let i=8;i>=0;i--)q.push(P(1,i/8));ink(c,poly(q),col,{lw:7,hi:.18});for(const u of[.25,.5,.75])line(c,Array.from({length:7},(_,i)=>P(u,i/6.2)),5,dark(col,.24))}});
// ---------- your room, the side of the door
const RD=(S,o={})=>{S.place='bedroom';S.floor=[750,1060];S.depth=null;const n=!!o.night;S.set('c_rd'+(n?1:0),c=>{const G=K.room(c,{W:900,D:1500,H:800,wall:n?'#5C74B8':'#9CD0F2',panel:null,floor:'wood',f1:n?'#7A6590':'#D9A26C',pat:null,vx:960,...(n?{ceil:'#55619A',skirt:'#8E9AD0'}:{})}),p=G.p,k=q=>n?dark(q,.3):q;
 for(let i=0;i<34;i++){const a=p(-860+hsh(i,14)*1720,70+hsh(i,16)*680,1500);put(c,a[0],a[1],hsh(i)*6,.55+hsh(i,9)*.35,c=>{c.fillStyle='rgba(255,255,255,.42)';c.fill(poly([[0,-15],[4,-4],[15,0],[4,4],[0,15],[-4,4],[-15,0],[-4,-4]]))})}
 G.rug(0,1000,520,240,n?['#4C5FA0','#7E8FC8','#4C5FA0','#93A2D6']:['#F2B636','#FFF0C9','#F2B636','#FFFBEA'],{step:.14});
 // door with the lines of how tall you were
 ink(c,rr(1000,196,250,552,6),k('#FFFDF6'),{lw:8});ink(c,rr(1022,216,206,530,4),k('#E9A66A'),{lw:6});for(const[a,b]of[[240,150],[420,120],[570,140]])ink(c,rr(1050,a,150,b,8),k('#F2B97E'),{lw:4});ink(c,ov(1204,496,12),'#FFD34D',{lw:5});for(let i=0;i<5;i++)line(c,[[1258,690-i*46],[1288,690-i*46]],6,['#E8463A','#F2B636','#37A862','#4FA9E2','#8E5BC0'][i],0);
 // left: the shelf with toys, a drawing of the crooked rainbow, small flags
 for(const yy of[470,280]){const a=p(-820,yy,1500),b=p(-330,yy,1500);line(c,[a,b],20,INK,0);line(c,[a,b],12,k('#C98A4F'),0);books3(c,a[0]+10,a[0]+150,a[1]-8,88,yy%7+3);put(c,a[0]+230,a[1]-8,0,.6,c=>yy>300?(ink(c,ov(0,-42,42),k('#E8463A'),{lw:9}),line(c,[[-40,-42],[0,-30],[40,-42]],7,'#fff')):(ink(c,rr(-60,-50,110,40,8),k('#4FA9E2'),{lw:9}),ink(c,rr(-20,-90,50,44,8),k('#FFC531'),{lw:9}),ink(c,ov(-34,-8,14),INK,{lw:4}),ink(c,ov(26,-8,14),INK,{lw:4})));}
 pic3(c,740,200,190,140,c=>{c.fillStyle=k('#FFFDF2');c.fillRect(740,200,190,140);put(c,752,226,0,.115,c=>bowP(c));if(n){c.fillStyle='rgba(20,20,80,.3)';c.fillRect(740,200,190,140)}});
 G.shade(640,900,980,1420,300);G.box(700,900,0,250,1000,1420,k('#F2B636'),{});const b=p(790,250,1160);put(c,b[0],b[1],0,.8,c=>{ink(c,ov(0,-60,58),k('#FFFDF2'),{lw:8});for(const a of[0,2.1,4.2])ink(c,ov(cos(a)*34,-60+sin(a)*34,14),k('#3F62B5'),{lw:4})})},n?NL:undefined);if(!n)K.motes(S,220,200,1700,980,30)};
// ---------- the talk at night: both sit on cushions on the floor, the suitcase between them, the little sun lies on the oven gloves on a stool behind it (from line 84 to 101)
const cushion=(c,x,y,w,h,k)=>ink(c,sp([[x-w,y-4],[x-w*.96,y-h+4],[x,y-h-4],[x+w*.96,y-h+4],[x+w,y-4],[x,y+6]]),k,{lw:7,hi:.12});
const sunG=(c,l)=>{for(const s of[-1,1])put(c,s*36,-14,s*1.35,[s*.62,.62],c=>{c.translate(0,-50);MITT(c)});put(c,0,-72,sin(l*.7)*.12,.92+.02*sin(l*4),c=>tsun(c))};
const STOOL=(S,x=960,y=800,h=96,o={})=>{K.stool(S,'st',x,y,{h});if(o.sun!==0)S.prop('ls',x,y+1,h,c=>sunG(c,S.l),{on:'st'})};
const SY=[660,987],SD=[1275,982];
const TALK=(S,y={},da={},o={})=>{const n=o.n??1;(o.v=='D'?RD:RW)(S,{night:n,flood:o.flood??1});if(o.v!='D'){MAILH(S,0,n);CURT(S,n,o.w||0)}STOOL(S,960,800,96);
 S.solid('cy',560,760,986,40,c=>cushion(c,SY[0],986,112,44,'#F28A2E'),{dep:20});S.solid('cd',1150,1400,981,44,c=>cushion(c,SD[0],981,138,48,'#8E5BC0'),{dep:20});
 CASE(S,960,1010,0,{bulge:.4,glow:0,...o.c});
 Y(S,...SY,{pose:'sit',seat:40,mood:'ok',look:[.8,.3],t:.3,...y});PJ(S,...SD,{pose:'sit',seat:44,look:[-.8,.4],t:-.3,...da});if(n)WARM(S,960,640,o.light||{})};
// small lightning like fireflies out of the pocket at x,y. a = how many seconds they fly already
const BOLTS=(S,x,y,a=1,n=9,o={})=>{const L=[];for(let i=0;i<n;i++){const t=S.l+a-i*.17;if(t<0)continue;const u=min(1,t/1.5),d=(hsh(i,81)-.5)*(o.w||620),h=70+hsh(i,82)*(o.h||330),k=1-(1-u)*(1-u);L.push([x+d*k+sin(t*2.4+i)*22,y-h*k+cos(t*3+i*2)*14,min(1,t/.3)*(.34+hsh(i,83)*.2),sin(t*5+i)*.4,i])}S.air(c=>{for(const[a,b,s]of L){c.fillStyle=rg(c,a,b,2,150*s,'rgba(190,225,255,.75)','rgba(120,190,255,0)');c.fill(ov(a,b,150*s))}});S.over(c=>{for(const[a,b,s,r]of L)put(c,a,b,r,s*(o.s||1),c=>ink(c,poly([[16,-62],[-38,10],[-6,10],[-18,62],[40,-14],[6,-14]]),'#FFF3A8',{lw:11,sh:0}))})};
// the kitchen at night: the same picture in blue, the moon comes through the window
const NK=S=>{K.kitchen(S,{});const f=S.paint;S.airs=[];S.set('c_nk',c=>{f(c);c.save();c.globalCompositeOperation='multiply';c.fillStyle='#5260A8';c.fillRect(-400,-400,2900,2300);c.restore();winB(c,800,176,330,250,{cur:'#8A5A86',seed:2,time:'night'});c.save();c.globalCompositeOperation='screen';c.filter='blur(6px)';c.fillStyle='rgba(120,150,255,.30)';c.fill(poly([[800,700],[1130,700],[1330,1100],[700,1100]]));c.restore()},NL);K.beam(S,[[810,190],[1120,190],[1360,1060],[700,1060]],'#9DB8FF',.24)};
// ==================== the pictures ====================
shot('75a',(S,l,d)=>{NIGHT(S,{mood:'shock',noBlink:1,look:[.75,-.1],r:hnd(S,440,902,520,770,-1.4),l_:hnd(S,440,902,360,770,-1.4)});const k=P(l,.5,.72);if(k>0){SUNLIGHT(S,900,470,k,900);S.light={...S.light,amb:['#1B1560',lerp(.3,.08,k)],dir:[1,-.4]}}S.cam([470,615,3.0],[470,612,3.35])});
// the light of the sun throws his shadow on the wall, big
const SHADW=(S,x,y,k=1)=>S.bg(c=>{const w=1+sin(S.l*5)*.008;c.save();c.filter='blur(5px)';c.fillStyle=`rgba(16,8,62,${.42*k})`;c.translate(x,y);c.scale(1.75*w,1.75*w);c.beginPath();c.rect(-600,-420,1300,560);c.clip();c.fill(ov(0,-40,96,104));c.fill(ov(-98,-30,24,34));c.fill(ov(98,-30,24,34));c.fill(sp([[-70,40],[70,40],[96,90],[104,330],[-104,330],[-96,90]]));c.restore()});
// Dad caught: K.bedroom with your bed on the left, the open suitcase on the right
const CAUGHT=(S,da={},y={},o={})=>{K.bedroom(S,{night:1,bx:-160});SHADW(S,o.sx??930,o.sy??330);CASE(S,1360,1000,0,{open:1,s:.95});PJ(S,960,965,{mood:'shock',...da});if(o.you!==0)Y(S,330,902,{pose:'sit',seat:130,mood:'shock',noBlink:1,look:[.9,0],t:.3,...y})};
// the sun in both gloves in front of his chest
const BOTH=(S,x,y,px,py,o={})=>({r:hnd(S,x,y,px+58,py,-1.2),l_:hnd(S,x,y,px-58,py,-1.9),gl:{l:.5,r:-.5},...o});
const SUNP=(S,by,px,py,yy,k=.95,o={})=>S.prop('sun',px,yy+1,yy+1-py,c=>tsun(c,k),{mv:'held',by,...o});
shot('75b',(S,l,d)=>{const u=back(P(l,0,.3)),py=lerp(800,745,u);CAUGHT(S,{pose:'crouch',mood:'shock',noBlink:1,look:[-.5,0],t:-.12,...BOTH(S,960,965,960,py)});SUNP(S,'dad',960,py-88,965,1);WARM(S,960,660,{k:1.15,dir:[0,1]});S.cam([955,610,1.42],[955,604,1.62],{t1:.55})});
shot('76a',(S,l,d)=>{CAUGHT(S,{noBlink:1,look:[-.5,0],...BOTH(S,960,965,960,700)});SUNP(S,'dad',960,612,965,1);WARM(S,960,640,{dir:[0,-1]});const a=ss(P(l,.62,1.15)),b=ss(P(l,1.5,1.95));S.cam([960,lerp(lerp(740,880,a),665,b),lerp(2.1,2.2,a)+.1*l])});
shot('76b',(S,l,d)=>{const T=.62,n=floor(l/T),u=(l%T)/T,s=n%2?1:-1,yy=[700,700];const px=lerp(-s*92,s*92,u),py=-150*4*u*(1-u)*.62,dip=q=>14*max(0,1-abs(q)/.18);const L=700+(s<0?dip(1-u):dip(u)),R=700+(s>0?dip(1-u):dip(u));
 CAUGHT(S,{mood:moods(l,[0,'scared'],[1.2,'wow'],[2.0,'shock']),noBlink:1,look:[px/140,.8],nod:.5,r:hnd(S,960,965,1052,R,-1.2),l_:hnd(S,960,965,868,L,-1.9),gl:{l:.3,r:-.3}});S.prop('sun',960+px,966,966-(610+py),c=>tsun(c,.95),{mv:'flies',rot:px*.004});WARM(S,960+px,610+py,{dir:[0,-1]});S.cam([960,640,1.75],[960,625,1.95])});
shot('77a',(S,l,d)=>{K.bedroom(S,{night:1,bx:180});Y(S,640,902,{pose:'sit',seat:130,mood:'shock',noBlink:1,look:[.9,-.4],t:.3,talk:voice(S),r:arms(l,[0,'front'],[.12,[132,-150+sin(l*9)*3,-.12,'point'],.2])});PJ(S,1270,1050,{back:1,s:1.12,...{r:hnd(S,1270,1050,1475,760,-1.2,'fist',1.12),gl:{r:0}}});S.prop('sun',1475,1051,1051-668,c=>tsun(c,1.05),{mv:'held',by:'dad'});WARM(S,1300,600,{R:1100,dir:[1,-.4]});S.cam([800,600,1.55],[790,605,1.7])});
shot('77b',(S,l,d)=>{RD(S,{night:1});PJ(S,1010,965,{mood:'sus',noBlink:1,look:[-.9,.25],t:-.2,talk:voice(S),l_:arms(l,[0,'front'],[.12,[-158,-262+sin(l*9)*3,3.0,'fist'],.2]),r:hnd(S,1010,965,1235,650),gl:{l:arms(l,[0,0],[1,0])*0-1.6,r:0}});S.prop('sun',1235,966,966-560,c=>tsun(c,.98),{mv:'held',by:'dad'});WARM(S,1235,560,{dir:[1,-.4]});S.cam([1000,520,1.65],[1000,515,1.8])});
shot('77c',(S,l,d)=>{pool(S,{});D(S,960,985,{mood:'wow',look:[.45,-1],nod:-.6,...CARD(S,'dad',960,985,'l',790,690,'sun')});S.over(c=>{for(let i=0;i<16;i++){const u=(l*1.5+hsh(i))%1;c.fillStyle='#8FD8FA';c.strokeStyle=INK;c.lineWidth=3;const q=ov(860+hsh(i,2)*200,560+u*400,7,12);c.fill(q);c.stroke(q)}});GIANT(S,1230,250+sin(l*2)*10-60*ss(P(l,.7,d)),'rock',c=>tcloud(c,1.9,'#8E9AB8'),{k:.95,hy:-120});S.cam([1010,440,1.3],[1030,400,1.42])});
shot('78a',(S,l,d)=>{const u=ss(P(l,.35,1.0)),day=ss(P(l,.85,1.15));K.cellar(S,{});S.bg(c=>{put(c,1130,150,0,1,c=>{ink(c,rr(-16,-16,232,182,6),'#C9B8DA',{lw:7});c.save();c.clip(rr(0,0,200,150,3));for(const[t,a]of[['night',1],['day',day]]){c.globalAlpha=a;K.T.view3(c,0,0,200,150,{time:t})}c.restore();c.globalAlpha=1;line(c,[[100,0],[100,150]],10,INK,0);line(c,[[100,0],[100,150]],5,'#C9B8DA',0);c.strokeStyle=INK;c.lineWidth=5;c.stroke(rr(0,0,200,150,3))})});if(day>0)S.air(c=>{c.fillStyle=`rgba(255,226,150,${.22*day})`;c.fill(poly([[1130,150],[1330,150],[1500,1050],[900,1050]]))});
 CASE(S,1190,1005,0,{open:1,s:1.05});const py=lerp(610,790,u);PJ(S,890,960,{mood:moods(l,[0,'focus'],[.95,'proud']),look:[.8,lerp(-.1,.6,u)],t:.3,r:hnd(S,890,960,1090,py),gl:{l:3.14,r:.2}});S.prop('sun',1108,961,961-py+88,c=>tsun(c,.95),{mv:'held',by:'dad'});S.cam([1040,600,1.35],[1050,590,1.46])});
shot('78b',(S,l,d)=>{studio(S,{num:'1,826',sub:'DAYS RIGHT'});PJ(S,960,985,{mood:'proud',r:[92,-206,0,'fist'],l_:[-92,-206,0,'fist'],gl:{l:-.7,r:.7},up:hop(l,.42,.3,26)});S.cam([960,470,1.3],[960,460,1.42])});
shot('79a',(S,l,d)=>{FIGHT(S,l,1,'d');cam(S,900,560,1.4)});
shot('80a',(S,l,d)=>{FIGHT(S,l,0,'y');cam(S,700,620,1.4)});
shot('81a',(S,l,d)=>{FIGHT(S,l,1,'d');cam(S,960,480,1.8)});
shot('82a',(S,l,d)=>{FIGHT(S,l,0,'y');cam(S,570,630,1.9)});
shot('82b',(S,l,d)=>{const day=floor(l/.42)%2==0;K.bedroom(S,{night:day?0:1});CASE(S,520,985,0,{s:.95});cam(S,540,840,1.75)});
shot('84a',(S,l,d)=>{K.bedroom(S,{bx:-60});Y(S,760,960,{mood:'sus',look:[.6,0],talk:voice(S),...K.holds(S,'map','you',760,960,'r',1010,740,c=>ink(c,poly([[-110,-90],[60,-90],[66,-50],[96,-44],[100,-10],[130,0],[130,90],[-110,90]]),'#CFE7A4',{lw:7}))});cam(S,870,680,1.6)});
shot('85a',(S,l,d)=>{K.kitchen(S,{});GOAT(S,960,985,{s:1.5,bell:1,thread:[[0,-250],[60,-215],[74,-180],[30,-176]],tcol:'#A9D07A'});cam(S,960,560,1.8)});
shot('86a',(S,l,d)=>{DUO(S,{mood:'scared'},{},{c:{bulge:.6+.6*abs(sin(l*9))}});S.shake(.1,6,3);cam(S,960,820,1.6)});
shot('86b',(S,l,d)=>{DUO(S,{mood:'wow'},{mood:'focus',l_:[-210,-110,3,'fist']},{c:{crack:1,bulge:.9}});cam(S,960,640,1.35)});
shot('87a',(S,l,d)=>{DUO(S,{mood:'wow',talk:voice(S)},{mood:'ok'},{c:{crack:1,bulge:.9}});S.over(c=>{for(let i=0;i<7;i++){const x=880+i*28+sin(l*3+i)*16,y=850-((l*70+i*37)%190);put(c,x,y,sin(l*4+i)*.4,.24,c=>ink(c,poly([[14,-52],[-34,8],[-4,8],[-16,52],[36,-12],[4,-12]]),'#FFE98A',{lw:9}))}});cam(S,900,720,1.7)});
shot('87b',(S,l,d)=>{DUO(S,{},{mood:'soft',talk:voice(S),look:[-.5,.6]});cam(S,1280,470,1.9)});
shot('87c',(S,l,d)=>{DUO(S,{mood:'shock',noBlink:1,look:[.8,-.4]});cam(S,640,620,2.3)});
shot('89a',(S,l,d)=>{DUO(S,{},{mood:'soft',look:[0,1],talk:voice(S)});cam(S,1280,470,2.1)});
shot('90a',(S,l,d)=>{OLD4(S);if(l<.16)K.dim(S,.7,'235,240,255');S.shake(.05,12,5);cam(S,900,560,1.2)});
shot('90b',(S,l,d)=>{OLD4(S,{},{talk:voice(S)});cam(S,830,650,1.9)});
shot('91a',(S,l,d)=>{OLD4(S,{mood:'ok',talk:voice(S),look:[.2,-.8]});cam(S,940,500,1.9)});
shot('92a',(S,l,d)=>{OLD4(S);if(l<.16)K.dim(S,.7,'235,240,255');S.shake(.05,14,5);cam(S,900,560,1.35)});
shot('92b',(S,l,d)=>{OLD4(S,{},{mood:'wow',talk:voice(S),look:[.7,-.8]});cam(S,790,660,2.2)});
shot('93a',(S,l,d)=>{OLD4(S,{mood:'bored',talk:voice(S),look:[0,0],tilt:sin(l*6)*.07},{mood:'happy'});cam(S,880,560,1.7)});
shot('94a',(S,l,d)=>{THUMB(S,{slv:'#5BB5E8',kid:'#FFD93B',t:''});cam(S,960,540,1.05)});
shot('94b',(S,l,d)=>{K.living(S,{});DN(S,960,892,{pose:'sit',seat:120,mood:'yawny',look:[-.6,.5],talk:voice(S)});K.you(S,770,892,4,{as:'you4',s:.74,pose:'sit',seat:120,mood:'sleep'});cam(S,880,580,1.6)});
shot('94c',(S,l,d)=>{K.yard(S,{time:'eve',house:0,shed:0,wall:0});DP(S,900,960,{mood:'focus',look:[.7,-.6],...K.holds(S,'bc','dad',900,960,'r',1110,400,c=>{K.MITT(c,1.1);c.translate(0,-56);tcloud(c,.9,'#4A4F7A')})});cam(S,980,560,1.35)});
shot('95a',(S,l,d)=>{DUO(S,{mood:'soft',talk:voice(S),look:[.7,-.4]});cam(S,640,620,2.1)});
shot('96a',(S,l,d)=>{DUO(S,{},{mood:'soft',talk:voice(S),look:[-.7,.3]});cam(S,1280,470,2.1)});
shot('97a',(S,l,d)=>{K.bedroom(S,{bx:640,cover:0});DP(S,1130,902,{pose:'sit',seat:130,mood:'soft',look:[.2,.3]});Y(S,860,902,{pose:'sit',seat:130,mood:'soft',look:[-.2,.3]});cam(S,980,600,1.25)});
shot('97c',(S,l,d)=>{DUO(S,{mood:'shock',up:K.hop(l,.05,.3,50)},{mood:'shock',up:K.hop(l,.05,.3,40)},{c:{bulge:1.3}});S.shake(.05,10,6);cam(S,960,620,1.4)});
shot('97d',(S,l,d)=>{DUO(S,{mood:'scared',talk:voice(S)},{mood:'focus',l_:[-210+sin(l*30)*20,-120,3,'fist']});cam(S,900,680,1.5)});
shot('98a',(S,l,d)=>{DUO(S,{},{mood:'shock',talk:voice(S),r:arms(l,[0,'front'],[.8,'up']),l_:arms(l,[0,'front'],[.8,'up'])});cam(S,1270,500,1.6)});
shot('99a',(S,l,d)=>{DUO(S,{mood:'scared',look:[lerp(.9,-.9,P(l,.5,.8)),-.3]},{mood:'soft',look:[-.7,.2]});cam(S,900,600,1.35)});
shot('99b',(S,l,d)=>{studio(S,{});K.chair(S,'ch',960,960,{h:150});GOAT(S,960,962,{s:1.1,tie:1});cam(S,960,650,1.6)});
shot('99c',(S,l,d)=>{LADDER(S,{t:'night'});S.cam([960,700,1.15],[960,500,1.35])});
shot('100a',(S,l,d)=>{DUO(S,{},{mood:'soft',talk:voice(S),look:[.4,.4],...K.holds(S,'card','dad',1280,960,'r',1420,680,c=>K.cardP(c,'sun'))});cam(S,1300,520,1.7)});
shot('100b',(S,l,d)=>{DUO(S,{mood:'sad',talk:voice(S),look:[.8,-.4]});cam(S,640,620,2.0)});
shot('100c',(S,l,d)=>{DUO(S,{},{mood:'smirk',talk:voice(S),look:[-.7,.3]});cam(S,1280,460,2.1)});
shot('101b',(S,l,d)=>{DUO(S,{mood:'soft',look:[.9,-.4]},{mood:'soft'});cam(S,900,590,1.5)});
shot('101c',(S,l,d)=>{DUO(S,{mood:'ok',talk:voice(S),look:[.8,-.4],...K.holds(S,'sun','you',640,965,'r',800,700,c=>SUNM(c,.8))},{mood:'wow',look:[-.8,.3]});cam(S,760,640,1.8)});
shot('102a',(S,l,d)=>{windowView(S,{flood:1,bow:1});cam(S,960,600,1.12)});
shot('103a',(S,l,d)=>{K.bedroom(S,{bx:-400,bed:0});CASECH(S,1130,965);DP(S,1450,960,{mood:'ok',look:[-.8,.2]});Y(S,760,965,{mood:'puff',look:[.8,.3],t:.4});cam(S,980,650,1.5)});
shot('103b',(S,l,d)=>{town(S,{bow:1});const y=lerp(690,1240,(l/d)**1.6);S.over(c=>{c.fillStyle='rgba(79,178,236,.9)';c.fill(sp([[-400,y],[300,y-12],[960,y+4],[1600,y-12],[2400,y],[2400,1700],[-400,1700]]));line(c,[[-400,y],[300,y-12],[960,y+4],[1600,y-12],[2400,y]],8,'#fff')});cam(S,960,560,1.05)});
shot('103c',(S,l,d)=>{town(S,{bow:1});S.over(c=>{const C=['#FFC531','#E8463A','#4FA9E2','#8E5BC0','#6FC28A','#F28A2E','#2F3E6B'];for(let i=0;i<46;i++){const x=(hsh(i,2)*2300-200+l*(520+hsh(i,3)*300)),y=110+hsh(i,4)*520+sin(l*4+i)*18;put(c,x,y,sin(l*5+i)*.6,.55+hsh(i,5)*.5,c=>CAPS(c,C[i%7]))}});cam(S,960,480,1.1)});
shot('104a',(S,l,d)=>{pool(S,{bow:1});CO(S,960,980,{mood:'wow',r:'head',l_:'head',talk:voice(S)});cam(S,960,540,1.7)});
shot('104b',(S,l,d)=>{pool(S,{bow:1});CO(S,960,980,{mood:'laugh',r:'up',l_:'up',up:K.hop(l,.1,.45,90),talk:voice(S)});cam(S,960,540,1.35)});
shot('105a',(S,l,d)=>{DUO(S,{mood:'scared',lean:.12},{mood:'shock',lean:.1});WIND(S,l);cam(S,960,600,1.25)});
shot('105b',(S,l,d)=>{DUO(S,{mood:'ok'},{mood:'sus',talk:voice(S),r:[180,-330,-.5,'point'],look:[.7,-.5]});WIND(S,l);cam(S,1200,540,1.6)});
shot('105c',(S,l,d)=>{DUO(S,{mood:'ok'},{mood:'sus',talk:voice(S),l_:[-190,-150,2.6,'point'],look:[-.6,.7]});WIND(S,l);cam(S,1080,700,1.5)});
shot('106a',(S,l,d)=>{DUO(S,{mood:'angry',talk:voice(S),look:[.7,-.4],noBlink:1});WIND(S,l);cam(S,640,620,2.2)});
shot('107a',(S,l,d)=>{DUO(S,{mood:'wow'},{mood:'focus',talk:0,l_:[-200+sin(l*18)*24,-130,3,'fist']},{c:{bulge:1}});cam(S,1060,740,1.7)});
shot('109a',(S,l,d)=>{K.bedroom(S,{night:1});K.stool&&K.stool(S,'st',1300,960,{h:120});S.prop('tc',1300,961,120,c=>tcloud(c,.8,'#DDE6F4'),{on:'st'});cam(S,1290,760,1.9)});
shot('110a',(S,l,d)=>{K.bedroom(S,{night:1});K.stool&&K.stool(S,'st',1300,960,{h:120});S.prop('tc',1300,961,120,c=>tcloud(c,lerp(.8,.42,l/d),'#DDE6F4'),{on:'st'});S.over(c=>{for(let i=0;i<8;i++){const u=(l*1.2+i/8)%1;c.fillStyle='#8FD8FA';c.fill(ov(1262+i*11,820+u*140,4,8))}});cam(S,1290,800,2.0)});
shot('110b',(S,l,d)=>{NIGHT(S,{mood:moods(l,[0,'yawny'],[.7,'sleep'])});cam(S,470,590,1.9)});
shot('111a',(S,l,d)=>{K.bedroom(S,{night:1});CASE(S,960,1000,0,{bulge:1.7+.4*abs(sin(l*7)),thread:1});S.shake(.1,6,2.5);cam(S,960,900,1.8)});
shot('111b',(S,l,d)=>{K.kitchen(S,{});GOAT(S,960,985,{s:1.4,bell:1});K.dim(S,.42);cam(S,960,600,1.5)});
shot('111c',(S,l,d)=>{K.kitchen(S,{});GOAT(S,960,985,{s:1.4,bell:1,still:1});K.dim(S,.42);cam(S,960,500,2.8)});
