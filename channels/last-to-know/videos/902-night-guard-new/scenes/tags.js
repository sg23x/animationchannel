// faces in the name tags, new look
import{cast,youBack}from'./common.js';import{tag as t0}from'/library/stage.js';
const bg=(g,a,b)=>{g.fillStyle=b;g.fillRect(0,0,420,420);const q=g.createRadialGradient(210,160,20,210,200,290);q.addColorStop(0,a);q.addColorStop(1,b);g.fillStyle=q;g.fillRect(0,0,420,420)};
t0('YOU',g=>{bg(g,'#3F6B62','#0E1F24');at(g,210,980,0,.52,()=>youBack(g,{t:1,wordZ:'700 80px',h:{turn:.4}}))});
t0('RAY',g=>{bg(g,'#5A6E8C','#141C2E');at(g,210,985,0,.52,()=>cast(g,'ray',{t:1,h:{open:1}}))});
t0('BOSS',g=>{bg(g,'#A32A28','#22070C');g.fillStyle='#0A0608';g.beginPath();g.ellipse(210,170,66,82,0,0,TAU);g.fill();g.fillRect(178,230,64,60);g.beginPath();g.moveTo(40,430);g.bezierCurveTo(48,304,130,304,178,278);g.lineTo(242,278);g.bezierCurveTo(290,304,372,304,380,430);g.fill()});
t0('BOSS',g=>{bg(g,'#A34A40','#22070C');at(g,210,1010,0,.51,()=>cast(g,'owner',{t:1,h:{open:1,smile:.4,angry:.3}}))},'s121');
