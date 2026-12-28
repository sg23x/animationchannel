// What the scenes of THIS film share: its own things, tables, pictures that come back. Everything common comes from the library.
// Example: channels/last-to-know/videos/906-starter/scenes/kit.js. How to draw: handbook/08_DRAWING.md
export*from'/library/toon/lit/kit.js';
import*as K from'/library/toon/lit/kit.js';
const{ink,sp,poly,rr,ov,line,text,tube,put,INK,CAST,T}=K;
Object.assign(CAST,{
 baker:{hair:'short',hairCol:'#2E2230',skin:'#C98E62',top:'shirt',col:'#F4F0E8',apron:'#E8705F',pants:'#5B4A44',shoe:'#3B3340',age:40,h:465,hat:'chef',hatCol:'#FFFFFF',mus:'#2E2230',wide:1.2},
 teacher:{hair:'tufts',hairCol:'#C96B3F',skin:'#F9CDA2',top:'shirt',col:'#8FB8F0',pants:'#6B5844',shoe:'#5A3522',age:40,h:490,glasses:'square'},
});
export const PINK='#FF7FB6',SWEATER={top:'tee',col:PINK};
export const ball=c=>{ink(c,ov(0,0,30,28),PINK,{lw:5,hi:.25});line(c,[[-22,-10],[0,4],[24,-4]],4,'#C9427C');line(c,[[-18,12],[6,-18],[18,16]],4,'#C9427C');line(c,[[22,16],[40,30],[30,42]],4,'#C9427C')};
export const needles=c=>{line(c,[[-6,4],[46,-52]],11,INK,0);line(c,[[-6,4],[46,-52]],5,'#DCE6F2',0);ink(c,ov(48,-55,7,7),'#FFD34D',{lw:3,sh:0})};
export const scarf=c=>{ink(c,rr(-38,0,76,86,10),PINK,{lw:5,hi:.15});for(let i=1;i<5;i++)line(c,[[-32,i*17],[-16,i*17-7],[0,i*17],[16,i*17-7],[32,i*17]],3.5,'#C9427C')};
export const duck=c=>{ink(c,ov(0,8,27,19),'#FFD93B',{lw:4,sh:0});ink(c,ov(16,-13,15,14),'#FFD93B',{lw:4,sh:0});ink(c,poly([[28,-15],[44,-10],[28,-6]]),'#F0803C',{lw:3,sh:0});c.fillStyle=INK;c.fill(ov(19,-17,3.2))};
export const basket=c=>{for(const[x,y]of[[-24,-52],[22,-54],[0,-66]]){c.save();c.translate(x,y);ball(c);c.restore()}ink(c,poly([[-62,-50],[62,-50],[46,0],[-46,0]]),'#C98A4F',{lw:6,hi:.1});line(c,[[-52,-30],[52,-30]],4,'#8A5A30');line(c,[[-48,-14],[48,-14]],4,'#8A5A30')};
export const paper=c=>{ink(c,rr(-56,-76,112,140,6),'#FFFDF4',{lw:5,sh:.05});for(let i=0;i<3;i++)line(c,[[-38,14+i*15],[38,14+i*15]],4,'#8A93C4');text(c,'D',0,-30,78,'#E8463A',{f:'Lucky',edge:0})};
export const socks=c=>{for(const[x,a]of[[-46,-.25],[44,.35]])put(c,x,-14,a,1,c=>{ink(c,sp([[-16,-26],[12,-26],[14,0],[44,4],[42,22],[0,22],[-18,8]]),'#F4F0E8',{lw:5});line(c,[[-13,-16],[11,-16]],6,'#5BB5E8')});for(const[x,y]of[[-20,-52],[8,-60],[34,-48]])line(c,[[x,y],[x+7,y-14],[x-3,y-26],[x+5,y-38]],4,'#6FA83A')};
export const armchair=(S,x,y)=>S.solid('chair',x-100,x+100,y,150,c=>{c.fillStyle='rgba(40,20,80,.3)';c.fill(ov(x+14,y+4,160,18));for(const s of[-1,1])line(c,[[x+s*104,y-150],[x+s*120,y-6]],22,'#8A5A30');ink(c,rr(x-128,y-360,256,230,70),'#E8A04F',{lw:7,hi:.12});for(const s of[-1,1])ink(c,rr(x+s*124-28,y-196,56,100,22),'#C97F38',{lw:6});ink(c,rr(x-120,y-150,240,52,18),'#E8705F',{lw:7});line(c,[[x-150,y-22],[x-60,y+2],[x+60,y+2],[x+150,y-22]],13,'#8A5A30')},{soft:1,zy:y-40});
// a bush that stands in front of somebody (y = its floor line)
export const bush=(S,x,y,k=1.35)=>S.item(y,c=>T.bush3(c,x,y,k,{fl:['#F47C85','#fff'],seed:3}));
