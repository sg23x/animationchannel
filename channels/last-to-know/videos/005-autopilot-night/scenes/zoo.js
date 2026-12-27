// Video 5, The count: one zoo, seen from every side. Metres. x right, z towards the path. The cage: x -4..4, z -3..3, bars at z 3, its door at x 2..3 (opens inwards), hatch in the back wall. The lion house stands wall to wall on its right, x 4..10
import{F,EL,RR,LN,glow,tone,mixc,lit,soft,brush,cast,CAST,SKIN,HAIR,YOU,D,W,clipTo}from'/library/flat/index.js';import{Room}from'/library/flat/room.js';import{WORLD,wPlace}from'/library/flat/world.js';import{lion,lionHead,COAT}from'./lion.js';
export{lion,lionHead,COAT};
// ---- people
Object.assign(YOU,{skin:SKIN.light,sleeve:'#8E4B38',out:'shirt',col:'#8E4B38',pants:'#39404E',shoes:'#D8D2C2',h:{skin:SKIN.light,hair:'short',hairCol:HAIR.brown}});
export const beltKey=(g,k)=>{g.save();g.translate(-118,k.hip+18);LN(g,[[0,0],[0,60]],9,'#2A221C');g.lineWidth=9;g.strokeStyle='#C9A24A';g.beginPath();g.arc(0,86,26,0,TAU);g.stroke();RR(g,-8,108,16,92,5,'#D6B45E');RR(g,6,168,24,12,3,'#D6B45E');RR(g,6,188,18,12,3,'#D6B45E');g.restore()};
Object.assign(CAST,{
 gus:{out:'shirt',col:'#587049',pants:'#4C4437',shoes:'#2F3B2C',s:.98,h:{skin:SKIN.pale,hair:'thin',hairCol:HAIR.white,beard:2,age:1}},
 ruth:{out:'shirt',col:'#7E8C98',pants:'#353B46',shoes:'#22242A',fem:1,h:{skin:SKIN.tan,hair:'bun',hairCol:'#2C2024',age:.45}},
 girl:{out:'tee',col:'#4B8A86',pants:'#8E4F63',shoes:'#E8E2D2',s:.64,fem:1,h:{skin:SKIN.brown,hair:'cap',capCol:'#E2B437',hairCol:HAIR.black,s:1.3}}});
export const gus=(g,o={})=>cast(g,'gus',{...o,on:o.key===0||o.back?undefined:beltKey}),ruth=(g,o={})=>cast(g,'ruth',o),girl=(g,o={})=>cast(g,'girl',o);
// ---- the light of the evening. m = minutes after 6:35
const SKY=[[0,['#5E7FA8','#E9B98A','#F2D3A4'],'#B9A29A'],[13,['#55709E','#E39A72','#F0C08C'],'#A58D92'],[21,['#465A8C','#CE7C68','#E9A67C'],'#8C7888'],[25,['#38487A','#A9667A','#DE9276'],'#746A86'],[30,['#2B3866','#7A5478','#B97676'],'#62607F'],[40,['#25305A','#5E4A70','#96667A'],'#5A5A7C']];
const mixN=(a,b,k)=>mixc(a,b,k);export const light=m=>{if(m=='day')return{sky:['#6FA9CF','#BFDCE2','#EAF1E2'],amb:'#DAD6CC'};let i=0;while(i<SKY.length-2&&m>SKY[i+1][0])i++;const A=SKY[i],B=SKY[i+1],k=clamp((m-A[0])/(B[0]-A[0]));return{sky:A[1].map((c,j)=>mixN(c,B[1][j],k)),amb:mixN(A[2],B[2],k)}};
export const CZ={
 out:[-.6,1.6,1.0,-.2,1.1,9,72],outDoor:[1.2,1.6,.6,2.9,1.15,6.5,66],outLow:[-1.6,.5,.4,1.2,1.1,8,74],
 in:[.6,1.7,7.4,-.2,1.25,-2,66],inWide:[-.6,2.3,10.6,1.6,1.4,-2,70],inDoor:[2.5,1.6,5.4,1.2,1.2,-2,60],high:[-3,5.2,9.5,2.5,.6,.5,64],
 hatch:[-.6,1.35,1.3,.85,.8,-3,66],hatchLow:[-1.4,.42,.6,.9,.75,-3,72],fromHatch:[.9,.5,-2.7,-.2,1.2,3.2,80],
 house:[4.6,1.6,8.2,6.6,1.5,2.8,64],path:[-3.2,1.6,5.6,4.6,1.2,7.0,66],pathBack:[6.4,1.5,6.2,-2,1.2,6,66],side:[-3.6,1.55,2.2,2.6,1.0,-1.4,72]};
