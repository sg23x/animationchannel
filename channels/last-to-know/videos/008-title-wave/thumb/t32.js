const{INK,sp,ov,rr,poly,ink,line,tube,text,dark,light,put,vgrad,person,CAST,bush,flower}=m;
const PR=OffscreenCanvasRenderingContext2D.prototype,F0=PR.fill,S0=PR.stroke;let ON=0;
const RGB=h=>{const v=parseInt(h.slice(1),16);return[v>>16,v>>8&255,v&255]},lum=h=>{const[a,b,d]=RGB(h);return(.3*a+.59*b+.11*d)/255};
const ROBE='#2A1C63';
PR.fill=function(q,r){F0.apply(this,arguments);if(!ON||!(q instanceof Path2D)||r=='evenodd'||typeof this.fillStyle!='string'||this.fillStyle[0]!='#')return;const C=this.fillStyle.toUpperCase(),L=lum(C),rb=C==ROBE;if(L<.12&&!rb||['#FFD93B','#8FE3FF','#FFFFFF','#F6E9C8','#FFF8E6','#F4FFF2','#B9C4D8','#FFF7E0'].includes(C))return;const[a,b,d]=RGB(C),z=Math.min(1,Math.hypot(this.getTransform().a,this.getTransform().b)/1.5)*(this.kk||1),dk=`rgba(${a*.5|0},${b*.36|0},${d*.55|0},.68)`;ON=0;this.save();this.clip(q);for(const[dx,dy,col,bl]of[[-20,-24,rb?'rgba(8,4,24,.9)':dk,50],[14,15,rb?'rgba(168,120,255,.95)':'rgba(255,255,255,.55)',rb?22:28]]){this.shadowColor=col;this.shadowBlur=bl*z;this.shadowOffsetX=dx*z;this.shadowOffsetY=dy*z;const p=new Path2D;p.rect(-3e3,-3e3,6e3,6e3);p.addPath(q);this.fillStyle='#000';F0.call(this,p,'evenodd')}this.restore();ON=1};
PR.stroke=function(q){S0.apply(this,arguments);if(!ON||this.lineWidth<17||typeof this.strokeStyle!='string'||this.strokeStyle[0]!='#')return;const C=this.strokeStyle.toUpperCase(),rb=C==ROBE;if(lum(C)<.12&&!rb)return;const w=this.lineWidth,z=Math.hypot(this.getTransform().a,this.getTransform().b);ON=0;this.save();this.lineCap='round';this.filter=`blur(${w*z*.12}px)`;this.translate(w*.18,w*.18);this.strokeStyle='rgba(20,5,60,.38)';this.lineWidth=w*.4;S0.call(this,q);this.translate(-w*.38,-w*.38);this.strokeStyle=rb?'rgba(168,120,255,.7)':'rgba(255,255,255,.5)';this.lineWidth=w*.18;S0.call(this,q);this.restore();ON=1};
const layer=(f,on=1)=>{const a=new OffscreenCanvas(1920,1080),g=a.getContext('2d');ON=on;f(g);ON=0;return a};
const sticker=(f,w=6,col='#fff')=>{const a=layer(f),b=new OffscreenCanvas(1920,1080),h=b.getContext('2d');for(let i=0;i<36;i++){const q=i/36*Math.PI*2;h.drawImage(a,Math.cos(q)*w,Math.sin(q)*w)}h.globalCompositeOperation='source-in';h.fillStyle=col;h.fillRect(0,0,1920,1080);c.save();c.shadowColor='rgba(20,10,70,.5)';c.shadowBlur=44;c.shadowOffsetY=18;c.drawImage(b,0,0);c.restore();c.drawImage(a,0,0)};
const soft=(x,y,a,b,al=.5)=>{c.save();c.filter='blur(12px)';c.fillStyle=`rgba(40,10,40,${al})`;c.fill(ov(x,y,a,b));c.restore()};

