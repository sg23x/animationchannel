// Daniel, drawn and animated by code. The head is a real turning shape: every point has a depth, so turn and nod are true rotations.
const {sin,cos,PI,abs,min,max,sqrt,floor}=Math,cl=(x,a=0,b=1)=>min(b,max(a,x)),lp=(a,b,k)=>a+(b-a)*k,sm=x=>(x=cl(x),x*x*(3-2*x)),hs=(i,j=0)=>{const s=sin(i*127.1+j*311.7)*43758.5453;return s-floor(s)};
export{sin,cos,PI,abs,min,max,cl,lp,sm,hs};
const tab=(T,y)=>{let i=0;while(i<T.length-2&&y>T[i+1][0])i++;const[a,p]=T[i],[b,q]=T[i+1];return lp(p,q,sm((y-a)/(b-a))*.35+cl((y-a)/(b-a))*.65)};
const Wd=[[-268,0],[-255,62],[-225,108],[-170,142],[-90,158],[-20,154],[40,150],[95,143],[145,130],[185,108],[215,82],[238,54],[250,0]],Df=[[-268,0],[-255,70],[-225,118],[-170,150],[-90,158],[-20,146],[40,142],[95,126],[145,100],[185,74],[215,52],[238,32],[250,0]],Db=[[-268,0],[-255,80],[-225,140],[-170,186],[-90,204],[-20,196],[40,160],[95,110],[145,84],[185,66],[215,46],[238,28],[250,0]],Zc=[[-268,0],[60,0],[100,10],[145,28],[185,50],[215,68],[250,84]];
// smooth line through points
export const cur=(P,close)=>{const p=new Path2D(),n=P.length,g=i=>close?P[(i+n)%n]:P[cl(i,0,n-1)];p.moveTo(...P[0]);for(let i=0;i<(close?n:n-1);i++){const a=g(i-1),b=g(i),c=g(i+1),d=g(i+2);p.bezierCurveTo(b[0]+(c[0]-a[0])/6,b[1]+(c[1]-a[1])/6,c[0]-(d[0]-b[0])/6,c[1]-(d[1]-b[1])/6,c[0],c[1])}if(close)p.closePath();return p};
export const poly=P=>{const p=new Path2D();P.forEach((q,i)=>i?p.lineTo(...q):p.moveTo(...q));p.closePath();return p};
const smp=(P,k=8)=>{const o=[],n=P.length;for(let i=0;i<n-1;i++)for(let j=0;j<k;j++){const t=j/k,a=P[max(0,i-1)],b=P[i],c=P[i+1],d=P[min(n-1,i+2)],f=q=>.5*(2*b[q]+(c[q]-a[q])*t+(2*a[q]-5*b[q]+4*c[q]-d[q])*t*t+(3*b[q]-a[q]-3*c[q]+d[q])*t*t*t);o.push([f(0),f(1)])}o.push(P[n-1]);return o};
// an ink line: thin at the ends, thick in the middle (a,b = how thick the ends stay)
export const ink=(c,P,w,col='#17101A',a=.1,b=.1)=>{const q=smp(P),n=q.length,L=[],R=[];for(let i=0;i<n;i++){const u=i/(n-1),p=q[max(0,i-1)],r=q[min(n-1,i+1)],dx=r[0]-p[0],dy=r[1]-p[1],l=Math.hypot(dx,dy)||1,k=w/2*lp(u<.5?a:b,1,sin(u*PI)**.7);L.push([q[i][0]-dy/l*k,q[i][1]+dx/l*k]);R.unshift([q[i][0]+dy/l*k,q[i][1]-dx/l*k])}c.fillStyle=col;c.fill(poly([...L,...R]))};
export const fil=(c,p,col)=>{c.fillStyle=col;c.fill(p)};export const clip=(c,p,f)=>{c.save();c.clip(p);f();c.restore()};
const INK='#17101A';
export function head(c,o){const{turn=0,nod=0,lx=0,ly=0,lid=0,sad=.8,frown=.5,open=0,wide=0,t=0,wind=1,wet=.5}=o,ca=cos(turn),sa=sin(turn),cb=cos(nod),sb=sin(nod);
 const dep=(x,y)=>{const W=max(20,tab(Wd,cl(y,-250,236))),D=tab(Df,cl(y,-250,236));return tab(Zc,y)+D*sqrt(max(0,1-min(1,(x/W)**2)))};
 const P=(x,y,dz=0)=>{const z=dep(x,y)+dz;return[x*ca+z*sa,y*cb-(z-70)*sb]},Q=a=>a.map(p=>P(...p)),raw=(x,y,z)=>[x*ca+z*sa,y*cb-(z-70)*sb];
 const jaw=open*20;                                      // the jaw really goes down
 const rows=[-268,-255,-225,-170,-90,-20,40,95,145,185,215,238,250],J=y=>y>110?jaw*cl((y-110)/70):0;
 const edge=s=>rows.map(y=>{const W=tab(Wd,y),D=tab(s*turn>=0?Df:Db,y),zc=tab(Zc,y);return[zc*sa+s*sqrt((W*ca)**2+(D*sa)**2),(y+J(y))*cb-(zc+(y>140?40:0)-70)*sb]});
 const L=edge(-1),R=edge(1),face=[...L.slice(2,-1),R[12],...R.slice(2,-1).reverse()],FP=cur(face,true);
 // ears
 const ear=s=>{const e=(x,y,z)=>raw(s*x,y,z),far=s*sa>.12;if(far)return;const O=[e(150,-34,-6),e(172,-52,-26),e(188,-36,-40),e(184,2,-36),e(172,40,-24),e(156,58,-8),e(148,40,0)];fil(c,cur(O,true),s<0?'#E2A07A':'#7C4A44');ink(c,O.slice(0,6),6);ink(c,[e(160,-28,-10),e(174,-30,-26),e(172,2,-24),e(162,26,-12)],4,'#5A2E30');};ear(-1);ear(1);
 fil(c,FP,'#D79A77');
 clip(c,FP,()=>{
  // two hard shadows: sun low on the left
  const T1=Q([[52,-262],[70,-190],[92,-120],[66,-66],[40,-34],[26,-8,20],[24,40,40],[40,84,30],[62,104],[58,128],[74,150+jaw*.5],[52,182+jaw],[36,214+jaw],[24,250+jaw]]),out=[[420,300],[420,-320]];
  fil(c,poly([...smp(T1),...out]),'#A3654F');
  fil(c,poly([...smp(Q([[112,-262],[128,-160],[142,-90],[118,-40],[132,20],[112,72],[104,130+jaw*.5],[88,180+jaw],[60,225+jaw],[50,252+jaw]])),...out]),'#7A4540');
  // left cheek hollow, sockets, under the lip
  fil(c,cur(Q([[-128,44],[-104,66],[-88,104],[-92,150+jaw*.6],[-116,176+jaw],[-160,150],[-170,60]]),true),'#C08162');
  fil(c,cur(Q([[-112,-32],[-70,-40],[-34,-28],[-26,-2],[-36,18],[-76,24],[-110,8]]),true),'#B87A60');fil(c,cur(Q([[116,-32],[72,-42],[34,-28],[24,0],[36,20],[78,26],[114,8]]),true),'#87504A');
  fil(c,cur(Q([[-26,178+jaw],[0,172+jaw],[28,178+jaw],[16,190+jaw],[-14,190+jaw]]),true),'#97594A');
  // shadow of the hair on the forehead
  fil(c,poly([[-300,-320],[300,-320],...Q([[130,-120],[96,-138],[60,-128],[30,-146],[-8,-132],[-44,-148],[-84,-126],[-120,-138],[-150,-100]])]),'#A3654F');
  // stubble: a flat tone and short strokes
  const B=cur(Q([[-134,70],[-116,120],[-84,140],[-60,126],[-34,122],[0,117],[34,122],[60,126],[84,140],[116,120],[134,70],[124,170+jaw],[84,226+jaw],[0,262+jaw],[-84,226+jaw],[-124,170+jaw]]),true);
  clip(c,B,()=>{c.fillStyle='rgba(58,38,44,.16)';c.fillRect(-400,-400,900,900);c.strokeStyle='rgba(34,20,26,.42)';c.lineWidth=1.8;c.lineCap='round';c.beginPath();for(let i=0;i<430;i++){const x=(hs(i,1)-.5)*256,y=lp(104,248,hs(i,2));if(abs(x)<52&&y>136&&y<172)continue;const p=P(x,y+(y>150?jaw:0));c.moveTo(p[0],p[1]);c.lineTo(p[0]+x*.018,p[1]+6+3*hs(i,3))}c.stroke()});
  // warm edge of the sun
  const e=smp(L.slice(3,-1)),k=e.map(([x,y],i)=>[x+15+9*sin(i*.55)+(i%5==2?7:0),y]);fil(c,poly([...e.map(([x,y])=>[x-20,y]),...k.reverse()]),'#FFC583');
 });
 // outline
 ink(c,L.slice(3),8,INK,.5,.7);ink(c,[...R.slice(3)],10,INK,.5,.7);
 // nose
 const N=[[13,-26,26],[17,8,42],[20,44,52],[26,76,52]];fil(c,cur(Q([[8,-24,26],[10,20,50],[8,64,68],[22,92,56],[38,98,26],[32,70,30],[18,20,30]]),true),'#8E5347');fil(c,cur(Q([[-7,0,38],[4,10,50],[4,62,66],[-6,72,64],[-9,40,52]]),true),'#F2C197');
 ink(c,Q(N),5,'#4A2428',.1,.6);ink(c,Q([[26,76,52],[40,88,22],[36,104,16],[22,102,34]]),6);ink(c,Q([[-28,84,24],[-37,94,14],[-30,106,16],[-20,103,30]]),5);ink(c,Q([[-22,104,28],[-8,108,44],[2,112,50],[12,108,44],[24,104,30]]),6);fil(c,cur(Q([[-24,104,24],[-14,99,34],[-9,106,40]]),true),INK);fil(c,cur(Q([[26,104,24],[16,99,34],[11,106,40]]),true),INK);
 // eyes
 for(const s of[-1,1]){const y0=s*-1,op=1-lid,U=[[s*37,8],[s*50,lp(13,-9,op)-3*op],[s*70,lp(17,-17,op)],[s*92,lp(13,-12,op)],[s*109,2]],D=[[s*109,2],[s*92,14],[s*70,18],[s*50,15],[s*37,8]],E=cur([...Q(U),...Q(D).slice(1,-1)],true);
  if(op>.04){fil(c,E,s<0?'#E9DDCF':'#B9A8A2');clip(c,E,()=>{const[ix,iy]=P(s*71+lx*17,-1+ly*8,3),rx=15.5*max(.55,cos(turn+s*.25));c.fillStyle='#27343D';c.beginPath();c.ellipse(ix,iy,rx+1.5,17,0,0,7);c.fill();c.fillStyle=s<0?'#7FA0A8':'#5B7680';c.beginPath();c.ellipse(ix,iy+2,rx-2.5,13.5,0,0,7);c.fill();c.fillStyle='#0E0C12';c.beginPath();c.ellipse(ix,iy,rx*.42,7,0,0,7);c.fill();
    const u=Q(U);fil(c,poly([...smp(u),...smp(u).reverse().map(([x,y])=>[x,y+9])]),'rgba(40,20,30,.55)');c.fillStyle='#FFF';c.beginPath();c.ellipse(ix-5,iy-6,3.6,4.4,0,0,7);c.fill();c.fillStyle=`rgba(255,240,225,${.75*wet})`;const d=Q(D);c.fill(poly([...smp(d),...smp(d).reverse().map(([x,y])=>[x,y-4])]))})}
  else fil(c,E,s<0?'#C48A6C':'#8A5148');
  ink(c,Q(U),lp(7,9,op),INK,.35,.7);ink(c,Q(D),2.6,'#5E3034',.2,.2);for(let i=0;i<4;i++){const p=P(...U[3].slice(0,2)),q=s*(4+i*5);ink(c,[[p[0]+q*.8,p[1]+i*2.4],[p[0]+q+s*7,p[1]-3+i*3+lid*8]],3,INK,.8,.05)}
  ink(c,Q([[s*36,lp(4,-6,op)],[s*52,lp(-2,-22,op)],[s*74,lp(-3,-29,op)],[s*98,lp(-2,-22,op)]]),3.4,'#5E3034');ink(c,Q([[s*42,27],[s*62,33],[s*88,28]]),3.4,s<0?'#9C5F4C':'#5A3034');
  // brow: the inner end goes up when he is sad
  const br=Q([[s*20,-44-20*sad+10*frown],[s*42,-50-13*sad+5*frown],[s*74,-47-3*sad],[s*104,-36+4*sad],[s*126,-20+7*sad]]);ink(c,br,21,'#20141A',.5,.02);for(let i=0;i<9;i++){const p=smp(br,3)[i];p&&ink(c,[[p[0],p[1]+7],[p[0]+s*8,p[1]-12]],3,'#20141A',.6,.05)}}
 ink(c,Q([[-12,-70],[-17,-52],[-12,-34]]),4*(.5+frown*.6),'#6B3836');ink(c,Q([[13,-72],[18,-52],[12,-34]]),5*(.5+frown*.6),'#4A2428');for(const[y,w]of[[-104,62],[-88,46]])ink(c,Q([[-w,y+3],[-w*.45,y-7*sad],[0,y+1],[w*.45,y-7*sad],[w,y+3]]),3.4*sad,'#8C503F');
 // folds beside the nose
 ink(c,Q([[-44,96],[-62,116],[-70,144+jaw*.4]]),4.5,'#84493F');ink(c,Q([[44,96],[62,116],[70,144+jaw*.4]]),5,'#4A2428');
 // mouth
 const mw=45+wide*9,my=146,dn=22*open,up=5*open,TL=[[-mw,my+2+2*sad],[-24,my-9-up],[-7,my-13-up],[0,my-10-up],[7,my-13-up],[24,my-9-up],[mw,my+2+2*sad]],MU=[[mw,my+2+2*sad],[22,my+1-up*.6],[0,my+2-up*.6],[-22,my+1-up*.6],[-mw,my+2+2*sad]],ML=[[-mw,my+2+2*sad],[-24,my+4+dn],[0,my+6+dn],[24,my+4+dn],[mw,my+2+2*sad]],BL=[[mw,my+3+2*sad],[26,my+17+dn],[0,my+21+dn],[-26,my+17+dn],[-mw,my+3+2*sad]];
 fil(c,cur([...Q(TL),...Q(MU).slice(1,-1)],true),'#A75B51');const hole=cur([...Q(ML),...Q(MU).slice(1,-1)],true);fil(c,hole,'#2A0E16');clip(c,hole,()=>{const p=Q([[-34,my-4-up],[34,my-4-up],[34,my+8-up*.4],[-34,my+8-up*.4]]);fil(c,poly(p),'#E8DBCB');if(open>.3)fil(c,cur(Q([[-22,my+8+dn],[0,my+1+dn],[22,my+8+dn],[0,my+20+dn]]),true),'#9A4549')});
 fil(c,cur([...Q(ML),...Q(BL).slice(1,-1)],true),'#C07A66');fil(c,cur(Q([[-20,my+11+dn],[-4,my+9+dn],[2,my+13+dn],[-12,my+16+dn]]),true),'#E8A88A');ink(c,Q(MU),lp(6,4,open),INK,.3,.3);if(open>.08)ink(c,Q(ML),3.4,INK);ink(c,Q([[-22,my+25+dn],[0,my+28+dn],[22,my+25+dn]]),3.6,'#6B3836');
 // scratch, a tear that stays
 ink(c,Q([[92,34],[84,54],[74,72]]),7,'#A8201F',.05,.05);ink(c,Q([[102,44],[90,60],[84,76]]),4,'#C23A2E',.05,.05);
 // hair: a cap and locks that hang in the wind
 const cap=[...L.slice(0,5).map(([x,y])=>[x*1.07-5,y*1.05-10]).reverse(),...R.slice(1,5).map(([x,y])=>[x*1.07+5,y*1.05-10])],line=Q([[150,-62],[134,-104],[104,-150],[62,-166],[14,-160],[-36,-168],[-84,-152],[-122,-116],[-148,-60]]);fil(c,cur([...cap,...line],true),'#2A1A18');
 const gust=x=>wind*(sin(t*2.1+x*.02)+.55*sin(t*4.3+x*.035+1));
 const K=[];for(let i=0;i<13;i++){const u=i/12,x=lp(-150,150,u);K.push([x*.94,-190-46*sin(u*PI),-20,x*1.1+(x<0?-8:8),-120+40*abs(u-.5)*2,46,0])}for(let i=0;i<15;i++){const u=i/14,x=lp(-128,132,u);K.push([x*.72,-236+18*abs(u-.5),0,x*.95-34+hs(i,5)*36,-112-34*sin(u*PI)+hs(i,6)*34,34,1])}for(let i=2;i<9;i++){const u=i/8,x=lp(-120,120,u);K.push([x*.75-30,-244+14*abs(u-.5)*2,-20,x*1.12+34+(hs(i,7)-.5)*30,-282+40*abs(u-.5)*2-hs(i,8)*10,46,2])}
 K.sort((a,b)=>(a[6]==2?-1:a[6])-(b[6]==2?-1:b[6]));
 K.forEach(([x,y,z,X,Y,w,k],i)=>{const a=k==2?raw(x,y+14,z):P(x,y,8),b=k==2?raw(X,Y,z):P(cl(X,-150,150),Y,20);if(k<2&&abs(X)>150)b[0]+=(X-Math.sign(X)*150)*ca;const g=gust(X+i*40)*(k==2?6:13);b[0]+=g+7*wind;b[1]+=g*.3;const m=[lp(a[0],b[0],.5)+(hs(i,9)-.5)*26-8+g*.35,lp(a[1],b[1],.45)-14];const lit=b[0]<-30&&k?1:0,col=lit?(i%2?'#8A5636':'#6A402B'):k==1?(i%3?'#3E2722':'#4E3128'):'#33201D';
  const q=smp([a,m,b],9),n=q.length,A=[],Bq=[];q.forEach(([px,py],j)=>{const u=j/(n-1),r=w/2*(1-u**1.7)*(.55+.45*min(1,u*3)),pp=q[max(0,j-1)],nn=q[min(n-1,j+1)],dx=nn[0]-pp[0],dy=nn[1]-pp[1],l=Math.hypot(dx,dy)||1;A.push([px-dy/l*r,py+dx/l*r]);Bq.unshift([px+dy/l*r,py-dx/l*r])});fil(c,poly([...A,...Bq]),col);if(k){ink(c,A,3.4,INK,.1,.2);ink(c,[a,[m[0]+4,m[1]+2],[b[0],b[1]]],2.4,lit?'#D08C55':'#5E3C30',.05,.05)}else ink(c,Bq,3,INK)});
 // sideburns
 for(const s of[-1,1]){if(s*sa>.25)continue;fil(c,cur([raw(s*160,-190,0),raw(s*138,-110,40),raw(s*136,-60,34),raw(s*142,-20,24),raw(s*150,-8,12),raw(s*162,-60,-10),raw(s*172,-120,-40)],true),s<0?'#4E3128':'#2A1A18')}}
