// ltk-009, the simple story, part a: lines 1 to 18
import*as K from'./kit.js';const{shot,D,DP,DN,N,CO,LA,MA,said,holds,toHand,voice,moods,arms,put,ink,line,tube,rr,ov,poly,sp,text,INK,dark,light,ALL,BELOW,BIRD,BLOW,BLUELIGHT,BOAT,BOLTS,BUS,CAL,CAPS,CARD,CASE,CASECH,CC,CLAP,CROWD,DADK,DOG,DRIPS,DUO,EATS,DESKTV,FEET,FIGHT,FOLK,GIANT,GOAT,HILL,INBED,INWATER,LADDER,LADY2,LIVE,LR,MAP,MITT,NB,NIGHT,NIGHTBED,OLD4,PARK,PLAN,RAFT,ROOF,SCHOOL,SIDEPOOL,SILL,SITD,SMALL,SPLASH,STORM,SUNH,SUNH2,SUNLIGHT,SUNM,TE,TESTP,THIEF,THUMB,TORN,TOWER,TOWER2,TOWERS,TREE,TVF,TW,TWO,TWR,WIND,Y,bagP,bellP,bowP,cam,cardP,cl,cornerP,dark2,flake,goat,keyP,lockers,mapP,micP,pool,raft,rain,snowF,snowmanP,studio,suitcase,tcloud,town,tsun,tube2,tube3,umbP,waterfall,whistleP,windowView}=K;
const COL={flake:'#fff'},UP={r:'up',l_:'up'},clapH=(l,p=0,y=-190)=>{const a=14+abs(sin(l*11+p))*28;return{r:[a,y,-1.35,'open'],l_:[-a,y,-1.8,'open']}};
const HOOD={as:'you'};

