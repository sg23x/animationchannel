// the moment of the thumbnail (owner's picture, 28 December 2026): his scythe breaks on your cereal spoon. Lines 1007a and 1007b, runs last, so it wins over a.js and c.js
import*as K from'./kit.js';
const{shot,you,gramps,him,said,moods,arms,kitchen,put,ink,line,text,sp,poly,rr,ov,tube,INK,shine,toHand}=K;
const BS=1.32,G=[1428,540],TI=S=>said(S,'grandpa')-.06,F0=.82,F1=-.25,PC=[-404*BS,-186*BS],YX=612,YY=880,YS=1.42,HX=1548,HY=985,HS=1.3;
const at=(f,p)=>[G[0]+p[0]*cos(f)-p[1]*sin(f),G[1]+p[0]*sin(f)+p[1]*cos(f)],SP=at(F1,PC),HD=[SP[0]+4,SP[1]+116];
const watch=(c,l,s=1)=>put(c,0,0,0,s,c=>{ink(c,rr(-7,-46,14,18,3),'#C9D3E3',{lw:5,sh:0});ink(c,ov(0,0,31,31),'#FFD36B',{lw:6});ink(c,ov(0,0,22,22),'#fff',{lw:3.5,sh:0});const a=l*5;line(c,[[0,0],[sin(a)*16,-cos(a)*16]],4.5,'#E8463A',0)});
const spoon=c=>{tube(c,[[0,46],[0,-52]],9,'#DCE6F2',{lw:5});ink(c,ov(0,-78,20,32),'#E9F0F8',{lw:6,hi:.3});c.fillStyle='rgba(120,140,170,.35)';c.fill(ov(3,-76,11,21))};
// the big scythe, 0,0 = his grip. k: how far it is cracked
const big=(c,k)=>{tube(c,[[14,250],[6,60],[0,-140],[0,-322]],27,'#A56A3A',{lw:8});const B=sp([[26,-300],[30,-356],[-40,-404],[-170,-408],[-300,-350],[-392,-238],[-420,-150],[-352,-232],[-262,-292],[-150,-318],[-40,-318]]);ink(c,B,'#DCE5F1',{lw:10,d:18,sh:.2,hi:.25});ink(c,rr(-26,-366,58,78,8),'#8E9BB2',{lw:8});
 if(k>0){c.save();c.clip(B);for(const p of[[[-336,-262],[-300,-300],[-262,-296],[-226,-340],[-180,-332]],[[-300,-300],[-306,-342],[-280,-372]],[[-226,-340],[-214,-384],[-184,-404]],[[-262,-296],[-236,-286],[-214,-262]],[[-180,-332],[-140,-366],[-96,-352],[-60,-384]]]){const n=max(2,Math.ceil(p.length*k));line(c,p.slice(0,n),13,INK,0);line(c,p.slice(0,n),6,'#FFD84A',0)}c.restore()}};
