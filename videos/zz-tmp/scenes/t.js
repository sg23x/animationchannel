// video 1: every shot that happens in library/places.js
import{shot,N,T,span,said,soft,vig,dust,once,face2,ui,PK,hallNight,garageNight,bedroomNight,streetNight,river1998,table1998,fieldDay}from'/library/stage.js';
// ---------- helpers ----------
const mixA=(a,b,k)=>a.map((v,i)=>lerp(v,b[i],k)),cam=(a,b,k,l=0,w=1)=>{const q=b?mixA(a,b,k):[...a];q[1]+=.006*w*sin(l*.9);q[2]+=.005*w*sin(l*1.3+1);return N.cam(...q)};
const R=(c,S,cm,o={})=>c.drawImage(N.render(S.s,cm,{con:1.1,sat:1.08,...o}),0,0);
// where a point of the set lands in the picture: [x, y, pixels per metre]
const pro=(cm,x,y,z)=>{cm.updateMatrixWorld();const v=new T.Vector3(x,y,z),w=v.clone().applyMatrix4(cm.matrixWorldInverse),f=402/Math.tan(cm.fov*PI/360)/-w.z;v.project(cm);return[960+v.x*960,402-v.y*402,f]};
// cards for drawn people, one per name and set; all are put away at the start of a shot
const put=(S,k,w,h,ppm,x,y,z,cm,f,o={})=>{S.cs=S.cs||{};const q=S.cs[k]=S.cs[k]||N.card(S,w,h,round(w*ppm),round(h*ppm),0,0,0,{cast:o.cast??1});q.m.visible=true;q.m.rotation.order='YXZ';q.m.rotation.set(o.rx||0,0,0);q.m.position.set(x,y+h/2,z);if(o.ry!=null)q.m.rotation.y=o.ry;else if(cm)face2(q.m,cm);q.draw(g=>{if(o.raw)f(g);else{g.translate(w*ppm/2,h*ppm-2);g.scale(ppm/1000,ppm/1000);f(g)}});return q};
const clear=S=>{for(const k in S.cs||{})S.cs[k].m.visible=false;for(const m of S.xt||[])m.visible=false};
const extra=(S,...m)=>{S.xt=(S.xt||[]).concat(m);return m[0]};
const say=(id,l)=>{const q=span(id),W=q.subs.flatMap(s=>s.w);let on=0,v=0;W.forEach((w,i)=>{if(w.t.includes('“'))on=1;if(on){const a=w.s-q.t0,b=min(W[i+1]?W[i+1].s-q.t0:a+.4,a+.45);if(l>=a&&l<b)v=.15+.7*abs(sin((l-a)/(b-a)*PI*(w.t.length>6?2:1)))}if(w.t.includes('”'))on=0});return v};
const dark=(c,a,col='4,6,24')=>{c.fillStyle=`rgba(${col},${a})`;c.fillRect(0,0,1920,804)};
const mul=(c,col,a=1)=>{c.save();c.globalCompositeOperation='multiply';c.globalAlpha=a;c.fillStyle=col;c.fillRect(0,0,1920,804);c.restore()};
const blurred=(k,px,f)=>once('plb'+k,()=>cvs(1000,420,g=>{g.filter=`blur(${px}px)`;g.drawImage(f(),-20,-9,1040,438)}));
// youBack tints its whole canvas, so it is drawn on its own sheet first
let YS;const youB=(c,x,y,s,o)=>{YS=YS||cvs(1100,1100,()=>0);const g=YS.getContext('2d');g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.clearRect(0,0,1100,1100);g.save();youBack(g,o);g.restore();at(c,x,y,o.rot||0,s,()=>c.drawImage(YS,-548,-330))};
// Dan from the front, head to shoes. origin: base of the neck, floor at y 1875
const danFull=(c,o={})=>{const p=o.p||DAY,K=tn(p),b=sin((o.t||0)*1.8)*4,w=[94,70,48];
 pg(c,[[-196,740],[196,740],[214,1240],[196,1822],[44,1822],[26,1240],[0,960],[-30,1240],[-50,1822],[-204,1822],[-216,1240]],K('#2F4468'));pg(c,[[40,740],[196,740],[214,1240],[196,1822],[44,1822],[26,1240],[0,960]],K('#1B2947'));for(const q of[[[-170,1290],[-120,1330],[-70,1296]],[[60,1290],[110,1330],[170,1296]]])br(c,q,9,K('#14203A'));
 pg(c,[[-210,1812],[-44,1812],[-36,1875],[-236,1875]],K('#5B3426'));pg(c,[[40,1812],[204,1812],[236,1875],[34,1875]],K('#3A2020'));
 const ar=o.arms;c.save();c.beginPath();pathP(c,[[-900,-700],[900,-700],[900,1400],[340,1400],[330,800],[150,826],[0,800],[-160,826],[-330,800],[-340,1400],[-900,1400]]);c.clip();danFront(c,{...o,arms:ar=='pocket'?'x':ar});c.restore();
 if(ar=='pocket'){armP(c,[312,186-b],[392,500],[352,800],w,p,-1,()=>downH(c,p,-1));armP(c,[-312,176-b],[-440,500],[-232,772],w,p,1);pg(c,[[-250,800],[-120,770],[-110,960],[-226,960]],K('#2F4468'));br(c,[[-256,806],[-190,800],[-116,772]],9,K('#14203A'),{flat:1})}
 if(o.box)at(c,-376,960,-.08,1.35,()=>{pg(c,[[-120,-60],[90,-72],[96,60],[-116,70]],K('#F4EEE2'));pg(c,[[40,-70],[90,-72],[96,60],[44,64]],K('#BDB6B0'));pg(c,[[-118,-30],[42,-38],[43,-8],[-117,0]],K('#2F8FA0'));c.fillStyle=K('#12323F');c.font='50px "League Gothic"';c.textAlign='center';c.fillText('DNA TEST',-38,46);at(c,20,-66,0,.9,()=>downH(c,p,1))})};
