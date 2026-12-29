// faults made on purpose: the guard must catch each one (the word after "bad-" is the kind), and must let the good ones pass
import{shot,walk,hop,arc,arms,ov,ink}from'/library/toon/stage.js';
const X=c=>ink(c,ov(0,0,20),'#E8463A');
shot('bad-glides',(S,l)=>S.person('you',400+l*120,900));
shot('bad-glides_2',(S,l)=>{S.solid('table',300,900,850,120);S.prop('ball',400+l*90,850,120,X,{on:'table'})});
shot('bad-on-the-spot',(S,l)=>S.person('you',400,900,{pose:'walk',ph:l,t:.8}));
shot('bad-feet-slide',(S,l)=>S.person('you',400+l*330,900,{pose:'walk',ph:l*.4,t:.8}));
shot('bad-wrong-view',(S,l)=>{const w=walk(S,{id:'you'},[[400,900],[1200,900]]);S.person('you',w.x,w.y,{...w.p,t:-.8})});
shot('bad-through',(S,l)=>{S.solid('table',500,900,900,150);S.person('you',700,900)});
shot('bad-through_2',(S,l)=>{S.person('you',700,900);S.person('gran',730,905)});
shot('bad-floats',(S,l)=>S.person('you',700,500));
shot('bad-floats_2',(S,l)=>{S.person('you',300,900);S.prop('cup',900,800,300,X)});
shot('bad-floats_3',(S,l)=>S.person('you',700,900,{pose:'sit',seat:120}));
shot('bad-floats_4',(S,l)=>{S.person('you',300,900);S.prop('cup',900,900,300,X,{mv:'held',by:'you'})});
shot('bad-floats_5',(S,l)=>S.person('you',700,900,{up:100}));
shot('bad-pops',(S,l)=>{S.person('you',300,900);if(l>1)S.person('gran',900,900)});
shot('bad-pops_2',(S,l)=>{S.person('you',300,900);if(l>1)S.prop('cup',900,900,0,X)});
shot('bad-jumps',(S,l)=>S.person('you',l>1?1200:300,900));
shot('bad-jumps_2',(S,l)=>{S.solid('chair',600,800,890,120,null,{soft:1});S.person('you',700,900,l>1?{}:{pose:'sit',seat:120})});
shot('bad-snaps',(S,l)=>S.person('you',700,900,{r:l>1?'up':'down'}));
shot('bad-camera',(S,l)=>{S.cam(l>1?[400,500,1]:[900,500,1]);S.person('you',700,900)});
shot('good-walk',(S,l)=>{const w=walk(S,{id:'you'},[[400,900],[1000,900]],{t0:.2});S.person('you',w.x,w.y,w.p)});
shot('good-run',(S,l)=>{const w=walk(S,{id:'you'},[[1500,900],[200,900]],{run:1});S.person('you',w.x,w.y,w.p)});
shot('good-depth',(S,l)=>{const w=walk(S,{id:'gran'},[[700,980],[700,700]],{t0:.2});S.person('gran',w.x,w.y,w.p)});
shot('good-hop',(S,l)=>S.person('you',700,900,{up:hop(l,.4,.6,160),r:arms(l,[0,'down'],[.4,'up'])}));
shot('good-sit',(S,l)=>{S.solid('chair',600,800,890,120,null,{soft:1});S.person('you',700,900,{pose:'sit',seat:120})});
shot('good-throw',(S,l)=>{S.person('you',300,900,{r:'up'});const[x,z]=arc(l,.4,.9,[400,300],[1200,0]);S.prop('ball',x,900,z,X,{mv:'flies'})});
// the Reaper goes through the same guard
shot('good-reaper-walk',(S,l)=>{const w=walk(S,{id:'reaper'},[[300,900],[1200,900]],{speed:260});S.person('reaper',w.x,w.y,w.p)});
shot('bad-glides_3',(S,l)=>S.person('reaper',300+l*120,900,{}));
shot('bad-feet-slide_2',(S,l)=>S.person('reaper',300+l*300,900,{pose:'walk',ph:l*.3,t:.8}));
shot('bad-snaps_2',(S,l)=>S.person('reaper',700,900,{r:l<1?'down':'up'}));
// a thing in somebody's hand goes through the head of another person (28 December 2026, found by the test of the handbook)
shot('bad-through_9',(S,l)=>{const x=700+l*60,z=430;S.person('you',760,900,{age:11});S.person('mom',520,900,{r:[(x-520)/1.32,-z/1.32,0,'fist']});S.prop('cake',x,901,z,X,{mv:'held',by:'mom'})});
shot('good-front',(S,l)=>{const x=700+l*60,z=430;S.person('you',760,860,{age:11});S.person('mom',520,930,{r:[(x-520)/1.32,-z/1.32,0,'fist']});S.prop('cake',x,931,z,X,{mv:'held',by:'mom'})});
// acting and camera (30 December 2026): a hand sent to a place it cannot reach; a locked camera that moves after all; a body that leans while the thing stays in the hand
import*as ACT from'/library/toon/act.js';
shot('bad-reach',(S,l)=>S.person('you',700,900,{r:ACT.at(1400,300,{to:'lamp'})}));
shot('bad-camera_lock',(S,l)=>{S.person('you',700,900);S.lock(960,540,1.2);S.cm=[960+l*20,540,1.2]});
shot('bad-camera_shake',(S,l)=>{S.person('you',700,900);S.lock(960,540,1.2);S.shake(.5,20,4)});
shot('bad-word_why',(S,l)=>{S.person('you',700,900);S.move([960,540,1],[960,540,1.2])});
shot('good-lean',(S,l)=>{const u=ss(P(l,.2,.8));S.person('you',700,900,{lean:.35*u,dip:.4*u,r:ACT.at(860,620,{to:'cup'}),grip:{id:'cup',h:'r',f:X}});S.lock(960,540,1.2)});
