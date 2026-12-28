import*as K from'./kit.js';const{shot,you,gran,said,voice,moods,arms,walk,yard,put,holds,bush,needles,scarf,basket,armchair}=K;
const GARDEN=(S,o={})=>yard(S,{shed:0,wall:0,...o});
// Grandma on her chair with the knitting, always the same
const KNIT=(S,l,o={})=>{GARDEN(S);armchair(S,760,938);const k=Math.sin(l*11)*9;
 gran(S,760,946,{pose:'sit',seat:150,t:.15,mood:o.mood||'happy',look:o.look||[.1,.8],r:[44+k*.5,-210+k,-.6,'fist'],l_:[-44-k*.5,-210-k,-2.5,'fist'],held:[{h:'r',front:1,f:needles},{h:'l',front:1,f:c=>{c.save();c.scale(-1,1);needles(c);c.restore();c.save();c.translate(44,6);scarf(c);c.restore()}}]});
 S.prop('basket',1010,948,0,basket,{lit:[70,80,70,0]})};
shot('1a',(S,l,d)=>{GARDEN(S);gran(S,860,950,{t:.2,mood:moods(l,[0,'happy'],[.9,'laugh']),look:[.6,0],r:arms(l,[0,'down'],[said(S,'waves')-.1,'wave',.2]),l_:'hip'});
 you(S,640,960,11,{mood:'happy',look:[.8,-.4]});S.cam([860,640,1.25],[880,640,1.36])},{fi:.3});
shot('1b',(S,l,d)=>{GARDEN(S);const w=walk(S,{as:'baker',id:'baker'},[[560,880],[1060,880]],{t0:0,run:1,speed:720});
 S.person('baker',w.x,w.y,{...w.p,mood:'scared'});bush(S,1180,930,1.9);S.shake(.65,5,9);S.cam([960,575,1.35],[975,575,1.45])});
shot('2a',(S,l,d)=>{GARDEN(S);you(S,880,960,11,{mood:moods(l,[0,'happy'],[said(S,'think')-.1,'proud']),talk:0,look:[.5,-.1],r:arms(l,[0,'down'],[said(S,'think')-.1,'chin',.2])});S.cam([900,640,1.9],[905,635,2.1])});
shot('2b',(S,l,d)=>{GARDEN(S);S.person('baker',980,930,{pose:'crouch',mood:moods(l,[0,'scared'],[.45,'shock']),look:[Math.sin(l*9)*.9,0],r:'front',l_:'front'});bush(S,960,975,2.1);S.cam([970,690,1.9],[975,685,2.05])});
shot('3a',(S,l,d)=>{KNIT(S,l);S.cam([850,700,1.45],[860,700,1.58])});
shot('3b',(S,l,d)=>{KNIT(S,l,{look:[0,.9]});S.cam([760,690,2.25],[762,700,2.45])});
