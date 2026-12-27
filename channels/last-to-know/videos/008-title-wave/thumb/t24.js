const{INK,sp,ov,rr,poly,ink,line,tube,text,dark,light,put,vgrad,person,CAST,bush,flower}=m;
const PR=OffscreenCanvasRenderingContext2D.prototype,F0=PR.fill,S0=PR.stroke;let ON=0;
const RGB=h=>{const v=parseInt(h.slice(1),16);return[v>>16,v>>8&255,v&255]},lum=h=>{const[a,b,d]=RGB(h);return(.3*a+.59*b+.11*d)/255};
const ROBE='#33237A';
PR.fill=function(q,r){F0.apply(this,arguments);if(!ON||!(q instanceof Path2D)||r=='evenodd'||typeof this.fillStyle!='string'||this.fillStyle[0]!='#')return;const C=this.fillStyle.toUpperCase(),L=lum(C),rb=C==ROBE;if(L<.12&&!rb||['#FFD93B','#8FE3FF','#FFFFFF','#F6E9C8','#FFF8E6','#F4FFF2'].includes(C))return;const[a,b,d]=RGB(C),z=Math.min(1,Math.hypot(this.getTransform().a,this.getTransform().b)/1.5)*(this.kk||1),dk=`rgba(${a*.5|0},${b*.36|0},${d*.55|0},.68)`;ON=0;this.save();this.clip(q);for(const[dx,dy,col,bl]of[[-20,-24,rb?'rgba(8,4,24,.9)':dk,50],[14,15,rb?'rgba(168,120,255,.95)':'rgba(255,255,255,.55)',rb?22:28]]){this.shadowColor=col;this.shadowBlur=bl*z;this.shadowOffsetX=dx*z;this.shadowOffsetY=dy*z;const p=new Path2D;p.rect(-3e3,-3e3,6e3,6e3);p.addPath(q);this.fillStyle='#000';F0.call(this,p,'evenodd')}this.restore();ON=1};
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
// ---- grandpa leans out from behind the door
soft(1600,1066,170,22,.55);
sticker(c=>{const hx=1572,hy=368;for(const s of[-1,1])ink(c,sp([[hx+s*140,hy-140],[hx+s*240,hy-112],[hx+s*264,hy-50],[hx+s*250,hy],[hx+s*268,hy+54],[hx+s*224,hy+98],[hx+s*140,hy+92],[hx+s*130,hy-20]]),'#FFFFFF',{lw:9,sh:.14});
 put(c,1652,1090,0,2.36,c=>person(c,{...CAST.gramps,old:0,glasses:'thin',t:-.3,mood:'smirk',l_:[-52,-224,-1.57,'fist',-1],noArm:'r',armsFront:[-1],lean:-.13,tilt:-.06,look:[-1,.25],hair:'none'},1));
 c.save();c.translate(1532,560);c.rotate(.05);c.scale(1.12,1.12);ink(c,rr(-25,-112,50,128,25),'#F2C29A',{lw:10});ink(c,rr(-13,-104,26,30,13),'#FBE3CF',{lw:4,sh:0});ink(c,ov(-4,30,60,52),'#F2C29A',{lw:10});for(const y of[14,34,52])line(c,[[-50,y],[-20,y+2]],6,dark('#F2C29A',.35));c.restore()});
