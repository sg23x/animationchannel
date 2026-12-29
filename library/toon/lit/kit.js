// THE KIT of the new look: everything a scene file needs from one place.   import*as K from'/library/toon/lit/kit.js'
// A video puts its own things into VIDEO/scenes/kit.js, which begins with   export*from'/library/toon/lit/kit.js'
import*as St from'/library/toon/stage.js';import*as Lp from'./places.js';import*as Op from'/library/toon/places.js';import*as Pr from'/library/toon/props.js';import'./light.js';
export*from'/library/toon/stage.js';export*from'/library/toon/props.js';export*from'/library/toon/death.js';export*from'/library/toon/fx.js';export*from'./places.js';export*from'./places2.js';
export{beam,motes,DAY,hex}from'./light.js';export{geo,room,depth}from'./geo.js';export*as T from'./things.js';export*as ACT from'/library/toon/act.js';
export{frameP,lamp,chair,desk}from'/library/toon/places.js';
// places that exist only in the OLD flat look: draw them new in ./places.js before a film uses them (README.md, "A new place")
export const OLD=Op;
const{INK,sp,poly,rr,ov,ink,line,tube,text,dark,light,put,CAST,VIEW}=St,BONE='#F6F1E4',COAT='#3A2C7C';
// ---------- people. y = floor line (950 = normal size). you(S,x,y,age,{mood,look,t,r,l_,pose,…})
export const you=(S,x,y,age,o={})=>S.person('you',x,y,{age,...o});
export const mom=(S,x,y,o={})=>S.person('mom',x,y,o),dad=(S,x,y,o={})=>S.person('dad',x,y,o),gran=(S,x,y,o={})=>S.person('gran',x,y,o),gramps=(S,x,y,o={})=>S.person('gramps',x,y,o),friend=(S,x,y,o={})=>S.person('friend',x,y,o);
// where a hand must go so that it is at (px,py) in the world: r:[...toHand(S,x,y,px,py,{s}),angle,'fist'|'open'|'pinch'|'point']
export const toHand=(S,x,y,px,py,o={})=>{const s=(o.s||1)*S.size*S.k(y);return[(px-x)/s,(py-y)/s]};
// a hand with a thing in it: both are at (px,py) and the guard sees that the hand holds it. side 'r'|'l'. draw(c) around 0,0. Returns what S.person needs: {r:[…]} or {l_:[…]}
export const holds=(S,id,who,x,y,side,px,py,draw,o={})=>{S.prop(id,px,y+(o.front===0?-1:1),y+(o.front===0?-1:1)-py,draw,{mv:'held',by:who,zy:y+(o.front===0?-.5:.5)});return{[side=='r'?'r':'l_']:[...toHand(S,x,y,px,py,{s:o.s}),o.a??-1.2,o.kind||'fist']}};
// ---------- big hands for very close pictures, drawn around 0,0, about 300 px, to be put into S.glow(…). kind rock | paper | scissors | thumb. o.skin, o.slv (sleeve), o.th (angle of the thumb), o.bone, o.band. They point to the right: put(c,x,y,0,[-1,1],…) for the other side
export const bigHand=(c,kind='rock',o={})=>{if(St.SKIN.bigHand&&!o.bone&&!o.band)return St.SKIN.bigHand(c,kind,o);const b=o.bone,sk=b?BONE:o.skin||'#F9CDA2',sl=o.slv||(b?COAT:'#37A862'),W=b?34:44,seg=(x,y,a,L,w=W,col=sk)=>{c.save();c.translate(x,y);c.rotate(a);if(b&&col==sk)for(let i=0;i<2;i++)ink(c,rr(i*L*.5,-w/2,L*.52,w,w*.48),col,{lw:7,d:7});else ink(c,rr(-4,-w/2,L,w,w/2),col,{lw:8,d:9});c.restore()};
 tube(c,[[-3600,420],[-1300,150],[-620,70],[-380,40],[-170,8]],150,sl,{lw:9});ink(c,rr(-196,-92,54,190,20),light(sl,.14),{lw:8});if(b){for(const y of[-22,22])ink(c,rr(-150,y-15,70,30,12),BONE,{lw:7,d:6})}
 const palm=()=>ink(c,b?sp([[-96,-52],[-50,-84],[34,-86],[62,-60],[64,62],[34,88],[-50,84],[-96,52]]):sp([[-150,-62],[-80,-92],[34,-92],[78,-64],[82,66],[34,94],[-80,92],[-150,62]]),sk,{lw:8,d:14});
 const curl=(i)=>seg(6,-66+i*44,0,104,W),th=o.th??-1.25;
 const thumb=()=>{const L=b?150:140;c.save();c.translate(-24,-78);c.rotate(th);if(b)for(let i=0;i<2;i++){c.save();if(i&&o.bent){c.translate(72,0);c.rotate(o.bent);c.translate(-70,0)}ink(c,rr(i*70,-19,78,38,18),BONE,{lw:7,d:7});c.restore()}else{ink(c,rr(-22,-29,L+16,58,29),sk,{lw:8,d:11});ink(c,rr(L-46,-17,32,30,13),'#FFE9D6',{lw:3.5,sh:0})}if(o.band){ink(c,rr(26,-31,112,62,26),'#fff',{lw:8,d:10,sh:.08});for(const x of[54,82,110])line(c,[[x-4,-28],[x+5,28]],4,'#B9C4D8')}c.restore()};
 if(kind=='thumb'){palm();for(let i=0;i<4;i++)curl(i);thumb()}
 else if(kind=='rock'){palm();for(let i=0;i<4;i++)curl(i);seg(-20,-34,.42,120,b?38:50);if(o.band){c.save();c.translate(-20,-34);c.rotate(.42);ink(c,rr(30,-29,80,58,24),'#fff',{lw:8,sh:.08});c.restore()}}
 else if(kind=='paper'){for(let i=0;i<4;i++)seg(36,-68+i*44,(i-1.4)*.07,[196,216,206,170][i],W);palm();c.save();c.translate(-34,-70);c.rotate(-.8);seg(0,0,0,130,b?38:50);if(o.band)ink(c,rr(28,-29,84,58,24),'#fff',{lw:8,sh:.08});c.restore()}
 else{seg(36,-56,-.2,206,W);seg(36,-18,.13,206,W);palm();for(const i of[2,3])curl(i);seg(-14,-6,.5,116,b?38:50);if(o.band){c.save();c.translate(-14,-6);c.rotate(.5);ink(c,rr(28,-29,80,58,24),'#fff',{lw:8,sh:.08});c.restore()}}};