const GL='#EFFFF0';
// ---- a sunny house wall with an open door, garden on the left
const bg=layer(c=>{c.fillStyle=vgrad(c,0,700,'#0E8BEF','#8FE0FF');c.fillRect(0,0,1920,1080);
 for(const[x,y,s]of[[640,130,1.2],[1130,250,.9]])ink(c,sp([[x-150*s,y+30*s],[x-120*s,y-24*s],[x-50*s,y-60*s],[x+30*s,y-50*s],[x+100*s,y-30*s],[x+150*s,y+26*s]]),'#FFFFFF',{lw:0,sh:.1});
 ink(c,sp([[-100,1300],[-100,560],[220,500],[620,570],[1000,510],[1400,580],[1400,1300]]),'#57B94A',{sh:0,lw:0});
 for(const[x,y,s,k]of[[90,760,1.9,'#2F9440'],[420,740,1.5,'#3BA548'],[700,750,1.7,'#2F9440'],[1010,745,1.5,'#3BA548'],[1280,750,1.7,'#2F9440']])bush(c,x,y,s,k);
 for(let i=0;i<12;i++)ink(c,rr(-40+i*116,650,74,200,[37,37,4,4]),'#FFE9C4',{lw:6,sh:.2});ink(c,rr(-60,710,1420,28,6),'#FFE9C4',{lw:6,sh:.2});
 for(let i=0;i<26;i++)flower(c,20+i*52,880+(i*53%26),1.9,['#FF4F7D','#FFD93B','#fff','#B07BE8','#FF8A3B'][i%5]);
 ink(c,poly([[-60,1200],[-60,880],[1980,880],[1980,1200]]),'#D9A866',{sh:0,lw:0});for(let i=0;i<13;i++)for(let j=0;j<4;j++)ink(c,rr(-60+i*170+(j&1)*85,890+j*56,158,46,14),(i+j)%3?'#EBC588':'#D9AC68',{lw:4,sh:.18,col:'#A67A42'});
 ink(c,sp([[-60,-60],[-60,330],[40,300],[90,210],[190,220],[230,120],[330,90],[340,-60]]),'#3FAE46',{lw:9});for(const[x,y]of[[40,110],[150,60],[90,215],[235,60]])ink(c,ov(x,y,25,27),'#FF4B3E',{lw:6})});
c.save();c.filter='blur(2.6px)';c.drawImage(bg,0,0);c.restore();
c.drawImage(layer(c=>{ink(c,rr(1330,-60,700,960,0),'#FF9E57',{lw:10,sh:0});for(let j=0;j<11;j++)line(c,[[1336,30+j*82],[1920,30+j*82]],5,'#E07F38',0);
 ink(c,rr(1452,120,420,790,14),'#FFF4DC',{lw:10});ink(c,rr(1486,156,352,760,8),'#4B2F63',{lw:9,sh:0});
}),0,0);
c.save();c.globalCompositeOperation='soft-light';const gl=c.createRadialGradient(900,560,120,900,560,1150);gl.addColorStop(0,'rgba(255,255,225,.95)');gl.addColorStop(.5,'rgba(255,255,220,.15)');gl.addColorStop(1,'rgba(20,10,80,.6)');c.fillStyle=gl;c.fillRect(0,0,1920,1080);c.restore();
c.save();c.translate(930,640);for(let i=0;i<20;i++){const a=i/20*Math.PI*2;c.fillStyle='rgba(255,255,255,.13)';c.fill(poly([[0,0],[Math.cos(a)*1500,Math.sin(a)*1500],[Math.cos(a+.15)*1500,Math.sin(a+.15)*1500]]))}c.restore();
// ---- his scythe leans at the wall, large and clear
soft(1372,1060,86,16,.6);
sticker(c=>{tube(c,[[1352,1010],[1366,700],[1384,420],[1400,130]],25,'#A56A3A',{lw:10});ink(c,sp([[1424,168],[1434,92],[1388,28],[1290,6],[1186,28],[1112,118],[1206,92],[1292,96],[1352,124],[1376,164]]),'#F6F9FD',{lw:14,sh:0});c.fillStyle='#AEBBD0';F0.call(c,sp([[1146,98],[1210,72],[1300,72],[1370,106],[1392,152],[1378,154],[1350,120],[1292,92],[1206,88]]));for(const y of[152,172])line(c,[[1378,y],[1422,y+2]],8,INK,0);
 // the umbrella stand
 for(const[w,col]of[[22,INK],[11,'#E8463A']]){c.strokeStyle=col;c.lineWidth=w;S0.call(c,sp([[1322,960],[1318,880],[1330,846],[1300,838],[1292,862]],false))}
 ink(c,sp([[1294,934],[1412,934],[1400,1062],[1306,1062]]),'#7A4FC0',{lw:10});line(c,[[1300,966],[1406,966]],7,'#4A2B86',0);line(c,[[1306,1030],[1402,1030]],7,'#4A2B86',0)},9);
