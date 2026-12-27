const{INK,sp,ov,rr,poly,ink,line,tube,text,dark,light,put,vgrad,person,CAST,bush,flower}=m;
const JAR=window.JAR||0;
const PR=OffscreenCanvasRenderingContext2D.prototype,F0=PR.fill,S0=PR.stroke;let ON=0;
const RGB=h=>{const v=parseInt(h.slice(1),16);return[v>>16,v>>8&255,v&255]},lum=h=>{const[a,b,d]=RGB(h);return(.3*a+.59*b+.11*d)/255};
const ROBE='#2A1F55';
PR.fill=function(q,r){F0.apply(this,arguments);if(!ON||!(q instanceof Path2D)||r=='evenodd'||typeof this.fillStyle!='string'||this.fillStyle[0]!='#')return;const C=this.fillStyle.toUpperCase(),L=lum(C),rb=C==ROBE;if(L<.12&&!rb||['#FFD93B','#8FE3FF','#FFFFFF','#F6E9C8','#FFF8E6','#F4FFF2'].includes(C))return;const[a,b,d]=RGB(C),z=Math.min(1,Math.hypot(this.getTransform().a,this.getTransform().b)/1.5)*(this.kk||1),dk=`rgba(${a*.5|0},${b*.36|0},${d*.55|0},.68)`;ON=0;this.save();this.clip(q);for(const[dx,dy,col,bl]of[[-20,-24,rb?'rgba(8,4,24,.9)':dk,50],[14,15,rb?'rgba(168,120,255,.95)':'rgba(255,255,255,.55)',rb?22:28]]){this.shadowColor=col;this.shadowBlur=bl*z;this.shadowOffsetX=dx*z;this.shadowOffsetY=dy*z;const p=new Path2D;p.rect(-3e3,-3e3,6e3,6e3);p.addPath(q);this.fillStyle='#000';F0.call(this,p,'evenodd')}this.restore();ON=1};
PR.stroke=function(q){S0.apply(this,arguments);if(!ON||this.lineWidth<17||typeof this.strokeStyle!='string'||this.strokeStyle[0]!='#')return;const C=this.strokeStyle.toUpperCase(),rb=C==ROBE;if(lum(C)<.12&&!rb)return;const w=this.lineWidth,z=Math.hypot(this.getTransform().a,this.getTransform().b);ON=0;this.save();this.lineCap='round';this.filter=`blur(${w*z*.12}px)`;this.translate(w*.18,w*.18);this.strokeStyle='rgba(20,5,60,.38)';this.lineWidth=w*.4;S0.call(this,q);this.translate(-w*.38,-w*.38);this.strokeStyle=rb?'rgba(168,120,255,.7)':'rgba(255,255,255,.5)';this.lineWidth=w*.18;S0.call(this,q);this.restore();ON=1};
const layer=(f,on=1)=>{const a=new OffscreenCanvas(1920,1080),g=a.getContext('2d');ON=on;f(g);ON=0;return a};
const sticker=(f,w=10,col='#fff')=>{const a=layer(f),b=new OffscreenCanvas(1920,1080),h=b.getContext('2d');for(let i=0;i<36;i++){const q=i/36*Math.PI*2;h.drawImage(a,Math.cos(q)*w,Math.sin(q)*w)}h.globalCompositeOperation='source-in';h.fillStyle=col;h.fillRect(0,0,1920,1080);c.save();c.shadowColor='rgba(20,10,70,.5)';c.shadowBlur=44;c.shadowOffsetY=18;c.drawImage(b,0,0);c.restore();c.drawImage(a,0,0)};
const soft=(x,y,a,b,al=.5)=>{c.save();c.filter='blur(12px)';c.fillStyle=`rgba(40,10,40,${al})`;c.fill(ov(x,y,a,b));c.restore()};
// ---- garden, bright and warm behind the Reaper
const bg=layer(c=>{c.fillStyle=vgrad(c,0,820,'#38B6FF','#FFF3B8');c.fillRect(0,0,1920,1080);
 c.save();c.translate(1180,560);for(let i=0;i<18;i++){const a=i/18*Math.PI*2;c.fillStyle='rgba(255,255,255,.34)';F0.call(c,poly([[0,0],[Math.cos(a)*1900,Math.sin(a)*1900],[Math.cos(a+.17)*1900,Math.sin(a+.17)*1900]]))}c.restore();
 ink(c,sp([[-100,1300],[-100,690],[400,640],[960,690],[1500,630],[2050,700],[2050,1300]]),'#93DE57',{sh:0,lw:0});for(let i=0;i<17;i++)ink(c,rr(-20+i*122,690,84,190,[42,42,4,4]),'#FFFFFF',{lw:5,sh:.12});ink(c,rr(-40,750,2100,28,6),'#FFFFFF',{lw:5,sh:.12});
 ink(c,sp([[-100,1300],[-100,860],[500,830],[1200,860],[2050,830],[2050,1300]]),'#5DBB38',{sh:0,lw:0});for(let i=0;i<22;i++)flower(c,1180+i*37+(i*37%23),930+(i*53%110),1.7,['#FF5F86','#FFD93B','#fff','#B07BE8'][i%4])});
