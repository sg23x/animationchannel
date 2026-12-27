const{INK,sp,ov,rr,poly,ink,line,tube,text,dark,light,put,vgrad,person,CAST,bush,flower}=m;
const JAR=window.JAR||0;
const PR=OffscreenCanvasRenderingContext2D.prototype,F0=PR.fill,S0=PR.stroke;let ON=0;
const RGB=h=>{const v=parseInt(h.slice(1),16);return[v>>16,v>>8&255,v&255]},lum=h=>{const[a,b,d]=RGB(h);return(.3*a+.59*b+.11*d)/255};
const ROBE='#2A1F55';
PR.fill=function(q,r){F0.apply(this,arguments);if(!ON||!(q instanceof Path2D)||r=='evenodd'||typeof this.fillStyle!='string'||this.fillStyle[0]!='#')return;const C=this.fillStyle.toUpperCase(),L=lum(C),rb=C==ROBE;if(L<.12&&!rb||['#FFD93B','#8FE3FF','#FFFFFF','#F6E9C8'].includes(C))return;const[a,b,d]=RGB(C),z=Math.min(1,Math.hypot(this.getTransform().a,this.getTransform().b)/1.5)*(this.kk||1),dk=`rgba(${a*.5|0},${b*.36|0},${d*.55|0},.68)`;ON=0;this.save();this.clip(q);for(const[dx,dy,col,bl]of[[-20,-24,rb?'rgba(8,4,24,.9)':dk,50],[14,15,rb?'rgba(168,120,255,.95)':'rgba(255,255,255,.55)',rb?22:28]]){this.shadowColor=col;this.shadowBlur=bl*z;this.shadowOffsetX=dx*z;this.shadowOffsetY=dy*z;const p=new Path2D;p.rect(-3e3,-3e3,6e3,6e3);p.addPath(q);this.fillStyle='#000';F0.call(this,p,'evenodd')}this.restore();ON=1};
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
sticker(c=>{put(c,196,1075,0,2.15,c=>person(c,{...CAST.gramps,old:0,glasses:'round',t:.2,mood:'smirk',l_:'down',r:'down',tilt:.09,look:[1,.1]},1));
 // his finger, clear and large
 c.save();c.translate(238,652);c.rotate(-.1);tube(c,[[-70,250],[-6,150],[6,60]],64,'#F6EFE0');ink(c,rr(-17,-112,36,120,18),'#F2C29A',{lw:8});ink(c,ov(6,24,54,48),'#F2C29A',{lw:8});for(const y of[8,28,46])line(c,[[22,y],[50,y+2]],6,dark('#F2C29A',.35));c.restore()},9);
c.drawImage(layer(c=>{ink(c,sp([[-60,1200],[-60,860],[-10,800],[60,822],[110,772],[190,800],[250,770],[320,826],[372,880],[390,1200]]),'#3C9C36',{d:24,lw:10});for(const[x,y]of[[60,900],[190,870],[300,930],[120,985]])line(c,[[x-22,y+8],[x,y-10],[x+24,y+6]],7,'#2B7A2B');ink(c,sp([[-200,-90],[-200,70],[-60,130],[40,96],[130,128],[250,70],[300,-90]]),'#3C9C36',{d:24,lw:10})}),0,0);
// ---- the Reaper, blown off his feet
sticker(c=>{
 // legs with socks and sandals, kicking
 for(const[x,y,a,k]of[[1690,560,-.35,1],[1742,430,-.75,1]]){c.save();c.translate(x,y);c.rotate(a);tube(c,[[-80,10],[0,0],[56,-6]],46,'#FFFFFF');ink(c,rr(44,-62,44,112,20),'#FFFFFF',{lw:9});ink(c,rr(86,-74,24,136,11),'#B9824F',{lw:9});tube(c,[[60,-30],[92,6]],16,'#B9824F',{lw:6});c.restore()}
 ink(c,sp([[1330,560],[1420,420],[1560,360],[1700,330],[1760,400],[1748,470],[1722,520],[1700,590],[1650,640],[1540,650],[1430,690],[1350,680]]),ROBE,{sh:0,lw:11});line(c,[[1440,560],[1560,500],[1690,455]],8,'#150C33');line(c,[[1430,630],[1540,590],[1640,560]],8,'#150C33');
 // far arm over the fist
 tube(c,[[1330,640],[1190,520],[1052,560]],84,ROBE);
 // hood
 ink(c,sp([[1160,600],[1110,440],[1170,270],[1330,190],[1440,150],[1500,250],[1568,390],[1550,560],[1470,690],[1330,730],[1215,690]]),ROBE,{sh:0,lw:12});
 ink(c,sp([[1190,560],[1160,440],[1206,318],[1320,262],[1440,300],[1500,420],[1486,560],[1410,660],[1310,690],[1226,650]]),'#0E0826',{sh:0,lw:0});
 // skull
 c.save();c.translate(1322,470);c.rotate(.1);const B='#FFF8E6';ink(c,sp([[-142,-30],[-122,-134],[0,-184],[122,-134],[142,-30],[120,62],[82,104],[74,166],[0,184],[-74,166],[-82,104],[-120,62]]),B,{lw:9,sh:0});
 for(const s of[-1,1]){ink(c,ov(s*62,-18,50,60),'#120A2B',{lw:0,sh:0});c.fillStyle='#35E0FF';F0.call(c,ov(s*62-18,-6,23,27));c.fillStyle='#fff';F0.call(c,ov(s*62-24,-16,9,11));line(c,[[s*18,-116],[s*66,-104],[s*110,-72]],13,'#6E6350')}
 c.fillStyle='#120A2B';F0.call(c,poly([[-14,62],[0,34],[14,62],[0,54]]));
 const M=sp([[-66,96],[0,84],[66,96],[60,142],[0,152],[-60,142]]);ink(c,M,'#fff',{lw:9,sh:0});for(const x of[-36,-12,12,36])line(c,[[x,92],[x,146]],6);line(c,[[-62,119],[62,119]],6);c.restore();
 // near arm: elbow on the table
 tube(c,[[1400,690],[1300,800],[1186,862]],92,ROBE);tube(c,[[1186,862],[1110,760],[1050,668]],84,ROBE);
 const drop=(x,y,s,r)=>put(c,x,y,r,s,c=>{ink(c,sp([[0,-26],[13,2],[0,18],[-13,2]]),'#3FC1FF',{lw:5,sh:0});c.fillStyle='#fff';F0.call(c,ov(-4,2,3,6))});for(const[x,y,s,r]of[[1120,300,2.5,-.8],[1072,420,1.8,-1.2],[1620,270,2.3,.8],[1210,190,1.8,-.3]])drop(x,y,s,r)});