// ---- grandpa leans out from behind the door, drawn by hand
soft(1610,1066,190,24,.6);
sticker(c=>{const S='#F2BE93',WH='#FFFFFF',FL=(...L)=>{for(const l of L)line(c,l,6,'rgba(40,20,60,.45)')};
 // legs, shoes
 for(const x of[1580,1678]){ink(c,poly([[x-46,840],[x+50,840],[x+44,1040],[x-40,1040]]),'#6B5844',{lw:10});FL([[x-24,900],[x-6,930],[x+16,934]],[[x-20,980],[x,996]]);ink(c,sp([[x-96,1078],[x-92,1034],[x-40,1018],[x+40,1022],[x+52,1060],[x+48,1080]]),'#5A3522',{lw:10});line(c,[[x-92,1068],[x+46,1070]],8,'#2E1A10',0)}
 // shirt, vest
 ink(c,sp([[1492,640],[1540,580],[1660,560],[1760,600],[1800,700],[1800,880],[1640,900],[1506,880],[1486,760]]),'#EBA91E',{lw:11,d:30});ink(c,poly([[1566,572],[1668,564],[1622,700]]),'#FFF6E4',{lw:8});
 for(const y of[742,812])ink(c,ov(1628,y,13,13),'#7A3FB5',{lw:6});FL([[1510,800],[1540,822],[1580,826]],[[1700,840],[1740,824]],[[1516,700],[1530,740]]);line(c,[[1534,840],[1590,846]],7,'#9A6A0C',0);
 // hair at the sides, curly, behind the head
 for(const[x,y,q]of[[1396,330,54],[1378,392,58],[1402,452,50],[1424,284,42],[1770,320,54],[1786,390,56]])ink(c,ov(x,y,q,q*.92),WH,{lw:10,sh:.18});for(const[x,y,q]of[[1404,350,40],[1396,410,44],[1770,350,42]]){c.fillStyle='#fff';F0.call(c,ov(x,y,q,q))}
 // ear, head
 ink(c,sp([[1424,372],[1396,350],[1382,388],[1398,436],[1430,430]]),S,{lw:9});line(c,[[1402,376],[1410,400],[1404,416]],5,'#B67A52');
 ink(c,sp([[1420,300],[1450,178],[1560,112],[1680,130],[1756,220],[1766,360],[1740,480],[1650,556],[1530,556],[1446,488],[1416,400]]),S,{lw:12,d:34});
 c.fillStyle='rgba(255,255,255,.8)';F0.call(c,sp([[1510,160],[1570,136],[1604,146],[1560,170],[1512,196]]));
 for(const L of[[[1530,214],[1590,204],[1650,214]],[[1544,240],[1590,232],[1636,240]]])line(c,L,6,'rgba(150,84,50,.6)');
 // beard
 ink(c,sp([[1430,436],[1462,452],[1520,470],[1590,476],[1690,466],[1752,430],[1748,520],[1700,590],[1650,606],[1616,636],[1580,612],[1530,618],[1494,570],[1448,540]]),WH,{lw:11,sh:.2,d:26});FL([[1500,540],[1530,574]],[[1680,540],[1660,580]],[[1604,570],[1610,610]]);
 // eyes: sly, to the side
 for(const[x,w]of[[1518,52],[1652,58]]){ink(c,ov(x,336,w,56),'#FFFFFF',{lw:8,sh:.12});c.save();c.clip(ov(x,336,w,56));c.fillStyle='#5B3A1E';F0.call(c,ov(x-22,346,27,30));c.fillStyle='#140C1E';F0.call(c,ov(x-24,346,16,19));c.fillStyle='#fff';F0.call(c,ov(x-31,336,8,9));c.fillStyle=S;F0.call(c,rr(x-70,270,140,x<1600?60:22,0));F0.call(c,rr(x-70,378,140,40,0));line(c,[[x-60,378],[x,372],[x+60,378]],8);c.restore();line(c,[[x-w,x<1600?330:300],[x,x<1600?328:292],[x+w,x<1600?334:300]],9)}
 // glasses, thin gold
 for(const[x,w]of[[1518,68],[1652,74]]){c.fillStyle='rgba(200,235,255,.20)';F0.call(c,ov(x,346,w,68));line(c,[[x-w+18,320],[x-w+34,300]],7,'rgba(255,255,255,.9)');c.strokeStyle=INK;c.lineWidth=13;S0.call(c,ov(x,346,w,68));c.strokeStyle='#F5B921';c.lineWidth=6;S0.call(c,ov(x,346,w,68))}line(c,[[1580,336],[1584,328],[1586,336]],7);
 // brows, one up
 ink(c,sp([[1442,268],[1478,250],[1540,262],[1590,300],[1544,298],[1490,286]]),WH,{lw:9,sh:.12});ink(c,sp([[1604,222],[1640,166],[1700,156],[1752,196],[1700,196],[1648,208]]),WH,{lw:9,sh:.12});
 // nose, moustache, grin
 ink(c,sp([[1560,372],[1544,420],[1556,452],[1590,462],[1624,450],[1630,418],[1606,376]]),'#EFAA7C',{lw:9,d:12});c.fillStyle='rgba(255,255,255,.6)';F0.call(c,ov(1572,420,9,13));
 ink(c,sp([[1462,520],[1530,536],[1620,534],[1690,506],[1688,548],[1640,584],[1560,590],[1492,566]]),'#7E1F33',{lw:9,sh:0});ink(c,sp([[1470,526],[1530,542],[1620,540],[1682,514],[1680,530],[1620,560],[1540,562],[1486,546]]),'#FFFFFF',{lw:0,sh:0});line(c,[[1682,498],[1702,506]],8);ink(c,sp([[1590,466],[1540,452],[1478,476],[1452,520],[1500,520],[1556,514],[1592,496],[1630,514],[1690,500],[1744,462],[1704,454],[1640,446]]),WH,{lw:10,sh:.16});
 // his arm: shoulder, elbow out over the wall, hand with one clear finger
 tube(c,[[1500,660],[1398,760],[1440,790]],84,'#FFF3DC',{lw:9});tube(c,[[1420,786],[1470,700],[1512,640]],78,'#FFF3DC',{lw:9});FL([[1400,740],[1424,752]],[[1444,768],[1468,764]],[[1454,712],[1490,726]]);
 ink(c,rr(1489,444,50,168,25),S,{lw:10,d:9});ink(c,rr(1500,452,28,32,13),'#FBE0C8',{lw:4,sh:0});ink(c,sp([[1458,596],[1484,560],[1560,556],[1590,590],[1584,650],[1540,674],[1478,664]]),S,{lw:10,d:14});for(const y of[588,612,636])line(c,[[1546,y],[1586,y+3]],7,'#B67A52');ink(c,sp([[1466,606],[1500,588],[1540,596],[1536,620],[1490,626]]),S,{lw:8,d:8})});
