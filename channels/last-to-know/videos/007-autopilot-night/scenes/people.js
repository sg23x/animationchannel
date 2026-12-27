// Video 7: Ben with his round cheek, Dr. Webb, Leo, and you (Kate): long dark hair, an ochre pullover, a ring
import{hand,person,head,headBack,cast,CAST,SKIN,HAIR,YOU,D,W,F,EL,RR,LN,clipTo,brush,tone,mixc,DEFN,RGBA,fade,soft,lit}from'/library/flat/index.js';
Object.assign(YOU,{skin:'#E2AE88',sleeve:'#C08A34',out:'hoodie',col:'#C08A34',pants:'#3E3A44',shoes:'#D8D2C2',fem:1,h:{skin:'#E2AE88',hair:'long',hairCol:'#33211C'}});
// a raised open hand shows its thumb on the side of the head
export const fixUp=(o,skin)=>o.hands?{...o,hands:o.hands.map((q,i)=>q&&q.k=='open'&&q.r!=null&&cos(q.r)<-.2?{...q,k:'none',f:g=>{hand(g,0,0,q.r,'open',skin,i?-1:1,1.02);q.f&&q.f(g)}}:q)}:o;
export const BLUE='#2F8FE0',GOLD='#E0B24A';
Object.assign(CAST,{
 ben:{out:'shirt',col:'#6C8A58',pants:'#4A4038',shoes:'#5A4030',h:{skin:SKIN.light,hair:'short',hairCol:'#5A3A22'}},
 webb:{out:'coat',col:'#E9ECE8',pants:'#4A505C',shoes:'#E9E4D8',tie:'#5E6E66',s:1.02,h:{skin:SKIN.pale,hair:'part',hairCol:'#A9AFB0',age:.7,glasses:1,tired:1}},
 leo:{out:'hoodie',col:'#D9722E',pants:'#3E4658',shoes:'#E8E2D2',s:.9,h:{skin:SKIN.light,hair:'curly',hairCol:'#7A3E22',s:1.12}}});
// the cheek after the tooth: round as an apple. m: which side of the picture
export const benHead=(c,o={})=>{if(o.back)return headBack(c,o);const sk=o.skin||SKIN.light,x=(o.turn||0)*56;head(c,{...o,smile:min(.9,o.smile||0)});if(o.cheek===0)return;const X=164+x*.75,Y=140;c.save();EL(c,X+5,Y+5,106,116,tone(sk,.74));EL(c,X-3,Y,103,114,tone(sk,o.side==-1?1:.9));soft(c,X-80,Y,90,130,sk,.85);soft(c,X-20,Y-34,70,66,'#FFEBD8',.45);soft(c,X+4,Y+10,84,80,'#E4634E',.26);c.restore()};
export const ben=(g,o={})=>cast(g,'ben',{side:-1,...fixUp(o,SKIN.light),face:o.h&&o.h.cheek===0?undefined:benHead});
export const webb=(g,o={})=>cast(g,'webb',fixUp(o,SKIN.pale));
// Webb in the night: a dark coat instead of the white one
export const webbN=(g,o={})=>cast(g,'webb',{col:'#3A4048',pants:'#23262E',shoes:'#17181F',...fixUp(o,SKIN.pale)});
const paintNose=(c,h)=>{(h.back?headBack:head)(c,h);if(h.nose){EL(c,(h.turn||0)*95,86,34,26,BLUE);EL(c,170,150,30,16,BLUE,.4)}};
export const leo=(g,o={})=>cast(g,'leo',{...fixUp(o,SKIN.light),face:o.h&&o.h.nose?paintNose:undefined});
// people nobody knows: hair and skin, no face (from video 6)
const plain=(c,o={})=>{if(o.back)return headBack(c,o);const{skin=SKIN.light,hairCol=HAIR.brown,turn=0,capCol='#6A6A4A'}=o,x=turn*56,s2=tone(skin,.78);[-1,1].forEach(m=>EL(c,m*258-x*.4,20,44,56,m>0?s2:skin));RR(c,-250,-330,500,630,216,skin);[-1,1].forEach(m=>soft(c,m*100+x*1.2,-10,96,60,tone(skin,.45),.5));F(c,[[-300,320],[-318,0],[-270,-290],[-110,-410],[110,-410],[270,-290],[318,0],[300,320],[240,120],[232,-120],[120,-230],[-120,-230],[-232,-120],[-240,120]],capCol)};
export const folk=(g,i,o={})=>person(g,{who:'crowd'+i,out:'coat',col:['#6E7A5A','#8A6A4A','#5E6672','#7A5A5A'][i%4],pants:'#33363E',shoes:'#23252E',s:.95+.08*hsh(i,4),...o,face:plain,h:{skin:[SKIN.light,SKIN.tan,SKIN.brown][i%3],capCol:['#59654A','#735840','#4C545E','#664A4A'][i%4],...o.h}});
