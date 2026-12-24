// second round, artist 2: fixes of the lobby and paper shots. Wins over v2_l.js
import{PKIT,shot,said,N,T,soft,vig,dust,shafts,once,receiverHand,radioHand,face2,lobbyNight,LOBBY_CAMS,lobbyDoor,fogLeave,DOOR_CAMS,guardBack,guardStand,guardSit,guardLegs,rayFront,rayFull,rayRun,radioBelt,redPhone,cuffHand,jacketSleeve,rulesSheet,keyCard,GK}from'/library/stage.js';
// ---------- helpers ----------
const GR={con:1.12,sat:1.08};
const hall=(o={})=>{const S=lobbyNight();S.reset();for(const k in S.C||{})S.C[k].m.visible=false;if(S.oc)S.oc.m.visible=false;S.logUp.position.x=-.22;S.lying.scale.setScalar(1);S.clock(...(o.clock||[5,2,0]));if(o.hook===0)S.phone(0);if(o.rec)S.receiver(o.rec);if(o.sky)S.sky(o.sky);if(o.chair===0)S.chair(null);return S};
const show=(c,S,cam,g=GR)=>c.drawImage(N.render(S.s,cam,g),0,0);
const smallC=(w,h)=>once('sm'+w,()=>cvs(w,h,()=>{}));
const blur=(c,S,cam,w=300)=>{const h=round(w*804/1920),a=smallC(w*2,h*2),b=smallC(w,h),g=a.getContext('2d'),q=b.getContext('2d');g.imageSmoothingQuality=q.imageSmoothingQuality='high';g.drawImage(N.render(S.s,cam,GR),0,0,w*2,h*2);q.drawImage(a,0,0,w,h);c.save();c.imageSmoothingQuality='high';c.drawImage(b,0,0,1920,804);c.restore()};
const who=(S,cam,name,p,f,{w=1.5,h=2.1,px=500,cast=true,ry}={})=>{S.C=S.C||{};const k='l'+name+w+'_'+h+'_'+px,q=S.C[k]=S.C[k]||N.card(S,w,h,round(w*px),round(h*px),0,0,0,{cast:1});q.m.visible=true;q.m.castShadow=cast;q.m.position.set(p[0],p[1]+h/2-.05,p[2]);face2(q.m,cam);if(ry!=null)q.m.rotation.y=ry;q.draw(g=>{g.translate(w*px/2,(h-.05)*px);g.scale(px/1000,px/1000);f(g)});q.at=(x,y,z=0)=>{const r=q.m.rotation.y;return[p[0]+cos(r)*x+sin(r)*z,p[1]+y,p[2]-sin(r)*x+cos(r)*z]};return q};
const cord3=(S,a,b,sag=.05,n=34)=>{const P0=[],N0=n*7;for(let i=0;i<=N0;i++){const u=i/N0,t=u*n*TAU,q=sin(PI*u);P0.push(new T.Vector3(lerp(a[0],b[0],u)+cos(t)*.011,lerp(a[1],b[1],u)-q*sag+cos(t)*.011,lerp(a[2],b[2],u)+sin(t)*.013))}const G0=new T.TubeGeometry(new T.CatmullRomCurve3(P0),n*12,.0055,5);S.C=S.C||{};if(!S.C.cord){const m=new T.Mesh(G0,N.mat('#C8281F'));S.s.add(m);S.C.cord={m}}else{S.C.cord.m.geometry.dispose();S.C.cord.m.geometry=G0}S.C.cord.m.visible=true};
const pj=(cam,x,y,z)=>{cam.updateMatrixWorld();const v=new T.Vector3(x,y,z).project(cam);return[(v.x+1)*960,(1-v.y)*402]};
const mixCam=(a,b,k)=>N.cam(...a.map((v,i)=>lerp(v,b[i],k)));
const near=(cam,n)=>{cam.near=n;cam.updateProjectionMatrix();return cam};
const led=(l,a,b=99)=>l<a?0:l>b?0:(.72+.28*sin(l*23)*sin(l*7.3))*(l<a+.12?1.6:1);
const you=(c,x,y,s,o)=>at(c,x,y,o.r||0,s,()=>guardBack(c,o));
const dark=(c,a)=>{c.fillStyle=`rgba(4,5,18,${a})`;c.fillRect(0,0,1920,804)};
const steps=(D,u)=>{const n=max(1,round(D/.58));return{ph:n*PI*u,adv:u-.72*sin(TAU*n*u)/(TAU*n)}};
const mv=(l,d)=>{const k=clamp(l/d);return .5*k+.5*ss(k)};
const LP=[1,1.2,-1.14],PH=[-.72,.9,-1.2];
const lampG=(c,cam,r=420,a=.25)=>soft(c,...pj(cam,...LP),r,'255,170,80',a);
// the street doors close, Ray behind the right leaf, solid
const DR=()=>once('l_door',()=>{const S=lobbyDoor();S.lf=N.card(S,1.5,2.1,1200,1680,0,0,0);return S});
const doors=(o={})=>{const S=DR();S.reset();for(const k of['fc','hc','pc'])if(S[k])S[k].m.visible=false;S.lf.m.visible=false;S.street(o.street??1);S.sky(o.sky??0);return S};
const ray=(S,f,x=.58,z=-.3)=>{S.lf.m.visible=true;S.lf.m.renderOrder=7;S.lf.m.position.set(x,-.04+1.05,z);S.lf.draw(g=>at(g,600,1660,0,.8,()=>f(g)))};
const RAYQ={p:NIGHT,p2:LAMP,side:-1,rim:.9,rimSide:-1,rimCol:'#FFC476'};
const arcs=(c,x,y,a0,s,on,col='#FFF0CC')=>{for(let i=0;i<3;i++){const u=clamp(on*4-i*.9);if(u<=0)continue;const R=(70+i*52)*s;c.save();c.globalAlpha=u*.95;c.strokeStyle=col;c.lineCap='round';c.lineWidth=(17-i*3)*s;c.beginPath();c.arc(x,y,R,a0-.62,a0+.62);c.stroke();c.restore()}};
const syl=(l,a,b)=>l>a&&l<b?clamp(.35+.62*abs(sin(l*9.4))*(.6+.4*sin(l*4.1)))*ss(P(l,a,a+.1))*(1-ss(P(l,b-.14,b))):0;
// ---------- hands on paper ----------
const SK=()=>GK.skY(LAMP);
// first finger out, tip at 0,0, the arm leaves to the lower right
const pointer=(c,t=0,p=LAMP)=>{const S=GK.skY(p);sm(c,[[10,26],[200,60],[600,150],[560,250],[180,140]],'rgba(3,3,12,.3)');for(const[a,z]of[[70,30],[112,64],[146,104]])fing(c,[[350,a],[230+z*.5,a+10],[270+z*.6,a+40]],74,60,S,{crease:[]});jacketSleeve(c,{x:480,y:60,r:.05,w:130,p,over:0});const M=[[250,-64],[380,-90],[520,-60],[540,150],[420,190],[300,130],[240,40]];sm(c,M,S.sk);clipP(c,M,()=>{sm(c,[[230,60],[400,84],[560,60],[560,220],[230,220]],S.sh);sm(c,[[260,-58],[380,-82],[500,-56],[390,-46],[290,-28]],S.lt)},1);fing(c,[[320,-20],[200,-34],[90,-14],[0,8]],86,56,S,{nail:1,crease:[.4,.7]});fing(c,[[380,110],[280,70],[190,92]],80,62,S,{nail:1,crease:[.6]});jacketSleeve(c,{x:476,y:56,r:.05,w:136,p,over:44})};
// thumb and first finger hold something at 0,0, the arm leaves to the lower right. mid: drawn between finger and thumb
const pinch=(c,mid,len=1300)=>{const S=SK();fing(c,[[250,-40],[130,-58],[2,-14]],70,50,S,{nail:0,crease:[.55]});if(mid)mid();for(const[a,z]of[[60,0],[104,34]])fing(c,[[330,90+z],[200,60+a*.6],[130,80+a*.5]],70,54,S,{nail:0,crease:[.5]});const M=[[190,-60],[300,-80],[420,20],[450,140],[400,240],[280,220],[180,130],[150,30]];sm(c,M,S.sk);clipP(c,M,()=>{sm(c,[[140,90],[280,110],[460,120],[460,260],[140,260]],S.sh);sm(c,[[200,-54],[296,-70],[390,14],[320,6],[230,-20]],S.lt)},1);fing(c,[[230,60],[130,30],[8,14]],72,50,S,{nail:1,crease:[.55]});jacketSleeve(c,{x:416,y:166,r:.42,w:128,p:LAMP,over:26,len})};
// ---------- papers ----------
const LGf=(g,s,sp=2)=>{g.font=`${s}px "League Gothic"`;g.letterSpacing=sp+'px'};
const deskBg=()=>once('l_deskbg',()=>cvs(1920,804,g=>{const k=cvs(1920,804,()=>{}),q=k.getContext('2d');tableTop(q,LAMP,0,0,1920,804,['#6A3C24','#7E4A2C','#3E2016']);pg(q,[[180,-40],[1760,-40],[1800,860],[140,860]],'#1C3C36');pg(q,[[180,-40],[250,-40],[214,860],[140,860]],'#5A2A22');pg(q,[[1690,-40],[1760,-40],[1800,860],[1728,860]],'#4A1E1E');sm(q,el(1840,120,110,110,20),'#C9A888');sm(q,el(1840,120,82,82,20),'#3A1C16');at(q,70,640,-1.1,1,()=>{pg(q,[[-190,-11],[180,-11],[200,0],[180,11],[-190,11]],'#16141C');pg(q,[[-190,-11],[180,-11],[184,-4],[-190,-4]],'#6A5A58')});g.filter='blur(5px)';g.drawImage(k,0,0)}));
const deskD=(c,k,z0=1.04,z1=1.1)=>{const s=lerp(z0,z1,k);c.drawImage(deskBg(),960-960*s,402-402*s,1920*s,804*s)};
const ruleC=()=>once('l_rule',()=>cvs(1300,960,g=>{g.translate(650,480);rulesSheet(g,{t:0,p:LAMP,finger:0})}));
// the back of the rules: empty, old, the tape still on the corners
const backC=()=>once('l_back',()=>cvs(1300,960,g=>{const B=[[24,30],[1276,26],[1272,934],[28,930]];pg(g,B,'#E7CF97');clipP(g,B,()=>{const r=rng(12);for(let i=0;i<26;i++){g.globalAlpha=.14;sm(g,el(r()*1300,r()*960,70+r()*160,40+r()*100,9),i%3?'#C49A52':'#F6E6BC')}g.globalAlpha=.5;for(const[x,y,a,b]of[[0,0,1300,60],[0,900,1300,60],[0,0,50,960],[1250,0,50,960]]){g.fillStyle='#C99F58';g.fillRect(x,y,a,b)}g.globalAlpha=1;for(const e of[[650,30,642,930],[28,482,1272,476]]){g.strokeStyle='rgba(110,66,34,.5)';g.lineWidth=5;g.beginPath();g.moveTo(e[0],e[1]);g.lineTo(e[2],e[3]);g.stroke();g.strokeStyle='rgba(255,244,210,.8)';g.lineWidth=3;g.beginPath();g.moveTo(e[0]+4,e[1]+4);g.lineTo(e[2]+4,e[3]+4);g.stroke()}g.strokeStyle='rgba(140,84,40,.35)';g.lineWidth=11;g.beginPath();g.arc(1090,770,92,.4,5.6);g.stroke()});pathP(g,B);g.strokeStyle='#8A6236';g.lineWidth=5;g.stroke();for(const[x,y,r]of[[40,44,-.7],[1262,40,.7],[36,918,.7],[1262,920,-.7]])at(g,x,y,r,1,()=>{pg(g,[[-70,-24],[70,-26],[66,24],[-68,26]],'rgba(250,236,190,.72)');pg(g,[[-70,-24],[70,-26],[69,-14],[-70,-12]],'rgba(255,250,226,.7)')})}));
// turns a sheet over round its middle. th 0..PI, the right edge comes up towards us and goes to the left. returns the place of that edge
const flip=(c,F,B,w,h,th)=>{const n=56,ca=cos(th),sa=sin(th),k=ca>=0?F:B,q=u=>{const s=1/(1-u*sa*.3);return[u*w/2*ca*s,s]};for(let i=0;i<n;i++){const a=-1+2*i/n,b=-1+2*(i+1)/n,[x0,s0]=q(a),[x1,s1]=q(b),s=(s0+s1)/2,u=ca>=0?i/n:1-(i+1)/n;const X=min(x0,x1),W0=abs(x1-x0)+1.2;c.drawImage(k,u*k.width,0,k.width/n,k.height,X-.6,-h/2*s,W0,h*s)}if(sa>.02){c.save();c.globalAlpha=.32*sa;const[x0,s0]=q(-1),[x1,s1]=q(1);pg(c,[[x0,-h/2*s0],[x1,-h/2*s1],[x1,h/2*s1],[x0,h/2*s0]],'#2A1018');c.restore()}const e=q(1);return[e[0],e[1]*h/2,e[1]]};
const shadowP=(c,w,h,o=14,a=.4)=>pg(c,[[-w/2+o,-h/2+o],[w/2+o,-h/2+o],[w/2+o,h/2+o],[-w/2+o,h/2+o]],`rgba(6,3,14,${a})`);
const lampOn=(c,x,y,r,a=.4)=>soft(c,x,y,r,'255,176,84',a);

