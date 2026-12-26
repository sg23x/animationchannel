// notes of the owner, 24 December 5:20 pm: no flat side views
import{shot,said,N,T,soft,vig,dust,once,stairwell,basementDoor,guardBack,jacketSleeve,GK}from'/library/stage.js';
const O={con:1.1,sat:1.08},pic=(c,S,cam,o={})=>c.drawImage(N.render(S.s,cam,{...O,...o}),0,0);
const cm=(a,b,k,sh=[0,0])=>{const q=a.map((v,i)=>lerp(v,(b||a)[i],k));q[4]+=sh[0];q[5]+=sh[1];return N.cam(...q)};
const pr=(cam,x,y,z)=>{cam.updateMatrixWorld();const v=new T.Vector3(x,y,z).applyMatrix4(cam.matrixWorldInverse),d=-v.z,f=402/Math.tan(cam.fov*PI/360);return[960+v.x*f/d,402-v.y*f/d,f/d]};
const clear=S=>{for(const k in S.cs||{})S.cs[k].m.visible=false};
const shade=(c,a,col='4,5,16')=>{c.fillStyle=`rgba(${col},${a})`;c.fillRect(0,0,1920,804)};
const bas=(S,l,o={})=>{clear(S);S.lamp(o.lamp??1);S.bulb(l+(o.t0||0),o.w??.35);S.door(o.door??0);S.lock(o.lock??0)};
const way=(S,u,w=.16)=>{let x=0,y=0,z=0,cx=0,cz=0;for(let i=-3;i<=3;i++){const p=S.path(u+i*w/3);x+=p[0]/7;y+=p[1]/7;z+=p[2]/7;cx+=cos(p[3])/7;cz+=sin(p[3])/7}return[x,y,z,atan2(cz,cx)]};
// ---------- the lock, front view. v 0 open .. 1 locked (lever), b 0..1 bolt, h 0..1 how far your hand is away ----------
const enamel=(c,x,y,w,h,f,d,t,sz)=>{c.fillStyle='#14121C';c.beginPath();c.roundRect(x-w/2-7,y-h/2-7,w+14,h+14,16);c.fill();c.fillStyle=f;c.beginPath();c.roundRect(x-w/2,y-h/2,w,h,11);c.fill();c.strokeStyle='#FFF6E0';c.lineWidth=5;c.beginPath();c.roundRect(x-w/2+8,y-h/2+8,w-16,h-16,7);c.stroke();c.save();c.font=sz+'px "League Gothic"';c.letterSpacing='3px';c.textAlign='center';c.textBaseline='middle';const m=c.measureText(t).width;c.fillStyle='#FFFFFF';at(c,x+1,y+4,0,[(w-28)/m,1],()=>c.fillText(t,0,0));c.restore()};
const fist=(c,p=LAMP)=>{const S=GK.skY(p);jacketSleeve(c,{x:196,y:0,r:0,w:104,p,over:0,len:1800});for(let i=0;i<4;i++)fing(c,[[70,-62+i*42],[6,-70+i*43],[-50+[6,0,2,10][i],-60+i*42],[-40+[6,0,2,10][i],-46+i*42]],48,42,S,{nail:0,crease:[.5]});const M=[[14,-84],[70,-98],[150,-78],[214,-60],[214,60],[140,92],[60,94],[22,70],[34,20],[24,-30]];sm(c,M,S.sk);clipP(c,M,()=>{sm(c,[[0,40],[70,46],[230,14],[230,130],[0,130]],S.sh);sm(c,[[20,-82],[72,-94],[150,-74],[210,-56],[120,-46],[50,-60]],S.lt)},1);for(let i=0;i<3;i++)br(c,[[14,-42+i*42],[40,-40+i*42],[72,-36+i*40]],5,S.ol||S.dp);fing(c,[[104,-70],[46,-106],[-26,-100]],48,40,S,{nail:0,crease:[.55]});jacketSleeve(c,{x:196,y:0,r:0,w:104,p,over:22,len:1800})};
const steelBg=()=>once('z1_steel',()=>cvs(2100,900,g=>{const r=rng(17),k='#14121C';g.translate(90,48);
 // wall, frame, gap, door leaf
 g.fillStyle='#8A6248';g.fillRect(1600,-60,500,1000);for(let j=0;j<6;j++)for(let i=0;i<3;i++){const x=1600+i*250-(j%2)*120,y=-50+j*160;pg(g,[[x+7,y+7],[x+240,y+5],[x+241,y+150],[x+6,y+152]],['#A2765A','#94694E','#AD8164'][(i+j*2)%3]);pg(g,[[x+7,y+7],[x+240,y+5],[x+238,y+20],[x+9,y+22]],'#C4977A')}pg(g,[[1590,-60],[1660,-60],[1660,900],[1590,900]],'rgba(20,8,20,.4)');
 pg(g,[[1366,-60],[1606,-60],[1606,900],[1366,900]],k);pg(g,[[1400,-60],[1596,-60],[1596,900],[1400,900]],'#56636F');pg(g,[[1400,-60],[1424,-60],[1424,900],[1400,900]],'#93A2AE');pg(g,[[1560,-60],[1596,-60],[1596,900],[1560,900]],'#36404C');
 pg(g,[[-100,-60],[1366,-60],[1366,900],[-100,900]],'#8D8778');pg(g,[[1000,-60],[1366,-60],[1366,900],[820,900]],'#7C7669');for(let i=0;i<70;i++){g.globalAlpha=.16;br(g,[[r()*1300-60,r()*860],[r()*1300-60,r()*860]],2+r()*3,i%2?'#4E4A44':'#C9C0A8',{flat:1})}g.globalAlpha=1;pg(g,[[1330,-60],[1366,-60],[1366,900],[1330,900]],'#C4B690');br(g,[[1330,-60],[1330,900]],5,k,{flat:1});for(let i=0;i<4;i++){sm(g,el(1290,40+i*250,17,17,14),k);sm(g,el(1288,38+i*250,12,12,14),'#B4AC98')}
 // round plate
 sm(g,el(712,444,396,396,40),'rgba(10,6,16,.4)');sm(g,el(690,420,396,396,40),k);sm(g,el(690,420,386,386,40),'#5E6C78');clipP(g,el(690,420,386,386,40),()=>{pg(g,[[200,-60],[560,-60],[260,900],[200,900]],'#8496A4');pg(g,[[900,-60],[1200,-60],[1200,900],[700,900]],'#4A5662')},1);sm(g,el(690,420,340,340,40),'#6E7E8C');clipP(g,el(690,420,340,340,40),()=>{pg(g,[[250,-60],[620,-60],[380,900],[250,900]],'#7E90A0')},1);for(let i=0;i<8;i++){const a=PI/8+i*PI/4,x=690+cos(a)*363,y=420+sin(a)*363;sm(g,el(x,y,15,15,12),k);sm(g,el(x-1,y-2,10,10,12),'#B4C2CE')}
 // the way of the lever: a groove from the green word to the red one
 g.strokeStyle='#39444F';g.lineWidth=26;g.lineCap='round';g.beginPath();g.arc(690,420,150,-PI/2,0);g.stroke();
 // rail for the bolt
 pg(g,[[1092,352],[1336,352],[1336,488],[1092,488]],k);pg(g,[[1100,360],[1330,360],[1330,480],[1100,480]],'#2C3440')}));
