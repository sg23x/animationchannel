const{INK,sp,ov,rr,poly,ink,line,tube,text,dark,light,put,vgrad,person,CAST,death,bush}=m;
// a figure on its own layer with a white edge like a sticker
const sticker=(f,w=11,glow='rgba(20,30,90,.35)')=>{const a=new OffscreenCanvas(1920,1080),g=a.getContext('2d');f(g);const b=new OffscreenCanvas(1920,1080),h=b.getContext('2d');for(let i=0;i<32;i++){const q=i/32*Math.PI*2;h.drawImage(a,Math.cos(q)*w,Math.sin(q)*w)}h.globalCompositeOperation='source-in';h.fillStyle='#fff';h.fillRect(0,0,1920,1080);c.save();c.shadowColor=glow;c.shadowBlur=34;c.shadowOffsetY=12;c.drawImage(b,0,0);c.restore();c.drawImage(a,0,0)};
const drop=(c,x,y,s,r)=>put(c,x,y,r,s,c=>ink(c,sp([[0,-26],[13,2],[0,18],[-13,2]]),'#7FD6FF',{lw:5,hi:.4}));
c.fillStyle=vgrad(c,0,800,'#19A9F5','#B9ECFF');c.fillRect(0,0,1920,1080);
c.save();c.translate(1080,560);for(let i=0;i<16;i++){const a=i/16*Math.PI*2+.1;c.fillStyle='rgba(255,255,255,.22)';c.fill(poly([[0,0],[Math.cos(a)*1900,Math.sin(a)*1900],[Math.cos(a+.19)*1900,Math.sin(a+.19)*1900]]))}c.restore();
ink(c,sp([[-100,1300],[-100,760],[400,720],[960,760],[1500,710],[2050,770],[2050,1300]]),'#7BD14B',{sh:0,lw:8});
bush(c,1800,790,1.5,'#4FAE3F');bush(c,1330,770,.9,'#58B548');
// grandpa behind the tree
sticker(c=>{put(c,232,1030,0,1.72,c=>person(c,{...CAST.gramps,t:.25,mood:'smirk',l_:'shush',r:'down',tilt:.1,look:[1,.1]},1))},9);
ink(c,sp([[-90,1200],[-60,700],[-80,200],[-90,-60],[96,-60],[84,200],[96,700],[140,1200]]),'#B07B45',{d:26,lw:10});for(const y of[240,480,740])line(c,[[14,y],[30,y+70],[18,y+130]],9,'#7C5230');
ink(c,sp([[-200,-90],[-200,110],[-40,160],[90,120],[230,150],[360,60],[380,-90]]),'#46A838',{d:24,lw:10,hi:.12});
// you, bored
sticker(c=>put(c,640,1235,0,2.5,c=>person(c,{...CAST.you,age:12,t:.16,mood:'yawn',arm:1.2,r:[152,-236,-1.45,'fist'],l_:[-112,-196,-1.4,'fist'],tilt:-.09,held:[{h:'l',f:c=>{ink(c,poly([[-19,-10],[19,-10],[2,50]]),'#E7A85A',{lw:6});line(c,[[-10,-2],[7,24]],3,'#B9752F');ink(c,ov(0,-30,31,28),'#FF8FB3',{lw:6,hi:.25});ink(c,ov(3,-70,25,23),'#FFF3D6',{lw:6,hi:.25});ink(c,ov(6,-96,9,9),'#E8463A',{lw:4,hi:.3})}}]},1)));
// table
ink(c,sp([[330,985],[960,955],[1420,985],[1440,1040],[960,1075],[310,1040]]),'#E9A85C',{d:16,lw:10,hi:.15});
// Death hangs from the arm
sticker(c=>{put(c,1772,772,-1.08,1.52,c=>death(c,{mood:'sweat',sweat:1,t:-.25,l_:[-172,-468,-2.2,'fist'],r:[-152,-500,-2.2,'fist'],tilt:.66,hem:-60},1));for(const[x,y,s,r]of[[1330,300,1.7,.9],[1400,390,1.2,1.2],[1010,330,1.5,-.7],[960,430,1.1,-1]])drop(c,x,y,s,r)});
// the pull: small lines around the hands
for(const a of[-2.6,-2.1,2.4,1.9])line(c,[[1016+Math.cos(a)*92,650+Math.sin(a)*92],[1016+Math.cos(a)*138,650+Math.sin(a)*138]],10,'#fff',0);
c.save();c.translate(1130,142);c.rotate(-.025);text(c,'626 : 0',0,0,250,'#fff',{f:'Lucky',edge:78,ec:'#fff'});text(c,'626 : 0',0,0,250,'#FFDF2B',{f:'Lucky',edge:48});c.restore();