// ---------- close pictures ----------
const zoomC=(c,x,y,z,f)=>{c.save();c.translate(960,402);c.scale(z,z);c.translate(-x,-y);f();c.restore()};
// ---------- the desk ----------
// the same hands with an arm long enough to leave the picture
const recvL=(c,o,len=4200)=>{receiverHand(c,o);const a=(o.away||0)*760,b=-(o.away||0)*560;c.save();c.translate(0,sin((o.t||0)*1.6)*3);c.rotate(-.05);c.translate(a,b);jacketSleeve(c,{x:236,y:-262,r:-.62,w:142,p:o.p,over:22,len});c.restore()};
const cuffL=(c,o,len=4200)=>{cuffHand(c,o);c.save();c.translate(0,sin((o.t||0)*1.6)*3);const k=ss(o.slide||0);jacketSleeve(c,{x:lerp(-20,60,k),y:0,r:0,w:lerp(178,160,k),p:o.p,over:lerp(270,30,k),len});c.restore()};
// clean steel over the elevator doors: two leaves, a dark gap, a slow gleam
const steel=(c,cam,l,a=1)=>{const y0=.03,y1=2.31,z=-4.17,q=(x,y)=>pj(cam,x,y,z);c.save();c.globalAlpha=a;for(const[x0,x1,e]of[[1.99,2.64,0],[2.66,3.31,1]]){const A=q(x0,y1),B=q(x1,y1),D=q(x1,y0),E=q(x0,y0),Q=[A,B,D,E],G=c.createLinearGradient(A[0],0,B[0],0);const s=e?['#56698F','#8FA5CC','#5F739B','#3C4B70']:['#46567C','#7488B0','#A9BEE2','#5E7199'];s.forEach((v,i)=>G.addColorStop(i/3,v));c.fillStyle=G;pathP(c,Q);c.fill();clipP(c,Q,()=>{const w=B[0]-A[0],h=E[1]-A[1],g=((l*.12)%1)*2.4-.7;pg(c,[[A[0]+w*(g+.5),A[1]],[A[0]+w*(g+.86),A[1]],[A[0]+w*(g+.26),A[1]+h],[A[0]+w*(g-.1),A[1]+h]],'rgba(214,230,255,.2)');for(let i=1;i<9;i++)br(c,[[A[0]+w*i/9,A[1]],[A[0]+w*i/9,A[1]+h]],2,'rgba(30,42,74,.35)',{flat:1});const H=c.createLinearGradient(0,A[1],0,E[1]);H.addColorStop(0,'rgba(8,10,28,.1)');H.addColorStop(1,'rgba(8,10,28,.55)');c.fillStyle=H;c.fillRect(A[0]-4,A[1]-4,w+8,h+8)});c.strokeStyle='#10162A';c.lineWidth=7;pathP(c,Q);c.stroke()}c.restore()};
// your hand on something lying in the room, seen from behind the desk. s: handset 900 units long
const layRec=(S,x,y,z,ry=-.12)=>{S.lying.visible=true;S.lying.position.set(x,y,z+1.2);S.lying.rotation.y=ry};
// ---------- the clock ----------
// ---------- the elevator ----------
// ---------- at the street doors ----------
const glassOver=(c,l,a=.12)=>{c.save();c.globalAlpha=a;const x=l*16;pg(c,[[1180+x,0],[1400+x,0],[1130+x,804],[910+x,804]],'#A8C4EC');pg(c,[[1450+x,0],[1494+x,0],[1224+x,804],[1180+x,804]],'#A8C4EC');c.restore()};
// ---------- the phone, the hiding place ----------

