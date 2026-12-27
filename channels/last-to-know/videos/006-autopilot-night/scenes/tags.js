// faces in the name tags
import{youBack,mia,anna,rider}from'./common.js';import{tag}from'/library/stage.js';
const bg=(g,a,b)=>{g.fillStyle=b;g.fillRect(0,0,420,420);const q=g.createRadialGradient(210,160,20,210,200,290);q.addColorStop(0,a);q.addColorStop(1,b);g.fillStyle=q;g.fillRect(0,0,420,420)};
tag('YOU',g=>{bg(g,'#B9704E','#2A1410');at(g,210,980,0,.52,()=>youBack(g,{t:1,h:{turn:.4}}))});
tag('MIA',g=>{bg(g,'#E0A93A','#4A2E10');at(g,210,735,0,.555,()=>mia(g,{t:1,h:{open:1,smile:.4}}))});
tag('ANNA',g=>{bg(g,'#6E9A7A','#14241A');at(g,210,985,0,.52,()=>anna(g,{t:1,h:{open:1}}))});
tag('RIDER',g=>{bg(g,'#B85A50','#2E100E');at(g,210,985,0,.52,()=>rider(g,{t:1,h:{open:1}}))});
