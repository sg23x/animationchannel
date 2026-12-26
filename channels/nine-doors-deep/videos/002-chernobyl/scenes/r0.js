// THE ROUGH FILM of video 2: pictures of the library, and plain cards that say what will be seen. Nothing new is drawn before the owner's yes.
import{shot as reg,tag}from'/library/stage.js';import{said,A,B,K,door,cards,plain,black,wrap}from'./common.js';
const get=async f=>{const r=await fetch('/channels/nine-doors-deep/videos/002-chernobyl/'+f+'?'+Math.random());return r.ok?r.json():null},S=(await get('script.json')).lines,TL=await get('timeline.json')||[],by={};S.forEach(l=>(by[l.shot]=by[l.shot]||[]).push(l));
const lv=K.CAM,U=K.CAM_B,WHITE={out:'hoodie',col:'#D3D6CF',pants:'#C4C8C0',shoes:'#3A3E40',h:{skin:K.SKIN.light,hair:'hood',hairCol:'#777',capCol:'#D3D6CF'}};
const BGS=['red','snow','snow','stone','stone','stone','gold','gold','stone','night','flat'];
// at which second of the shot does each of its lines begin
const starts=q=>{const W=q.subs.flatMap(s=>s.w),o=[];let n=0;for(const id of q.lines){const L=S.find(l=>l.id==id);o.push([Math.max(0,(W[n]?W[n].s:q.t0)-q.t0-.25),L]);n+=L.say.split(' ').length}o[0][0]=0;return o};
const NAMES={1:'THE CLOSED\nLAND',2:'THE LID',3:'THE DARK',4:'THE METER',5:'THE RULE',6:'THE HEART',7:'THE ROOM',8:'THE STONE',9:'?'};
for(const n in NAMES)cards(+n,NAMES[n]);
// a small line at the top of a library picture: what will stand there in the final film
const cap=(c,l,s)=>{c.save();c.globalAlpha=Math.min(.95,l/.4);A.LG(c,40,2);const w=c.measureText(s).width;K.RR(c,60,34,w+44,58,6,'rgba(8,3,6,.72)');A.txt(c,s,82,77,40,'#E8B65A',{al:'left',shd:0});c.restore()};
const zoom=(c,l,d,f,a=1,b=1.07)=>{const z=a+(b-a)*(l/d);c.save();c.translate(960,402);c.scale(z,z);c.translate(-960,-402);f();c.restore()};
const cellar=(c,l,o={},people)=>K.basement(c,U.basement[o.cam||'wide'],{t:l,door:o.door??0,lamp:o.lamp??0,amb:o.amb||'#2A2426'},people);
const suit=(l,o={})=>g=>K.cast(g,'stranger',{...WHITE,t:l,back:1,...o,h:{...WHITE.h,...o.h}});
const dark=(c,a)=>{c.fillStyle=`rgba(5,2,6,${a})`;c.fillRect(-100,-100,2120,1004)};
// the doorway that comes back at every door: he stands in it and looks back
const doorway=(turn,he=1)=>(c,l,d)=>{zoom(c,l,d,()=>cellar(c,l,{cam:'run',door:1},R=>{R.light(0,1.5,-1.9,2.6,'#FFD9A0',.9);if(he)R.card(.05,0,-1.5,suit(l,turn?{back:0,h:{turn:.35,look:-.2}}:{}),{sh:1})}));A.torch(c,960,430,760,{dark:.8});A.vig(c,.6)};
const LIB={
 o2:(c,l,d)=>{zoom(c,l,d,()=>cellar(c,l,{},R=>{R.light(.6,1.2,-1.2,2.2,'#FFD9A0',.8);R.card(.35,0,-1.2,g=>K.shadowOf(g,q=>K.cast(q,'stranger',{t:l}),1,'#0A0608'),{sh:1})}));A.torch(c,1000,430,700,{dark:.82});cap(c,l,'TO COME: THE BLACK STONE BESIDE HIM')},
 o5:(c,l,d)=>{zoom(c,l,d,()=>K.kitchen(c,lv.kitchen.wide,{t:l,lamp:1}));A.vig(c,.5);cap(c,l,'TO COME: HIS HANDS HANG A SHIRT OVER THE CHAIR')},
 o6:(c,l,d)=>{zoom(c,l,d,()=>K.living(c,lv.living.tv,{t:l,lamp:0,tv:1}));A.vig(c,.5)},
 o7:(c,l,d)=>{zoom(c,l,d,()=>K.hallway(c,lv.hallway.long,{t:l,openL:.7},R=>R.card(.1,0,-2.6,g=>K.cast(g,'friend',{t:l,back:1,out:'coat',col:'#4A5560',h:{hair:'short',hairCol:K.HAIR.brown,skin:K.SKIN.light}}),{sh:1})));A.vig(c,.5);cap(c,l,'TO COME: HER HAND ON HIS SLEEVE')},
 o10:(c,l,d)=>{zoom(c,l,d,()=>cellar(c,l,{cam:'run'}));K.pov.torch(c,{t:l});A.torch(c,960,400,640,{dark:.86})},
 b5:(c,l,d)=>{zoom(c,l,d,()=>cellar(c,l,{cam:'wide',door:.35}));A.vig(c,.7);cap(c,l,'TO COME: THE STEEL DOOR FALLS SHUT, THE STRIP OF LIGHT GETS THIN')},
 c1:(c,l,d)=>{zoom(c,l,d,()=>cellar(c,l,{cam:'run',door:1},R=>{R.light(.1,1.4,-1.6,2.4,'#FFD9A0',.9);R.card(.1,0,-1.2,suit(l),{sh:1})}));A.torch(c,960,420,720,{dark:.84});A.vig(c,.6)},
 c2:doorway(1),
 c11b:(c,l,d)=>{zoom(c,l,d,()=>K.street(c,lv.street.car,{t:l},R=>0));A.vig(c,.4);cap(c,l,'TO COME: A SUNNY ROAD, THE DAY BEFORE')},
 c13:(c,l,d)=>{zoom(c,l,d,()=>K.kitchen(c,lv.kitchen.table,{t:l,night:0,lamp:1}));A.vig(c,.4);cap(c,l,'TO COME: NOON, THE SUN ON THE TABLE')},
 c14:(c,l,d)=>{zoom(c,l,d,()=>{K.table(c);c.save();c.translate(960,470);K.deskPhone(c,{t:l});c.restore()});A.vig(c,.5)},
 d1:(c,l,d)=>{zoom(c,l,d,()=>cellar(c,l,{cam:'low',door:1},R=>{R.light(.1,1.3,-1.6,2.2,'#FFD9A0',.9);R.card(.25,0,-1.5,suit(l,{back:0,h:{turn:-.3}}),{sh:1})}));A.torch(c,980,430,700,{dark:.84})},
 d2:(c,l,d)=>{zoom(c,l,d,()=>cellar(c,l,{cam:'run'}));A.torch(c,960+120*Math.sin(l*.6),420,520,{dark:.9})},
 d10:(c,l,d)=>{zoom(c,l,d,()=>K.kitchen(c,lv.kitchen.table,{t:l,lamp:1}));A.vig(c,.55);cap(c,l,'TO COME: SOUP, BREAD, A HAND AT A TROUSER LEG')},
 e1:(c,l,d)=>{zoom(c,l,d,()=>cellar(c,l,{cam:'low',door:1},R=>{R.light(.1,1.5,-1.6,2.6,'#FFD9A0',1);R.card(.3,0,-1.7,suit(l,{back:0,h:{turn:-.55,look:-.5,mask:1}}),{sh:1})}));A.torch(c,1010,420,760,{dark:.8});cap(c,l,'TO COME: HE STOPS, TURNS HALF ROUND, HIS FACE STAYS IN THE DARK')},
 e11:doorway(1),g8:doorway(1),
 g5:(c,l,d)=>{zoom(c,l,d,()=>cellar(c,l,{cam:'run',door:1},R=>{R.light(0,1.4,-1.6,2.4,'#FFD9A0',.9);R.card(-.35,0,-1.7,suit(l),{sh:1});R.card(.45,0,-.9,suit(l+2,{col:'#B9C0BC',s:.96}),{sh:1})}));A.torch(c,960,430,760,{dark:.82});cap(c,l,'TO COME: THE CAMERAMAN WITH HIS FILM CAMERA')},
 i1:doorway(0,0),
 i6:(c,l,d)=>{zoom(c,l,d,()=>cellar(c,l,{cam:'run'}));A.torch(c,960,430,420,{dark:.94})},
 z1:(c,l,d)=>{zoom(c,l,d,()=>K.living(c,lv.living.tv,{t:l,lamp:0,tv:1}));A.vig(c,.55)},
 z4:(c,l,d)=>{zoom(c,l,d,()=>K.hallway(c,lv.hallway.long,{t:l,openL:.7},R=>R.card(.1,0,-2.6,g=>K.cast(g,'friend',{t:l,back:1,out:'coat',col:'#4A5560',h:{hair:'short',hairCol:K.HAIR.brown,skin:K.SKIN.light}}),{sh:1})));A.vig(c,.5)}
};
// the guide's round picture: his white hood from behind in the light of a lamp, no face
tag('CHECHEROV',(g,t)=>{A.vgrad(g,0,0,420,420,[[0,'#1A0D0A'],[1,'#5A3A20']]);A.add(g,()=>K.glow(g,300,110,190,'#FFC879',.5));K.closeup('his round picture',()=>{g.save();g.translate(210,820);g.scale(.42,.42);K.cast(g,'stranger',{...WHITE,t:0,back:1});g.restore()})});
for(const q of TL){if(q.id.startsWith('card'))continue;const n=(by[q.id]||[{door:0}])[0].door,st=starts(q),D=door(n);
 D(q.id,LIB[q.id]?LIB[q.id]:(c,l,d)=>{let k=0;st.forEach(([t],i)=>{if(l>=t)k=i});const t0=st[k][0],L=st[k][1];
  if(L.black){black(c,l,d);return}
  plain(c,Math.max(0,l-t0)+(k?0:0),d,L.see||L.say,{bg:BGS[n]})})}