const lock=(c,l,{v=0,b=0,h=1,jx=0,jy=0,z=1})=>{const k='#14121C';c.save();c.translate(960+jx,402+jy);c.scale(z,z);c.translate(-960,-402);c.drawImage(steelBg(),-90,-48);
 // hole of the bracket, the bolt, then the straps over it
 pg(c,[[1410,330],[1632,330],[1632,510],[1410,510]],k);pg(c,[[1418,338],[1624,338],[1624,502],[1418,502]],'#46525E');pg(c,[[1418,368],[1596,368],[1596,472],[1418,472]],'#07060C');
 const X=lerp(1326,1578,b);pg(c,[[1096,366],[X+7,366],[X+7,474],[1096,474]],k);pg(c,[[1100,373],[X,373],[X,467],[1100,467]],'#D3DCE6');pg(c,[[1100,373],[X,373],[X,398],[1100,398]],'#FFFFFF');pg(c,[[1100,444],[X,444],[X,467],[1100,467]],'#8794A4');pg(c,[[X-16,373],[X,373],[X,467],[X-16,467]],'#A9B6C4');
 for(const y of[338,470]){pg(c,[[1412,y-4],[1630,y-4],[1630,y+36],[1412,y+36]],k);pg(c,[[1418,y],[1624,y],[1624,y+30],[1418,y+30]],'#8C9AA8');pg(c,[[1418,y],[1624,y],[1624,y+9],[1418,y+9]],'#C9D5E0');for(const x of[1444,1600])sm(c,el(x,y+16,9,9,10),k)}pg(c,[[1590,334],[1634,334],[1634,506],[1590,506]],k);pg(c,[[1596,338],[1628,338],[1628,502],[1596,502]],'#7C8A98');
 for(const x of[1150,1262]){pg(c,[[x-22,344],[x+22,344],[x+22,496],[x-22,496]],k);pg(c,[[x-16,350],[x+16,350],[x+16,490],[x-16,490]],'#6E7E8C');pg(c,[[x-16,350],[x-6,350],[x-6,490],[x-16,490]],'#A9B8C6')}
 enamel(c,690,86,212,96,'#1E8E4C','',"OPEN",92);enamel(c,1007,420,152,96,'#C8281E','','LOCKED',86);
 // little lamp
 const on=b>.85,col=on?'#FF3B30':'#3FE07A';sm(c,el(1230,190,60,60,24),k);sm(c,el(1230,190,50,50,24),'#56636F');sm(c,el(1230,190,37,37,22),col);sm(c,el(1218,176,12,9,10),'#FFFFFF');soft(c,1230,190,on?270:230,on?'255,60,44':'70,240,130',.5+.06*sin(l*7));
 // lever: hub, arm, ball at its end
 const a=v*PI/2;at(c,690,420,a,1,()=>{c.save();c.translate(cos(a)*14+sin(a)*16,-sin(a)*14+cos(a)*16);sm(c,[[-34,20],[-28,-190],[28,-190],[34,20]],'rgba(8,4,14,.42)');c.restore();sm(c,el(0,0,74,74,26),k);sm(c,el(0,0,65,65,26),'#C9601A');pg(c,[[-39,10],[-31,-170],[31,-170],[39,10]],k);pg(c,[[-32,10],[-25,-170],[25,-170],[32,10]],'#FF8A24');pg(c,[[-32,10],[-25,-186],[-10,-186],[-12,10]],'#FFC26A');pg(c,[[14,10],[11,-186],[25,-186],[32,10]],'#D2661A');sm(c,el(0,-174,49,49,22),k);sm(c,el(0,-174,41,41,22),'#FF8A24');sm(c,el(-12,-188,15,12,12),'#FFE0A8');sm(c,el(0,0,30,30,18),k);sm(c,el(0,0,22,22,18),'#FFC26A')});
 // one hand on the ball, the arm leaves at the lower edge
 if(h<1){const R=lerp(176,142,v),x=690+sin(a)*R,y=420-cos(a)*R,an=lerp(lerp(2.72,1.6,ss(P(v,.02,.42))),1.74,ss(P(v,.5,1))),e=h*h*(3-2*h)*900;at(c,x+cos(an)*e,y+sin(an)*e,an,.74,()=>fist(c))}
 c.restore()};
