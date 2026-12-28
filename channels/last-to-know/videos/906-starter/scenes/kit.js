// what the scenes of THIS film share. Everything common comes from the library
export*from'/library/toon/lit/kit.js';
import*as K from'/library/toon/lit/kit.js';
const{ink,sp,poly,rr,ov,line,text,tube,put,INK}=K;
export const bowl=c=>{c.fillStyle='rgba(44,24,104,.25)';c.fill(ov(26,2,104,14));ink(c,sp([[-96,-66],[96,-66],[74,-14],[44,0],[-44,0],[-74,-14]]),'#fff',{lw:7,d:12});line(c,[[-80,-34],[0,-26],[80,-34]],8,'#4FA3E8');ink(c,ov(0,-68,96,20),'#FFFDF4',{lw:7,sh:0});for(let i=0;i<8;i++){const x=-62+i*18,y=-70+(i%3)*5-3;c.lineWidth=9;c.strokeStyle=INK;c.stroke(ov(x,y,9,8));c.lineWidth=4.5;c.strokeStyle=['#F4574F','#FFC531','#4FB3F2','#7ED08C'][i%4];c.stroke(ov(x,y,9,8))}};
export const spoon=c=>{tube(c,[[0,46],[0,-40]],8,'#DCE6F2',{lw:4.5});ink(c,ov(0,-62,17,26),'#E9F0F8',{lw:5.5,hi:.3})};
export const list=(c,big=0)=>{c.fillStyle='rgba(44,24,104,.25)';c.fill(poly([[-52,8],[70,8],[84,20],[-40,20]]));ink(c,poly([[-60,-10],[56,-16],[70,10],[-50,14]]),'#FFFDF2',{lw:5,sh:.08});for(let i=0;i<3;i++)line(c,[[-44+i*5,-6+i*6],[40+i*6,-10+i*6]],2.6,'#7A83AE')};
// the table where you sit, always the same: you left, the bowl, the list, Mom behind
export const BREAKFAST=(S,o={})=>{K.kitchen(S,{table:1,tx0:560,tx1:1220,ty:930});K.chair(S,'chair',640,872,{h:150});
 K.you(S,640,880,11,{pose:'sit',seat:150,t:.15,...o.you});if(o.mom!==0)K.mom(S,o.mx??1080,850,{t:-.25,...o.mom});
 S.prop('bowl',800,932,176,bowl,{on:'table'});S.prop('list',985,933,178,c=>list(c),{on:'table'})};