// ================= my shots =================
const tickS=l=>{const f=l%1;return[floor(l)+min(1,back(f/.16,3)),exp(-f*7)]};
// your hand with the red receiver as a card in the room: things in front of it cover it. x,y,z: middle of the receiver, len: how long it is in metres
const recCard=(S,cam,x,y,z,o={},{len=.3,rot=0,key='rec'}={})=>{const ry=atan2(cam.position.x-x,cam.position.z-z),k=len*1000/900,ox=.5,oy=.42;const q=who(S,cam,key,[x+cos(ry)*ox,y-oy,z-sin(ry)*ox],g=>at(g,-ox*1000,-oy*1000,rot,k,()=>o.gone?GK.handset(g,GK.REDP(LAMP)):recvL(g,{p:LAMP,cord:0,swing:0,...o})),{w:2.1,h:1.7,px:820,cast:false,ry});return q};
const RIB=new Set(['c42a20']);
const noRibbon=S=>S.logUp.traverse(m=>{if(m.isMesh&&m.material&&m.material.color&&RIB.has(m.material.color.getHexString()))m.visible=false});

// s15 his voice in the radio, the old man small behind the glass
shot('s15',(c,l,d)=>{const S=doors(),k=mv(l,d),a=said('s15','do'),on=.55+.45*syl(l,.2,d-.2);ray(S,g=>rayFull(g,{t:l,...RAYQ,look:.35,ly:.05,arm:'down',mood:'worry'}),-.46,-.35);const cam=mixCam([31,.25,1.5,5.3,-.08,1.28,-.5],[27.5,.2,1.5,5.0,-.1,1.3,-.5],k);show(c,S,cam);const e=pj(cam,-.46,1.5,-.35);soft(c,e[0],e[1],280,'255,196,120',.16);glassOver(c,l,.05);vig(c,.58,900,402);
 const X=lerp(1290,1270,k),Y=lerp(452,470,k),s=lerp(1.2,1.28,k);you(c,X,Y,s,{t:l,armL:'down',armR:'radio',led:on,turn:lerp(.1,-.42,ss(P(l,a-.4,a+.4))),shrug:.35*pulse(l,a,1),rim:.95});soft(c,X+150*s,Y-150*s,330,'255,50,40',.26*on)});