// ===== hook
const WET=(S,l)=>S.over(c=>{for(let i=0;i<9;i++){const u=(l*1.1+hsh(i))%1;c.fillStyle='#8FD8FA';c.strokeStyle=INK;c.lineWidth=2.5;const q=ov(i%2?848+i*3:1056+i*3,330+u*330,7,12);c.fill(q);c.stroke(q)}});
shot('1a',(S,l,d)=>{PARK(S);D(S,960,1000,{s:1.16,mood:'happy',talk:voice(S),look:[0,0],...K.holds(S,'card','dad',960,1000,'r',1215,596,c=>{c.scale(1.12,1.12);K.cardP(c,'sun')},{s:1.16})});GIANT(S,960,lerp(-40,70,ss(P(l,0,d-.1))),'rock',c=>put(c,0,40,0,2.8,c=>tcloud(c,1,'#7288B4')),{k:1.15,hy:-140});TVF(S);S.cam([960,440,.88],[960,430,.9])});
shot('1b',(S,l,d)=>{const q=said(S,'squeeze'),k=ss(P(l,q,q+.3));INBED(S,{mood:'laugh',r:[...toHand(S,470,902,640,690),-.6,'fist'],look:[.7,.5]});S.over(c=>{c.translate(660,700);c.scale(1+.12*k,1-.25*k);tcloud(c,.72,'#7288B4')});if(l>q+.25)S.over(c=>{c.translate(660,722);c.scale(.25,.25);waterfall(c,l,150,330)});cam(S,540,640,1.75)});
shot('5a',(S,l,d)=>{const w=said(S,'SUNNY');PARK(S);D(S,960,1000,{s:1.16,mood:moods(l,[0,'happy'],[.3,'shock']),talk:voice(S),noBlink:1,...K.holds(S,'card','dad',960,1000,'r',1215,596,c=>{c.scale(1.12,1.12);K.cardP(c,'sun')},{s:1.16})});GIANT(S,960,75,'rock',c=>put(c,0,40,0,[2.8,2.8-.7*ss(P(l,.05,.35))],c=>tcloud(c,1,'#7288B4')),{k:1.15,hy:-140});if(l>.22)S.over(c=>{c.translate(960,196);waterfall(c,l,170,126)});K.WORD(S,'SUNNY?!',{t:w,x:470,y:600,size:190,a:-.1});S.shake(.25,8,3);TVF(S);S.cam([960,440,.92],[960,440,.98])});
shot('6a',(S,l,d)=>{PARK(S);CROWD(S,960,FOLK,['shock','wow'],[-.7,-.1],{noBlink:1});cam(S,960,640,1.2)});
shot('6b',(S,l,d)=>{LIVE(S,{mood:moods(l,[0,'shock'],[.5,'sus']),look:[0,lerp(0,-1,ss(P(l,.2,.7)))],nod:-.4*ss(P(l,.2,.7))});WET(S,l);cam(S,960,440,1.7,1.02)});
const TVROOM=(S,l,y={},da={})=>{K.bedroom(S,{bx:-400,bed:0});S.item(700,c=>{ink(c,rr(1090,330,560,440,26),'#2B2440',{lw:9});ink(c,rr(1120,360,500,380,12),'#8FD0F5',{lw:6,sh:0})});S.person('dad',1370,1010,{as:'dadw',s:.92,mood:'happy',zy:701,noSh:1,ok:'in the TV',...da});S.item(702,c=>{ink(c,rr(1090,738,560,34,12),'#2B2440',{lw:8});ink(c,rr(1050,772,640,270,14),'#C98A4F',{lw:9,hi:.2});ink(c,rr(1080,810,280,190,8),'#B5743F',{lw:6});ink(c,rr(1380,810,280,190,8),'#B5743F',{lw:6});ink(c,ov(1336,905,11),'#FFD34D',{lw:4});ink(c,ov(1404,905,11),'#FFD34D',{lw:4})});Y(S,760,965,{mood:'ok',look:[.8,-.2],t:.3,...y})};
shot('107a',(S,l,d)=>{TVROOM(S,l,{mood:'smirk',look:[.8,-.2]});cam(S,1080,620,1.25)});
shot('107b',(S,l,d)=>{LIVE(S,{mood:'proud'});K.fxAt(S,1010,430,c=>K.shine&&K.shine(c,l-.15));cam(S,960,440,2.0)});
shot('107c',(S,l,d)=>{INBED(S,{mood:moods(l,[0,'ok'],[.25,'shock']),r:[...toHand(S,470,902,640,690),-.6,'fist'],look:[.6,.6]});S.over(c=>{c.translate(660,700);tcloud(c,.5,'#7288B4');c.translate(0,20);c.scale(.25,.25);waterfall(c,l,150,300)});cam(S,540,640,2.0)});
shot('108a',(S,l,d)=>{CAL(S,[],{c:.2});S.cam([1140,560,1.2],[1380,570,1.6])});
shot('108b',(S,l,d)=>{studio(S,{});DESKTV(S);D(S,960,985,{mood:'proud',look:[0,0]});cam(S,960,600,1.25)});
shot('108c',(S,l,d)=>{studio(S,{});DESKTV(S);GOAT(S,960,985,{s:1.25,tie:1,still:l<.3?1:0,mouth:0});K.fxAt(S,960,560,c=>{for(let i=0;i<9;i++){const a=i*.7,u=P(l,0,.35),r=120+u*260;c.fillStyle=`rgba(255,255,255,${.9*(1-u)})`;c.fill(ov(cos(a)*r,sin(a)*r*.7,46*(1-u*.4)))}});cam(S,960,600,1.25)});
// ===== why
shot('9a',(S,l,d)=>{K.bedroom(S,{});CASE(S,520,985,0,{crack:1,s:.95});S.cam([620,820,1.7],[560,850,2.0])});
shot('9b',(S,l,d)=>{MAP(S,{clouds:[[560+sin(l)*10,330,1.1],[1210-sin(l)*10,420,.9],[1420,250,.8]],sun:[900,220,1.1]});S.cam([960,540,1.0],[960,530,1.12])});
shot('10a',(S,l,d)=>{K.bedroom(S,{bx:-60});CASE(S,960,1000,0,{s:1.3,key:1,open:2});K.fxAt(S,985,880,c=>K.shine&&K.shine(c,l-.1));cam(S,960,850,2.0)});
shot('10b',(S,l,d)=>{const x=lerp(600,860,ss(P(l,.05,.9)));MAP(S,{clouds:[[x,520,1.5,'#B9C4DA']],sun:[1300,260,1]});SMALL(S,x+150,560,'paper');cam(S,960,540,1.06)});
shot('10c',(S,l,d)=>{town(S,{clear:1});const x=lerp(620,1040,ss(P(l,0,d)));S.prop('big',x,960,700,c=>tcloud(c,4.4,'#B9C4DA'),{mv:'flies',ok:'the cloud that your finger pushes'});cam(S,900,520,1.1)});
const KIDS=(S,L,f)=>L.forEach(([id,x],i)=>{S.person(id,x,985,{mood:'ok',look:[0,-.3],...f(id,i)});K.desk(S,'dk'+i,x,1035)});
shot('12a',(S,l,d)=>{K.classroom(S,{board:['BIG TEST','ON FRIDAY'],bs:104});TE(S,420,945,{mood:'happy',talk:0,look:[.6,0],r:[200,-420,-.4,'point']});cam(S,860,420,1.25)});
shot('12b',(S,l,d)=>{K.classroom(S,{board:['BIG TEST','ON FRIDAY'],bs:104});Y(S,960,985,{mood:moods(l,[0,'ok'],[.35,'shock']),look:[0,0]});K.desk(S,'dk',960,1035);cam(S,960,640,1.9)});
shot('13a',(S,l,d)=>{K.classroom(S,{board:['IT IS ABOUT','','THE WEATHER'],bs:88});TE(S,965,960,{s:1.12,mood:'happy',talk:1,look:[0,0],r:'out',l_:'hip'});cam(S,960,440,1.35)});
shot('13b',(S,l,d)=>{K.classroom(S,{board:['IT IS ABOUT'],bs:88});Y(S,520,985,{mood:'soft',look:[-1,-.4],t:-.7,l_:'chin'});K.desk(S,'dk',520,1035);cam(S,440,620,1.75)});
shot('14a',(S,l,d)=>{PLAN(S,P(l,.05,.7)+P(l,said(S,'no'),said(S,'no')+.6));cam(S,800,580,1.05)});
shot('14b',(S,l,d)=>{PLAN(S,2+P(l,.75,1.35));cam(S,1130,580,1.12)});
// ===== Monday
shot('115a',(S,l,d)=>{const n=1+floor(P(l,said(S,'four')-.1,d-.2)*4);CAL(S,[],{c:0});S.over(c=>{for(let i=0;i<min(n,4);i++)put(c,452+i*254,650,0,1,c=>{ink(c,ov(0,0,62),'#4FA9E2',{lw:7});text(c,String(4-i),0,6,86,'#fff',{f:'Lucky',edge:0})})});S.cam([960,560,1.0],[990,560,1.1])});
shot('115b',(S,l,d)=>{K.bedroom(S,{bx:-400,bed:0});CASECH(S,1160,965,{open:1});Y(S,800,965,{mood:'smirk',look:[.7,.3],t:.4,r:arms(l,[0,'down'],[.15,'front',.25],[.8,'hip',.25]),l_:arms(l,[0,'down'],[.15,'cross',.25],[.8,'hip',.25])});cam(S,970,660,1.6)});
shot('15a',(S,l,d)=>{MAP(S,{clouds:[[640,360,1.2,'#7288B4'],[1230,340,1.1,'#7288B4'],[940,560,1.5+.1*sin(l*9),'#667DAA']]});S.over(c=>{c.translate(940,600);c.scale(.6,.6);waterfall(c,l,190,260)});SMALL(S,980,540,'rock');cam(S,960,540,1.06)});
shot('15b',(S,l,d)=>{town(S,{clear:1});K.dim(S,.16);S.over(c=>{for(let i=0;i<9;i++)put(c,-100+i*260+sin(l+i)*12,90+hsh(i)*80,0,3,c=>tcloud(c,1,'#7288B4'))});rain(S,1.6,'#8FD8FA');cam(S,960,560,1.1)});
shot('15c',(S,l,d)=>{K.bedroom(S,{});Y(S,960,960,{mood:'proud',r:[190,-250,-.3,'open'],look:[.7,-.1]});DRIPS(S,1190,650,6,150);DRIPS(S,1150,660,5,130);cam(S,1000,620,1.8)});
shot('16a',(S,l,d)=>{SCHOOL(S,{sign:'OPEN'});K.dim(S,.2);S.over(c=>{for(let i=0;i<9;i++)put(c,-100+i*260+sin(l+i)*12,40+hsh(i)*60,0,3,c=>tcloud(c,1,'#7288B4'))});rain(S,1.6,'#8FD8FA');S.cam([960,520,1.05],[1060,520,1.3])});
const CLASSRAIN=(S,l,o={})=>{K.classroom(S,{board:['4 DAYS','TO THE TEST'],bs:96})};
shot('17a',(S,l,d)=>{CLASSRAIN(S,l);TE(S,960,900,{mood:'happy',talk:voice(S),...holds(S,'um','teach',960,900,'r',1130,560,c=>umbP(c,'#8E5BC0'))});for(const[id,x,k]of[['kid1',430,'#FFC531'],['wom1',0,0],['kid2',1500,'#4FA9E2']])if(k){S.person(id,x,1010,{mood:'sus',look:[.3*(x<900?1:-1),-.4],...holds(S,'u'+id,id,x,1010,'r',x+110,760,c=>umbP(c,k))})}S.over(c=>{for(let i=0;i<14;i++){const u=(l*1.3+hsh(i))%1,x=150+hsh(i,3)*1650;c.fillStyle='#8FD8FA';c.strokeStyle=INK;c.lineWidth=3;const q=ov(x,60+u*900,6,11);c.fill(q);c.stroke(q)}});cam(S,960,560,1.12)});
shot('17b',(S,l,d)=>{CLASSRAIN(S,l);Y(S,960,985,{mood:moods(l,[0,'smirk'],[.35,'shock']),look:[0,0]});K.desk(S,'dk',960,1035);S.over(c=>{c.fillStyle='rgba(143,216,250,.75)';c.fill(sp([[-400,1010],[400,1002],[960,1014],[1600,1002],[2400,1010],[2400,1700],[-400,1700]]));put(c,lerp(700,1050,l/d),1004,sin(l*3)*.08,1,c=>{ink(c,poly([[-70,-10],[70,-10],[44,24],[-44,24]]),'#fff',{lw:6});ink(c,poly([[-34,-10],[0,-70],[34,-10]]),'#F4F7FF',{lw:6})})});cam(S,960,770,1.5)});
const KIT=(S,o={})=>K.kitchen(S,o),SLEEVE=(S,y={},da={})=>{KIT(S);DN(S,1230,955,{mood:'sus',look:[-.8,.5],t:-.3,...da});Y(S,760,965,{mood:'happy',look:[.8,-.4],t:.3,r:[130,-210,.9,'open'],...y});DRIPS(S,885,745,6,190)};
shot('18a',(S,l,d)=>{SLEEVE(S);cam(S,980,600,1.4)});
shot('18b',(S,l,d)=>{SLEEVE(S);cam(S,1230,440,2.3)});
shot('18c',(S,l,d)=>{SLEEVE(S,{mood:'happy',noBlink:1});cam(S,790,640,2.0)});
shot('118a',(S,l,d)=>{const q=said(S,'shut')+.12;K.bedroom(S,{night:1,bx:-400,bed:0});const sh=l>q;CASE(S,960,1000,0,{open:sh?0:2,s:1.5,key:1});S.glow(1062,[400,300,1520,1080],c=>{const y=sh?800:lerp(520,790,P(l,q-.45,q)**2);for(const s of[-1,1])put(c,960+s*210,y,0,[s*-.62,.62],c=>K.bigHand(c,'paper',{th:-.6}))});if(!sh)BLUELIGHT(S,960,760,1,600);S.shake(q,8,8);cam(S,960,780,1.45)});
shot('118b',(S,l,d)=>{town(S,{t:'night',clear:1});const u=ss(P(l,.1,.8));S.over(c=>{for(let i=0;i<8;i++)put(c,-100+i*290+(i<4?-1:1)*u*700,110+hsh(i)*70,0,2.6,c=>tcloud(c,1,'#5A6590'))});if(u<.95)rain(S,1.4*(1-u),'#8FD8FA');cam(S,960,540,1.06)});