export function bust(c,{breath=0,turn=0,swallow=0,t=0}){const b=breath*5,k=turn*26;
 // neck
 const nk=cur([[-92,90],[-88,200],[-120,268-b],[-60,420],[70,420],[128,268-b],[92,200],[94,90]],true);fil(c,nk,'#C58A69');clip(c,nk,()=>{fil(c,poly([[-140,140],[-70+k,214],[0+k,262],[70+k,240],[140,160],[140,60],[-140,60]]),'#8A5044');fil(c,poly([[30+k,200],[22,300],[40,430],[200,430],[200,150]]),'#8A5044');fil(c,poly([[-140,180],[-80,196],[-82,250],[-110,300],[-150,300]]),'#F0B384')});ink(c,[[-66+k,236],[-34,300-b],[-14,350-b]],5,'#5E3034');ink(c,[[66+k,236],[44,300-b],[24,352-b]],6,'#43212A');ink(c,[[-6+k*.5,268+swallow*-16],[6+k*.5,284+swallow*-16],[-2+k*.5,298+swallow*-16]],6,'#5E3034');
 // shirt
 c.save();c.translate(0,-b);const sh=cur([[-128,256],[-60,372],[6,470],[60,392],[126,262],[200,330],[150,640],[-190,640],[-210,330]],true);fil(c,sh,'#E9E0D2');clip(c,sh,()=>{fil(c,poly([[20,440],[60,392],[126,262],[240,300],[220,660],[40,660]]),'#A9A9B2');[[[-120,360],[-92,430],[-96,520]],[[-60,420],[-52,500],[-70,600]],[[70,440],[62,520],[84,620]]].forEach(p=>ink(c,p,5,'#8B8790'))});ink(c,[[6,470],[4,540],[10,640]],6);
 const c1=[[-122,246],[-190,286],[-150,398],[-84,352],[-104,300]],c2=[[122,250],[196,300],[176,344],[188,362],[160,372],[164,398],[128,382],[108,408],[74,366],[102,310]];fil(c,poly(c1),'#FBF2E3');fil(c,poly(c2),'#BDBBC0');ink(c,[...c1,c1[0]],6);for(let i=0;i<c2.length;i++)ink(c,[c2[i],c2[(i+1)%c2.length]],5.5,INK,.5,.5);
 // jacket
 const j1=[[-186,282],[-330,322],[-480,400],[-560,680],[-60,680],[-96,560],[-150,430]],j2=[[196,292],[330,332],[480,410],[570,680],[70,680],[110,560],[150,440]];fil(c,cur(j1,true),'#25314B');fil(c,cur(j2,true),'#141B2C');clip(c,cur(j1,true),()=>{fil(c,poly([[-186,270],[-340,314],[-500,392],[-590,690],[-520,690],[-440,430],[-320,352],[-190,310]]),'#D98A54');fil(c,poly([[-180,300],[-318,350],[-430,440],[-470,560],[-330,470],[-250,560],[-230,690],[-90,690]]),'#33415F')});
 const l1=[[-190,290],[-292,352],[-262,410],[-300,420],[-120,660],[-76,600],[-128,470]],l2=[[198,300],[300,364],[266,420],[306,434],[130,664],[86,604],[136,476]];fil(c,poly(l1),'#2C3A58');fil(c,poly(l2),'#1B2438');for(const l of[l1,l2])for(let i=0;i<l.length;i++)ink(c,[l[i],l[(i+1)%l.length]],6,INK,.5,.5);ink(c,[[-190,284],[-330,322],[-480,400],[-560,680]],9,INK,.6,.8);ink(c,[[200,294],[330,332],[480,410],[570,680]],10,INK,.6,.8);[[[-420,470],[-400,560],[-420,660]],[[-370,430],[-330,520]],[[400,470],[390,570],[410,660]]].forEach(p=>ink(c,p,6,'#0E1320'));c.restore()}