c.save();c.filter='blur(4px)';c.drawImage(bg,0,0);c.restore();
c.save();c.globalCompositeOperation='soft-light';const gl=c.createRadialGradient(1150,520,80,1050,540,1080);gl.addColorStop(0,'rgba(255,250,200,1)');gl.addColorStop(.55,'rgba(255,255,220,.1)');gl.addColorStop(1,'rgba(20,10,80,.6)');c.fillStyle=gl;c.fillRect(0,0,1920,1080);c.restore();
// ---- grandpa over the hedge, big
sticker(c=>{put(c,214,1085,0,2.1,c=>person(c,{...CAST.gramps,old:0,glasses:'round',t:.2,mood:'smirk',l_:[8,-222,-1.57,'fist'],r:'down',tilt:.09,look:[1,.1]},1));
 for(const s of[-1,1])ink(c,sp([[226+s*168,250],[226+s*214,262],[226+s*232,306],[226+s*222,346],[226+s*236,388],[226+s*206,424],[226+s*170,410],[226+s*158,330]]),'#FFFFFF',{lw:9,sh:.12});
 // his finger, clear and large
 c.save();c.translate(236,602);c.rotate(-.05);ink(c,rr(-24,-118,48,130,24),'#F2C29A',{lw:10});ink(c,rr(-13,-110,26,30,12),'#FBE3CF',{lw:4,sh:0});ink(c,ov(6,26,64,56),'#F2C29A',{lw:10});for(const y of[8,28,46])line(c,[[22,y],[50,y+2]],6,dark('#F2C29A',.35));c.restore()},9);
// ---- the Reaper, blown off his feet
sticker(c=>{
 c.translate(56,-6);
 tube(c,[[1560,985],[1610,700],[1668,250]],22,'#9A6238',{lw:9});ink(c,sp([[1636,262],[1650,196],[1730,176],[1796,206],[1836,268],[1846,338],[1794,284],[1742,250],[1692,252]]),'#E9F1FA',{lw:10,sh:.1});
 ink(c,sp([[1330,560],[1420,420],[1520,372],[1610,352],[1706,322],[1684,382],[1752,416],[1692,454],[1764,510],[1686,532],[1728,596],[1640,592],[1560,650],[1430,690],[1350,680]]),ROBE,{sh:0,lw:11});line(c,[[1440,560],[1550,510],[1650,474]],8,'#150C33');line(c,[[1430,630],[1530,594],[1620,560]],8,'#150C33');
 // hood
 ink(c,sp([[1160,600],[1110,440],[1170,270],[1330,190],[1440,150],[1500,250],[1568,390],[1550,560],[1470,690],[1330,730],[1215,690]]),ROBE,{sh:0,lw:12});
 ink(c,sp([[1190,560],[1160,440],[1206,318],[1320,262],[1440,300],[1500,420],[1486,560],[1410,660],[1310,690],[1226,650]]),'#0E0826',{sh:0,lw:0});
 // skull
 c.save();c.translate(1322,470);c.rotate(.1);const B='#FFF8E6';ink(c,sp([[-142,-30],[-122,-134],[0,-184],[122,-134],[142,-30],[120,62],[82,104],[74,166],[0,184],[-74,166],[-82,104],[-120,62]]),B,{lw:9,sh:0});
 for(const s of[-1,1]){ink(c,ov(s*62,-18,50,60),'#120A2B',{lw:0,sh:0});c.fillStyle='#35E0FF';F0.call(c,ov(s*62-18,-6,23,27));c.fillStyle='#fff';F0.call(c,ov(s*62-24,-16,9,11));line(c,[[s*18,-116],[s*66,-104],[s*110,-72]],13,'#6E6350')}
 c.fillStyle='#120A2B';F0.call(c,poly([[-14,62],[0,34],[14,62],[0,54]]));
 const M=sp([[-66,96],[0,84],[66,96],[60,142],[0,152],[-60,142]]);ink(c,M,'#fff',{lw:9,sh:0});for(const x of[-36,-12,12,36])line(c,[[x,92],[x,146]],6);line(c,[[-62,119],[62,119]],6);c.restore();
 tube(c,[[1400,690],[1390,800],[1300,880]],96,ROBE);
 const drop=(x,y,s,r)=>put(c,x,y,r,s,c=>{ink(c,sp([[0,-26],[13,2],[0,18],[-13,2]]),'#3FC1FF',{lw:5,sh:0});c.fillStyle='#fff';F0.call(c,ov(-4,2,3,6))});for(const[x,y,s,r]of[[1120,300,2.5,-.8],[1086,440,1.8,-1.2],[1540,196,2.2,.5]])drop(x,y,s,r)});