const E_=(p)=>EP.get(p);
// Eleanor from hat height to shoes. origin: base of the neck, floor at y 1750. wipe: seconds of wiping
const elFull=(c,o={})=>{const p=o.p||DAY,K=tn(p),w=o.wipe??-1,sw=w>=0?sin(w*5.2):0,a=w>=0&&sin(w*2.6)>0?1:0;
 for(const s of[-1,1]){const on=(s<0)==!!a,dx=on?sw*16:0,dy=on?abs(sw)*-10+4:0,X=s*78+dx;pg(c,[[s*70-46,1280],[s*70+44,1280],[X+28,1640+dy],[X-30,1640+dy]],K('#3A3440'));pg(c,[[s*70-46,1280],[s*70-16,1280],[X-12,1640+dy],[X-30,1640+dy]],K('#5A5060'));at(c,X,1690+dy,on?sw*.09:s*.03,1,()=>{const q=[[-44,-52],[-26,-66],[28,-66],[46,-50],[60,14],[44,46],[0,56],[-44,46],[-58,14]];sm(c,q,K('#17141E'));clipP(c,q,()=>{sm(c,[[-60,-20],[-30,-30],[-26,20],[-10,50],[-60,50]],K('#4A4458'));pg(c,[[-60,38],[60,38],[60,60],[-60,60]],K('#0A0810'));br(c,[[-34,-6],[-30,18],[-20,34]],9,K('#9A94AC'))},1);pg(c,[[-30,-62],[32,-62],[26,-24],[0,-12],[-24,-24]],K('#5A5060'));br(c,[[-34,-40],[-22,-18],[0,-8],[24,-18],[36,-40]],6,K('#0A0810'))})}
 c.save();pathP(c,[[-900,-700],[900,-700],[900,1372],[290,1372],[120,1396],[-60,1386],[-290,1364],[-900,1364]]);c.clip();eleanorFront(c,o);c.restore();br(c,[[-262,1360],[-60,1384],[120,1394],[272,1368]],11,K('#3B3C4A'),{flat:1})};
