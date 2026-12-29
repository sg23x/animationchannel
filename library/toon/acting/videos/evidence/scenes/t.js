// Test pictures for acts.py: bad-… promises something and does not show it (must warn), good-… shows it (must not)
import*as K from'/library/toon/acting/videos/example/scenes/kit.js';const{ACT,shot,you,mom,hall,kitchen,box,sponge}=K,IN=[960,880];
const two=(S,a={},b={})=>{hall(S,{});S.prop('box',960,985,0,box);you(S,730,965,11,{t:.4,...a});mom(S,1210,965,{t:-.4,...b})};
// only the eyes go down and the camera pushes in: that is not bending
shot('bad-bend',(S,l,d)=>{two(S,{look:[.6,.6]},{look:[-.6,.7]});S.cam([960,650,1.3],[960,650,1.6])});
shot('good-bend',(S,l,d)=>{two(S,{eye:IN,...ACT.bend(l,.1,{dir:1})},{eye:IN,...ACT.bend(l,.45,{dir:-1})});S.lock(960,680,1.25,'feet and box')});
// the thing changes, but no hand is on it
shot('bad-squeeze',(S,l,d)=>{kitchen(S,{table:1});const k=ss(P(l,.6,.8));S.prop('sponge',930,960,214,c=>sponge(c,[1+.1*k,1-.25*k]),{on:'table',ok:'near the front edge',sq:.25*k,r:75});you(S,620,975,11,{zy:976,mood:'laugh'});S.lock(810,690,1.55)});
shot('good-squeeze',(S,l,d)=>{kitchen(S,{table:1});const b=ACT.beats(S,[['reach',.5],['grip',.25],['press',.6]]),g=ACT.grab(b,892,738,{to:'sponge'});S.prop('sponge',930,960,214,c=>sponge(c,g.squash(l)),{on:'table',ok:'near the front edge',sq:g.sq(l),r:75});you(S,700,975,11,{zy:976,lean:.1*ss(P(l,0,.4)),r:ACT.hands(l,g.hand)});S.lock(810,690,1.55)});
// promised, but the scene says why nobody moves
shot('good-still',(S,l,d)=>{two(S,{mood:'shock',noBlink:1},{mood:'shock',noBlink:1});S.still('they freeze: the box ticks');S.lock(960,680,1.25)});
