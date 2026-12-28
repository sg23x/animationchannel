// Things of the cartoon look that a story can hold, put on a table or carry. Each is drawn around 0,0 = the point it stands on (bottom middle) or is held by (said behind it).
import{INK,sp,poly,rr,ov,ink,line,tube,text,dark,light,put,vgrad}from'./base.js';
import{skull}from'./death.js';
// a pickle. middle
export const pickle=(c,s=1,a=0,col='#5FC22C')=>put(c,0,0,a,s,c=>{ink(c,rr(-13,-32,26,64,13),col,{lw:5,hi:.16});for(const[x,y]of[[-4,-16],[5,-4],[-4,9],[5,19]]){c.fillStyle='#358A14';c.fill(ov(x,y,2.6,2.6))}});
// Grandpa's jar of pickles, stands on 0,0, 150 high. o: lid 0..1 (1 = off, beside), lock, chain, n pickles, label
export const jar=(c,s=1,o={})=>put(c,0,0,o.a||0,s,c=>{const G=sp([[-46,-124],[46,-124],[60,-106],[62,-22],[52,-4],[0,0],[-52,-4],[-62,-22],[-60,-106]]);c.save();c.clip(G);c.fillStyle='rgba(225,255,225,.75)';c.fillRect(-70,-130,140,140);c.fillStyle='rgba(176,226,96,.75)';c.fillRect(-70,-100,140,110);const n=o.n??4;for(let i=0;i<n;i++)put(c,-36+i*(72/Math.max(1,n-1)),-46-(i%2)*6,(i%2?-.12:.1),1,c=>pickle(c,1.05));c.restore();ink(c,G,null,{lw:6});line(c,[[-48,-100],[-48,-40]],6,'rgba(255,255,255,.8)');if(o.label!==0)ink(c,rr(-40,-46,80,30,5),'#FFF7E0',{lw:4,sh:0}),text(c,o.label||'PICKLES',0,-30,17,'#E11D1D',{f:'Lucky',edge:0});
 if(o.chain)for(const q of[[[-60,-100],[60,-26]],[[60,-100],[-60,-26]]]){line(c,q,13,INK,0);c.setLineDash([9,7]);line(c,q,7,'#D3DBE8',0);c.setLineDash([])}
 const k=o.lid||0;c.save();if(k)c.translate(-k*20,-k*50),c.rotate(-k*.5);ink(c,rr(-54,-150,108,30,8),'#EF3B33',{lw:6,hi:.2});for(let i=-4;i<5;i++)line(c,[[i*11,-144],[i*11,-127]],3,'#A3151A',0);c.restore();
 if(o.lock)put(c,0,-82,0,1,c=>{c.strokeStyle=INK;c.lineWidth=13;c.stroke(sp([[-12,-6],[-12,-24],[0,-34],[12,-24],[12,-6]],false));c.strokeStyle='#C9D3E3';c.lineWidth=6;c.stroke(sp([[-12,-6],[-12,-24],[0,-34],[12,-24],[12,-6]],false));ink(c,rr(-21,-8,42,36,7),'#FFC21E',{lw:5});c.fillStyle=INK;c.fill(ov(0,8,4.5,4.5));c.fillRect(-2,8,4,11)})});