// s23 only the clock
shot('s23',(c,l,d)=>{const[j,f]=tickS(l),S=hall({hook:0,rec:1,clock:[5,5,j],chair:0}),k=mv(l,d);const cam=mixCam([19.5,-.2,2.86,-1.5,.0,3.1,-4.2],[16.4,-.12,2.92,-1.5,0,3.1,-4.2],k);show(c,S,cam);const e=pj(cam,0,3.1,-4.1);soft(c,e[0],e[1],640,'225,232,255',.1+.12*f);vig(c,.62)});
// s20 smooth steel, no keyhole anywhere
shot('s20',(c,l,d)=>{const S=doors(),k=mv(l,d),a=said('s20','keyhole'),b=said('s20','you');ray(S,g=>rayFull(g,{t:l,...RAYQ,look:.5,ly:.3,mood:'worry'}),.42,-.3);const cam=mixCam([27,.7,1.45,2.2,.84,1.42,-.3],[25,.7,1.45,2.15,.84,1.42,-.3],k);blur(c,S,cam,300);glassOver(c,l,.05);
 zoomC(c,880,402,lerp(1,1.07,k),()=>{const x=640,w=400;pg(c,[[x-16,-90],[x+w+16,-90],[x+w+16,900],[x-16,900]],'#0C1122');const G=c.createLinearGradient(x,0,x+w,0);[['#8C9DC0',0],['#B9C8E4',.18],['#8FA0C4',.34],['#7383A8',.7],['#55648A',1]].forEach(q=>G.addColorStop(q[1],q[0]));c.fillStyle=G;c.fillRect(x,-90,w,990);pg(c,[[x,-90],[x+30,-90],[x+30,900],[x,900]],'#E7BE84');pg(c,[[x+w-44,-90],[x+w,-90],[x+w,900],[x+w-44,900]],'#36415F');for(let i=0;i<14;i++)br(c,[[x+48+i*23,-90],[x+45+i*23,400],[x+48+i*23,900]],2.4,'rgba(60,76,116,.35)',{flat:1});
  // where two leaves meet: one straight dark line, nothing else
  br(c,[[x+w*.52,-90],[x+w*.52,900]],12,'#121930',{flat:1});br(c,[[x+w*.52+9,-90],[x+w*.52+9,900]],4,'#DCE8FF',{flat:1});
  // a slow gleam down the bare steel
  const gy=lerp(-200,900,(l*.3+.1)%1);c.save();c.beginPath();c.rect(x,-90,w,990);c.clip();pg(c,[[x,gy+160],[x+w,gy-60],[x+w,gy+60],[x,gy+280]],'rgba(236,244,255,.22)');c.restore()});
 // the flat hand feels its way down, up and down again
 const v=l<a+.3?ss(P(l,.1,a+.3)):l<b?1-ss(P(l,a+.45,b)):ss(P(l,b+.1,d+.2)),X=lerp(1500,1512,k),Y=lerp(548,556,k),s=1.62;at(c,1085+sin(l*2.2)*9,lerp(370,580,v),lerp(.95,.78,v),.72,()=>cuffL(c,{t:l*.6,p:NIGHT,slide:1,bend:.06}));
 you(c,X,Y,s,{t:l,armL:'none',armR:'down',turn:-.5,nod:.4*v,rim:.95,led:0});vig(c,.5,900,402)});
// ---------- the receiver goes behind the book ----------
// s112 from the front of the desk: the receiver sinks behind the book and is gone
shot('s112',(c,l,d)=>{const S=hall({hook:0,chair:0,clock:[5,55,0],sky:.12}),k=mv(l,d),h=said('s112','hide'),b=said('s112','behind'),bk=said('s112','book'),mvx=ss(P(l,h-.35,b)),dn=ss(P(l,b-.05,bk-.1)),go=P(l,bk-.05,bk+.2),out=ss(P(l,bk+.05,d+.05));S.receiver(0);S.logUp.position.x=-.14;const cam=mixCam([31,.1,1.42,.32,-.3,1.03,-1.2],[25,.04,1.38,.28,-.27,1.0,-1.2],k);
 const X=lerp(-.6,-.16,mvx),Y=lerp(lerp(1.1,1.33,mvx),.93,dn)+.008*sin(l*2)*(1-dn),Z=-1.27;recCard(S,cam,X,Y,Z,{t:l*(1-dn),go:go*.3,away:out*1.5},{rot:lerp(-.12,0,dn),len:.34});cord3(S,[-.78,.9,-1.2],[X-.15,Y-.04,Z],lerp(.12,.03,dn),26);show(c,S,cam);lampG(c,cam,460,.24);const e=pj(cam,-.22,1.0,-1.07);soft(c,e[0],e[1],520,'255,180,100',.12);vig(c,.55,e[0],402)});