c.save();c.shadowColor='rgba(20,10,60,.55)';c.shadowBlur=40;c.shadowOffsetX=-14;c.drawImage(layer(c=>{ink(c,poly([[1716,110],[1990,40],[1990,1080],[1716,1000]]),'#2FA7D9',{lw:11});ink(c,poly([[1762,190],[1930,150],[1930,500],[1762,506]]),'#49BDEB',{lw:7});ink(c,poly([[1762,580],[1930,578],[1930,960],[1762,930]]),'#49BDEB',{lw:7});}),0,0);c.restore();
c.drawImage(layer(c=>{for(let i=0;i<4;i++)ink(c,rr(1684,660+i*36,74,34,17),'#F2BE93',{lw:9,d:8})}),0,0);
// ---- the jar
soft(1000,1046,300,30,1);soft(1000,1050,220,18,.8);
const JX=1000,JB=982;const GP=sp([[-240,-570],[240,-570],[296,-500],[300,-130],[262,-34],[150,0],[0,6],[-150,0],[-262,-34],[-300,-130],[-296,-500]]);
c.save();c.translate(JX,JB);c.rotate(-.035);c.scale(1.06,1.06);c.clip(GP);c.fillStyle='rgba(150,226,150,.58)';c.fillRect(-340,-620,680,660);c.fillStyle='rgba(176,226,96,.85)';c.fillRect(-340,-150,680,200);c.fillStyle='rgba(240,255,200,.9)';c.fillRect(-340,-156,680,10);c.restore();
sticker(c=>{c.translate(JX,JB);c.rotate(-.035);c.scale(1.06,1.06);
 // handle
 for(const[w,col]of[[26,INK],[13,'#DDE5F0']]){c.strokeStyle=col;c.lineWidth=w;S0.call(c,sp([[-232,-600],[-214,-690],[-110,-760],[0,-776],[110,-760],[214,-690],[232,-600]],false))}
 const G=GP;
 c.save();c.clip(G);

 // pickles that float around him
 // his scythe, folded in with him
 c.save();c.translate(0,18);c.scale(1.07,1.07);
 // his robe
 ink(c,sp([[-250,40],[-236,-150],[-170,-250],[0,-290],[170,-250],[236,-150],[250,40]]),ROBE,{sh:0,lw:11});
 // hood and face, pressed to the glass
 ink(c,sp([[-222,-180],[-238,-320],[-176,-424],[-70,-482],[22,-528],[84,-478],[180,-420],[238,-316],[222,-180],[126,-100],[0,-84],[-126,-100]]),ROBE,{sh:0,lw:12});
 ink(c,sp([[-168,-200],[-178,-316],[-128,-392],[0,-428],[128,-392],[178,-316],[168,-200],[96,-134],[0,-120],[-96,-134]]),'#0E0826',{sh:0,lw:0});
 c.save();c.translate(0,-284);c.scale(1.04,.93);const B='#FFF8E6';ink(c,sp([[-156,-30],[-134,-124],[0,-166],[134,-124],[156,-30],[132,62],[92,100],[84,154],[0,170],[-84,154],[-92,100],[-132,62]]),B,{lw:9,sh:0});
 for(const s of[-1,1]){ink(c,ov(s*68,-18,56,64),'#120A2B',{lw:0,sh:0});c.fillStyle='#35E0FF';F0.call(c,ov(s*68-24,-36,23,26));c.fillStyle='#fff';F0.call(c,ov(s*68-31,-46,10,11));line(c,[[s*18,-112],[s*70,-104],[s*120,-68]],14,'#6E6350')}
 c.fillStyle='#120A2B';F0.call(c,poly([[-14,60],[0,32],[14,60],[0,52]]));ink(c,sp([[-74,92],[0,78],[74,92],[68,140],[0,150],[-68,140]]),'#fff',{lw:9,sh:0});for(const x of[-42,-14,14,42])line(c,[[x,88],[x,143]],6);line(c,[[-70,116],[70,116]],6);c.restore();
 for(const[x,y,q,g]of[[96,-388,2.2,-.12]])put(c,x,y,g,q,c=>{ink(c,sp([[0,-26],[13,2],[0,18],[-13,2]]),'#3FC1FF',{lw:4.5,sh:0});c.fillStyle='#fff';F0.call(c,ov(-4,2,3,6))});
 // hands flat on the glass
 for(const s of[-1,1]){tube(c,[[s*150,-120],[s*214,-150],[s*206,-236]],56,ROBE);c.save();c.translate(s*206,-262);c.scale(s,1);for(const[r,L]of[[-1.95,58],[-1.62,70],[-1.28,68],[-.95,56]]){c.save();c.rotate(r);ink(c,rr(6,-12,L,24,12),B,{lw:7,sh:0});c.restore()}ink(c,ov(0,0,33,31),B,{lw:8,sh:0});c.restore()}
 c.restore();
 for(const[x,y,a]of[[-244,-168,.14],[-196,-118,-.16],[250,-172,-.12],[204,-116,.2]])put(c,x,y,a,.98,c=>{ink(c,rr(-38,-80,76,160,38),'#57B52A',{lw:9});for(const[u,v]of[[-14,-44],[14,-14],[-12,20],[12,48]]){c.fillStyle='#2F7F14';F0.call(c,ov(u,v,7,7))}});
 c.restore();
 ink(c,G,null,{lw:12});
 c.fillStyle='rgba(255,255,255,.8)';F0.call(c,sp([[-278,-420],[-232,-440],[-240,-230],[-280,-215]]));F0.call(c,sp([[-262,-210],[-246,-214],[-248,-170],[-262,-166]]));c.fillStyle='rgba(255,255,255,.4)';F0.call(c,sp([[250,-420],[266,-410],[270,-120],[252,-110]]));
 // label
 ink(c,sp([[-244,-140],[0,-126],[244,-140],[240,-22],[0,-6],[-240,-22]]),'#FFF7E0',{lw:9,sh:.06});c.save();c.translate(0,-68);text(c,'PICKLES',0,0,128,'#E11D1D',{f:'Lucky',edge:0});c.restore();
 // lid
 ink(c,rr(-262,-646,524,92,26),'#EF3B33',{lw:12});for(let i=-8;i<9;i++)line(c,[[i*29,-626],[i*29,-576]],6,'#A3151A',0);c.fillStyle='rgba(255,255,255,.32)';F0.call(c,rr(-236,-636,472,12,6))},7);
