const{INK,sp,ov,rr,poly,ink,line,tube,text,dark,light,put,vgrad,person,CAST,death,tree,bush}=m;
// sky, hills, garden
c.fillStyle=vgrad(c,0,760,'#4FC3FF','#BDEBFF');c.fillRect(0,0,1920,1080);
c.save();c.translate(960,560);for(let i=0;i<18;i++){const a=i/18*Math.PI*2;c.fillStyle='rgba(255,255,255,.20)';c.fill(poly([[0,0],[Math.cos(a)*1700,Math.sin(a)*1700],[Math.cos(a+.17)*1700,Math.sin(a+.17)*1700]]))}c.restore();
ink(c,sp([[-100,1200],[-100,700],[400,640],[960,690],[1500,630],[2050,700],[2050,1200]]),'#7FCB52',{sh:0,lw:8});
for(const[x,s]of[[1720,1.5],[1420,.9]])bush(c,x,700,s,'#58AE44');
// grandpa behind the tree
person0();
function person0(){put(c,250,1010,0,1.62,c=>person(c,{...CAST.gramps,t:.35,mood:'smirk',r:'shush',l_:'down',tilt:.08},1));
 ink(c,sp([[-60,1100],[-40,700],[-60,200],[-80,-60],[130,-60],[118,200],[130,700],[170,1100]]),'#A8743F',{d:26});for(const y of[180,420,640])line(c,[[20,y],[34,y+70],[24,y+130]],8,'#7C5230');
 ink(c,sp([[-200,-80],[-200,140],[-40,190],[90,150],[230,170],[330,60],[330,-80]]),'#4FA23F',{d:24});}
// you
put(c,690,1270,0,2.15,c=>person(c,{...CAST.you,age:12,t:.12,mood:'yawn',r:[128,-318,-1.4,'fist'],l_:[-120,-236,-1.4,'fist'],tilt:-.1,held:[{h:'l',f:c=>{ink(c,poly([[-20,-14],[20,-14],[2,52]]),'#E7A85A',{lw:6});line(c,[[-12,-6],[8,24]],3,'#B9752F');ink(c,ov(0,-34,30,28),'#FF9DBB',{lw:6,hi:.2});ink(c,ov(4,-74,24,22),'#FFF3D6',{lw:6,hi:.2});ink(c,ov(6,-98,8,8),'#E8463A',{lw:4})}}]},1));
// table
ink(c,sp([[360,880],[960,850],[1560,880],[1580,930],[960,960],[340,930]]),'#E2A35A',{d:16,lw:10});ink(c,poly([[880,955],[1040,955],[1070,1100],[850,1100]]),'#C4833F',{lw:10});
// Death hangs from the arm
put(c,1580,730,-1.08,1.32,c=>death(c,{mood:'sweat',sweat:1,t:-.25,l_:[-172,-468,-2.2,'fist'],r:[-150,-500,-2.2,'fist'],tilt:.62,hem:-60},1));
text(c,'626 : 0',1010,135,270,'#FFE03A',{f:'Lucky',edge:54});
