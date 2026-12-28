// What the scenes of ltk-008 share: people, the table with the three, the garden, the hourglass, the big hands, TURN, the score. Import everything from here: import*as K from'./kit.js'
import*as St from'/library/toon/stage.js';import*as Pl from'/library/toon/places.js';import*as Pr from'/library/toon/props.js';import*as De from'/library/toon/death.js';import*as Fx from'/library/toon/fx.js';
export*from'/library/toon/stage.js';export*from'/library/toon/places.js';export*from'/library/toon/props.js';export*from'/library/toon/death.js';export*from'/library/toon/fx.js';
const{INK,sp,poly,rr,ov,ink,line,tube,text,dark,light,put,CAST,pale,person,VIEW,mixc}=St,{hourglass,bhand,COAT,skull}=De,BONE='#F6F1E4';
// ---------- people. y = floor line. age of "you": 1 3 5 6 7 8 9 10 11
export const you=(S,x,y,age,o={})=>S.person('you',x,y,{age,...o});
// Grandpa. k 0..1 = how gray he is. o.suit = his good suit (Thursdays 540 and 627)
export const SUIT={top:'suit',col:'#33457F',under:'#fff',tie:'#8E5BC0',pants:'#33457F',shoe:'#2B2440'};
export const gramps=(S,x,y,k=0,o={})=>S.person('gramps',x,y,{...pale({...CAST.gramps,...(o.suit?SUIT:{})},k),...(o.suit?SUIT:{}),...o});
// Mister Thursday. o.band:1 = bandage on the thumb (every picture from Thursday 340 until he takes it off in line 112)
export const him=(S,x,y,o={})=>S.person('reaper',x,y,o);
export const mom=(S,x,y,o={})=>S.person('mom',x,y,o),dad=(S,x,y,o={})=>S.person('dad',x,y,o);
Object.assign(CAST,{
 girl:{hair:'pony',hairCol:'#D9742B',skin:'#F9CDA2',top:'dress',col:'#F47CB5',pants:'#fff',shoe:'#8E5BC0',age:4},
 kidA:{hair:'curly',hairCol:'#241A20',skin:'#9A6242',top:'tee',col:'#FFC531',pants:'#4A4F6B',shoe:'#5BB5E8',age:4},
 kidB:{hair:'short',hairCol:'#E0B458',skin:'#F9CDA2',top:'tee',col:'#5BB5E8',pants:'#B5653C',shoe:'#37A862',age:4},
 thin:{hair:'bald',hairCol:'#C9CBD8',skin:'#EFE4D6',top:'suit',col:'#4A3A93',under:'#fff',tie:'#241A20',pants:'#3A2C7C',shoe:'#241A20',age:40,h:500,R:78,wide:.72,old:1},   // what grown-ups see
 nbA:{hair:'short',hairCol:'#5B3A2A',skin:'#EFBE92',top:'shirt',col:'#E8705F',pants:'#4A4F6B',shoe:'#3B3340',age:40,h:450,mus:'#5B3A2A',wide:1.25},
 nbB:{hair:'bun',hairCol:'#C96B3F',skin:'#F9CDA2',top:'cardigan',col:'#2FA7A0',under:'#FFF1D6',pants:'#5A6B8C',shoe:'#7A4E3A',age:40,h:420,glasses:'round'},
 nbC:{hair:'curly',hairCol:'#8A8FA8',skin:'#9A6242',top:'shirt',col:'#FFC531',pants:'#38507F',shoe:'#3B3340',age:40,h:470},
 man:{hair:'short',hairCol:'#3E2A22',skin:'#F2C29A',top:'shirt',col:'#37A862',pants:'#5B4A44',shoe:'#3B3340',age:35,h:440,hat:'cap',hatCol:'#E8463A'}});
