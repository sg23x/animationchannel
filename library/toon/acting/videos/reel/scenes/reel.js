// THE COMPARISON REEL: five pictures of ltk-009 (Weather) again, with acting. Its kit, places and original pictures are only read, never written.
// Same words, same lengths, same staging. The old pictures: film.py ltk-009 … ; both side by side: library/toon/acting/compare.py
import'/channels/last-to-know/videos/009-early-wave/scenes/a.js';import'/channels/last-to-know/videos/009-early-wave/scenes/c.js';   // 6a and 50a stay exactly as they are
import*as K from'/channels/last-to-know/videos/009-early-wave/scenes/kit.js';import{wdrop}from'/library/toon/frizzo.js';
const{ACT,shot,said,voice,INBED,PARK,GIANT,TVF,D,DP,Y,CASE,BLUELIGHT,tcloud,waterfall,cardP,put,line,ov,rr,ink,sp}=K,GREY='#7288B4';
const card=(o={})=>({id:'card',h:'r',dx:62,dy:-14,r:110,...o,f:c=>{c.scale(1.12,1.12);cardP(c,'sun')}});
// drops out of his hair, from where the head really is
const WETHEAD=(S,l,id,t0=0)=>{const[hx,hy,R]=S.head(id);S.over(c=>{[[-.98,-.1],[.98,-.1],[-.9,.44],[.9,.44],[-.7,.76],[.7,.76],[-.2,1],[.24,1.02]].forEach(([a,b],i)=>{const T=.62+hsh(i)*.4,L=l-t0-i*.03;if(L<0)return;const u=((L/T+hsh(i,4))%1+1)%1;c.save();c.translate(hx+a*R,hy+b*R+(u<.3?3*u:1+760*((u-.3)*T)**2));c.globalAlpha=clamp((1-u)*7);wdrop(c,u<.3?2+u*12:5.6);c.restore()})})};

// 1b, 2.57 s: he checks the cloud, grips it, squeezes on "squeeze", it rains, he laughs
shot('n1b',(S,l,d)=>{const q=said(S,'squeeze'),b=ACT.beats(S,[['check',.4],['reach',.3],['grip',.24],['press',.34,{at:q}],['laugh',1.1,{min:.8}]]),X=690,Yc=690,g=ACT.grab(b,X-36,Yc-6,{to:'cloud',from:[92,-118,.2,'open'],give:10,gap:30,up:6}),k=g.press(l),[sx,sy]=g.squash(l);
 INBED(S,{noBlink:1,t:.22,...ACT.add(ACT.perform(l,{mood:[[0,'ok'],[b.reach,'sus'],[b.grip+.06,'smirk'],[b.press,'focus',.08],[b.laugh,'laugh',.12]],eye:[[0,[430,380]],[.06,[X,Yc],.14]],brows:[[0,[0,0]],[b.reach,[0,1],.14],[b.press,[0,0],.1]],lean:[[0,0],[b.reach,.13,.3],[b.press,.17,.12,'out'],[b.laugh,-.03,.24]],r:g.hand}),ACT.chuckle(l,b.laugh+.1))});
 S.prop('cloud',X,901,901-Yc,c=>{c.scale(sx*1.05,sy*1.05);c.translate(0,k*8);tcloud(c,.72,GREY)},{mv:'hangs',sq:g.sq(l),r:96});
 const w=ss(P(l,b.press+.05,b.press+.24));if(w>0)S.item(901.4,c=>{c.translate(X,Yc+24);c.scale(.27,.27);waterfall(c,l,150,330*w)});
 S.does('squeeze',{who:'you',to:'cloud'});S.lock(588,640,2.45,'face, hand and cloud in one picture; the squeeze is the only movement')});

// 5a, 1.6 s: he presents, the water hits, he ducks and the card dips, he stands up straight again: SUNNY?!
shot('n5a',(S,l,d)=>{PARK(S);const h=.2,b=ACT.beats(S,[['shine',.2],['hit',.42,{at:h}],['up',.7,{min:.6}]]),f=ACT.flinch(l,h+.03,{k:1.15,dir:-1,rec:b.up,T:.34,dip:.5,end:-.12}),x=960,y=1000;
 D(S,x,y,{s:1.16,noBlink:1,talk:voice(S),...ACT.add({t:.02},f.body),mood:ACT.face(l,[[0,'happy'],[h,'scared',.07],[b.up+.12,'shock',.1]]),eye:ACT.track(l,[[0,[960,470]],[b.up+.1,[960,420],.2]]),
  r:ACT.at(1160,612+f.thing.dy*1.6,{to:'card'}),grip:card({rot:f.thing.rot})});
 const[,hy,R]=S.head('dad'),top=196,k=ss(P(l,.1,.24));GIANT(S,960,75,'rock',c=>put(c,0,40,0,[2.8,2.8-.7*ss(P(l,.02,.2))],c=>tcloud(c,1,GREY)),{k:1.15,hy:-140});
 if(k>0)S.over(c=>{c.translate(960,top);waterfall(c,l,170,max(20,(hy-R*1.02-top)*k))});
 S.does('bend',{who:'dad'});TVF(S);S.lock(960,452,1.03,'hand, cloud, head and card must all be seen')});

