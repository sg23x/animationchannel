// the bronze beast that holds a door ring in its mouth. 0,0 = middle of the face, about 200 wide, 270 high with the ring
import*as K from'/library/flat/index.js';const{F,EL,RR,LN,brush,tone,lit}=K;
export const beast=(c,x,y,s=1,ang=0)=>at(c,x,y,0,s,()=>{const B0='#A8763A',B1='#6A4420',HI='#E9C079',M=(p,m)=>p.map(q=>[q[0]*m,q[1]]);
 const S=[[0,-92],[34,-104],[70,-132],[104,-118],[98,-84],[80,-66],[96,-34],[88,10],[62,44],[52,78],[0,92],[-52,78],[-62,44],[-88,10],[-96,-34],[-80,-66],[-98,-84],[-104,-118],[-70,-132],[-34,-104]];
 F(c,S.map(q=>[q[0]+6,q[1]+9]),'rgba(20,8,4,.5)');
 lit(c,g=>{F(g,S,B0);for(const m of[-1,1]){// horns, brow, eye, cheek
   brush(g,M([[60,-78],[88,-96],[82,-116],[66,-108]],m),11,B1);brush(g,M([[10,-34],[34,-60],[72,-52],[90,-30]],m),17,B1);brush(g,M([[12,-42],[36,-68],[72,-60]],m),8,HI);
   F(g,M([[16,-22],[42,-40],[72,-22],[44,-4]],m),'#2E1A0C',false);EL(g,m*44,-22,9,15,HI);EL(g,m*44,-22,4,14,'#1A0C06');
   brush(g,M([[58,10],[80,-4],[74,-18]],m),8,B1);brush(g,M([[52,34],[74,24],[84,8]],m),7,B1)}
  F(g,[[-14,-30],[14,-30],[20,6],[34,20],[24,36],[-24,36],[-34,20],[-20,6]],tone(B0,1.22));brush(g,[[-6,-26],[-8,4]],6,HI);EL(g,-13,24,6,4,'#2E1A0C');EL(g,13,24,6,4,'#2E1A0C');
  F(g,[[-52,42],[0,50],[52,42],[46,74],[0,84],[-46,74]],'#24120A',false);for(const m of[-1,1]){F(g,M([[42,44],[28,47],[34,72]],m),'#F0DDB0',false);F(g,M([[20,48],[9,49],[14,62]],m),'#E0C89A',false)}},[-110,-140,220,240],{a:.4,b:6,l:.4});
 // the ring hangs from the mouth
 at(c,0,62,ang,1,()=>{c.lineCap='butt';for(const[w,col,o]of[[22,'rgba(20,8,4,.45)',8],[20,'#8A5A24',0],[11,'#D9A24A',-2],[4,'#FBE2A4',-5]]){c.lineWidth=w;c.strokeStyle=col;c.beginPath();c.arc(o>0?4:0,62+(o>0?8:0),52+(o<0?o:0),0,TAU);c.stroke()}});
 F(c,[[-26,46],[26,46],[20,64],[0,70],[-20,64]],tone(B0,.95),false);for(const m of[-1,1])F(c,[[m*22,46],[m*10,48],[m*15,70]],'#F0DDB0',false)});