// s113 the open line
shot('s113',(c,l,d)=>{const S=hall({hook:0,chair:0,clock:[5,55,20],sky:.15}),k=mv(l,d);S.receiver(0);S.logUp.position.x=-.1;const cam=mixCam([25,-.45,1.36,.3,-.49,.97,-1.2],[20,-.45,1.32,.26,-.47,.96,-1.2],k);
 const X=-.32,Y=.9,Z=-1.19;recCard(S,cam,X,Y,Z,{gone:1},{len:.4,key:'rec2'});cord3(S,[-.62,.86,-1.16],[X-.19,Y-.02,Z],.012,14);show(c,S,cam);const e=pj(cam,-.45,.95,-1.18);soft(c,e[0],e[1],320,'255,110,80',.22);const v=l>.3?.45+.55*syl(l,.3,d):0;arcs(c,e[0]-6,e[1]-30,-1.75,1.25,v);lampG(c,cam,400,.2);vig(c,.55,960,400)});
// s9 the receiver goes down on the desk, not on the hook
shot('s9',(c,l,d)=>{const S=hall({hook:0,chair:0}),k=mv(l,d),dw=said('s9','down'),dn=ss(P(l,.3,dw)),go=P(l,dw+.1,dw+.35),out=ss(P(l,dw+.25,dw+.8));S.receiver(0);noRibbon(S);S.logUp.position.x=.12;const cam=mixCam([27,-.12,1.5,-2.35,-.5,.92,-1.2],[22,-.16,1.46,-2.3,-.5,.92,-1.22],k);
 const X=lerp(-.3,-.36,dn),Y=lerp(1.2,.9,dn),Z=-1.36;recCard(S,cam,X,Y,Z,{t:l*(1-dn),go:go*.3,away:out*2.2},{rot:lerp(-.2,.03,dn),len:.27});cord3(S,[-.8,.88,-1.13],[X-.11,Y-.03,Z],lerp(.1,.0,dn),26);show(c,S,cam);const e=pj(cam,X,.9,Z);soft(c,e[0],e[1],420,'255,130,80',.16);lampG(c,cam,460,.2);lampOn(c,1800,60,900,.18);vig(c,.55,960,400)});
// ---------- the log without a name ----------
const emptyP=(side)=>once('y_page'+side,()=>cvs(820,900,g=>{g.fillStyle='#EBDDB8';g.fillRect(0,0,820,900);const r=rng(side+4);for(let i=0;i<12;i++){g.globalAlpha=.13;sm(g,el(r()*820,r()*900,60+r()*140,40+r()*80,9),i%3?'#B99A62':'#FFF6DA')}g.globalAlpha=1;const G=g.createLinearGradient(side?0:820,0,side?170:650,0);G.addColorStop(0,'rgba(80,46,30,.5)');G.addColorStop(1,'rgba(80,46,30,0)');g.fillStyle=G;g.fillRect(0,0,820,900);
 g.fillStyle='#2A2030';LGf(g,84,5);g.textAlign='left';g.fillText('GUARD',330,108);g.fillText('DATE',74,108);g.fillRect(50,136,720,7);g.fillStyle='#B4584A';g.fillRect(284,30,5,850);g.fillStyle='#8FA2B4';for(let i=1;i<9;i++)g.fillRect(50,136+i*84,720,4);g.strokeStyle='#8A7044';g.lineWidth=6;g.strokeRect(3,3,814,894)}));
shot('s52',(c,l,d)=>{const k=mv(l,d),n=said('s52','there');deskD(c,k,1.06,1.12);const T0=[.3,1.2,2.05],TT=.72,W0=820,H0=900;at(c,960,416,-.012,lerp(.74,.8,k),()=>{pg(c,[[-850,-460],[880,-460],[884,500],[-846,500]],'rgba(6,3,14,.5)');pg(c,[[-848,-474],[848,-474],[848,474],[-848,474]],'#15141C');pg(c,[[-848,-474],[848,-474],[848,-462],[-848,-462]],'#4A4854');for(let i=0;i<5;i++)pg(c,[[-832+i*3,-454-i],[832-i*3,-454-i],[832-i*3,458-i],[-832+i*3,458-i]],i%2?'#C9B78C':'#E2D3AC');c.drawImage(emptyP(0),-822,-452);c.drawImage(emptyP(1),2,-452);
  let E=null;for(const t0 of T0){const u=P(l,t0,t0+TT);if(u<=0||u>=1)continue;const th=PI*ss(u),ca=cos(th),sa=sin(th),N0=30,F=ca>0?emptyP(0):emptyP(1);
   // a page goes from the left to the right, back in time
   const px=v=>{const s=1/(1-v*sa*.24);return[-v*W0*(ca+.12*sin(v*PI)*sa),s]};pg(c,[[0,-440],[px(1)[0]*1.04,-440],[px(1)[0]*1.04,470],[0,470]],`rgba(30,14,16,${.3*sa})`);for(let i=0;i<N0;i++){const[a,s0]=px(i/N0),[b,s1]=px((i+1)/N0),s=(s0+s1)/2,x=min(a,b),w=abs(b-a)+1.2,sx=ca>0?W0*(1-(i+1)/N0):W0*i/N0;c.drawImage(F,sx,0,W0/N0,H0,x,-452*s,w,H0*s)}pg(c,[[0,-452],[px(1)[0],-452*px(1)[1]],[px(1)[0],448*px(1)[1]],[0,448]],`rgba(40,18,20,${.22*sa})`);const e=px(1);E=[e[0],e[1]]}
  br(c,[[0,-452],[0,448]],10,'rgba(60,34,28,.6)',{flat:1});pg(c,[[-14,-474],[10,-474],[14,440],[2,470],[-12,440]],'#B0282C');
  // one hand, its arm always from the right
  const prev=T0.filter(t=>t<=l).pop(),nx=T0.find(t=>t>l);let hx,hy;if(E){hx=E[0]+10;hy=280*E[1]-70*(E[1]-1)}else if(nx==null){const o=ss(P(l,T0[2]+TT,T0[2]+TT+.6));hx=lerp(812,1700,o);hy=lerp(280,420,o)}else{const a=prev==null?0:prev+TT,o=ss(P(l,a,nx));hx=prev==null?lerp(-620,-810,o):lerp(812,-810,o);hy=280-50*sin(PI*o)}at(c,hx,hy,-.34,.86,()=>pinchL(c))});lampOn(c,300,40,1100,.26);const q=ss(P(l,n,n+.6));lampOn(c,960,380,620,.12*q);vig(c,.66,960,400)});
