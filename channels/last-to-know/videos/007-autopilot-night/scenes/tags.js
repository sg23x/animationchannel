// faces in the name tags
import{youBack,ben,webb,leo}from'./common.js';import{tag}from'/library/stage.js';
const bg=(g,a,b)=>{g.fillStyle=b;g.fillRect(0,0,420,420);const q=g.createRadialGradient(210,160,20,210,200,290);q.addColorStop(0,a);q.addColorStop(1,b);g.fillStyle=q;g.fillRect(0,0,420,420)};
tag('YOU',g=>{bg(g,'#B9704E','#2A1410');at(g,210,980,0,.52,()=>youBack(g,{t:1,h:{turn:.4}}))});
tag('BEN',g=>{bg(g,'#7E9E6A','#1A2814');at(g,205,985,0,.52,()=>ben(g,{t:1,h:{open:1,smile:.4}}))});
tag('DR. WEBB',g=>{bg(g,'#8A7CB0','#1E1A30');at(g,210,1000,0,.52,()=>webb(g,{t:1,h:{open:1}}))});
tag('LEO',g=>{bg(g,'#E0A93A','#4A2E10');at(g,210,900,0,.52,()=>leo(g,{t:1,h:{open:1,smile:.4}}))});