// turns it between t0 and t1. back 1: from LOCKED to OPEN
const turnIt=(c,l,d,t0,t1,back)=>{const u=.08*ss(P(l,t0-.2,t0))+.92*pow(P(l,t0,t1),1.7),v=back?1-ss(P(l,t0-.1,t1)):u,b=back?1-ss(P(v,.95,.35)):pow(P(v,.5,1),1.4),hit=l>t1?exp(-(l-t1)*9)*sin(l*85)*(back?6:13):0,tr=l>t0&&l<t1?sin(l*62)*1.8:0,h=l<t0?1-ss(P(l,back?-.25:-.1,back?t0-.12:.5)):ss(P(l,t1+.22,t1+.75));
 lock(c,l,{v,b,h:min(h,1),jx:tr+hit,jy:hit*.4,z:lerp(1.0,1.045,ss(l/d))});if(l>t1&&!back){const q=1-P(l,t1,t1+.45);soft(c,1590,420,330,'255,236,190',.7*q);for(let i=0;i<9;i++){const w=(l-t1),n=i*.7-2.4;if(w<.5)br(c,[[1590+cos(n)*(60+w*420),420+sin(n)*(60+w*420)],[1590+cos(n)*(96+w*560),420+sin(n)*(96+w*560)]],7*q,'#FFE6A8')}}
 soft(c,240,-40,1200,'255,190,110',.22+.02*sin(l*3));vig(c,.5,980,410)};