// the pinching hand with an arm that always leaves the picture
const pinchL=c=>pinch(c,null,3600);
// s140 the corner is peeled, then the sheet turns
const peelC=q=>{const K=once('y_peel',()=>cvs(1300,960,()=>{})),g=K.getContext('2d');g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,1300,960);if(q<3){g.drawImage(ruleC(),0,0);return K}const X=1270,Y=930,A=[X-q*1.25,Y+40],B=[X+40,Y-q*1.0];g.save();g.beginPath();g.moveTo(0,0);g.lineTo(1300,0);g.lineTo(1300,B[1]);g.lineTo(B[0],B[1]);g.lineTo(A[0],A[1]);g.lineTo(0,960);g.closePath();g.clip();g.drawImage(ruleC(),0,0);
 // the corner mirrored in the fold
 const dx=B[0]-A[0],dy=B[1]-A[1],n=dx*dx+dy*dy,t=((X-A[0])*dx+(Y-A[1])*dy)/n,C=[2*(A[0]+t*dx)-X,2*(A[1]+t*dy)-Y];pg(g,[A,B,[C[0]-26,C[1]+6]],'rgba(40,16,20,.4)');pg(g,[A,B,C],'#D9BE84');pg(g,[mix(A,B,.0),mix(A,B,1),mix(mix(A,B,.5),C,.35)],'#F4E4B8');br(g,[A,C,B],5,'#8A6236',{flat:1});at(g,lerp(C[0],(A[0]+B[0])/2,.16),lerp(C[1],(A[1]+B[1])/2,.16),.75,1,()=>pg(g,[[-52,-22],[52,-22],[52,22],[-52,22]],'rgba(250,236,190,.8)'));g.restore();K.tip=[C[0]-650,C[1]-480];return K};
shot('s140',(c,l,d)=>{const k=mv(l,d),a=said('s140','takes')-.35,o=said('s140','off'),t=said('s140','turns')-.1,z=lerp(.74,.79,k),pe=ss(P(l,a,o+.35)),ba=ss(P(l,t-.35,t+.25)),q=250*pe*(1-ba),up=ss(P(l,a+.2,o+.7)),th=PI*ss(P(l,t-.15,t+1.1)),out=ss(P(l,t+1.15,d+.25));deskD(c,k,1.08,1.02);
 at(c,930,392-14*up,lerp(-.03,.012,up),z*(1+.05*up),()=>{const w=1300,ca=abs(cos(th));pg(c,[[-610*ca+10,-440+30*up],[610*ca+20+40*up,-440+30*up],[610*ca+20+40*up,450+50*up],[-610*ca+10,450+50*up]],'rgba(6,3,14,.42)');const F=peelC(q);if(th<.01)c.drawImage(F,-650,-480);const e=th<.01?[650,480,1]:flip(c,F,backC(),w,960,th);
  const jt=pulse(l,a+.1,.5)*sin(l*40)*2,T1=q>=3?F.tip:[612,440],m=ss(P(l,t-.35,t+.2)),hx=lerp(T1[0],e[0]-18,m)+jt+out*1500,hy=lerp(T1[1],300*e[2],m)+out*260;at(c,hx,hy,lerp(-.46,-.3,m),.98,()=>pinchL(c))});
 lampOn(c,340,40,1100,.32);vig(c,.66,940,390)});
// ---------- at the doors ----------
// s18 real steps from head to shoes, he gets bigger
shot('s18',(c,l,d)=>{const S=doors(),D=2.9,u=P(l,-.1,d+.35),w=steps(D,u),cz=lerp(5.9,3.0,w.adv),yz=cz-2.62,b=abs(sin(w.ph));ray(S,g=>rayFull(g,{t:l,...RAYQ,look:-.2,arm:'down',mood:'worry'}),.46,-.35);const cam=N.cam(44,-.05+.03*sin(w.ph),.98-b*.02,cz,.05+.02*sin(w.ph),.94,-.5);show(c,S,cam);const e=pj(cam,.46,1.5,-.35);soft(c,e[0],e[1],300,'255,196,120',.16);glassOver(c,l,.04);vig(c,.56,e[0],402);
 const f=pj(cam,-.74,0,yz),g=pj(cam,-.74,1,yz),s=(f[1]-g[1])/1000;c.save();c.globalAlpha=.5;sm(c,el(f[0]+20,f[1]+4,250*s,34*s,14),'rgba(3,4,14,.9)');c.restore();at(c,f[0]+sin(w.ph)*20,f[1],sin(w.ph)*.022,s,()=>guardStand(c,{t:l,walk:1,ph:w.ph,swing:sin(w.ph)*.95,turn:.3,rim:1,rimW:7,led:0}))});