const shade=(c,x,y,rx,ry,a=.4)=>{c.fillStyle=`rgba(4,2,16,${a})`;c.beginPath();c.ellipse(x,y,rx,ry,0,0,TAU);c.fill()};
// Dan strides to the right with the child over his near shoulder. 1000 = 1 m, feet at 0,0
const carry=(c,t)=>{const w=t*6.2,u=sin(w),bob=-14*abs(cos(w)),PL=['#A83E34','#6E2028','#D29A54'],ps='rgba(40,8,30,.4)',J='#2F4468',Jd='#1B2947',Jl='#4A6592',SK='#DDA078',Sd='#B06E50';
 const leg=(a,col,lt,sh)=>{const th=.52*sin(a),bn=.14+.95*max(0,cos(a)),H=[0,-900+bob],Kn=[H[0]+440*sin(th),H[1]+440*cos(th)],s2=th-bn,A=[Kn[0]+410*sin(s2),min(-60,Kn[1]+410*cos(s2))],q=arm3(H,Kn,A,104,78,58);pg(c,q,col);clipP(c,q,()=>{br(c,[[H[0]+78,H[1]],[Kn[0]+64,Kn[1]],[A[0]+46,A[1]]],34,lt,{flat:1});br(c,[[Kn[0]-60,Kn[1]-20],[Kn[0],Kn[1]+6],[Kn[0]+50,Kn[1]-24]],9,'#14203A')});at(c,A[0],A[1],-s2*.75+(A[1]>-80?0:.1),1,()=>{pg(c,[[-58,-26],[60,-26],[150,22],[156,56],[-62,56]],sh);pg(c,[[-62,44],[156,44],[156,60],[-62,60]],'#D8C6A0')})};
 // far arm swings, far leg, near leg
 at(c,60,-1390+bob,0,1,()=>{const a=.75*sin(w+PI);sleeve(c,[60,0],[60+sin(a)*250,250*cos(a)],[60+sin(a)*250+190*sin(a+.7),250*cos(a)+190*cos(a+.7)],[56,48,38],['#6E2028','#4A1420','#A8743C'],ps,-1);sm(c,el(60+sin(a)*250+225*sin(a+.7),250*cos(a)+225*cos(a+.7),36,44,8),Sd)});
 leg(w+PI,Jd,'#25365E','#3A2020');leg(w,J,Jl,'#5B3426');
 at(c,0,-900+bob,.09,1,()=>{c.translate(0,900);
  // the child's legs, in front of his chest, kicking
  for(const e of[1,0]){const kk=.22*sin(w+e*2.4),kn=[330+e*40,-1500-e*44],an=[kn[0]+70+170*sin(kk+.1),kn[1]+330-e*20-30*abs(kk)];br(c,[[20,-1580-e*20],[190,-1590-e*30],kn],134,e?'#9A98A0':'#D5D3CE',{flat:1});sm(c,el(kn[0],kn[1],67,67,10),e?'#9A98A0':'#D5D3CE');br(c,[kn,mix(kn,an,.36)],112,e?'#9A98A0':'#D5D3CE',{flat:1});br(c,[mix(kn,an,.34),an],92,e?'#80242A':'#C2402F',{flat:1});br(c,[mix(kn,an,.4),mix(kn,an,.47)],96,'#F3EAD6',{flat:1});at(c,an[0],an[1],-.3-kk,1,()=>{pg(c,[[-52,-34],[54,-34],[128,30],[124,60],[-56,60]],e?'#141219':'#2A2834');pg(c,[[-56,50],[126,50],[126,68],[-56,68]],'#E9E2D2')})}
  const T=[[-130,-880],[-158,-1100],[-176,-1320],[-120,-1440],[-30,-1500],[90,-1494],[176,-1410],[196,-1250],[166,-1050],[140,-880]];plaid(c,T,.02,0,-1170,PL);clipP(c,T,()=>{pg(c,[[-200,-1500],[-90,-1500],[-110,-1250],[-70,-1060],[-90,-860],[-260,-860]],ps);for(const q of[[[40,-1300],[70,-1140],[30,-980]],[[120,-1240],[90,-1100],[120,-960]]])br(c,q,12,ps)});pg(c,[[-134,-890],[142,-890],[142,-856],[-134,-856]],'#4A2A20');
  // his head from behind, looking where he goes
  at(c,96,-1500,.06,1,()=>{c.save();c.beginPath();c.rect(-140,-330,300,336);c.clip();c.translate(0,1500);dadBack(c,{t:0});c.restore();capBack(c)});
  // the child: hips on the shoulder, upper body and arms down his back
  const sw=.05*sin(w+.6);at(c,-90,-1500,sw,1,()=>{const p=[[70,-86],[-40,-92],[-140,-40],[-196,80],[-216,250]],e=p[4];
   // far arm hangs straight down, head hangs
   const fa=[[-190,250],[-150+20*sin(w),420],[-168+60*sin(w),580]];br(c,fa,58,Sd,{flat:1});sm(c,el(fa[2][0],fa[2][1]+16,30,38,8),Sd);
   at(c,-226,316,PI+.1+sw,.9,()=>{c.save();c.beginPath();c.rect(-200,-330,400,346);c.clip();c.translate(0,1000);kidBack(c,{t:0});c.restore()});
   br(c,p,252,'#CBBCA4',{flat:1});br(c,p.map(([x,y],i)=>[x+[0,-4,-16,-24,-24][i],y+[-20,-22,-14,0,0][i]]),204,'#F3EAD6',{flat:1});
   br(c,[[62,-214],[78,-90],[72,42]],40,'#2A2630',{flat:1});br(c,[[84,-206],[150,-150],[176,-80]],150,'#D5D3CE',{flat:1});
   pg(c,[[e[0]+60,e[1]-70],[e[0]+126,e[1]-50],[e[0]+140,e[1]+50],[e[0]+50,e[1]+50]],'#80242A');pg(c,[[e[0]-118,e[1]-96],[e[0]-30,e[1]-60],[e[0]-54,e[1]+56],[e[0]-156,e[1]+30]],'#C2402F');at(c,-172,34,PI-.62,1,()=>{c.font='216px "League Gothic"';c.textAlign='center';c.textBaseline='middle';c.fillStyle='#80242A';c.fillText('7',6,8);c.fillStyle='#C2402F';c.fillText('7',0,4)});
   // near arm stretched out behind, hand waving
   const wv=sin(t*10),A=[e[0]-104,e[1]-20],B=[A[0]-180,A[1]+36],H=[B[0]-70+50*wv,B[1]-190];br(c,[A,B],64,SK,{flat:1});sm(c,el(B[0],B[1],33,33,10),SK);br(c,[B,H],58,SK,{flat:1});br(c,[[A[0],A[1]+20],[B[0],B[1]+20]],16,Sd,{flat:1});at(c,H[0],H[1]+6,-.25+.3*wv,.5,()=>palmUp(c,tnP(YOU,DAY)))});
  // his near arm locks round the thighs
  sleeve(c,[-10,-1390],[150,-1200],[250,-1440],[70,60,48],PL,ps,1);at(c,250,-1440,-1.3,1,()=>{for(let i=3;i>=0;i--)fing(c,[[40,-36+i*26],[96,-34+i*27],[116,-6+i*22]],36,30,DAY,{nail:0,crease:[.6]});const M=[[-20,-46],[50,-60],[78,-30],[74,52],[30,66],[-20,46]];sm(c,M,DAY.sk);clipP(c,M,()=>pg(c,[[-30,22],[90,26],[90,90],[-30,90]],DAY.sh),1)});cuffB(c,250,-1440,-1.18,48,DAY)})};
const mitt=(c)=>{const o=[[70,280],[30,190],[24,100],[52,84],[66,130],[74,40],[108,28],[124,110],[140,18],[176,16],[182,108],[212,34],[246,46],[240,150],[300,120],[334,150],[290,240],[220,290]];sm(c,o,'#B86A34');clipP(c,o,()=>{pg(c,[[200,0],[360,0],[360,300],[180,300]],'#8E4C24');sm(c,[[90,190],[150,160],[210,190],[200,260],[110,262]],'#743A1C');for(let i=0;i<5;i++)br(c,[[74+i*38,140],[90+i*32,170],[110+i*24,190]],7,'#4A2212')},1);pathS(c,o);c.strokeStyle='#4a2a20';c.lineWidth=9;c.stroke()};

shot(1,(c,l)=>{c.fillStyle='#8DB68A';c.fillRect(0,0,1920,804);at(c,480,780,0,.42,()=>carry(c,l));at(c,1420,780,0,.42,()=>carry(c,l+.5))});