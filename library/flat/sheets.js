import*as B from'./base.js';import{Room}from'./room.js';import*as P from'./people.js';import*as Y from'./you.js';import*as T from'./things.js';import*as L from'./places.js';
const A=L.CAM;
const bg=(c,a='#2B4350',b='#385563',f='#1A2831')=>{c.fillStyle=a;c.fillRect(0,0,1920,804);B.EL(c,960,420,760,620,b);c.fillStyle=f;c.fillRect(0,660,1920,144)};
export const SHEETS={
 cast(c,t){bg(c);P.closeup('all nine people in a row, a sample',()=>[['oldman',150],['neighbor',355],['boss',565],['mother',775],['kid',960],['cop',1140],['agent',1350],['friend',1560],['stranger',1775]].forEach(([w,x],i)=>at(c,x,745,0,.385,()=>P.cast(c,w,{t,seed:i}))))},
 faces(c,t){bg(c);const L=[['mother',{h:{fear:1,teeth:1,turn:.7,sweat:1}}],['boss',{h:{angry:.9,turn:-.4,smile:-.6}}],['cop',{h:{talk:.8,turn:.3}}],['oldman',{h:{sad:1,turn:-.5,smile:-.5}}],['friend',{h:{smile:1,turn:.4}}]];P.closeup('five faces, a sample',()=>L.forEach(([w,o],i)=>at(c,200+i*380,1240,0,.68,()=>P.cast(c,w,{t,...o}))))},

 // the 8 places, each with people in it
 kitchen:(c,t)=>L.kitchen(c,A.kitchen.wide,{t,rain:1},R=>{R.card(-.72,0,-1.3,g=>P.cast(g,'mother',{t,h:{turn:.8,look:.7,smile:.5},hands:[{x:-150,y:-960,k:'flat'},{x:150,y:-960,k:'flat'}]}),{sh:1})}),
 kitchen2:(c,t)=>L.kitchen(c,A.kitchen.table,{t,lamp:0,fridge:1}),
 living:(c,t)=>L.living(c,A.living.wide,{t,rain:1},R=>R.card(-.95,0,-1.3,g=>P.cast(g,'oldman',{t,pose:'sit',seat:.57,h:{turn:.6,look:.8,sad:.7,smile:-.4},hands:[{x:-96,y:-690},{x:96,y:-690}]}),{near:.6})),
 living2:(c,t)=>L.living(c,A.living.tv,{t,lamp:0,tv:1}),
 bedroom:(c,t)=>L.bedroom(c,A.bedroom.wide,{t}),
 bedroom2:(c,t)=>L.bedroom(c,A.bedroom.closet,{t,lamp:0,closet:.75},R=>R.over(c=>{const p=R.at(1.38,1.52,.52);[-1,1].forEach(m=>B.EL(c,p.x+m*13,p.y,8,6*B.blink(t),'#E9E2C8'))})),
 hallway:(c,t)=>L.hallway(c,A.hallway.long,{t,openL:.8,behind:g=>at(g,0,1090+80,0,1,()=>Y.shadowOf(g,q=>P.cast(q,'boss',{t}),1,'#05080E')),glass:'#6F94AE'}),
 hallway2:(c,t)=>L.hallway(c,A.hallway.door,{t,lamp:0,lamp2:0,glow:1,glass:'#6F94AE',behind:g=>at(g,0,1170,0,1,()=>Y.shadowOf(g,q=>P.cast(q,'boss',{t}),1,'#05080E'))}),
 street:(c,t)=>L.street(c,A.street.wide,{t},R=>R.card(-1.85,.16,-2.6,g=>P.cast(g,'stranger',{t,back:1}),{near:.4})),
 street2:(c,t)=>L.street(c,A.street.car,{t,beams:1,rain:1}),
 car:(c,t)=>L.carInside(c,{t,behind:1}),
 car2:(c,t)=>L.carInside(c,{t,rainOn:1,drive:L.drive(t,{v:14,brake:.8,stop:2.6}),things:[{x:.5,z:36,who:'neighbor',f:g=>P.cast(g,'neighbor',{t,h:{look:0}})}]}),
 office:(c,t)=>L.office(c,A.office.wide,{t},R=>{const w=P.walk(R,[2.3,-2.6],[2.2,.5],t);R.light(w.x-.5,1.7,w.z+.9,2.2,'#FFDDA6',.75);R.card(w.x,0,w.z,g=>P.cast(g,'agent',{t,...w.p,h:{turn:-.6,look:-.6}}),{sh:1})}),
 office2:(c,t)=>L.office(c,A.office.desk,{t,others:1}),
 interview:(c,t)=>L.interview(c,A.interview.across,{t,chairs:0},R=>R.card(0,0,-.7,g=>P.cast(g,'cop',{t,pose:'sit',seat:.49,h:{angry:.5,look:0,talk:.3+.3*sin(t*9)},hands:[{x:-190,y:-760,k:'flat'},{x:170,y:-760,k:'flat'}]}),{near:.05})),
 interview2:(c,t)=>L.interview(c,A.interview.camera,{t}),
 side:(c,t)=>L.living(c,A.living.wide,{t},R=>{const w=P.walk(R,[1.5,.75],[-1.2,.9],t);R.card(w.x,0,w.z,g=>P.cast(g,'friend',{t,...w.p}),{sh:1})}),
 // "you": never a face
 you1:(c,t)=>{L.living(c,A.living.wide,{t,lamp:0});Y.pov.phone(c,{t,x:960,y:440,s:.92,type:1,screen:T.chat([{text:'Are you home?'},{text:'Yes. Why?',me:1},{text:'Do not turn on the light.'}],'MOM')})},
 you2:(c,t)=>L.hallway(c,A.hallway.long,{t,lamp:0,lamp2:0,glow:1,glass:'#6F94AE',behind:g=>at(g,0,1170,0,1,()=>Y.shadowOf(g,q=>P.cast(q,'boss',{t}),1,'#05080E'))},R=>{R.light(0,1.2,.6,3,'#9FB8D8',.5);const w=P.walk(R,[-.5,1.6],[-.45,-1.4],t,{speed:.8});R.card(w.x,0,w.z,g=>Y.youBack(g,{t,...w.p}),{sh:1})}),
 you3:(c,t)=>{L.bedroom(c,A.bedroom.closet,{t,lamp:0},R=>{R.light(.4,1.2,.4,3.4,'#FFDDA6',.9);R.card(1.15,0,1.45,g=>at(g,0,0,0,1.32,()=>Y.shadowOf(g,q=>P.cast(q,'stranger',{t}),.4)));R.card(.75,0,1.3,g=>Y.youShadow(g,{t},.66))})},
 you4:(c,t)=>{c.fillStyle='#4E3A36';c.fillRect(0,0,1920,804);for(let i=0;i<9;i++){c.fillStyle=i%2?'#54403B':'#4A3733';c.fillRect(i*220-30,0,214,804)}B.glow(c,960,240,900,'#D9B98A66',1);at(c,1010,190,.12,.62,()=>{c.save();c.globalAlpha=.35;B.RR(c,-280,-160,600,400,14,'#05070C');c.restore();T.envelope(c)});Y.youFeet(c,{t})},
 you5:(c,t)=>{L.hallway(c,A.hallway.door,{t,lamp:0,lamp2:0,glow:1,glass:'#6F94AE'});const s=.5;Y.pov.reach(c,{t,x:1095,y:560,k:.92+.08*sin(t*2),kind:'open',from:1500})},
 you6:(c,t)=>{let p;L.kitchen(c,A.kitchen.table,{t,lamp:0,amb:'#1E2740'},R=>{R.li=[];const x=1.15+.12*sin(t);R.light(x,1.15,-1.5,2,'#FFF0C4',1);R.light(-.45,1.7,-2.1,1.6,'#8FB2D8',.35);p=R.at(x,1.15,-1.5)});Y.pov.torch(c,{t,ax:p.x,ay:p.y})},
 // things, close
 things:(c,t)=>{bg(c,'#33404A','#435460','#1F2830');const L1=[[170,215,.5,c=>T.cell(c,{t,screen:T.calling('DAD','is calling')})],[480,210,.72,c=>T.key(c)],[790,215,.62,c=>T.mug(c,{t})],[1110,205,.52,c=>T.alarm(c,{t,ring:1})],[1430,205,.5,c=>T.envelope(c)],[1745,215,.52,c=>T.photo(c)],[170,600,.5,c=>T.paper(c,{w:460,h:600,draw:T.note(['Do not','open','the door.'],62)})],[480,600,.62,c=>T.handle(c,{keyIn:1})],[800,605,.42,c=>T.laptop(c)],[1090,600,.7,c=>T.pills(c)],[1340,630,.6,c=>T.radio(c,{t})],[1640,600,.55,c=>T.suitcase(c)]];L1.forEach(([x,y,s,f])=>at(c,x,y,0,s,()=>f(c)))}};