c.save();c.shadowColor='rgba(20,10,60,.55)';c.shadowBlur=40;c.shadowOffsetX=-14;c.drawImage(layer(c=>{ink(c,poly([[1716,110],[1990,40],[1990,1080],[1716,1000]]),'#2FA7D9',{lw:11});ink(c,poly([[1762,190],[1930,150],[1930,500],[1762,506]]),'#49BDEB',{lw:7});ink(c,poly([[1762,580],[1930,578],[1930,960],[1762,930]]),'#49BDEB',{lw:7});}),0,0);c.restore();
c.drawImage(layer(c=>{for(let i=0;i<4;i++)ink(c,rr(1688,640+i*32,66,30,15),'#F2C29A',{lw:8,sh:0})}),0,0);
// ---- you, on your way out, one heavy step
soft(370,1022,240,24,.6);
sticker(c=>{tube(c,[[486,640],[640,560],[716,420],[868,226]],92,'#37A862');put(c,440,1018,0,2.06,c=>person(c,{...CAST.you,age:15,t:-.3,pose:'walk',ph:.03,mood:'yawny',look:[.9,.1],l_:[-54,-262,-1.0,'open'],noArm:'r',armsFront:[-1],tilt:-.13},1))});
// ---- the jar
soft(990,1042,270,26,.9);
const JX=990,JB=968;const GP=sp([[-240,-570],[240,-570],[296,-500],[300,-130],[262,-34],[150,0],[0,6],[-150,0],[-262,-34],[-300,-130],[-296,-500]]);
c.save();c.translate(JX,JB);c.rotate(-.035);c.scale(.95,.95);c.clip(GP);c.fillStyle='rgba(232,255,244,.42)';c.fillRect(-340,-620,680,660);c.fillStyle='rgba(176,226,96,.85)';c.fillRect(-340,-150,680,200);c.fillStyle='rgba(240,255,200,.9)';c.fillRect(-340,-156,680,10);c.restore();
sticker(c=>{c.translate(JX,JB);c.rotate(-.035);c.scale(.95,.95);
 // handle
 for(const[w,col]of[[26,INK],[13,'#DDE5F0']]){c.strokeStyle=col;c.lineWidth=w;S0.call(c,sp([[-226,-590],[-206,-690],[-96,-774],[50,-774],[200,-690],[226,-590]],false))}
 const G=GP;
 c.save();c.clip(G);

 // pickles that float around him
 // his scythe, folded in with him
 tube(c,[[262,40],[256,-240],[236,-470]],20,'#9A6238',{lw:9});ink(c,sp([[262,-452],[250,-528],[150,-560],[20,-556],[-110,-516],[-196,-436],[-90,-478],[30,-498],[140,-492],[214,-460]]),'#A9B4C8',{lw:10,sh:.2});line(c,[[-90,-496],[30,-524],[150,-522]],7,'#FFFFFF');
 for(const[x,y,a]of[[-246,-84,.12],[248,-84,-.1]])put(c,x,y,a,1,c=>{ink(c,rr(-38,-80,76,160,38),'#57B52A',{lw:9});for(const[u,v]of[[-14,-44],[14,-14],[-12,20],[12,48]]){c.fillStyle='#2F7F14';F0.call(c,ov(u,v,7,7))}});
 // his robe, folded small, one knee and one sandal
 ink(c,sp([[-250,40],[-236,-150],[-170,-250],[0,-290],[170,-250],[236,-150],[250,40]]),ROBE,{sh:0,lw:11});
 // hood and face, pressed to the glass
 ink(c,sp([[-204,-190],[-216,-320],[-160,-412],[-60,-462],[14,-492],[74,-458],[164,-408],[216,-316],[204,-190],[120,-110],[0,-92],[-120,-110]]),ROBE,{sh:0,lw:12});
 ink(c,sp([[-168,-200],[-178,-316],[-128,-392],[0,-428],[128,-392],[178,-316],[168,-200],[96,-134],[0,-120],[-96,-134]]),'#0E0826',{sh:0,lw:0});
 c.save();c.translate(0,-272);c.scale(1.04,.93);const B='#FFF8E6';ink(c,sp([[-156,-30],[-134,-124],[0,-166],[134,-124],[156,-30],[132,62],[92,100],[84,154],[0,170],[-84,154],[-92,100],[-132,62]]),B,{lw:9,sh:0});
 for(const s of[-1,1]){ink(c,ov(s*68,-18,56,64),'#120A2B',{lw:0,sh:0});c.fillStyle='#35E0FF';F0.call(c,ov(s*68-10,-4,24,28));c.fillStyle='#fff';F0.call(c,ov(s*68-17,-15,10,12));line(c,[[s*18,-112],[s*70,-104],[s*120,-68]],14,'#6E6350')}
 c.fillStyle='#120A2B';F0.call(c,poly([[-14,60],[0,32],[14,60],[0,52]]));ink(c,sp([[-74,92],[0,78],[74,92],[68,140],[0,150],[-68,140]]),'#fff',{lw:9,sh:0});for(const x of[-42,-14,14,42])line(c,[[x,88],[x,143]],6);line(c,[[-70,116],[70,116]],6);c.restore();
 // hands flat on the glass
 for(const s of[-1,1]){tube(c,[[s*150,-120],[s*214,-150],[s*206,-236]],56,ROBE);c.save();c.translate(s*206,-262);c.scale(s,1);for(const[r,L]of[[-1.95,58],[-1.62,70],[-1.28,68],[-.95,56]]){c.save();c.rotate(r);ink(c,rr(6,-12,L,24,12),B,{lw:7,sh:0});c.restore()}ink(c,ov(0,0,33,31),B,{lw:8,sh:0});c.restore()}
 c.restore();
 ink(c,G,null,{lw:12});
 c.fillStyle='rgba(255,255,255,.8)';F0.call(c,sp([[-262,-430],[-236,-440],[-244,-250],[-264,-240]]));F0.call(c,sp([[-262,-210],[-246,-214],[-248,-170],[-262,-166]]));c.fillStyle='rgba(255,255,255,.4)';F0.call(c,sp([[250,-420],[266,-410],[270,-120],[252,-110]]));
 // label
 ink(c,sp([[-214,-126],[0,-112],[214,-126],[210,-26],[0,-10],[-210,-26]]),'#FFF7E0',{lw:9,sh:.1});c.save();c.translate(0,-66);text(c,'PICKLES',0,0,104,'#E8302A',{f:'Lucky',edge:16,ec:'#fff'});c.restore();
 // lid
 ink(c,rr(-262,-646,524,92,26),'#EF3B33',{lw:12});for(let i=-8;i<9;i++)line(c,[[i*29,-626],[i*29,-576]],6,'#A3151A',0);c.fillStyle='rgba(255,255,255,.32)';F0.call(c,rr(-236,-636,472,12,6))},7);
// ---- your hand around the handle
sticker(c=>{c.translate(912,214);c.rotate(-.1);ink(c,sp([[-52,-20],[-34,-50],[40,-52],[62,-20],[58,34],[-38,40],[-56,16]]),'#F9CDA2',{lw:9});for(const x of[-22,6,34])line(c,[[x,-4],[x+3,32]],6,dark('#F9CDA2',.4))});
PR.fill=F0;PR.stroke=S0;