// ---------- on the screen: a big word, a score, soft darkness, effects at a place in the world
export const WORD=(S,w,o={})=>{const t=o.t??.1,u=back(P(S.l,t,t+.24));if(u<=0)return;S.hud(c=>{const T=VIEW.tall,x=T?540:o.x??960,y=T?o.ty??430:o.y??200;put(c,x,y,o.a??-.04,u*(T?Math.min(1,900/(w.length*(o.size||120)*.52)):1),c=>St.SKIN.word&&!o.col?St.SKIN.word(c,w,0,0,o.size||120):text(c,w,0,0,o.size||120,o.col||'#FFD93B',{f:'Lucky',edge:26}))})};
export const score=(S,a,b,o={})=>S.hud(c=>{const T=VIEW.tall,t=o.t??-1,k=back(P(S.l,t,t+.25)),A=o.a0??a,B=o.b0??b,n=S.l>=t+.06;c.save();c.translate(T?540:1210,T?330:112);const s=(T?1.05:1)*(t>=0?1+.12*sin(clamp((S.l-t)/.4)*Math.PI):1);c.scale(s,s);ink(c,rr(-330,-62,660,124,30),INK,{lw:0,sh:0});ink(c,rr(-322,-54,318,108,24),'#37A862',{lw:0,sh:0});ink(c,rr(4,-54,318,108,24),'#5B3FB0',{lw:0,sh:0});text(c,'YOU',-232,4,50,'#fff',{edge:0});text(c,o.n2||'HIM',232,4,o.n2&&o.n2.length>4?40:50,'#fff',{edge:0});text(c,n?a:A,-72,6,96,'#FFD93B',{f:'Lucky',edge:14});text(c,n?b:B,72,6,96,'#FFD93B',{f:'Lucky',edge:14});c.restore()});
export const fxAt=(S,x,y,f)=>S.over(c=>{c.translate(x,y);f(c)});
export const dim=(S,k,col='14,18,52')=>S.hud(c=>{c.fillStyle=`rgba(${col},${k})`;c.fillRect(0,0,1920,1920)});
