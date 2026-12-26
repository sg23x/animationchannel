// Final pictures, artist A: opening, doors 1 and 2, door cards. A shot here replaces the one of the same name in the rough film (s0.js to s9.js)
import{shot as reg}from'/library/stage.js';import{said,A,B,Q,R,X,K,door,cross,num,you,stands,dark,rainy}from'./common.js';import*as Z from'./r_a.js';const{cam,vgrad,torch,vig,add,flick,motes,txt,GOLD,LITE}=A,{glow,EL,RR,LN,F,brush,tone,soft,mixc,fade}=K;const S=door(0),S1=door(1),S2=door(2);
// ---------------------------------------------------------------- the eight door cards
[[1,'THE ARMY'],[2,'THE HILL'],[3,'THE ONE NOBODY\nEXPECTED'],[4,'THE WATER'],[5,'THE GATE'],[6,'THE TRAP'],[7,'THE RIVER'],[8,'YOU']].forEach(([n,s])=>reg('card'+n,(c,l,d)=>Z.card(c,l,d,n,s),{}));
// ---------------------------------------------------------------- opening
S('o6',(c,l,d,w)=>Z.nine(c,l,d,w('first')));
S('o4',(c,l,d,w)=>{const u=l/d,a=.10+.10*u,z=lerp(1.0,1.12,ss(u));c.save();c.translate(960,402);c.scale(z,z);c.rotate(a);c.drawImage(Z.fromSpace(),-1100,-1100);
 // the marks: four corners, they jump onto the hill one after the other
 for(let i=0;i<4;i++){const q=P(l,.62+i*.13,.62+i*.13+.28);if(q<=0)continue;const s=lerp(2.1,1,back(q,2.2)),sx=i%3?1:-1,sy=i<2?-1:1,x=sx*292*s,y=sy*292*s;c.save();c.globalAlpha=min(1,q*3);for(const[w0,col]of[[22,'rgba(10,20,24,.55)'],[13,'#FFFFFF']])LN(c,[[x-sx*96,y],[x,y],[x,y-sy*96]],w0,col);c.restore()}
 const g=P(l,1.3,2.1);if(g>0&&g<1){c.save();c.globalAlpha=(1-g)*.8;c.lineWidth=7;c.strokeStyle='#fff';const r=292+90*outc(g);c.strokeRect(-r,-r,2*r,2*r);c.restore()}c.restore();
 Z.clouds(c,l);K.fade(c,0,0,1920,804,'#BFD6E4',.16,.02);vig(c,.55)});
S('o4b',(c,l,d)=>Z.fourLook(c,l,d));
S('o3',(c,l,d,w)=>Z.slab(c,l,d,w));
S('o8',(c,l,d,w)=>Z.throne(c,l,d,w));
S('o8_2',(c,l,d)=>Z.pit(c,l,d));
S('o10',(c,l,d,w)=>Z.emperorClose(c,l,d,w));
S('o7_2',(c,l,d)=>Z.ninthClose(c,l,d));
// ---------------------------------------------------------------- door 2
S2('b1',(c,l,d)=>Z.march(c,l,d));
S2('b8',(c,l,d)=>Z.camp(c,l,d));
S2('b6',(c,l,d)=>Z.probe(c,l,d));
S2('b6_2',(c,l,d,w)=>Z.points(c,l,d,w));
S2('b7',(c,l,d)=>Z.crawl(c,l,d));
S2('b8b',(c,l,d)=>Z.oneShovel(c,l,d));
S2('b8c',(c,l,d,w)=>Z.tablet(c,l,d,w));
S2('b3',(c,l,d,w)=>Z.inkArmy(c,l,d,w));
S1('a4_2',(c,l,d)=>Z.buried(c,l,d));
S1('a8',(c,l,d,w)=>Z.blade(c,l,d,w));
// ---------------------------------------------------------------- better versions of old shots
S('o1',(c,l,d,w)=>Z.intoTheHill(c,l,d,w));
S('o5',(c,l,d)=>Z.tonight(c,l,d));
S1('a3',(c,l,d,w)=>Z.asTall(c,l,d,w));
S1('a4',(c,l,d,w)=>Z.rows(c,l,d,w));
S1('a7',(c,l,d,w)=>Z.weapons(c,l,d,w));
S2('b4',(c,l,d)=>Z.beforeHill(c,l,d));
S2('b4b',(c,l,d,w)=>Z.builders(c,l,d,w));
S2('b5',(c,l,d,w)=>Z.howBig(c,l,d,w));
S1('a5',(c,l,d,w)=>Z.farmers(c,l,d,w));
S1('a11',(c,l,d,w)=>Z.broken(c,l,d,w));
S1('a10',(c,l,d,w)=>Z.notice(c,l,d,w));
S1('a12',(c,l,d,w)=>Z.angryMan(c,l,d,w));