// ---- you: half asleep, one arm
sticker(c=>{put(c,776,1216,0,2.3,c=>person(c,{...CAST.you,age:14,t:.22,mood:'yawny',look:[1,-.1],r:[24,-50,1.57,'fist'],l_:[-24,-50,1.57,'fist'],tilt:-.12},1));
 tube(c,[[860,822],[876,860],[890,892]],88,'#37A862')},10);
// ---- table
c.save();c.shadowColor='rgba(20,10,60,.5)';c.shadowBlur=30;c.shadowOffsetY=18;c.globalCompositeOperation='source-over';
c.drawImage(layer(c=>{const E=(y,rx,ry)=>ov(948,y,rx,ry);ink(c,rr(960,1040,100,200,4),'#8A4F20',{lw:11});ink(c,E(1016,690,60),'#A8622A',{sh:0,lw:11});c.fillStyle='#A8622A';F0.call(c,rr(258,954,1380,62,0));line(c,[[258,952],[258,1014]],11,INK,0);line(c,[[1638,952],[1638,1014]],11,INK,0);ink(c,E(952,690,60),'#F4B05C',{sh:0,lw:11});for(const[x,y,w]of[[600,945,220],[1010,975,300],[1320,935,160]])line(c,[[x,y],[x+w*.5,y+5],[x+w,y-2]],5,'#C98338')}),0,0);c.restore();
soft(900,934,100,18,.6);soft(1360,934,104,18,.6);
c.drawImage(layer(c=>{tube(c,[[1356,896],[1270,840],[1160,770]],90,ROBE);tube(c,[[890,896],[980,830],[1078,756]],84,'#37A862')}),0,0);
for(const[x,s]of[[880,-1],[1372,1]])for(const a of[.25,.6])line(c,[[x+s*78,914-a*20],[x+s*(126+a*10),902-a*70]],8,'#fff',0);
// ---- the fists: yours closed and calm, four thick bony fingers around it
sticker(c=>{c.translate(1122,734);c.rotate(.56);c.scale(1.85,1.85);
 ink(c,sp([[40,-36],[84,-34],[96,10],[84,50],[44,56]]),'#FFF8E6',{lw:7,sh:0});
 ink(c,sp([[-58,-20],[-46,-54],[-8,-66],[34,-58],[58,-30],[60,16],[36,48],[-14,54],[-52,36]]),'#F9CDA2',{lw:7});
 for(const y of[-28,-4,20])line(c,[[-50,y],[-16,y+3]],5,dark('#F9CDA2',.4));
 for(const[y,L]of[[-38,60],[-13,72],[12,70],[37,54]]){ink(c,rr(74-L,y-11,L+8,22,11),'#FFF8E6',{lw:6,sh:0});}
 ink(c,sp([[-34,-58],[-18,-80],[24,-78],[42,-60],[22,-48],[-16,-46]]),'#F9CDA2',{lw:7})},8);