// s37 down behind the desk, the red receiver stays over the edge
shot('s37',(c,l,d)=>{const S=hall({hook:0,chair:0,clock:[5,20,0]}),k=mv(l,d),a=said('s37','get')-.1,u=ss(P(l,a,a+.85));const cam=mixCam([26,-.05,1.5,1.15,.2,1.36,-1.8],[17.5,.08,1.36,1.05,.24,1.02,-1.8],.12*k+.88*ss(P(l,a-.05,a+1.1)));const y=lerp(0,-.645,u)+.012*sin(l*2)-.03*sin(PI*P(l,a+.8,a+1.2)),q=who(S,cam,'you',[.36,y,-1.86],g=>guardStand(g,{t:l,arm:'receiver',turn:lerp(-.25,-.65,u)+.2*sin(l*.9),shrug:.4*u,rim:1,rimSide:1}),{px:900});cord3(S,PH,q.at(-.15,1.38,.02),lerp(.1,.02,u)+.006*sin(l*3),30);show(c,S,cam);const e=pj(cam,...q.at(-.14,1.56,.05));soft(c,e[0],e[1],220,'255,110,70',.2);lampG(c,cam,430,.24);vig(c,.6,960,402)});
// ---------- a cut through the house ----------
const cutY=()=>once('y_cut',()=>cvs(1920,804,g=>{const S=hall({chair:0,clock:[5,30,0]}),cam=N.cam(36,-.2,.9,4.4,-.2,.9,-4),y0=pj(cam,0,0,-.2)[1],F=336;g.drawImage(N.render(S.s,cam,GR),0,0,1920,804,0,F+6-y0*.86,1920,804*.86);g.fillStyle='#0A0812';g.fillRect(0,F,1920,804);g.fillStyle='#98A2B8';g.fillRect(0,F,1920,10);g.fillStyle='#4A5268';g.fillRect(0,F+10,1920,34);for(let i=0;i<70;i++)sm(g,el(hsh(i)*1920,F+16+hsh(i,2)*22,4+hsh(i,3)*7,3+hsh(i,4)*4,7),i%2?'#5E6880':'#343B50');g.fillStyle='#141828';g.fillRect(0,F+44,1920,10);
 const B=F+54,E=772;g.fillStyle='#161C3A';g.fillRect(0,B,1920,E-B);for(let r=0;r<13;r++)for(let i=-1;i<22;i++){g.fillStyle=['#1C2446','#212B52','#182040'][floor(hsh(i,r)*3)];g.fillRect(i*92+(r%2)*46+2,B+2+r*30,88,26)}g.fillStyle='#2E385A';g.fillRect(0,B+18,1920,15);g.fillStyle='#46547E';g.fillRect(0,B+18,1920,4);for(let i=0;i<6;i++){g.fillStyle='#1C2440';g.fillRect(180+i*340,B+12,16,28)}g.fillStyle='#262E4E';g.fillRect(0,E,1920,60);g.fillStyle='#46527C';g.fillRect(0,E,1920,6);
 for(const[x,w,h,y1]of[[1540,150,130,E],[1705,100,84,E],[1580,90,70,E-130],[210,90,110,E],[90,110,80,E]]){const y=y1-h;pg(g,[[x,y],[x+w,y],[x+w,y1],[x,y1]],'#4A343A');pg(g,[[x,y],[x+w,y],[x+w,y+9],[x,y+9]],'#7A5850');g.strokeStyle='#1A1220';g.lineWidth=5;g.strokeRect(x,y,w,h);br(g,[[x+6,y1-6],[x+w-6,y+12]],7,'#2E2028',{flat:1})}}));
shot('s55',(c,l,d)=>{const f=said('s55','footsteps')-.3,r=said('s55','feet')+.1,k=mv(l,d),pb=ss(P(l,f-.35,f+.45)),z=lerp(lerp(1.42,1.36,P(l,0,f)),1.0+.03*P(l,f,d),pb),YX=1000,F=336,E=772,fy=lerp(402/1.38+4,402,pb);c.save();c.translate(960,402);c.scale(z,z);c.translate(-lerp(YX,970,pb),-fy);c.drawImage(cutY(),0,0);soft(c,YX,230,360,'255,190,110',.2);
 at(c,YX,F+5,0,.176,()=>guardStand(c,{t:l,nod:1.6*ss(P(l,f+.1,f+.7)),turn:lerp(.2,-.5,ss(P(l,f,f+.7))),shrug:.4*ss(P(l,f,f+.5)),rim:1,rimW:14}));
 const v=205,x=YX+(l-r)*v,al=ss(P(l,f-.2,f+.25));if(l>f-.3){c.save();soft(c,x,E-190,330,'255,214,150',.34);soft(c,x+112,E-197,90,'255,244,210',.8);c.save();c.globalCompositeOperation='screen';const G=c.createLinearGradient(x+60,0,x+760,0);G.addColorStop(0,'rgba(255,236,180,.8)');G.addColorStop(1,'rgba(255,220,150,0)');c.fillStyle=G;pathP(c,[[x+112,E-206],[x+800,E-350],[x+860,E],[x+460,E],[x+112,E-188]]);c.fill();c.restore();
  at(c,x,E,0,.205,()=>rayRun(c,{t:l,p:LAMP,dir:1,speed:.42,ph:(l-f)*3.4*1.02,on:0,rim:1,rimSide:1,rimW:16,rimCol:'#FFE2A8'}));c.restore();
  // each step shakes dust from the ceiling and light rings from the floor
  for(let i=0;i<9;i++){const t0=f+.15+i*.3,u=(l-t0)/.8;if(u<0||u>1)continue;const X=YX+(t0-r)*v;for(let q=0;q<9;q++){c.globalAlpha=.8*(1-u);c.fillStyle='#E4D6BC';const g=3+hsh(q,i+4)*4;c.fillRect(X+(hsh(q,i)-.5)*120,F+56+u*u*230*(.5+hsh(q,i+9)*.6),g,g)}c.globalAlpha=.7*(1-u);c.strokeStyle='#FFE2B4';c.lineWidth=5;c.lineCap='round';for(const s of[-1,1]){c.beginPath();c.arc(X,E,26+u*46,s>0?-.7:PI+.1,s>0?-.1:PI+.7);c.stroke()}c.globalAlpha=1}}
 // the basement is black until the first step
 if(al<1){c.fillStyle=`rgba(5,6,18,${.97*(1-al)})`;c.fillRect(-200,F+54,2400,600)}c.restore();vig(c,.5,1000,402)});
