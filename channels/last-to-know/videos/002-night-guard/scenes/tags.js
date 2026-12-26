// faces in the name tags
import{tag,guardBack,rayFront,bossFront}from'/library/stage.js';
const bg=(g,a,b)=>{const q=g.createRadialGradient(210,160,20,210,200,290);q.addColorStop(0,a);q.addColorStop(1,b);g.fillStyle=q;g.fillRect(0,0,420,420)};
tag('YOU',g=>{bg(g,'#2A3A66','#0B1024');at(g,210,330,0,.86,()=>guardBack(g,{t:0,p:LAMP,arm:'down',turn:.35}))});
tag('RAY',g=>{bg(g,'#35507E','#0C1226');at(g,206,372,0,.66,()=>rayFront(g,{t:0,p:LAMP,p2:NIGHT,side:1,arm:'down',look:.1,open:1}))});
// nobody has seen the boss yet: an outline. From s121 on we know his face
tag('BOSS',g=>{bg(g,'#C82A20','#1E040C');g.fillStyle='#09050D';g.beginPath();g.arc(210,172,69,0,TAU);g.fill();g.save();g.translate(210,194);g.scale(1,1.25);g.beginPath();g.arc(0,0,61,0,TAU);g.fill();g.restore();g.fillRect(176,230,68,68);g.beginPath();g.moveTo(34,430);g.bezierCurveTo(42,302,126,302,176,277);g.lineTo(244,277);g.bezierCurveTo(294,302,378,302,386,430);g.fill()});
tag('BOSS',g=>{bg(g,'#8E2A24','#1A060E');at(g,214,376,0,.66,()=>bossFront(g,{t:0,p:LAMP,p2:NIGHT,side:1,arm:'down',smile:.15,open:.9}))},'s121');