// the big jar, 420 high. o.who = the Reaper sits inside; o.look [x,y], o.mood, o.hands 0/1, o.fog 0..1 breath on the glass, o.handle. 0,0 = bottom middle; with o.hang the point of the handle is 0,0
export const bigJar=(c,s=1,o={},l=0)=>put(c,0,0,o.a||0,s,c=>{if(o.hang)c.translate(0,512);const G=sp([[-152,-362],[152,-362],[188,-318],[190,-76],[165,-20],[0,4],[-165,-20],[-190,-76],[-188,-318]]);
 if(o.handle!==0){const q=sp([[-147,-380],[-136,-438],[-70,-484],[0,-494],[70,-484],[136,-438],[147,-380]],false);line(c,[[0,0],[0,0]],1);c.lineCap='round';c.strokeStyle=INK;c.lineWidth=19;c.stroke(q);c.strokeStyle='#DDE5F0';c.lineWidth=9;c.stroke(q)}
 c.save();c.clip(G);c.fillStyle='rgba(205,245,205,.62)';c.fillRect(-200,-380,400,400);
 if(o.who){const br=sin(l*3)*2;ink(c,sp([[-160,30],[-150,-90],[-108,-160],[0,-184],[108,-160],[150,-90],[160,30]]),'#3A2C7C',{lw:7,sh:.3});ink(c,sp([[-140,-118],[-150,-212],[-110,-280],[-44,-318],[10,-338+br],[54,-314],[114,-276],[150,-208],[140,-118],[80,-66],[0,-56],[-80,-66]]),'#3A2C7C',{lw:7,sh:.3,hi:.12});ink(c,sp([[-116,-124],[-122,-204],[-88,-258],[0,-284],[88,-258],[122,-204],[116,-124],[66,-80],[0,-70],[-66,-80]]),'#150C33',{lw:0,sh:0});
  c.save();c.translate(0,-186+br);skull(c,{mood:o.mood||'panic',look:o.look,talk:o.talk,sweat:o.sweat},112,0,l);c.restore();
  if(o.hands!==0)for(const sd of[-1,1]){tube(c,[[sd*108,-74],[sd*144,-96],[sd*138,-150]],34,'#46378F',{lw:6});c.save();c.translate(sd*138,-168);c.scale(sd,1);for(const[r,L]of[[-1.95,36],[-1.62,44],[-1.28,42],[-.95,35]]){c.save();c.rotate(r);ink(c,rr(4,-7,L,14,7),'#F6F1E4',{lw:4.5,sh:0});c.restore()}ink(c,ov(0,0,20,19),'#F6F1E4',{lw:5,sh:0});if(o.band!==0&&sd>0){c.rotate(-2.75);ink(c,rr(8,-12,34,24,11),'#fff',{lw:5,sh:.08});line(c,[[19,-10],[22,10]],3,'#B9C4D8');line(c,[[30,-10],[33,10]],3,'#B9C4D8')}c.restore()}}
 if(o.n!==0)for(const[x,y,a]of(o.who?[[-160,-88,.16],[-130,-60,-.14],[162,-90,-.14],[134,-58,.18]]:[[-120,-60,.1],[-60,-70,-.08],[0,-60,.05],[60,-72,.12],[120,-60,-.1]]))put(c,x,y,a,1.5,c=>pickle(c));
 if(o.fog){c.fillStyle=`rgba(255,255,255,${.7*o.fog})`;c.fill(ov(0,-104,70,34))}c.restore();
 ink(c,G,null,{lw:8});line(c,[[-164,-300],[-166,-170]],11,'rgba(255,255,255,.75)');line(c,[[160,-296],[164,-120]],7,'rgba(255,255,255,.5)');
 ink(c,sp([[-140,-86],[0,-78],[140,-86],[136,-18],[0,-8],[-136,-18]]),'#FFF7E0',{lw:6,sh:.05});text(c,'PICKLES',0,-46,66,'#E11D1D',{f:'Lucky',edge:0});
 const k=o.lid||0;c.save();if(k){c.translate(-k*60,-k*150);c.rotate(-k*.6)}ink(c,rr(-166,-416,332,60,16),'#EF3B33',{lw:8,hi:.18});for(let i=-8;i<9;i++)line(c,[[i*18.5,-404],[i*18.5,-368]],4,'#A3151A',0);c.restore()});