// ---- you, on your way out, one heavy step
soft(370,1022,240,24,.6);
// the pavement breaks under your foot
c.drawImage(layer(c=>{ink(c,sp([[70,1040],[150,1000],[330,984],[520,1000],[610,1040],[540,1080],[330,1096],[140,1084]]),'#2A1508',{lw:9,sh:0});for(const[g,L,w]of[[3.25,400,34],[-.06,430,34],[2.7,250,24],[.42,300,26]]){const cx=330,cy=1040,P=(d,o)=>[cx+Math.cos(g)*d-Math.sin(g)*o,cy+(Math.sin(g)*d+Math.cos(g)*o)*.42];ink(c,poly([P(60,-w),P(L*.45,-w*.2-14),P(L*.7,w*.5),P(L,0),P(L*.68,w*.9),P(L*.42,w*.55-8),P(60,w)]),'#2A1508',{lw:5,sh:0})}const SB=(P,h)=>{ink(c,poly([...P.slice(2),P[0],[P[0][0],P[0][1]+h],[P[3][0],P[3][1]+h],[P[2][0],P[2][1]+h]]),'#A8742F',{lw:9,sh:0});ink(c,poly(P),'#FFDDA0',{lw:9,d:10})};SB([[22,994],[84,936],[166,962],[122,1022]],20);SB([[112,1064],[190,1030],[262,1052],[196,1086]],16);SB([[500,992],[566,934],[640,968],[590,1026]],20);SB([[404,1064],[486,1034],[566,1052],[490,1088]],16);SB([[640,1050],[700,1012],[752,1036],[700,1072]],14)}),0,0);
for(const[x,y,q]of[[120,968,30],[78,990,22],[540,962,26],[580,986,18]]){c.fillStyle='rgba(255,246,225,.85)';c.fill(ov(x,y,q,q*.8))}
sticker(c=>{const FL=(...L)=>{for(const l of L)line(c,l,6,'rgba(8,60,30,.6)')};
 {const on=ON;ON=0;const Q=new Path2D('M446 676 L640 214 L944 172');c.lineCap='butt';c.lineJoin='miter';c.miterLimit=3;const st=(w,col)=>{c.strokeStyle=col;c.lineWidth=w;S0.call(c,Q)};c.lineJoin='round';st(134,INK);st(114,'#37A862');
  c.save();c.translate(20,18);line(c,[[470,650],[640,250],[930,204]],30,'rgba(10,70,40,.30)',0);c.restore();line(c,[[560,330],[606,214]],13,'rgba(255,255,255,.6)',0);line(c,[[664,172],[880,142]],13,'rgba(255,255,255,.6)',0);
  c.lineCap='butt';const Q2=new Path2D('M888 180 L946 172');c.strokeStyle=INK;c.lineWidth=142;S0.call(c,Q2);const Q3=new Path2D('M897 179 L937 173');c.strokeStyle='#2B8F50';c.lineWidth=124;S0.call(c,Q3);ON=on}FL([[636,268],[668,236],[720,232]],[[652,292],[690,262]],[[596,232],[622,252]],[[540,470],[582,486]],[[770,206],[776,236]]);
 put(c,424,1018,0,2.06,c=>person(c,{...CAST.you,age:15,t:-.3,pose:'walk',ph:.03,mood:'yawny',mk:1.02,look:[.9,.1],lean:-.17,l_:[-50,-250,-1.0,'fist'],noArm:'r',armsFront:[-1],tilt:-.13},1));
 c.fillStyle='rgba(255,255,255,.34)';F0.call(c,sp([[196,196],[250,160],[330,150],[300,178],[240,192],[206,222]]));c.fillStyle='rgba(255,255,255,.26)';F0.call(c,sp([[330,600],[362,570],[380,580],[352,640],[334,700]]));
 // light in the hair
 for(const L of[[[150,236],[180,196],[214,222]],[[266,176],[292,146],[320,178]],[[368,170],[396,150],[420,186]]])line(c,L,9,'rgba(255,190,120,.5)');
 FL([[330,740],[352,772],[344,800]],[[520,700],[500,740]]);
 // the flat hand in front of the yawn
 c.save();c.translate(282,516);c.rotate(-.16);c.scale(1.06,1.06);ink(c,sp([[-34,46],[-44,4],[-30,-26],[24,-30],[42,2],[34,46],[0,58]]),'#F9CDA2',{lw:9,d:12});for(const[x,y,g,L]of[[-31,-20,-.07,60],[-10,-28,-.02,72],[12,-28,.03,68],[33,-16,.09,56]]){c.save();c.translate(x,y);c.rotate(g);ink(c,rr(-12,-L,24,L+16,12),'#F9CDA2',{lw:7,sh:0});c.restore()}c.fillStyle='#F9CDA2';F0.call(c,ov(2,6,33,28));ink(c,sp([[36,20],[62,0],[78,8],[62,34],[36,46]]),'#F9CDA2',{lw:7,sh:0});c.restore()});
// ---- your hand around the handle
sticker(c=>{c.translate(984,158);c.rotate(-.06);c.scale(1.3,1.3);ink(c,sp([[-52,0],[-44,34],[0,46],[48,38],[58,6],[40,-10],[-36,-10]]),'#F9CDA2',{lw:9,d:14});for(let i=0;i<4;i++)ink(c,rr(-60+i*30,-52+Math.abs(i-1.4)*5,31,74,15.5),'#F9CDA2',{lw:8,d:8});ink(c,sp([[-58,30],[-40,14],[6,22],[14,38],[-6,48],[-44,50]]),'#F9CDA2',{lw:8,sh:0})});
PR.fill=F0;PR.stroke=S0;
