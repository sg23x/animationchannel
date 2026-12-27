// faces in the name tags
import{youBack,gus,ruth,girl}from'./common.js';import{tag}from'/library/stage.js';
const bg=(g,a,b)=>{g.fillStyle=b;g.fillRect(0,0,420,420);const q=g.createRadialGradient(210,160,20,210,200,290);q.addColorStop(0,a);q.addColorStop(1,b);g.fillStyle=q;g.fillRect(0,0,420,420)};
tag('YOU',g=>{bg(g,'#B9704E','#2A1410');at(g,210,980,0,.52,()=>youBack(g,{t:1,h:{turn:.4}}))});
tag('GUS',g=>{bg(g,'#6E8A5A','#16200F');at(g,210,985,0,.51,()=>gus(g,{t:1,h:{open:1}}))});
tag('RUTH',g=>{bg(g,'#4E7BA6','#101C2E');at(g,210,985,0,.52,()=>ruth(g,{t:1,h:{open:1}}))});
tag('GIRL',g=>{bg(g,'#C9A23A','#3A2A10');at(g,210,740,0,.6,()=>girl(g,{t:1,h:{open:1}}))});