// SLEEP, the hidden brother. He never moves and never looks at anybody. In the open: sleeper(S,x,y). Sitting on the garden wall: sleeper(S,x,y,{pose:'sit',seat:H}). Behind a window: sleepWin (call it right after the place)
export const sleeper=(S,x,y,o={})=>S.person('sleep',x,y,{mood:'bored',noArm:0,r:'front',l_:'front',...o});
export const sleepWin=(S,x,y,w,h,o={})=>S.bg(c=>{c.save();c.clip(rr(x,y,w,h,4));c.translate(x+w*(o.at??.5),y+h*(o.v??.56)+215*(o.s||.86));c.scale(o.s||.86,o.s||.86);person(c,{...CAST.sleep,mood:'bored',r:'front',l_:'front'},.6);c.restore();line(c,[[x+w/2,y],[x+w/2,y+h]],8,'#fff',0);line(c,[[x,y+h*.5],[x+w,y+h*.5]],8,'#fff',0);c.strokeStyle=INK;c.lineWidth=5;c.stroke(rr(x,y,w,h,4))});
export const KWIN=[820,150,330,270],BWIN=[1180,120,340,290],LWIN=[1330,130,300,300];   // windows of kitchen, baby room, living room
// ---------- where a hand must go so that it is at (px,py) in the world. fig 'reaper' or a person. seat as given to the person
export const toHand=(S,fig,x,y,px,py,o={})=>{const s=(o.s||1)*S.size*S.k(y);return fig=='reaper'?[(px-x)/s,(py-y)/s-(o.seat?210-o.seat/s:0)]:[(px-x)/s,(py-y)/s]};
// ---------- the little hourglass. k = sand still above (1 full, 0 run out), z = height of what it stands on
export const glass=(S,x,y,z,k,o={})=>S.prop(o.id||'glass',x,y,z,c=>{c.translate(0,-72*(o.s||.85));glassC(c,k,o.s||.85,o.turn||0,o)},{on:o.on,zy:o.zy,mv:o.mv,by:o.by,ok:o.ok});
// o.word: the side with the writing: a brass plate. o.half: the writing half hidden and too small to read
export const glassC=(c,k,s=1,turn=0,o={})=>put(c,0,0,0,s,c=>{hourglass(c,k,1,turn);if(o.word){ink(c,rr(-40,50,80,24,6),'#FFD36B',{lw:4});text(c,o.word===1?'GRANDPA':o.word,0,63,17,INK,{edge:0,f:'Lucky'})}if(o.grains!=null){c.fillStyle='#FFC531';for(let i=0;i<o.grains;i++){c.strokeStyle=INK;c.lineWidth=1.6;const q=ov([0,-8,8][i],[-14,-22,-23][i],3.6);c.fill(q);c.stroke(q)}}});
// ---------- THE TABLE with the three. set 'kitchen' | 'garden' | 'eve' (garden in evening light) | 'living'
// o: age, you:{…}, him:{…}, g:{…} or 0 (Grandpa behind the table), pale, sand, gx (where the hourglass stands), suit, glass:0, yx, hx (seats), place:{…} for the place
export const TB={kitchen:{y:930,h:176,yx:560,hx:1370,ys:140,hs:118},garden:{y:930,h:170,yx:650,hx:1290,ys:112,hs:92}};
export const TABLE=(S,o={})=>{const kt=o.set=='kitchen',T=kt?TB.kitchen:TB.garden,yx=o.yx??T.yx,hx=o.hx??T.hx,ys=o.ys??(o.age<=5?146:o.age>=10?100:T.ys);
 if(kt)Pl.kitchen(S,{table:1,tx0:660,tx1:1260,...o.place});else yard(S,{time:o.set=='eve'?'eve':undefined,...o.place});
 if(kt){Pl.chair(S,'chairL',yx,950,{h:ys});if(o.him!==0)Pl.chair(S,'chairR',hx,950,{h:T.hs,d:-1})}else{Pr.gtable(S,'table',960,930,{});Pr.stool(S,'stoolL',yx,945,{h:ys});if(o.him!==0)Pr.stool(S,'stoolR',hx,945,{h:T.hs})}
 if(o.you!==0)you(S,yx,kt?960:955,o.age||9,{pose:'sit',seat:ys,t:.35,...o.you});
 if(o.him!==0)him(S,hx,kt?960:955,{pose:'sit',seat:T.hs,t:-.35,...o.him});
 if(o.g!==0)gramps(S,o.gpx??960,kt?850:800,o.pale||0,{suit:o.suit,...o.g});
 if(o.glass!==0)glass(S,o.gx??960,935,T.h,o.sand??.5,{on:'table',grains:o.grains,word:o.word});return T};
