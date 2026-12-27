// THE ROUGH FILM of video 2 (simple script, autopilot): pictures of the library and of w.js, and plain cards that say what will be seen.
import{shot as reg,tag}from'/library/stage.js';import{said,A,B,K,door,cards,plain,black}from'./common.js';import*as W from'./w.js';
const D0='/channels/nine-doors-deep/videos/002-chernobyl/',get=async f=>{const r=await fetch(D0+f+'?'+Math.random());return r.ok?r.json():null},S=(await get('script.json')).lines,TL=await get('timeline.json')||[],by={};S.forEach(l=>(by[l.shot]=by[l.shot]||[]).push(l));
const lv=K.CAM,BGS=['red','snow','snow','stone','stone','stone','gold','gold','stone','night','flat'];
['THE EMPTY\nCITY','THE LID','THE DARK',"THE THING YOU\nCAN'T FEEL",'THE LIMIT','THE HEART','THE ROOM','THE STONE','?'].forEach((n,i)=>cards(i+1,n));
const zoom=(c,l,d,f,a=1,b=1.06)=>{const z=a+(b-a)*(l/d);c.save();c.translate(960,402);c.scale(z,z);c.translate(-960,-402);f();c.restore()};
const cap=(c,l,s)=>{c.save();c.globalAlpha=Math.min(.95,l/.4);A.LG(c,40,2);const w=c.measureText(s).width;K.RR(c,60,34,w+44,58,6,'rgba(8,3,6,.72)');A.txt(c,s,82,77,40,'#E8B65A',{al:'left',shd:0});c.restore()};
// the ruin in the light of one torch. deep: how far down (narrower, lower, warmer)
const DEEP=[{seed:14,w:2.8,h:2.6},{seed:9,w:2.5,h:2.4,wall:'#6F6052'},{seed:5,w:2.2,h:2.25,wall:'#725A44'}];
const ruin=(c,l,d,o={},f)=>zoom(c,l,d,()=>W.ruin(c,o.cam||[0,1.5,3.1,0,1.1,-2.4,60],{t:l,torch:[-.1,1.4,-1.3,2.6,1.1],...DEEP[o.deep||0],...o,deep:undefined},f));
const guide=(l,o={})=>g=>W.suit(g,{t:l,guide:1,back:1,...o});
// THE DOORWAY: always the same picture. he:0 nobody
const doorway=(deep,he=1)=>(c,l,d)=>ruin(c,l,d,{deep,torch:[0,1.35,-2.2,2.6,1.15]},R=>{if(he)R.card(.05,0,-2.9,guide(l,{back:0,torch:[300,-760],aim:[380,-300],head:{turn:-.35,look:-.4}}),{sh:1})});
const room7=(c,o,R7)=>W.ruin(c,o.cam||[0,1.45,2.5,.35,.75,-2,56],{t:o.t,seed:5,door:0,w:4.2,d:5.4,h:2.3,torch:o.torch||[-.9,1.2,-.4,2.6,1.1]},R=>{R.card(.5,0,-1.6,g=>W.foot(g,{light:1,...o.foot}),{});if(o.man)R.card(-1.15,0,-1.5,g=>W.shape(g,{t:0}),{sh:1});R7&&R7(R)});
const photo=(c,l,d,z=1,date=0)=>{A.vgrad(c,0,0,1920,804,[[0,'#1A0D0A'],[1,'#3A2316']]);const k=.62*z*(1+.04*l/d);c.save();c.translate(960,402);c.rotate(-.03);c.scale(k,k);K.RR(c,-1010,-452,2020,960,10,'#E9E2D2');c.save();c.beginPath();c.rect(-960,-402,1920,804);c.clip();c.translate(-960,-402);K.photoOf?0:0;room7(c,{t:0,man:1,cam:[-.1,1.35,2.6,.2,.98,-2,62],foot:{light:.12}});c.restore();if(date&&l>1.6)A.txt(c,'1996',820,486,64,'#4A3A30',{shd:0});c.restore()};
const cellar=(c,l,d,f)=>ruin(c,l,d,{seed:9,w:3.4,h:2.1,water:.45,rubble:0,wall:'#4A5A60',torch:[.2,1.3,-1.4,3,1.1,'#CFE0E8']},f);
const two=(l,n)=>R=>{for(let i=0;i<n;i++)R.card(-.55+i*1.0,0,-1.6-i*.5,g=>W.suit(g,{t:l+i,back:1,cap:1,meters:0}),{sh:1})};
const cut=(o,lab)=>(c,l,d)=>W.cutaway(c,l,{...o,cam:[960,430+10*l/d,1+.05*l/d]});
const S2=W.SPOT,L2=k=>[S2[k],[S2[k][0]+.35,S2[k][1],S2[k][2]]];
const dial=(v,max,dark=0)=>(c,l,d)=>{A.vgrad(c,0,0,1920,804,[[0,'#0C0A0A'],[1,'#2A2420']]);W.dial(c,960,420,360,{v:typeof v=='function'?v(l,d):v,max,t:l})};
const flat=(room,cam,o,f)=>(c,l,d)=>{zoom(c,l,d,()=>K[room](c,lv[room][cam],{t:l,...o},f?R=>f(R,l):undefined));A.vig(c,.5)};
const V=l=>({t:l,back:1,out:'coat',col:'#4A5560',h:{hair:'short',hairCol:K.HAIR.brown,skin:K.SKIN.light}});
const LIB={
 o2:flat('kitchen','wide',{night:1,lamp:1}),o3:flat('hallway','long',{openL:.7},(R,l)=>R.card(.1,0,-2.6,g=>K.cast(g,'friend',V(l)),{sh:1})),
 o5:(c,l,d)=>ruin(c,l,d,{seed:22,w:4,door:0,rubble:2,torch:[Math.sin(l*.7)*.9,1.3,-1.4,2,1]}),
 o7:(c,l,d)=>photo(c,l,d),o8:(c,l,d)=>photo(c,l,d,1.35),o9:(c,l,d)=>photo(c,l,d,1.8),o10:(c,l,d)=>{ruin(c,l,d);K.pov.torch(c,{t:l})},
 b6:black,
 c1:(c,l,d)=>ruin(c,l,d,{},R=>{const w=K.walk(R,[-.1,.1],[0,-2.9],l,{speed:.8});R.card(w.x,0,w.z,guide(l,{...w.p}),{sh:1})}),
 c2:(c,l,d)=>ruin(c,l,d,{},R=>R.card(.1,0,-1.2,guide(l,{back:0,head:{turn:-.4,look:-.5}}),{sh:1})),
 c3:(c,l,d)=>ruin(c,l,d,{torch:[.9,1.3,-2.6,1.6*(1-.5*l/d),1]}),c4:doorway(0),
 c5:(c,l,d)=>cellar(c,l,d),
 c6:(c,l,d)=>cellar(c,l,d),c7:(c,l,d)=>cellar(c,l,d,R=>{for(let i=0;i<3;i++)R.card(-.9+i*.8,0,-1.2-i*.3,g=>K.shadowOf(g,q=>K.person(q,{t:l+i,back:1,out:'overall'}),1,'#0A0A10'),{sh:0})}),c8:(c,l,d)=>cellar(c,l,d),
 c11:(c,l,d)=>ruin(c,l,d,{},R=>R.card(.1,0,-1.4,guide(l),{sh:1})),
 d2:(c,l,d)=>ruin(c,l,d,{seed:31,torch:[0,1.4,-2,3,1]},two(l,2)),d3:dial((l,d)=>Math.min(1,.4+.9*l/d),'200'),d4:(c,l,d)=>ruin(c,l,d,{seed:31},two(l,1)),d5:flat('kitchen','table',{night:1,lamp:1}),
 d6:dial((l,d)=>.12+.3*Math.min(1,l/d*1.4),'50'),d7:(c,l,d)=>ruin(c,l,d,{deep:1},R=>R.card(.1,0,-.9,guide(l),{sh:1})),
 e1:(c,l,d)=>ruin(c,l,d,{deep:1},R=>{const w=K.walk(R,[0,-.4],[.05,-2.9],l,{speed:.6});R.card(w.x,0,w.z,guide(l,{...w.p}),{sh:1})}),
 e2:(c,l,d)=>ruin(c,l,d,{deep:1},R=>R.card(.1,0,-.9,guide(l,{back:0,head:{turn:-.2,look:-.2}}),{sh:1})),
 e4:(c,l,d)=>ruin(c,l,d,{deep:1},R=>R.card(.1,0,-1.2,guide(l,{back:0,hands:[null,{x:360,y:-1500,k:'open'}],head:{turn:.2,look:.2}}),{sh:1})),
 e8:(c,l,d)=>ruin(c,l,d,{deep:1,torch:[0,1.3,-2.4,1.8,1]},R=>{const w=K.walk(R,[0,-.8],[0,-3],l,{speed:.7});R.card(w.x,0,w.z,guide(l,{...w.p}),{sh:1})}),
 e9:(c,l,d)=>ruin(c,l,d,{deep:1,torch:[0,1.3,-2.8,1.2,.7]}),e10:doorway(1),e11:(c,l,d)=>ruin(c,l,d,{deep:1,door:0},R=>R.card(.4,0,-2.9,guide(l),{sh:1})),
 f7:cut({lights:L2('shaft'),footK:0}),g3:(c,l,d)=>W.cutaway(c,l,{shaft:'full',lids:0,lava:Math.min(1,l/d*1.2),hot:1,footK:0}),
 
 g5:(c,l,d)=>ruin(c,l,d,{deep:2},R=>{R.card(.45,0,-2.2,guide(l,{back:0,head:{turn:-.5,look:-.4,ly:.8}}),{sh:1});R.card(-.4,0,-1.2,g=>W.suit(g,{t:l+2,back:1,cap:1,meters:0}),{sh:1})}),
 g8:doorway(2),g9:(c,l,d)=>zoom(c,l,d,()=>room7(c,{t:l,foot:{light:Math.min(1,.15+l/d*1.3)},torch:[-.6,1.2,-.6,1+1.6*l/d,1]})),
 g10:(c,l,d)=>zoom(c,l,d,()=>room7(c,{t:l},R=>R.card(-1.2,0,-1.7,guide(l,{back:0,head:{turn:.5,look:.5,ly:.6}}),{sh:1}))),g11:(c,l,d)=>zoom(c,l,d,()=>room7(c,{t:l})),
 h1:(c,l,d)=>zoom(c,l,d,()=>room7(c,{t:l,cam:[.2,.9,1,.5,.45,-1.6,60]})),h6:(c,l,d)=>zoom(c,l,d,()=>room7(c,{t:l,cam:[.3,1.1,1.2,.5,.45,-1.6,60],foot:{dull:.8,crack:Math.min(1,l/d)}})),
 h7:(c,l,d)=>zoom(c,l,d,()=>room7(c,{t:l,cam:[-.2,1.4,2,-.4,.8,-2,52]})),h8:(c,l,d)=>photo(c,l,d,1,1),h9:(c,l,d)=>zoom(c,l,d,()=>room7(c,{t:l,foot:{dull:.9}})),h11:(c,l,d)=>{zoom(c,l,d,()=>room7(c,{t:l,man:1,foot:{dull:.6}}));const f=Math.max(0,1-Math.abs(l-(d-1.0))/.22);if(f){c.fillStyle=`rgba(255,250,235,${.85*f})`;c.fillRect(0,0,1920,804)}},
 h16:(c,l,d)=>ruin(c,l,d,{deep:2,torch:[.2,1,-.6,1.4,.8]}),
 i1:doorway(2,0),i6:(c,l,d)=>ruin(c,l,d,{deep:2,cam:[0,1.5,1.2,0,1.2,-2.6,58]}),i12:doorway(2,0),i4:(c,l,d)=>ruin(c,l,d,{deep:2,door:0}),
 z4:flat('living','tv',{lamp:0,tv:1}),z5:flat('hallway','long',{openL:.7},(R,l)=>R.card(.1,0,-2.6,g=>K.cast(g,'friend',{...V(l),back:0,h:{hair:'short',hairCol:K.HAIR.brown,skin:K.SKIN.light}}),{sh:1})),z10:flat('hallway','long',{openL:0,lamp:0})
};
for(const k of['e2','z5'])0;
tag('KONSTANTIN',(g,t)=>{A.vgrad(g,0,0,420,420,[[0,'#1A0D0A'],[1,'#5A3A20']]);A.add(g,()=>K.glow(g,300,110,190,'#FFC879',.5));K.closeup('his round picture',()=>{g.save();g.translate(210,300);g.scale(.62,.62);W.hoodHead(g,{t,turn:-.15});g.restore()})});
for(const q of TL){if(q.id.startsWith('card')||q.id=='close')continue;const L=(by[q.id]||[{door:0}])[0],D=door(L.door);D(q.id,LIB[q.id]||((c,l,d)=>plain(c,l,d,L.see||L.say,{bg:BGS[L.door]})))}