shot('s71',(c,l,d)=>turnIt(c,l,d,said('s71','turn')-.05,said('s71','lock')+.16,0));
// s100 down the real stairs, then the lock back
const runIt=(c,l,q)=>{const S=stairwell(),k=l/q,u=lerp(6.15,3.6,k),p0=way(S,u+.62,.34),p=way(S,u-.38,.42);S.view('run',p[1]+.9);S.dark(p[1]-.6,1.2);clear(S);const n=l*3.1,bo=.075*abs(sin(n*PI)),sw=sin(n*PI),cam=N.cam(60,p0[0]*.98,p0[1]+1.72+bo,p0[2]*.98,p[0],p[1]+.7,p[2],.018*sw);pic(c,S,cam);const g=c.createLinearGradient(0,420,0,804);g.addColorStop(0,'rgba(2,3,10,0)');g.addColorStop(1,'rgba(2,3,10,.8)');c.fillStyle=g;c.fillRect(0,0,1920,804);
 at(c,lerp(1180,1130,k)+sw*26,455-bo*560,sw*.045,.98,()=>guardBack(c,{t:l,swing:1.15*sw,runA:.8,turn:-.12+.08*sin(l*2),nod:.5,shrug:.25,led:.3,rim:1,rimCol:'#DCF2FF',rimSide:1}));vig(c,.6,900,330)};
shot('s100',(c,l,d)=>{const q=said('s100','and')-.05;if(l<q)runIt(c,l,q);else turnIt(c,l-q,d-q,said('s100','turn')-q+.05,said('s100','lock')-q+.35,1)});
// s72 you listen at the steel, the lock beside you
shot('s72',(c,l,d)=>{const S=basementDoor(),k=ss(l/d),ln=ss(P(l,.1,.9));bas(S,l*.6,{w:.12,lock:1});const cam=cm([31,-.02,1.42,-.42,-.07,1.24,-2],[28,.0,1.4,-.5,-.05,1.22,-2],k);pic(c,S,cam);at(c,lerp(585,610,ln),lerp(436,446,ln),lerp(.02,.1,ln),1.2,()=>guardBack(c,{t:l*.45,turn:lerp(.2,.75,ln),nod:.4,shrug:.35*ln,led:.15,rimSide:1,rim:1,rimCol:'#FFD08A'}));const q=pr(cam,.155,1.08,-1.9);soft(c,q[0],q[1],340,'255,200,120',.16);vig(c,.6,1080,400)});