// the scythe, foot at 0,0, 560 high
export const scythe=(c,s=1,a=0)=>put(c,0,0,a,s,c=>{tube(c,[[0,0],[-6,-190],[-3,-360],[0,-516]],14,'#A56A3A',{lw:6});ink(c,sp([[14,-500],[18,-544],[-6,-578],[-58,-592],[-116,-576],[-160,-522],[-104,-538],[-54,-534],[-22,-518],[-12,-498]]),'#D9E1EC',{lw:7,sh:.14});line(c,[[-14,-504],[14,-502]],5)});
// one onion (whole or half peeled), middle
export const onion=(c,s=1,k=0)=>put(c,0,0,0,s,c=>{ink(c,sp([[0,-34],[8,-22],[28,-8],[30,12],[14,28],[-14,28],[-30,12],[-28,-8],[-8,-22]]),k>.5?'#FFF3D6':'#D9934A',{lw:5,hi:.2});line(c,[[-10,-18],[-16,4],[-8,24]],3,k>.5?'#E5D2A0':'#A8642A');line(c,[[10,-18],[16,4],[8,24]],3,k>.5?'#E5D2A0':'#A8642A');line(c,[[0,-34],[-4,-46]],4);line(c,[[0,-34],[6,-45]],4)});
// a tulip, foot at 0,0. h = how far it hangs its head 0..1, col, plastic
export const tulip=(c,s=1,h=0,col='#FF5F86',o={})=>put(c,0,0,0,s,c=>{const x=h*34,y=-86+h*40;line(c,[[0,0],[2,-44],[x*.6,-84+h*8],[x,y]],8,INK);line(c,[[0,0],[2,-44],[x*.6,-84+h*8],[x,y]],4.5,'#3F8A3C');ink(c,sp([[0,-6],[-22,-30],[-26,-52],[-8,-30]]),'#4FA83F',{lw:4,sh:0});put(c,x,y,h*2.3,1,c=>{ink(c,sp([[-17,4],[-20,-22],[-9,-14],[0,-28],[9,-14],[20,-22],[17,4],[0,14]]),col,{lw:5,hi:.2});if(o.tag){line(c,[[14,2],[30,14]],3);ink(c,rr(26,8,40,24,4),'#fff',{lw:3.5,sh:0});text(c,o.tag,46,21,14,INK,{edge:0})}})});
// birthday cake 0,0 = bottom middle. n candles, on = burning
export const cake=(c,s=1,n=3,on=1,l=0)=>put(c,0,0,0,s,c=>{ink(c,ov(0,-2,92,13),'#DDE5F0',{lw:5,sh:0});ink(c,rr(-72,-62,144,60,10),'#C98A4F',{lw:6});ink(c,sp([[-74,-58],[-74,-76],[0,-84],[74,-76],[74,-58],[52,-40],[30,-56],[8,-38],[-16,-56],[-40,-40],[-58,-56]]),'#FFB3CC',{lw:6,hi:.2});for(let i=0;i<n;i++){const x=n>1?-54+i*(108/(n-1)):0;ink(c,rr(x-4,-108,8,30,3),['#5BB5E8','#FFC531','#6FC28A'][i%3],{lw:3.5,sh:0});if(on)ink(c,sp([[x,-130+sin(l*13+i)*3],[x+7,-116],[x,-108],[x-7,-116]]),'#FFC531',{lw:3,sh:0})}});
// ice cream in the hand (the hand holds the cone at 0,0)
export const icecream=(c,s=1,k=1)=>put(c,0,0,0,s,c=>{ink(c,poly([[-17,-14],[17,-14],[2,42]]),'#E7A85A',{lw:5});line(c,[[-10,-6],[7,20]],2.6,'#B9752F');if(k>.3)ink(c,ov(0,-32,27,24),'#FF8FB3',{lw:5,hi:.2});if(k>.7)ink(c,ov(3,-66,21,19),'#FFF3D6',{lw:5,hi:.2})});
// a playing card. middle. t: text
export const card=(c,s=1,a=0,t='',col='#E8463A')=>put(c,0,0,a,s,c=>{ink(c,rr(-24,-34,48,68,7),t?'#fff':'#5B6FB5',{lw:4.5,sh:.05});if(t)text(c,t,0,2,32,col,{edge:0});else line(c,[[-14,-22],[14,22]],4,'#fff',0),line(c,[[14,-22],[-14,22]],4,'#fff',0)});
// hats, 0,0 = brim. k 0..5
export const hatK=(c,k=0,s=1)=>put(c,0,0,0,s,c=>{const C=['#3B3340','#B5453C','#5B8FD9','#E9C46A','#37A862','#8E5BC0'][k%6];if(k%3==0){ink(c,ov(0,0,46,11),C,{lw:5});ink(c,rr(-28,-52,56,52,6),C,{lw:5,hi:.12});ink(c,rr(-28,-18,56,12,2),'#E8463A',{lw:3.5,sh:0})}else if(k%3==1){ink(c,ov(0,0,54,13),C,{lw:5});ink(c,sp([[-30,-2],[-24,-36],[0,-44],[24,-36],[30,-2]]),C,{lw:5,hi:.14})}else{ink(c,sp([[-34,0],[-30,-28],[0,-42],[30,-28],[34,0]]),C,{lw:5,hi:.14});ink(c,ov(0,-44,8,8),'#fff',{lw:4,sh:0});ink(c,rr(-38,-10,76,16,8),light(C,.4),{lw:5,sh:0})}});
// balloon, knot at 0,0, string down
export const balloon=(c,s=1,col='#E8463A',l=0,L=150)=>put(c,0,0,sin(l*1.3)*.05,s,c=>{line(c,[[0,0],[8,L*.4],[-4,L*.7],[2,L]],3.5);ink(c,sp([[0,0],[-34,-34],[-40,-76],[0,-112],[40,-76],[34,-34]]),col,{lw:5.5,hi:.2});ink(c,poly([[-7,8],[7,8],[0,-2]]),col,{lw:4,sh:0});c.fillStyle='rgba(255,255,255,.6)';c.fill(ov(-16,-78,7,14,.4))});
// a wrench, held in the middle
export const wrench=(c,s=1,a=0)=>put(c,0,0,a,s,c=>{ink(c,rr(-9,-70,18,120,8),'#AEB9CC',{lw:5});ink(c,sp([[-26,-104],[-12,-112],[-12,-88],[12,-88],[12,-112],[26,-104],[28,-80],[12,-62],[-12,-62],[-28,-80]]),'#C9D3E3',{lw:5})});
// a pillow, held at 0,0
export const pillow=(c,s=1,a=0)=>put(c,0,0,a,s,c=>ink(c,sp([[-60,-34],[0,-28],[60,-34],[54,0],[60,34],[0,28],[-60,34],[-54,0]]),'#FFFFFF',{lw:6,sh:.1}));
// a cloth or towel hanging from the hand
export const towel=(c,s=1,l=0)=>put(c,0,0,0,s,c=>ink(c,sp([[-24,-8],[24,-8],[30,50+sin(l*3)*3],[10,78],[-14,70],[-30,56]]),'#fff',{lw:5}));
// flat garden table on S. id, x middle, y floor, h. Two stools beside it: stool(S,id,x,y)
export const gtable=(S,id,x,y,o={})=>{const h=o.h||170,w=o.w||190;return S.solid(id,x-w+30,x+w-30,y,h,c=>{ink(c,rr(x-15,y-h+10,30,h-10,5),'#B9824F');ink(c,sp([[x-86,y+4],[x-40,y-20],[x+40,y-20],[x+86,y+4]]),'#B9824F',{lw:6});ink(c,rr(x-w,y-h-6,w*2,30,13),o.col||'#E9A85C',{hi:.18})},{dep:30,...o})};
export const stool=(S,id,x,y,o={})=>S.solid(id,x-50,x+50,y-6,o.h||104,c=>{const h=o.h||104;for(const s of[-1,1])line(c,[[x+s*34,y-h],[x+s*44,y]],13,INK,0),line(c,[[x+s*34,y-h],[x+s*44,y]],7,'#C98A4F',0);ink(c,rr(x-54,y-h-4,108,22,10),o.col||'#E8705F',{hi:.15})},{soft:1,zy:o.zy??y-12});
