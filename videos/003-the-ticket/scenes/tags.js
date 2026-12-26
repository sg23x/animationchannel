// faces in the name tags
import{cast,youBack}from'./common.js';import{tag}from'/library/stage.js';
const bg=(g,a,b)=>{g.fillStyle=b;g.fillRect(0,0,420,420);const q=g.createRadialGradient(210,160,20,210,200,290);q.addColorStop(0,a);q.addColorStop(1,b);g.fillStyle=q;g.fillRect(0,0,420,420)};
tag('YOU',g=>{bg(g,'#3F6B62','#0E1F24');at(g,210,980,0,.52,()=>youBack(g,{t:1,h:{turn:.4}}))});
tag('JUNE',g=>{bg(g,'#A34A40','#22070C');at(g,210,985,0,.52,()=>cast(g,'june',{t:1,h:{open:1}}))});
tag('COLE',g=>{bg(g,'#4E7BA6','#101C2E');at(g,210,1000,0,.51,()=>cast(g,'cole',{t:1,h:{open:1}}))});
tag('BUCK',g=>{bg(g,'#A6772E','#22160A');at(g,210,1040,0,.5,()=>cast(g,'buck',{t:1,h:{open:1,smile:.5}}))});