// ---------- the garden of the house: shed on the left (x 70..330), low wall with Sleep's place (x 420..780), house on the right. o.shed 0, o.wall 0, o.lit (light in the shed), o.shedOpen 0..1
export const shedC=(c,o={})=>{const n=o.night;ink(c,rr(-150,-300,300,300,4),n?'#6B4A5E':'#B5743F',{d:18});for(let i=1;i<6;i++)line(c,[[-150+i*50,-296],[-150+i*50,-4]],4,n?'#4E3548':'#8E5730',0);ink(c,poly([[-186,-290],[0,-410],[186,-290]]),n?'#4B3A66':'#7A4FC0',{hi:.1});ink(c,rr(-128,-230,96,86,4),o.lit?'#FFE27A':n?'#2B2F5E':'#BFE6F7',{lw:7});line(c,[[-80,-230],[-80,-144]],5,INK,0);line(c,[[-128,-187],[-32,-187]],5,INK,0);const D=o.open||0;ink(c,rr(6,-226,112,226,4),D?'#2B1B33':n?'#5A3E52':'#9A6237');if(D){c.save();c.transform(1-D*.7,-D*.12,0,1,118*D*.7+0,D*14);ink(c,rr(6,-226,112,226,4),n?'#5A3E52':'#9A6237');c.restore()}ink(c,ov(D?104:102,-112,7),'#FFD93B',{lw:4})};
export const yard=(S,o={})=>{Pl.garden(S,{time:o.time,door:o.door,house:o.house,sx:o.sx,fl:o.fl});const n=o.time=='night';if(o.shed!==0)S.solid('shed',60,340,744,300,c=>put(c,200,744,0,1,c=>shedC(c,{night:n,lit:o.lit,open:o.shedOpen})),{dep:20});if(o.wall!==0)S.solid('wall',430,790,742,92,c=>{ink(c,rr(420,650,380,96,6),n?'#5E6488':'#C9C3D6');for(let j=0;j<2;j++)for(let i=0;i<5;i++)ink(c,rr(426+i*74+(j?-0:30)*(i<4||j?1:0),656+j*44,68,40,6),n?'#6C7299':['#D9D4E2','#BFB8CE','#CFC9DA'][(i+j)%3],{lw:3,sh:.08})},{dep:16})};
export const wallSleeper=S=>sleeper(S,610,741,{pose:'sit',seat:92,on:'wall',up:0,s:.82});   // his place on the wall, the same in 6a and 76b
// a row of tulips on the ground from x0 to x1. h(i) or a number = how far they hang their heads, plastic:1
export const tulips=(S,x0,x1,y,n,h=0,o={})=>{for(let i=0;i<n;i++){const x=n>1?lerp(x0,x1,i/(n-1)):x0,k=typeof h=='function'?h(i):h;S.item(y+(i%2)*8,c=>{c.translate(x,y+(i%2)*8);Pr.tulip(c,o.s||1.35,k,o.plastic?['#FF3D8B','#FF9A1F','#29C5E8'][i%3]:['#FF5F86','#FFC531','#B07BE8'][i%3],{tag:o.plastic&&i==(o.tagAt??1)?'2 FOR 1':0});if(o.plastic){c.fillStyle='rgba(255,255,255,.8)';c.fill(ov(-6+k*40,-106+k*58,4,8,.3))}})}};
// ---------- big hands for very close pictures, drawn around 0,0, about 300 px. kind rock | paper | scissors | thumb. o.bone, o.skin, o.slv (sleeve), o.th = angle of the thumb (-1.5 up … 0 flat forward), o.band. They point to the right: use put(c,x,y,0,[-1,1],…) for the other side
export const bigHand=(c,kind='rock',o={})=>{const b=o.bone,sk=b?BONE:o.skin||'#F9CDA2',sl=o.slv||(b?COAT:'#37A862'),W=b?34:44,seg=(x,y,a,L,w=W,col=sk)=>{c.save();c.translate(x,y);c.rotate(a);if(b&&col==sk)for(let i=0;i<2;i++)ink(c,rr(i*L*.5,-w/2,L*.52,w,w*.48),col,{lw:7,d:7});else ink(c,rr(-4,-w/2,L,w,w/2),col,{lw:8,d:9});c.restore()};
 tube(c,[[-3600,420],[-1300,150],[-620,70],[-380,40],[-170,8]],150,sl,{lw:9});ink(c,rr(-196,-92,54,190,20),light(sl,.14),{lw:8});if(b){for(const y of[-22,22])ink(c,rr(-150,y-15,70,30,12),BONE,{lw:7,d:6})}
 const palm=()=>ink(c,b?sp([[-96,-52],[-50,-84],[34,-86],[62,-60],[64,62],[34,88],[-50,84],[-96,52]]):sp([[-150,-62],[-80,-92],[34,-92],[78,-64],[82,66],[34,94],[-80,92],[-150,62]]),sk,{lw:8,d:14});
 const curl=(i)=>seg(6,-66+i*44,0,104,W),th=o.th??-1.25;
 const thumb=()=>{const L=b?150:140;c.save();c.translate(-24,-78);c.rotate(th);if(b)for(let i=0;i<2;i++){c.save();if(i&&o.bent){c.translate(72,0);c.rotate(o.bent);c.translate(-70,0)}ink(c,rr(i*70,-19,78,38,18),BONE,{lw:7,d:7});c.restore()}else{ink(c,rr(-22,-29,L+16,58,29),sk,{lw:8,d:11});ink(c,rr(L-46,-17,32,30,13),'#FFE9D6',{lw:3.5,sh:0})}if(o.band){ink(c,rr(26,-31,112,62,26),'#fff',{lw:8,d:10,sh:.08});for(const x of[54,82,110])line(c,[[x-4,-28],[x+5,28]],4,'#B9C4D8')}c.restore()};
 if(kind=='thumb'){palm();for(let i=0;i<4;i++)curl(i);thumb()}
 else if(kind=='rock'){palm();for(let i=0;i<4;i++)curl(i);seg(-20,-34,.42,120,b?38:50);if(o.band){c.save();c.translate(-20,-34);c.rotate(.42);ink(c,rr(30,-29,80,58,24),'#fff',{lw:8,sh:.08});c.restore()}}
 else if(kind=='paper'){for(let i=0;i<4;i++)seg(36,-68+i*44,(i-1.4)*.07,[196,216,206,170][i],W);palm();c.save();c.translate(-34,-70);c.rotate(-.8);seg(0,0,0,130,b?38:50);if(o.band)ink(c,rr(28,-29,84,58,24),'#fff',{lw:8,sh:.08});c.restore()}
 else{seg(36,-56,-.2,206,W);seg(36,-18,.13,206,W);palm();for(const i of[2,3])curl(i);seg(-14,-6,.5,116,b?38:50);if(o.band){c.save();c.translate(-14,-6);c.rotate(.5);ink(c,rr(28,-29,80,58,24),'#fff',{lw:8,sh:.08});c.restore()}}};