// ---- you: half asleep, one arm
sticker(c=>{put(c,640,1165,0,2.3,c=>person(c,{...CAST.you,age:14,t:.22,mood:'yawny',look:[1,-.1],r:'back',l_:JAR?'down':[-66,-150,-1.35,'fist'],tilt:-.07,held:JAR?[]:[{h:'l',f:c=>{ink(c,poly([[-19,-22],[19,-22],[2,46]]),'#E7A85A',{lw:6});ink(c,ov(0,-40,30,27),'#FF7FA8',{lw:6});ink(c,ov(3,-78,24,22),'#FFF3D6',{lw:6})}}]},1));
 tube(c,[[776,760],[806,820],[842,866]],88,'#37A862');tube(c,[[842,866],[900,770],[950,672]],80,'#37A862')},10);
// ---- table
c.save();c.shadowColor='rgba(20,10,60,.5)';c.shadowBlur=30;c.shadowOffsetY=18;c.globalCompositeOperation='source-over';
c.drawImage(layer(c=>{const E=(y,rx,ry)=>ov(1010,y,rx,ry);ink(c,E(1000,560,66),'#A8622A',{sh:0,lw:11});c.fillStyle='#A8622A';F0.call(c,rr(450,944,1120,56,0));line(c,[[450,942],[450,1000]],11,INK,0);line(c,[[1570,942],[1570,1000]],11,INK,0);ink(c,E(940,560,66),'#F4B05C',{sh:0,lw:11});for(const[x,y,w]of[[600,945,220],[1010,975,300],[1320,935,160]])line(c,[[x,y],[x+w*.5,y+5],[x+w,y-2]],5,'#C98338')}),0,0);c.restore();
// elbows stand on the table: draw both forearms again in front, with a dark contact
soft(858,918,96,18,.6);soft(1172,918,100,18,.6);
c.drawImage(layer(c=>{tube(c,[[846,892],[900,780],[950,672]],80,'#37A862');tube(c,[[1184,892],[1112,770],[1050,668]],84,ROBE)}),0,0);
for(const[x,s]of[[846,-1],[1190,1]])for(const a of[.25,.6])line(c,[[x+s*70,912-a*20],[x+s*(118+a*10),900-a*70]],8,'#fff',0);
// ---- the two fists, big and clear
sticker(c=>{c.translate(1000,610);c.scale(1.28,1.28);tube(c,[[-44,66],[-30,40]],56,'#37A862');
 ink(c,sp([[-66,-22],[-40,-66],[20,-72],[62,-40],[66,16],[30,58],[-36,56],[-66,24]]),'#F9CDA2',{lw:8});
 for(let i=0;i<4;i++)ink(c,rr(-12+i*3,-60+i*27,86,25,12),'#FFF8E6',{lw:7,sh:0});ink(c,rr(-52,-88,84,28,14),'#F9CDA2',{lw:7});for(let i=0;i<3;i++)ink(c,rr(-86,-40+i*28,66,25,12),'#FFF8E6',{lw:7,sh:0})},7);
if(JAR){soft(430,930,110,20,.6);sticker(c=>{c.translate(430,905);c.scale(1.35,1.35);ink(c,rr(-72,-150,144,160,26),'#A8DD6B',{lw:8});for(const[x,y,a]of[[-34,-60,.1],[4,-74,-.15],[38,-56,.2]])put(c,x,y,a,1,c=>{ink(c,rr(-17,-54,34,104,17),'#4E9A2E',{lw:6});});ink(c,rr(-82,-196,164,52,12),'#9AA6BC',{lw:8});for(const x of[-54,-18,18,54])ink(c,ov(x,-170,11,11),'#E8EDF6',{lw:5,sh:0})},8);
 c.save();c.shadowColor='rgba(20,10,60,.5)';c.shadowBlur=18;c.shadowOffsetY=8;ink(c,sp([[232,700]]),null,{lw:0});c.restore()}
// ---- the score
const num=(s,x,cs)=>{c.save();c.translate(x,158);c.rotate(-.02);c.shadowColor='rgba(20,10,60,.55)';c.shadowBlur=30;c.shadowOffsetY=14;text(c,s,0,0,262,'#fff',{f:'Lucky',edge:74,ec:'#fff'});c.shadowColor='transparent';text(c,s,0,0,262,vgrad(c,-90,90,...cs),{f:'Lucky',edge:46});c.restore()};
num('626',640,['#FFF27A','#FFD21E','#FF9D0A']);num(':',948,['#fff','#fff']);num('0',1110,['#FF8A7A','#FF3B30','#C9101A']);
PR.fill=F0;PR.stroke=S0;