const bar=(R,x,z,y0,y1,w,col,near=0)=>R.obj.push({k:R.v([x,1.2,z])[2]-near,f:()=>{const a=R.v([x,y0,z]);if(a[2]<.12&&R.v([x,y1,z])[2]<.12)return;const r=[R.r[0]*w/2,R.r[2]*w/2],q=(s,e)=>[[x+r[0]*s,y0,z+r[1]*s],[x+r[0]*e,y0,z+r[1]*e],[x+r[0]*e,y1,z+r[1]*e],[x+r[0]*s,y1,z+r[1]*s]];R.poly(q(-1,1),col);R.poly(q(-1,-.35),tone(col,1.7));R.poly(q(.4,1),tone(col,.55))}});
const beam=(R,a,b,y,w,col,near=.02)=>R.obj.push({k:(R.v([a[0],y,a[1]])[2]+R.v([b[0],y,b[1]])[2])/2-near,f:()=>{R.poly([[a[0],y,a[1]],[b[0],y,b[1]],[b[0],y+w,b[1]],[a[0],y+w,a[1]]],col);R.poly([[a[0],y+w*.75,a[1]],[b[0],y+w*.75,b[1]],[b[0],y+w,b[1]],[a[0],y+w,a[1]]],tone(col,1.6))}});
export const STEEL='#3B3F46';
// the painted sign
export const signArt=(g,w=900,h=620)=>{RR(g,-w/2-26,-h/2-26,w+52,h+52,26,'#4A3324');RR(g,-w/2,-h/2,w,h,14,'#D9C08C');EL(g,-150,20,250,250,'#C56A3A');at(g,-150,10,0,.78,()=>lionHead(g,COAT.sultan,{roar:.62,t:.4,eye:1}));g.font='150px "League Gothic"';g.textAlign='center';g.textBaseline='middle';g.fillStyle='#4A2A1C';g.fillText('SULTAN',255,-60);g.font='58px "League Gothic"';g.fillText('KING OF THE ZOO',255,50);g.save();g.globalAlpha=.16;for(let i=0;i<24;i++)EL(g,(hsh(i,3)-.5)*w*.95,(hsh(i,7)-.5)*h*.92,10+30*hsh(i,2),7+14*hsh(i,5),'#5A3C28');g.restore()};
export const cart=(g,t=0)=>{lit(g,q=>{[-330,330].forEach(x=>{EL(q,x,-130,130,130,'#2A2024');EL(q,x,-130,98,98,'#B9564A');for(let i=0;i<8;i++)LN(q,[[x,-130],[x+cos(i*PI/4)*98,-130+sin(i*PI/4)*98]],12,'#2A2024')});RR(q,-520,-880,1040,640,40,'#EFE3CB');for(let i=0;i<7;i++)RR(q,-520+i*160,-880,80,640,0,'#D9776A');RR(q,-560,-940,1120,90,30,'#C9564A');RR(q,-250,-720,500,260,20,'#FFF6E0')},[-620,-960,1240,980],{a:.45,b:7});g.font='150px "League Gothic"';g.textAlign='center';g.textBaseline='middle';g.fillStyle='#C9564A';g.fillText('ICE CREAM',0,-585);RR(g,-14,-1900,28,980,8,'#6E5040');lit(g,q=>{for(let i=0;i<6;i++){const a=-660+i*220;F(q,[[a,-1690],[a+220,-1690],[a*.12+26,-2060],[a*.12,-2060]],i%2?'#EFE3CB':'#C9564A',false)}},[-680,-2080,1360,410],{a:.4,b:7})};
const tree=(g,s=1,col='#4B6340')=>{lit(g,q=>{F(q,[[-90,0],[-60,-900],[-150,-1500],[150,-1500],[70,-900],[100,0]],'#5A4234');[[0,-2300,720],[-560,-1900,520],[560,-1950,540],[-260,-2700,520],[300,-2750,500]].forEach(([x,y,r],i)=>EL(q,x,y,r,r*.82,tone(col,[1,.86,.9,1.1,1.02][i])))},[-1200,-3300,2400,3320],{a:.5,b:9})};
// meat: k how much is left
export const meatArt=(g,k=1,s=1)=>{g.save();g.scale(s,s);lit(g,q=>[[-190,-60,150],[60,-70,170],[250,-50,120],[-40,-150,140],[130,-150,120]].slice(0,Math.ceil(5*k)).forEach(([x,y,r],i)=>{EL(q,x,y,r,r*.55,['#A33A34','#8E2F2E','#B24A3E'][i%3]);EL(q,x-r*.2,y-r*.12,r*.5,r*.2,'#C97766');EL(q,x+r*.55,y+4,r*.22,r*.17,'#EADFC8')}),[-370,-260,760,280],{a:.45,b:6});g.restore()};
const jacket=(g,t,glowOn)=>{lit(g,q=>{F(q,[[-230,-40],[-240,-300],[-120,-420],[120,-410],[230,-290],[250,60],[90,90],[-120,70]],'#3F6B8A');F(q,[[120,-400],[230,-290],[330,20],[250,120],[180,60]],'#345A75');brush(q,[[0,-400],[-10,-160],[10,70]],14,'#2A485E');RR(q,-170,-130,130,120,18,'#345A75')},[-260,-440,620,580],{a:.45,b:6});if(glowOn){glow(g,-105,-110,240,'#CFEFFFFF',.55+.25*sin(t*6));RR(g,-140,-168,72,60,10,'#E8F8FF')}};
// THE ZOO. m minutes after 6:35 or 'day'; door 0..1; hatch 0..1 open; meat pile 0..1; piece 1 lies on the path; jacket 1, ring (phone lights up); ldoor 0..1; lamp; deep: how far the sun reaches; behind: what stands in the hatch
export const zoo=(c,cam,o={},f)=>{wPlace('zoo',o);const{t=0,m=0,door=0,hatch=0,meat=1,piece=0}=o,L=light(m),day=m=='day',R=new Room(c,Array.isArray(cam)?cam:CZ[cam]),mm=day?0:m,deep=o.deep??(day?3.2:2.2+min(1,mm/24)*3.7),lamp=o.lamp??(!day&&mm>=24);R.amb=o.amb||L.amb;R.sha=[-.5,-.7];
 const P=(a,col,al)=>R.poly(a,col,al),e=R.e,inside=e[2]<3&&abs(e[0])<4;
 R.base.push(()=>{const H=R.at(e[0]+R.f[0]*300,0,e[2]+R.f[2]*300).y,g=c.createLinearGradient(0,min(0,H-900),0,max(60,H));L.sky.forEach((k,i)=>g.addColorStop(i/2,k));c.fillStyle=g;c.fillRect(0,0,1920,804);const an=atan2(R.f[0],R.f[2]);for(let i=0;i<34;i++){let a=(i/34*TAU-an)%TAU;if(a>PI)a-=TAU;if(a<-PI)a+=TAU;if(abs(a)>1.15)continue;const x=960+Math.tan(a)*R.F,r=110+80*hsh(i,4);EL(c,x,H-26-r*.35,r*1.5,r,mixc(L.sky[1],day?'#5E8A5A':'#3A4A4A',.72));EL(c,x+90,H-20,r*1.3,r*.7,mixc(L.sky[1],day?'#4E7A4E':'#33424A',.82))}
  // the ground
  c.fillStyle=day?'#8CA765':'#7F8558';c.fillRect(0,max(0,H),1920,804);
  P([[-30,0,3.0],[30,0,3.0],[30,0,8.3],[-30,0,8.3]],'#C2A683');for(let i=0;i<70;i++){const x=(hsh(i,1)-.5)*26,z=3.4+hsh(i,2)*4.6;P([[x,.002,z],[x+.16,.002,z],[x+.14,.002,z+.07],[x+.02,.002,z+.08]],i%2?'#A98D6C':'#D6BC99',.8)}
  // the cage as a box without a front: ceiling, floor, walls
  const wall='#A59482';if(e[2]>-3){P([[-4,3.4,3],[4,3.4,3],[4,3.4,-3],[-4,3.4,-3]],'#6E6258');P([[-4,0,3],[4,0,3],[4,0,-3],[-4,0,-3]],'#A08C70');
   if(e[0]>-4){P([[-4,0,3],[-4,0,-3],[-4,3.4,-3],[-4,3.4,3]],tone(wall,.84));for(let i=1;i<7;i++)P([[-4,i*.5,3],[-4,i*.5,-3],[-4,i*.5+.02,-3],[-4,i*.5+.02,3]],tone(wall,.72))}
   if(e[0]<4){P([[4,0,3],[4,0,-3],[4,3.4,-3],[4,3.4,3]],tone(wall,.92));for(let i=1;i<7;i++)P([[4,i*.5,3],[4,i*.5,-3],[4,i*.5+.02,-3],[4,i*.5+.02,3]],tone(wall,.78))}
   const q=R.plane([0,0,-3],[1,0,0]);q.rect(-4,0,8,3.4,wall);for(let j=0;j<7;j++){q.rect(-4,j*.5,8,.02,tone(wall,.8));for(let i=0;i<9;i++)q.rect(-4+i+(j%2)*.5,j*.5,.02,.5,tone(wall,.84))}q.rect(-4,0,8,.12,tone(wall,.6));
   // hatch: hole, steel frame, the plate that slides up
   q.rect(.02,0,1.76,1.62,'#2C3036');q.rect(.1,0,1.6,1.5,'#0D0F14');if(hatch>0){q.poly([[.1,0],[1.7,0],[1.45,.34],[.35,.34]],'#6E5C3E');for(let i=0;i<9;i++)q.line(.3+i*.14,.05+.2*hsh(i,2),.42+i*.14,.09+.2*hsh(i,5),.02,'#B99A58');q.rect(.35,.34,1.1,.9,'#1A1B20')}
   const y=1.5*hatch;if(hatch<1){q.rect(.1,y,1.6,1.5-y,'#6B747C');for(let i=0;i<8;i++){const Y=y+i*.19;if(Y<1.46)q.rect(.1,Y,1.6,.03,'#4C545C');if(Y+.05<1.47)q.rect(.1,Y+.05,1.6,.02,'#8C969E')}q.rect(.1,y,1.6,.06,'#E0B23A');for(let i=0;i<8;i++)q.poly([[.1+i*.2,y],[.2+i*.2,y],[.25+i*.2,y+.06],[.15+i*.2,y+.06]],'#23262B')}
   q.rect(-.06,1.5,1.92,.2,'#4A5058');q.rect(.66,1.72,.48,.28,'#D9C08C');q.circ(1.96,1.62,.07,hatch>0||o.red?'#FF5A46':'#5A2A24');
   // sun through the bars: bright strips on the floor and up the wall
   if(!o.nosun){const dx=-.32;for(let i=0;i<27;i++){const x=-4+i*.3+.06,z1=3-min(6,deep);P([[x,.004,3],[x+.2,.004,3],[x+.2+dx*deep,.004,z1],[x+dx*deep,.004,z1]].map(a=>[clamp(a[0],-4,4),a[1],a[2]]),day?'#FFF0C8':mixc('#FFD79A','#F08A5A',clamp(mm/25)),(day?.5:.62)*(mm>25?max(0,1-(mm-25)/3):1))}}
   for(let i=0;i<150;i++){const x=(hsh(i,11)-.5)*7.6,z=-2.8+hsh(i,12)*5,a=hsh(i,13)*PI;P([[x,.006,z],[x+cos(a)*.24,.006,z+sin(a)*.24],[x+cos(a)*.24+.02,.006,z+sin(a)*.24+.02],[x+.02,.006,z+.02]],['#D9B96A','#B8924A','#EBD08A'][i%3],.9)}}});
 // solid things for the guard: walls, bars
 WORLD.grp='cage';R.solid('back wall',[[-4,-3.2],[4,-3.2],[4,-3],[-4,-3]],0,3.4);R.solid('left wall',[[-4.2,-3],[-4,-3],[-4,3],[-4.2,3]],0,3.4);R.solid('right wall',[[4,-3],[4.05,-3],[4.05,2.9],[4,2.9]],0,3.4);R.solid('bars',[[-4,2.97],[1.96,2.97],[1.96,3.03],[-4,3.03]],0,3.4);R.solid('bars',[[3.04,2.97],[4,2.97],[4,3.03],[3.04,3.03]],0,3.4);if(door<.6)R.solid('cage door',[[2,2.97],[3,2.97],[3,3.03],[2,3.03]],0,2.3);WORLD.grp=null;
 // bars. The door is a frame that swings inwards round its left edge
 for(let x=-3.9;x<4;x+=.2)if(x<1.95||x>3.05)bar(R,x,3,0,3.4,.045,STEEL);else bar(R,x,3,2.32,3.4,.045,STEEL);
 [.1,2.3].forEach(y=>{beam(R,[-4,3],[1.95,3],y,.07,STEEL);beam(R,[3.05,3],[4,3],y,.07,STEEL)});beam(R,[1.95,3],[3.05,3],2.3,.08,STEEL);
 [1.97,3.03].forEach(x=>bar(R,x,3,0,2.35,.09,'#2C3036',.01));
 {const a=-door*1.45,C=cos(a),S=sin(a),q=u=>[2.02+u*C,3+u*S];for(let u=.02;u<1;u+=.19){const p=q(u);bar(R,p[0],p[1],.06,2.26,.045,'#4A4F58',.015)}[.06,1.05,2.2].forEach(y=>beam(R,q(0),q(.98),y,.075,'#4A4F58',.03));const k=q(.88);R.obj.push({k:R.v([k[0],1.1,k[1]])[2]-.05,f:()=>{const n=[R.r[0]*.1,R.r[2]*.1];P([[k[0]-n[0],1.0,k[1]-n[1]],[k[0]+n[0],1.0,k[1]+n[1]],[k[0]+n[0],1.26,k[1]+n[1]],[k[0]-n[0],1.26,k[1]-n[1]]],'#C9A24A');const s=[n[0]*.22,n[1]*.22];P([[k[0]-s[0],1.08,k[1]-s[1]],[k[0]+s[0],1.08,k[1]+s[1]],[k[0]+s[0],1.18,k[1]+s[1]],[k[0]-s[0],1.18,k[1]-s[1]]],'#1A1614')}})}
 if(e[2]>3.05){R.obj.push({k:R.v([0,3.5,3.1])[2]-.1,f:()=>{P([[-4.2,3.34,3.1],[4.05,3.34,3.1],[4.05,3.86,3.1],[-4.2,3.86,3.1]],'#5E5248');P([[-4.2,3.78,3.1],[4.05,3.78,3.1],[4.05,3.86,3.1],[-4.2,3.86,3.1]],'#7E6E60')}});R.card(-3.05,1.15,3.16,g=>at(g,0,0,0,.92,()=>signArt(g)),{near:.1})}
 // the lion house, brick, wall to wall
 if(!inside)R.box(7.05,0,0,6,3.9,6,'#A2604A',{id:'lion house',sh:0,near:1.2,front:q=>{for(let j=0;j<15;j++){q.rect(-3,j*.26,6,.018,'#7E4838');for(let i=0;i<11;i++)q.rect(-3+i*.56+(j%2)*.28,j*.26,.016,.26,'#7E4838')}q.rect(-3,3.6,6,.3,'#6E4234');
  const u=o.ldoor||0;q.rect(-1.66,0,1.32,2.36,'#3A3F46');q.rect(-1.56,0,1.12,2.26,u?'#0E1014':'#5C666E');if(u<1){const w=1.12*(1-u*.85);q.rect(-1.56,0,w,2.26,'#5C666E');[.3,1.0,1.7].forEach(y=>q.rect(-1.56,y,w,.05,'#7E8890'));if(w>.5)q.rect(-1.56+w-.22,1.02,.13,.24,'#C9A24A')}
  q.rect(.62,1.28,1.0,.72,'#3A2A24');q.rect(.7,1.36,.84,.56,'#2C3438');q.rect(.7,1.36,.84,.16,'#8A6E40');q.poly([[.74,1.4],[1.0,1.9],[1.12,1.9],[.86,1.4]],'#FFFFFF',.12);q.rect(-1.9,2.62,1.8,.42,'#D9C08C');[...'LIONS'].forEach((k,i)=>0);q.rect(-1.7,2.8,1.4,.06,'#4A2A1C')},top:0});
 // path: bench with your jacket, cart, hedge, tree, lamp
 R.one('bench',()=>{[-.7,.7].forEach(x=>R.box(-1.3+x,0,6.6,.08,.44,.4,'#3A3F46',{sh:0}));R.shadow(-1.3,6.6,1.7,.5,.5);R.box(-1.3,.44,6.6,1.7,.06,.46,'#8A6242',{sh:0});R.box(-1.3,.62,6.82,1.7,.34,.05,'#8A6242',{sh:0,hang:1})});if(o.jacket!==0)R.card(-.95,.52,6.6,g=>at(g,0,0,0,.9,()=>{g.translate(0,-10);jacket(g,t,o.ring)}),{near:.35});
 R.solid('ice cream cart',[[2.7,7.1],[3.9,7.1],[3.9,7.7],[2.7,7.7]],0,1.9);R.shadow(3.3,7.4,1.2,.6,.9);R.card(3.3,0,7.4,g=>cart(g,t));
 R.one('hedge',()=>[-10,-6,-2,2,6,10,14].forEach((x,i)=>R.box(x,0,9.6,4,1.25,.9,day?'#5F8A4C':'#56714A',{sh:0,id:'hedge'})));R.obj.push({k:R.v([0,1.2,9.1])[2]-.2,f:()=>{for(let i=0;i<90;i++){const x=-12+i*.3,p=R.at(x,1.22+.05*hsh(i,2),9.15);if(p.z>.3&&p.x>-100&&p.x<2020)EL(c,p.x,p.y,p.m*.22,p.m*.13,i%2?(day?'#6B9956':'#5F7C52'):(day?'#577F45':'#4C6644'))}}});
 [[-5.4,10.6,1],[6.6,11.2,1.15],[1.6,12.4,1.3]].forEach(([x,z,s],i)=>R.card(x,0,z,g=>at(g,0,0,0,s,()=>tree(g,1,day?'#5E8A4E':'#53693F'))));
 R.cyl(.9,0,8.6,.06,.05,3.0,'#33383F',{id:'lamp post'});R.card(.9,3.0,8.6,g=>{if(lamp)glow(g,0,-60,900,'#FFE2A0FF',.5);RR(g,-110,-190,220,200,40,lamp?'#FFEFC4':'#8A8578');RR(g,-140,-220,280,50,16,'#33383F')});if(lamp){R.light(.9,2.4,8.2,7,'#FFD79A',.55);R.light(1.5,1.3,5.2,5.5,'#FFCF96',.32)}
 if(meat)R.card(.95,0,-1.9,g=>meatArt(g,meat,1),{sh:'soft'});if(piece)R.card(1.9,0,6.4,g=>meatArt(g,.4,.62),{sh:'soft'});
 if(!day&&mm<27)R.light(-1.5,1.2,5.5,8,'#FFB070',.28*(1-mm/30));if(!day)R.light(0,1.6,.4,5.6,'#FFC890',mm>24?.3:.2);if(o.extra)o.extra(R);
 if(f){WORLD.part='scene';f(R);WORLD.part='place'}R.draw({vig:o.vig??.3});return R};
// an animal in the room: a lion never moves by itself
export const put=(R,who,x,z,o={},q={})=>{R.shadow(x,z,o.pose=='stand'?.6:1.5,.6,.5,0,1);R.card(x,q.y||0,z,g=>lion(g,who,o),{near:q.near||0})};
export const sultan=(R,o={},x=-2.1,z=-1.5)=>put(R,'sultan',x,z,{pose:'sleep',eye:0,...o});