// ---------- TURN: his hand turns the hourglass over, Grandpa goes from gray to pink. set 'kitchen'|'garden'|'eve'|'living'|'babyroom'|'hall'. o: suit, band, k (how gray he was, .9), say (0/1 Grandpa speaks), t0 (second at which the hand turns), left (sand left, 0 … .1), place, slow
export const TURN=(S,l,d,o={})=>{const set=o.set||'kitchen',t0=o.t0??Math.min(.22,d*.18),T=(o.slow||1)*.42,u=ss(P(l,t0,t0+T)),kk=(o.k??.9)*(1-ss(P(l,t0+T*.7,t0+T*.7+.5*(o.slow||1))));
 if(set=='kitchen')Pl.kitchen(S,{...o.place});else if(set=='living')Pl.living(S,{sofa:0,...o.place});else if(set=='babyroom')Pl.babyroom(S,{crib:0,...o.place});else if(set=='hall')Pl.hall(S,{stand:0,...o.place});else yard(S,{time:set=='eve'?'eve':undefined,...o.place});
 S.floor=[760,1200];S.solid('tt',430,1500,1060,330,c=>{ink(c,rr(380,722,1180,46,16),set=='garden'||set=='eve'?'#E9A85C':'#D89B62',{hi:.18});ink(c,rr(420,768,1100,500,4),set=='garden'||set=='eve'?'#C98A4F':'#B9824F',{sh:.2})},{dep:20});
 gramps(S,1130,900,kk,{suit:o.suit,s:1.12,t:-.22,mood:moodsK(l,t0+T*.8,o),talk:o.say?St.voice(S)*(l>t0?1:0):0,look:[-.8,.5],r:'down',l_:l<t0+T?'down':St.arms(l,[0,'down'],[t0+T,'front',.25]),...o.g});
 S.prop('glass',760,1061,330+122,c=>glassC(c,u<1?(o.left||0):1,1.62,u<1?u*Math.PI:0),{ok:'his hand turns it',zy:1061});
 S.item(1062,c=>{const g=sin(u*Math.PI),r=clamp((l-t0-T)/.3),X=760-40*r,Y=1060-330-122-118+g*26-46*r,A=1.45-u*.5;tube(c,[[300-70*r,700-60*r],[470-40*r,560-40*r],[X-60,Y+16]],78,COAT);ink(c,ov(X-66,Y+18,46,46),light(COAT,.16),{lw:7,sh:0});c.translate(X,Y+10);c.scale(1.9,1.9);bhand(c,0,0,.62+.5*g,'open',o.band,1)});
 if(l>t0+T+.25)S.item(900.5,c=>{c.translate(1130,470);Fx.shine(c,l-t0-T-.25,230,'#FFF3B0')});
 S.cam([930,590,1.42],[950,590,1.5])};