// ---------- you ----------
// s76 the head goes down, both elbows out, the jacket front is pulled
shot('s76',(c,l,d)=>{const S=hall({clock:[5,46,0],chair:0}),k=mv(l,d),p1=pulse(l,.55,.9),p2=pulse(l,1.8,1.3),pu=max(p1,p2),w=said('s76','why');const cam=mixCam([33,.35,1.35,-3.4,.0,1.05,-1.2],[30,.3,1.32,-3.35,-.02,1.05,-1.2],k);blur(c,S,cam,620);dark(c,.08);lampG(c,cam,560,.3);const X=lerp(960,950,k),Y=lerp(410,396,k),s=lerp(1.16,1.24,k),j=GK.jk(NIGHT),o=.35+.65*pu;
 // the two halves of the front, pulled away from the body, orange inside
 at(c,X,Y,0,s,()=>{for(const m of[-1,1])at(c,0,0,0,[m,1],()=>{const x=lerp(280,372,o);sm(c,[[200,170],[x-26,250],[x+10,330],[x+4,470],[x-30,560],[220,600]],j.k);sm(c,[[200,176],[x-32,256],[x+1,332],[x-5,466],[x-36,550],[220,590]],m<0?j.l:j.c);sm(c,[[200,300],[x-40,320],[x-22,400],[x-30,470],[x-56,540],[220,580]],j.o)})});
 you(c,X,Y,s,{t:l,arm:['collar','collar'],pull:o,nod:lerp(2.4,4.4,ss(P(l,.1,.7)))+.7*pu,turn:.28*sin(l*1.1+.4),shrug:.3*pu,rim:1});dust(c,l,26,'#FFD9A0',[300,60,1100,420]);vig(c,.6)});
// s48 the lie: radio up, the receiver pressed to the chest, low behind the desk
shot('s48',(c,l,d)=>{const S=hall({hook:0,chair:0,clock:[5,20,20]}),k=mv(l,d),a=said('s48','it’s'),on=l<a-.2?.95:.35+.3*exp(-(l-a));const cam=N.cam(40,-.1,.62,-3.35,-.02,.62,-1.0);blur(c,S,cam,720);dark(c,.14);lampG(c,cam,420,.2);const X=lerp(1010,995,k),Y=lerp(306,300,k),s=lerp(.9,.95,k),jt=sin(l*21)*1.4,pr=3*sin(l*2.1);
 at(c,X+jt,Y,0,s,()=>{GK.coil(c,[[-430,500],[-470,570],[-420,650],[-460,800]],NIGHT,{w:32,step:16,lw:9});at(c,-318+pr,392,-.42,.52,()=>GK.handset(c,GK.REDP(LAMP)))});
 you(c,X+jt,Y,s,{t:l,armL:'collar',pull:.9+.1*sin(l*2.1),armR:'radio',led:on,turn:lerp(.15,.62,ss(P(l,.05,.6))),shrug:.7+.3*pulse(l,.25,.6),nod:1.2,rim:.95});soft(c,X+180*s,Y-140*s,380,'255,50,40',.28*on);vig(c,.6,960,400)});
// s118 the arrow over the elevator
shot('s118',(c,l,d)=>{const a=said('s118','light')-.05,on=l<a?0:l<a+.09?.9:l<a+.2?.25:1,S=hall({hook:0,rec:1,chair:0,clock:[5,57,0],sky:.2}),k=mv(l,d);S.arrow(on);S.neon(.5);const cam=mixCam([52,1.5,1.4,-1.75,2.5,1.8,-4.2],[46,1.52,1.4,-1.8,2.52,1.9,-4.2],k);show(c,S,cam);steel(c,cam,l,.8);
 const A=pj(cam,2.38,2.86,-4.02),B=pj(cam,2.92,2.62,-4.02),w=B[0]-A[0],h=B[1]-A[1],n=on?max(1,7-floor(6.99*P(l,a+.5,d-.1))):0;pg(c,[[A[0]-8,A[1]-8],[B[0]+8,A[1]-8],[B[0]+8,B[1]+8],[A[0]-8,B[1]+8]],'#8A5C26');pg(c,[[A[0],A[1]],[B[0],A[1]],[B[0],B[1]],[A[0],B[1]]],'#0C0E18');const cx=(A[0]+B[0])/2,cy=(A[1]+B[1])/2,col=on>.5?'#FFB45A':'#3A2A2A';pg(c,[[A[0]+w*.14,cy-h*.2],[A[0]+w*.42,cy-h*.2],[A[0]+w*.28,cy+h*.26]],col);if(n){c.fillStyle=col;LGf(c,h*.92,0);c.textAlign='center';c.textBaseline='middle';c.fillText(n,A[0]+w*.7,cy+h*.05);soft(c,cx,cy,460,'255,150,60',.42*on)}
 const e=pj(cam,2.65,1.2,-4.1);soft(c,e[0],e[1],480,'140,180,255',.2);vig(c,.56,cx,402);you(c,lerp(520,500,k),lerp(470,490,k),1.18,{t:l,turn:.42,nod:lerp(0,-.7,ss(P(l,a,a+.6))),shrug:.4*ss(P(l,a,a+.6)),rim:.9})});