// 6b, 1.7 s: dripping, he puts the card straight (nothing happened), and then he alone looks up: we go up with his eyes
shot('n6b',(S,l,d)=>{PARK(S);const t=said(S,'looks'),x=960,y=960;
 D(S,x,y,{noBlink:1,...ACT.perform(l,{mood:[[0,'shock'],[.1,'proud',.16],[t,'up',.12]],look:[[0,[.1,.1]],[t-.1,[0,-1],.2]],pitch:[[0,0],[t,.8,.34]],hunch:[[0,.35],[.12,0,.3]],nod:[[0,.6],[.12,-.2,.3]],lean:[[0,-.03],[.12,0,.3]]}),r:ACT.at(1150,ACT.track(l,[[0,640],[.14,598,.3,'back']]),{to:'card'}),grip:card({rot:ACT.track(l,[[0,-.12],[.16,.02,.3,'back']])})});
 WETHEAD(S,l,'dad');GIANT(S,960,lerp(30,-60,ss(P(l,t+.62,d+.35))),'rock',c=>{put(c,0,40,0,[2.1,2.0],c=>tcloud(c,1,GREY));for(let i=0;i<4;i++){const u=((l*1.2+i*.27)%1);c.save();c.translate(-66+i*44,112+u*u*150);wdrop(c,8*(1-u*.3));c.restore()}},{k:1.05,hy:-140});
 S.does('look up',{who:'dad'});S.reveal([960,486,2.05],[960,404,1.24],t+.12,.38,'we see what he sees: the hand with the cloud')});

// 50b, 1.67 s: both bend to the suitcase, you first, Dad a little later, slower. His sleeves are still rolled up from the picture before
shot('n50b',(S,l,d)=>{K.bedroom(S,{bx:-400,bed:0,night:1});CASE(S,960,1000,0,{open:2,s:1,key:1});const IN=[960,880];
 Y(S,690,965,{t:.4,eye:IN,...ACT.perform(l,{mood:[[0,'happy'],[.4,'wow',.16]]}),...ACT.bend(l,.08,{dir:1,k:.9,T:.36})});
 DP(S,1268,960,{t:-.42,eye:ACT.track(l,[[0,[690,600]],[.3,IN,.18]]),talk:voice(S),roll:{r:1,l:1},...ACT.perform(l,{mood:[[0,'happy'],[.95,'smirk',.2]],l_:[[0,'hip'],[.5,ACT.at(1136,874,{to:'suitcase'}),.4]],r:[[0,'hip']]}),...ACT.bend(l,.36,{dir:-1,k:1.12,T:.5})});
 BLUELIGHT(S,960,840,1,640);S.light={...S.light,shade:.13};S.does('bend',{who:'you',to:'case'});S.does('bend',{who:'dad',to:'case'});
 S.lock(966,702,1.38,'feet, faces and the open suitcase in one picture')});

// a quiet reaction, 4.2 s, the camera is locked: the hand on the way to the last piece of cake, caught, a long still look, then the hand goes away as if nothing had been
shot('n1s',(S,l,d)=>{K.kitchen(S,{table:1});const b=ACT.beats(S,[['reach',.75],['caught',2.05,{at:.95}],['hide',1.0,{min:.9}]]),x=700,y=975,stop=[846,706],me=[712,600];
 S.prop('plate',960,931,176,c=>{ink(c,ov(0,-6,74,15),'#fff',{lw:5});ink(c,sp([[-40,-10],[44,-10],[40,-54],[-26,-62]]),'#F7C6D0',{lw:5});line(c,[[-34,-34],[42,-32]],7,'#fff');ink(c,ov(6,-70,11),'#E8463A',{lw:4})},{on:'table'});
 K.you(S,x,y,11,{zy:976,noBlink:1,t:.2,behind:l>b.hide+.42?[1]:[],...ACT.perform(l,{eye:[[0,[960,700]],[b.caught,me,.1,'snap'],[b.hide+.45,[620,300],.3]],mood:[[0,'happy'],[b.caught,'shock',.08],[b.hide+.4,'innocent',.2]],lean:[[0,0],[.1,.12,.5],[b.hide,0,.6]],hunch:[[0,0],[b.caught+.03,.7,.08,'out'],[b.hide+.15,0,.5]],r:[[0,'down'],[.1,ACT.at(...stop,{kind:'open',a:-.25}),.8,'out'],[b.hide,'back',.75]]})});
 S.still('he is caught: the stillness is the joke');S.lock(850,650,1.62,'nothing may move but his eyes')});