soft(470,988,200,22,.7);
// hedge low, covers grandpa's legs
c.drawImage(layer(c=>ink(c,sp([[-60,1200],[-60,880],[0,846],[70,862],[130,836],[210,858],[280,846],[340,900],[372,1200]]),'#2F9A34',{d:24,lw:10})),0,0);
sticker(c=>{c.translate(462,990);c.rotate(-.02);c.scale(.9,.9);
 ink(c,sp([[-150,-266],[150,-266],[186,-214],[190,-60],[164,-8],[0,6],[-164,-8],[-190,-60],[-186,-214]]),'#F4FFF2',{lw:11});
 c.fillStyle='#D9F7B0';F0.call(c,sp([[-180,-196],[180,-196],[182,-60],[158,-14],[0,0],[-158,-14],[-182,-60]]));
 for(const[x,y,a,s]of[[-108,-112,.07,1.02],[0,-108,-.04,1.08],[108,-112,.05,1.02]])put(c,x,y,a,s,c=>{ink(c,rr(-47,-98,94,196,47),'#5FC22C',{lw:9});for(const[u,v]of[[-20,-58],[16,-34],[-14,-4],[20,24],[-10,54]]){c.fillStyle='#358A14';F0.call(c,ov(u,v,8,8))}c.fillStyle='rgba(255,255,255,.55)';F0.call(c,rr(-32,-70,12,90,6))});
 c.fillStyle='rgba(255,255,255,.75)';F0.call(c,rr(-170,-206,16,150,8));
 ink(c,sp([[-128,-262],[0,-284],[128,-262],[0,-244]]),'#BFE6C4',{lw:8,sh:0});c.save();c.translate(-150,-268);c.rotate(-.2);c.translate(150,268);ink(c,rr(-172,-352,344,82,26),'#EF3B33',{lw:11});for(let i=-5;i<6;i++)line(c,[[i*30,-332],[i*30,-290]],6,'#A3151A',0);
 // your free hand lies on the lid
 tube(c,[[268,-196],[196,-276],[96,-352]],74,'#37A862');ink(c,ov(66,-366,46,38,-.2),'#F9CDA2',{lw:9});for(const[x,y,g]of[[34,-388,.5],[20,-366,.25],[24,-342,0]]){c.save();c.translate(x,y);c.rotate(3.14-g);ink(c,rr(-14,-12,62,24,12),'#F9CDA2',{lw:7,sh:0});c.restore()}c.restore();
 // the lock, broken open
 c.save();c.translate(140,-150);c.rotate(.3);for(const[w,col]of[[30,INK],[15,'#D3DBE8']]){c.strokeStyle=col;c.lineWidth=w;S0.call(c,sp([[-24,-10],[-26,-58],[2,-86],[34,-70],[48,-44]],false))}ink(c,rr(-46,-20,92,80,16),'#FFC21E',{lw:9});c.fillStyle=INK;F0.call(c,ov(0,12,11,11));F0.call(c,poly([[-5,16],[5,16],[9,42],[-9,42]]));c.restore();},9);
sticker(c=>ink(c,sp([[24,970],[70,1008],[136,994],[174,934],[138,914],[240,842],[266,962],[224,956],[174,1036],[76,1054],[6,1010]]),'#FFE21F',{lw:11,sh:.12}),9);
// ---- the score
const num=(s,x,cs)=>{c.save();c.translate(x,136);c.rotate(-.02);c.shadowColor='rgba(20,10,60,.55)';c.shadowBlur=30;c.shadowOffsetY=14;text(c,s,0,0,212,'#fff',{f:'Lucky',edge:66,ec:'#fff'});c.shadowColor='transparent';text(c,s,0,0,212,vgrad(c,-90,90,...cs),{f:'Lucky',edge:35});c.restore()};
num('626',770,['#FFF27A','#FFD21E','#FF9D0A']);num(':',1018,['#fff','#fff']);num('0',1150,['#FF8A7A','#FF3B30','#C9101A']);
PR.fill=F0;PR.stroke=S0;