const star=(c,r,n,col,lw=9)=>{const p=[];for(let i=0;i<n*2;i++){const a=i/n*Math.PI,q=i&1?r*.42:r*(1+.24*sin(i*2.7));p.push([cos(a)*q,sin(a)*q])}ink(c,poly(p),col,{lw,sh:0})};
const RC=['#F4574F','#FFC531','#4FB3F2','#7ED08C','#B07BE8','#FF8A3B'];
const ring=(c,s,col)=>{c.lineWidth=17*s;c.strokeStyle=INK;c.stroke(ov(0,0,15*s,13*s));c.lineWidth=9*s;c.strokeStyle=col;c.stroke(ov(0,0,15*s,13*s))};
// l: seconds, t: second of the blow
const SCENE=(S,l,t,o={})=>{kitchen(S,{table:1,tx0:330,tx1:930});const q=l-t,hit=q>=0,w=ss(P(l,t-.17,t)),f=hit?F1+.035*sin(q*52)*Math.exp(-q*5)+.006*sin(l*41):lerp(F0+.1*ss(P(l,.1,.6)),F1,w*w);
 gramps(S,300,862,0,{t:.3,armsFront:[1],...o.g,held:[{h:'l',front:1,f:c=>{c.translate(-4,-30);watch(c,l,1.2)}}]});
 K.chair(S,'chairY',YX,872,{h:150});const up=ss(P(l,t-.36,t-.05)),e0=[YX+96,650],bx=lerp(e0[0],HD[0],up),by=lerp(e0[1]-10*abs(sin(l*5))*(1-up),HD[1],up)-34*sin(up*Math.PI)+(hit?2*sin(l*47)*Math.exp(-q*3):0),sq=(x,y)=>toHand(S,'you',YX,YY,x,y,{s:YS});
 you(S,YX,YY,9,{pose:'sit',seat:150,s:YS,t:.12,arm:1.5,noBlink:hit&&q<.5?1:0,mood:'bored',look:[-.25,.85],talk:hit?0:.16+.12*sin(l*13),tilt:hit?-.07*Math.exp(-q*2.4):0,r:[...sq(bx,by),-1.45,'fist'],l_:'front'});
 S.prop('spoon',bx-2,YY+1,YY+1-by,c=>{c.rotate(lerp(.5,.02,up));spoon(c)},{mv:'held',by:'you'});
 S.prop('bowl',YX+6,935,176,c=>{ink(c,sp([[-96,-66],[96,-66],[74,-14],[44,0],[-44,0],[-74,-14]]),'#fff',{lw:8,d:12});line(c,[[-80,-34],[0,-26],[80,-34]],8,'#4FA3E8');ink(c,ov(0,-68,96,20),'#FFFDF4',{lw:8,sh:0});for(let i=0;i<9;i++)put(c,-66+i*16.5,-70+(i%3)*5-3,0,.62,c=>ring(c,1,RC[i%6]))},{on:'table'});
 him(S,HX,HY,{s:HS,t:-.16,mood:hit?'shock':'angry',look:hit?[-1,.35]:[-.9,.2],sweat:hit&&q>.15?1:0,tilt:hit?-.05:.04,l_:[...toHand(S,'reaper',HX,HY,G[0],G[1],{s:HS}),-.6,'fist'],r:[...toHand(S,'reaper',HX,HY,...at(f,[8,118]),{s:HS}),-.6,'fist']});
 S.prop('scythe',G[0],HY+1,HY+1-G[1],c=>{c.rotate(f);c.scale(BS,BS);big(c,hit?outc(P(q,0,.3)):0)},{mv:'held',by:'reaper'});
 for(const[a,b]of[[0,0],[8,118]]){const h=at(f,[a,b]);S.item(HY+1.5,c=>{c.translate(h[0],h[1]);c.rotate(f);for(let i=0;i<4;i++)ink(c,rr(-27,-29+i*15,52,15,7),'#F6F1E4',{lw:5,sh:.1})})}
 if(!hit&&w>.04)S.over(c=>{c.globalAlpha=.75*sin(w*Math.PI);for(let i=0;i<3;i++){c.strokeStyle='#fff';c.lineWidth=14-i*3;c.lineCap='round';const r=520-i*52;c.beginPath();c.arc(G[0],G[1],r,-Math.PI/2+f-.62,-Math.PI/2+f-.2+.5);c.stroke()}c.globalAlpha=1});
 if(hit)S.over(c=>{const u=back(P(q,0,.14)),z=1+.05*sin(l*23);c.save();c.translate(SP[0],SP[1]);c.globalAlpha=.55*(1-P(q,.1,.6));c.strokeStyle='#fff';c.lineWidth=22;c.stroke(ov(0,0,60+520*outc(P(q,0,.6)),(60+520*outc(P(q,0,.6)))*.8));c.globalAlpha=1;c.rotate(l*.35);star(c,104*u*z*(1-.35*P(q,.3,1.2)),11,'#FFD93B');star(c,58*u*z*(1-.35*P(q,.3,1.2)),9,'#FFFFFF',0);c.restore();
  put(c,bx-2,by,.02,1,spoon);
  for(let i=0;i<7;i++){const a=-2.5+i*.36+hsh(i)*.2,v=520+hsh(i,3)*380,x=SP[0]+cos(a)*v*q*.62,y=SP[1]+sin(a)*v*q*.62+900*q*q;if(y<1100)put(c,x,y,i+q*9,1,c=>ink(c,poly([[-17,-9],[13,-17],[19,11],[-5,17]]),'#DCE5F1',{lw:6}))}
  for(let i=0;i<9;i++){const x=YX+6+(i-4)*20+(i-4)*92*q,v=620+hsh(i,7)*420,y=690-v*q+980*q*q;if(q>0&&y<700)put(c,x,y,i+q*7,1,c=>i%3==2?ink(c,sp([[0,-17],[10,6],[0,15],[-10,6]]),'#FFFDF4',{lw:5,sh:0}):ring(c,1.05,RC[i%6]))}});
 return{q,hit}};
shot('1007a',(S,l,d)=>{const t=TI(S),{q}=SCENE(S,l,t,{g:{mood:moods(l,[0,'focus'],[t+.25,'proud']),look:[.95,.1],nod:0,l_:[-84,-214,-1.2,'fist'],r:'down'}});
 if(q>.12)S.over(c=>put(c,1030,150,-.07,back(P(q,.12,.3))*(1+.02*sin(l*19)),c=>text(c,'HOW?!',0,0,190,'#FFE03A',{f:'Lucky',edge:44})));
 S.shake(t,30,9);S.cam([985,470,1.12],[985,436,1.25])});
shot('1007b',(S,l,d)=>{SCENE(S,l+1.75,0,{g:{mood:'smirk',look:l<.28?[.9,.1]:[0,.1],l_:[-84,-214,-1.2,'fist'],r:arms(l,[0,'down'],[.2,'shush',.24])}});S.cam([395,500,1.72],[330,478,2.15])});