const moodsK=(l,t,o)=>o.mood||St.moods(l,[0,'scared'],[t,'happy']);
export const LOOK=(a,b,k)=>[lerp(a[0],b[0],k),lerp(a[1],b[1],k)];
// ---------- on the screen: a big word (also right in the tall picture), and the score
export const WORD=(S,w,o={})=>{const t=o.t??.1,u=back(P(S.l,t,t+.24));if(u<=0)return;S.hud(c=>{const T=VIEW.tall,x=T?540:o.x??960,y=T?430:o.y??200;put(c,x,y,o.a??-.04,u*(T?Math.min(1,900/(w.length*(o.size||120)*.52)):1),c=>text(c,w,0,0,o.size||120,o.col||'#FFD93B',{f:'Lucky',edge:26}))})};
export const score=(S,a,b,o={})=>S.hud(c=>{const T=VIEW.tall,t=o.t??-1,k=back(P(S.l,t,t+.25)),A=o.a0??a,B=o.b0??b,n=S.l>=t+.06;c.save();c.translate(T?540:1210,T?330:112);const s=(T?1.05:1)*(t>=0?1+.12*sin(clamp((S.l-t)/.4)*Math.PI):1);c.scale(s,s);ink(c,rr(-330,-62,660,124,30),INK,{lw:0,sh:0});ink(c,rr(-322,-54,318,108,24),'#37A862',{lw:0,sh:0});ink(c,rr(4,-54,318,108,24),'#5B3FB0',{lw:0,sh:0});text(c,'YOU',-232,4,50,'#fff',{edge:0});text(c,o.n2||'HIM',232,4,o.n2&&o.n2.length>4?40:50,'#fff',{edge:0});text(c,n?a:A,-72,6,96,'#FFD93B',{f:'Lucky',edge:14});text(c,n?b:B,72,6,96,'#FFD93B',{f:'Lucky',edge:14});c.restore()});
// dust, stars and the like at a place in the world: fxAt(S,x,y,c=>pow(c,l-t0,'THUD'))
export const fxAt=(S,x,y,f)=>S.over(c=>{c.translate(x,y);f(c)});
// soft darkness over everything (0..1), for night or for silence
export const dim=(S,k,col='14,18,52')=>S.hud(c=>{c.fillStyle=`rgba(${col},${k})`;c.fillRect(0,0,1920,1920)});
// very close picture of an hourglass on a table top, for "the sand runs". k0 → k1 during the shot
export const glassClose=(S,l,d,k0,k1,o={})=>{if(o.set=='kitchen'||!o.set)Pl.kitchen(S,{night:o.night});else yard(S,{time:o.set=='eve'?'eve':undefined});S.solid('tt',300,1620,1060,330,c=>{ink(c,rr(-400,722,2900,60,16),'#E2A45C',{hi:.18});ink(c,rr(-400,780,2900,900,4),'#B9824F',{sh:.2})});glass(S,960,1061,330,lerp(k0,k1,P(l,0,d)),{s:2.3,on:'tt',word:o.word,grains:o.grains});S.cam([960,560,1.35],[960,560,1.55])};
