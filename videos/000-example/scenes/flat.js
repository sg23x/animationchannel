// Four examples of the new look inside the film engine. Copy these patterns.
import{shot,said}from'/library/stage.js';
import{kitchen,hallway,living,interview,CAM,cast,youBack,pov,chat,shadowOf,walk}from'/library/flat/index.js';
const go=(a,b,k)=>a.map((v,i)=>lerp(v,b[i],k));                       // a slow camera move from one camera to another
// a place, a person in it, a slow push of the camera
shot('n1',(c,l,d)=>kitchen(c,go(CAM.kitchen.wide,[1.45,1.6,1.75,-.45,1.05,-1.2,74],ss(l/d)),{t:l,rain:1},R=>R.card(-.72,0,-1.3,g=>cast(g,'mother',{t:l,h:{turn:.7,look:.7,talk:.4+.4*sin(l*9),smile:.4}}),{sh:1})));
// your own eyes: your phone in your hand
shot('n2',(c,l,d)=>{living(c,CAM.living.wide,{t:l,lamp:0});pov.phone(c,{t:l,x:960+30*sin(l*.6),s:.95,screen:chat([{text:'Are you home?'},{text:'Yes. Why?',me:1},...(l>1.6?[{text:'Do not turn on the light.'}]:[])],'MOM')})});
// you from behind, walking towards the door. Somebody stands behind the glass
shot('n3',(c,l,d)=>hallway(c,go(CAM.hallway.long,[0,1.5,3.1,0,1.25,-3,66],l/d),{t:l,lamp:0,lamp2:0,glow:1,glass:'#6F94AE',behind:l>1.8?g=>at(g,0,1170,0,1,()=>shadowOf(g,q=>cast(q,'boss',{t:l}),1,'#05080E')):null},R=>{R.light(0,1.2,.6,3,'#9FB8D8',.5);const w=walk(R,[-.52,1.9],[-.45,-1.2],l,{speed:.8});R.card(w.x,0,w.z,g=>youBack(g,{t:l,...w.p}),{sh:1})}));
// a talk across a table
shot('n4',(c,l,d)=>interview(c,go(CAM.interview.across,[0,1.27,1.35,0,1.12,-1.4,58],ss(l/d)),{t:l,chairs:0},R=>R.card(0,0,-.7,g=>cast(g,'cop',{t:l,pose:'sit',seat:.49,h:{angry:.5,talk:.35+.35*sin(l*10)}}),{near:.05})),{fo:.4});
