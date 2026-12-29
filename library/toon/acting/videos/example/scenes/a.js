// ACTING, six working examples. Look at them:  python3 library/toon/film.py library/toon/acting/videos/example strip /tmp/e2.jpg e2 n=12 w=480 c=4
import*as K from'./kit.js';const{ACT,shot,you,mom,dad,said,voice,kitchen,living,hall,yard,sponge,cup,box}=K;

// e1 · a suspicious look, a smile on one side, decided. Locked: only the face plays
shot('e1',(S,l,d)=>{living(S,{sofa:0});
 const b=ACT.beats(S,[['rest',.35],['look',1.15],['decided',.8,{min:.6}]]);
 you(S,900,960,11,{t:.2,noBlink:1,...ACT.perform(l,ACT.scheme(b.look,b.decided,[1500,640],[200,480]))});
 S.lock(930,600,1.9,'only his face matters')});

// e2 · THE SMALLEST COMPLETE EXAMPLE: hand, contact, pressure, the thing gives way, the hand lets go
shot('e2',(S,l,d)=>{kitchen(S,{table:1});
 const b=ACT.beats(S,[['see',.3],['reach',.4],['grip',.25],['press',.7],['release',.7,{min:.5}]]);      // the clock. A word as a cue: ['press',.7,{at:said(S,'squeeze')}]
 const g=ACT.grab(b,892,738,{to:'sponge'});                                                             // the hand goes to 892,738 and the guard checks that it arrives
 S.prop('sponge',930,960,214,c=>sponge(c,g.squash(l)),{on:'table',ok:'on the table, near its front edge',sq:g.sq(l),r:75});
 const lean=ACT.track(l,[[0,0],[b.reach,.1,.35],[b.release+.2,0,.4]]);
 you(S,700,975,11,{zy:976,t:.25,eye:[930,740],mood:ACT.face(l,[[0,'ok'],[b.press,'focus'],[b.release+.1,'happy']]),lean,r:ACT.hands(l,g.hand)});
 S.lock(810,690,1.55,'hand, sponge and face in one picture')});

// e3 · a shock: shoulders, head, knees, and last the cup. Then he pretends that nothing was
shot('e3',(S,l,d)=>{hall(S,{});
 const t=.6,f=ACT.flinch(l,t,{rec:1.45});
 const body=ACT.add({t:.1},f.body),y=700+f.thing.dy;
 dad(S,960,965,{...body,noBlink:1,mood:ACT.face(l,[[0,'proud'],[t,'scared',.08],[1.5,'proud',.25]]),eye:[960,500],
  r:ACT.at(1085,y,{to:'cup'}),grip:{id:'cup',h:'r',dx:30,dy:-6,rot:f.thing.rot,f:cup}});
 S.lock(960,600,1.5,'the whole duck stays in the picture')});

// e4 · two people bend to the same thing. Both feet stay, the second one starts later
shot('e4',(S,l,d)=>{hall(S,{});
 S.prop('box',960,985,0,box);
 you(S,730,965,11,{t:.4,eye:[960,880],mood:'wow',...ACT.bend(l,.3,{dir:1})});
 mom(S,1210,965,{t:-.4,eye:[960,880],mood:ACT.face(l,[[0,'ok'],[1.0,'wow']]),...ACT.bend(l,.75,{dir:-1,k:1.1})});
 S.lock(970,680,1.25,'feet, faces and the box')});

// e5 · a double take. After the second look nothing moves any more: the silence is the joke
shot('e5',(S,l,d)=>{living(S,{sofa:0});
 const q=ACT.doubleTake(.45,[1500,760],[960,640]);
 you(S,900,960,11,{noBlink:1,...ACT.perform(l,q.keys)});S.still('silent hold after the double take');
 S.lock(920,610,1.8,'he must stand still, so the camera does too')});

// e6 · a conversation: only Mom's mouth moves (the words in quotation marks are hers), the eyes meet, the two listeners stand differently
shot('e6',(S,l,d)=>{kitchen(S,{});
 mom(S,1240,960,{t:-.45,eye:[700,560],mood:'talk',talk:voice(S),l_:ACT.hands(l,[[0,'down'],[.5,'shrug',.3],[1.9,'down',.35]])});
 you(S,560,985,11,{eye:[1230,430],mood:'sus',...ACT.listen('closed',1)});
 dad(S,840,930,{eye:[1230,430],mood:ACT.face(l,[[0,'ok'],[1.7,'smirk']]),...ACT.listen('in',1),nod:ACT.track(l,[[0,.2],[1.7,1,.2],[2.0,.2,.25]])});
 S.lock(930,600,1.3,'three people, all eyelines in one picture')});
