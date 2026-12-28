// ltk-009, the simple story, part d: lines 70 to 91
import{wdrop}from'/library/toon/frizzo.js';import*as K from'./kit.js';const PUDDLE=K.PUDDLE;const{shot,D,DP,DN,N,CO,LA,MA,said,holds,toHand,voice,moods,arms,put,ink,line,tube,rr,ov,poly,sp,text,INK,dark,light,ALL,BELOW,BIRD,BLOW,BLUELIGHT,BOAT,BOLTS,BUS,CAL,CAPS,CARD,CASE,CASECH,CC,CLAP,CROWD,DADK,DOG,DRIPS,DUO,EATS,DESKTV,FEET,FIGHT,FOLK,GIANT,GOAT,HILL,INBED,INWATER,LADDER,LADY2,LIVE,LR,MAP,MITT,NB,NIGHT,NIGHTBED,OLD4,PARK,PLAN,RAFT,ROOF,SCHOOL,SIDEPOOL,SILL,SITD,SMALL,SPLASH,STORM,SUNH,SUNH2,SUNLIGHT,SUNM,TE,TESTP,THIEF,THUMB,TORN,TOWER,TOWER2,TOWERS,TREE,TVF,TW,TWO,TWR,WIND,Y,bagP,bellP,bowP,cam,cardP,cl,cornerP,dark2,flake,goat,keyP,lockers,mapP,micP,pool,raft,rain,snowF,snowmanP,studio,suitcase,tcloud,town,tsun,tube2,tube3,umbP,waterfall,whistleP,windowView}=K;
const COL={flake:'#fff'},UP={r:'up',l_:'up'},clapH=(l,p=0,y=-190)=>{const a=14+abs(sin(l*11+p))*28;return{r:[a,y,-1.35,'open'],l_:[-a,y,-1.8,'open']}};
const HOOD={as:'you'};


// ===== the test
const DESKY=(S,y={},o={})=>{K.classroom(S,{board:['TEST'],bs:150});if(o.kids!==0)for(const[id,x]of[['kid1',400],['kid2',1520]]){S.person(id,x,955,{mood:'focus',look:[0,.7],nod:.3,...o.k});K.desk(S,'d'+id,x,1000)}Y(S,960,985,{as:'you',mood:'ok',look:[0,.4],...y});K.desk(S,'dk',960,1035);if(o.pap)for(const[x,Y0]of[[960,1035],...(o.kids!==0?[[400,1000],[1520,1000]]:[])])S.item(Y0+1,c=>{ink(c,poly([[x-62,Y0-158],[x+46,Y0-158],[x+64,Y0-136],[x-72,Y0-136]]),'#FFFDF6',{lw:5});for(let i=0;i<2;i++)line(c,[[x-48-i*3,Y0-152+i*7],[x+32+i*5,Y0-152+i*7]],3,'#8A93C4',0)})};
shot('70a',(S,l,d)=>{K.classroom(S,{board:['','TEST'],bs:140});TE(S,430,935,{mood:'happy',look:[.6,.2]});for(const[id,x]of[['kid1',760],['kid2',1560]]){S.person(id,x,975,{mood:'ok',look:[0,0]});K.desk(S,'d'+id,x,1020)}Y(S,1160,1000,{mood:'scared'});K.desk(S,'dk',1160,1050);cam(S,960,540,1.05)});
shot('70b',(S,l,d)=>{DESKY(S,{mood:'scared',look:[0,0],noBlink:1});cam(S,960,650,2.1)});
shot('71a',(S,l,d)=>{K.classroom(S,{board:['TEST'],bs:150});Y(S,760,985,{mood:'scared',look:[.7,-.3],t:.3});K.desk(S,'dk',760,1035,{w:176});TE(S,1130,965,{zy:1037,mood:'happy',look:[-.6,.5],t:-.3,...(()=>{const u=ss(P(l,.2,.9)),x=lerp(1000,900,u),y=lerp(700,856,u);return holds(S,'pp','teach',1130,965,'l',x,y,c=>{c.translate(-34,10);ink(c,poly([[-62,-14],[62,-14],[84,16],[-76,16]]),'#FFFDF6',{lw:6})},{zz:1})})()});cam(S,935,676,1.46)});
// your hand takes the paper at its edge and turns it over
shot('71b',(S,l,d)=>{const u=ss(P(l,.75,1.65)),k=cos(u*3.1416);TESTP(S,{back:k>0,fx:max(.03,abs(k)),title:'THE WEATHER',ty:-60,ts:150});const g=l<.75?ss(P(l,.15,.6)):1,out=ss(P(l,1.8,2.3)),x=960-650*k,X=lerp(lerp(2150,x+30,g),2300,out);S.glow(1040,[-400,100,2400,1080],c=>put(c,X,lerp(760,600,sin(u*3.1416))+30,0,[-.95,.95],c=>K.bigHand(c,'rock',{th:-.5})),{flat:1});cam(S,960,540,1.0)});
shot('72a',(S,l,d)=>{TESTP(S,{title:'THE WEATHER',ty:-60,ts:150});S.cam([960,540,1.05],[960,530,1.35])});
shot('72b',(S,l,d)=>{DESKY(S,{mood:'wow',look:[0,.3],noBlink:1},{kids:0});cam(S,960,640,3.0)});
shot('73a',(S,l,d)=>{TESTP(S,{n:1,q:['WHAT HAPPENS WHEN HOT','SUN SHINES ON SNOW?']});cam(S,960,520,1.05)});
shot('74a',(S,l,d)=>{TESTP(S,{n:1,q:['WHAT HAPPENS WHEN HOT','SUN SHINES ON SNOW?'],a:['A FLOOD.'],p:P(l,.1,d-.3)});cam(S,960,640,1.35)});
shot('74b',(S,l,d)=>{studio(S,{});DESKTV(S);GOAT(S,960,985,{s:1.25,tie:1});cam(S,960,640,1.3)});
shot('75a',(S,l,d)=>{TESTP(S,{n:2,q:['WHAT CAN A STRONG','WIND TAKE AWAY?']});cam(S,960,520,1.08)});
shot('76a',(S,l,d)=>{TESTP(S,{n:2,q:['WHAT CAN A STRONG','WIND TAKE AWAY?'],a:['EVERY HAT.','ONE TEACHER.'],p:P(l,.05,d-.1)});cam(S,960,640,1.3)});
shot('76b',(S,l,d)=>{town(S,{clear:1});const u=l/d;S.over(c=>put(c,lerp(300,1650,u),lerp(620,330,u),u*5,1.1,c=>{c.translate(0,250);goat(c,{tie:1})}));cam(S,960,500,1.05)});
shot('77a',(S,l,d)=>{TESTP(S,{n:3,q:['HOW DO YOU STOP','BAD WEATHER?']});S.cam([960,520,1.05],[960,480,1.25])});
shot('78a',(S,l,d)=>{DESKY(S,{mood:'soft',look:[-.7,-.4],l_:'chin'},{pap:1});cam(S,960,650,2.0)});
shot('78b',(S,l,d)=>{TESTP(S,{n:3,q:['HOW DO YOU STOP','BAD WEATHER?'],a:["YOU CAN'T. YOU CAN ONLY",'STOP MAKING MORE.'],p:P(l,.1,d-.3)});cam(S,960,620,1.15)});
shot('79a',(S,l,d)=>{DESKY(S,{mood:'proud',look:[0,0]},{pap:1,k:{mood:'wow',look:[0,0],nod:0}});cam(S,960,600,1.3)});
shot('79b',(S,l,d)=>{DESKY(S,{mood:moods(l,[0,'proud'],[.7,'wow']),look:[lerp(-.6,.6,P(l,.3,1.2)),0]},{pap:1});cam(S,960,650,1.9)});
const READ=(S,o={})=>{K.classroom(S,{board:['TEST'],bs:150});TE(S,960,965,{mood:'sus',look:[-.2,.8],...holds(S,'pp','teach',960,965,'r',1120,600,c=>{ink(c,rr(-64,-84,128,168,6),'#FFFDF6',{lw:6});for(let i=0;i<4;i++)line(c,[[-42,-50+i*32],[42,-50+i*32]],6,'#8A93C4',0)}),...o})};
// her eyes go along the lines, and then once more
shot('80a',(S,l,d)=>{const v=(l/(d*.5))%1,r=(v*4)%1;READ(S,{look:[.55+.4*(r<.82?r/.82:1-(r-.82)/.18),.15+.55*v],t:.1,mood:moods(l,[0,'focus2'],[d*.5,'sus'])});cam(S,1000,500,1.7)});
shot('80b',(S,l,d)=>{READ(S,{mood:'wow',look:[-.5,.6],talk:voice(S)});cam(S,960,440,2.3)});
shot('81a',(S,l,d)=>{DESKY(S,{mood:'bored',look:[.3,-.5],talk:voice(S)},{kids:0});cam(S,960,650,2.3)});
// ===== Dad
shot('82a',(S,l,d)=>{studio(S,{});DESKTV(S);S.over(c=>{for(let i=0;i<8;i++){const u=min(1,(l*.5+hsh(i)*.5)),x=300+i*190+sin(l*3+i)*40*(1-u);put(c,x,lerp(260,1040,u),(1-u)*(l*2+i)+hsh(i),1,c=>ink(c,poly([[-44,-30],[44,-30],[50,30],[-50,30]]),'#FFFDF2',{lw:5}))}});cam(S,960,600,1.3)});
shot('82b',(S,l,d)=>{K.kitchen(S,{});DN(S,960,955,{mood:moods(l,[0,'ok'],[.6,'shock']),look:[0,0],...holds(S,'ph','dad',960,955,'r',1070,470,c=>{ink(c,rr(-20,-70,40,140,18),'#E8463A',{lw:7});ink(c,rr(-34,-78,44,40,12),'#E8463A',{lw:6});ink(c,rr(-34,38,44,40,12),'#E8463A',{lw:6})})});cam(S,980,520,1.8)});
const EVE=(S,o={})=>{PARK(S,{time:'eve'});D(S,960,960,{mood:'ok',...o})},MICE=(S,x=740)=>S.over(c=>put(c,x,640,-.05,1,c=>micP(c))),BLANK=S=>holds(S,'card','dad',960,960,'r',1150,730,c=>{c.scale(1.2,1.2);cardP(c,'')});
shot('83a',(S,l,d)=>{EVE(S,{mood:moods(l,[0,'ok'],[.9,'scared']),look:[lerp(-.6,0,P(l,.8,1.1)),0],...BLANK(S)});MICE(S,lerp(480,740,ss(P(l,.1,.5))));TVF(S);cam(S,940,540,1.4)});
shot('84a',(S,l,d)=>{const k=ss(P(l,.28,.62));EVE(S,{mood:moods(l,[0,'ok'],[.32,'up']),look:[.15*k,-k],pitch:.9*k,noBlink:1,...BLANK(S)});MICE(S);S.cam([960,486,1.75],[960,430,1.6],{t0:.2,t1:.9})});
shot('84b',(S,l,d)=>{PARK(S,{time:'eve'});Y(S,760,985,{mood:'soft',look:[.8,-.2],t:.3});S.over(c=>put(c,1330,960,0,1.25,c=>{for(const z of[-80,0,80])line(c,[[0,-270],[z,0]],16,INK);ink(c,rr(-110,-400,190,130,16),'#4A4F6B',{lw:8});ink(c,poly([[-110,-370],[-180,-396],[-180,-282],[-110,-304]]),'#2F3448',{lw:7});for(const x of[-40,40])ink(c,ov(x,-424,36),'#5A6076',{lw:7});c.fillStyle='#FF5A4A';c.fill(ov(56,-372,9))}));cam(S,940,640,1.5)});
shot('84c',(S,l,d)=>{EVE(S,{mood:moods(l,[0,'soft'],[1.2,'happy']),talk:voice(S),look:[0,0],...holds(S,'card','dad',960,960,'r',1160,600,c=>{c.scale(1.4,1.4);cardP(c,'')})});MICE(S);cam(S,1000,500,1.7)});
const SHOWBUS=(S,x,o)=>S.prop('bus',x,1000,0,c=>BUS(c,o),{s:1.15,mv:'rolls',lit:[640,470,640,30]});
shot('85a',(S,l,d)=>{PARK(S,{time:'eve'});S.person('man1',780,960,{mood:'laugh',talk:l<said(S,'An')-.1?voice(S):0,look:[.4,0],r:[150,-420,-1.0,'fist']});S.person('wom1',1160,955,{mood:'happy',look:[-.4,0],talk:l>=said(S,'An')-.1?voice(S):0});cam(S,970,520,1.7)});
shot('85b',(S,l,d)=>{PARK(S,{time:'eve'});FOLK.forEach(([id,x,dy],i)=>S.person(id,x,960+dy,{mood:'laugh',...clapH(l,i,id.startsWith('kid')?-120:-196)}));cam(S,960,600,1.25)});
shot('85c',(S,l,d)=>{EVE(S,{mood:'soft',look:[.4,.3],skin:'#F59C86'});cam(S,960,440,2.2)});
shot('86a',(S,l,d)=>{K.street(S,{});SHOWBUS(S,lerp(-900,900,1-(1-P(l,0,1.3))**2.4),{});cam(S,960,620,1.05)});
shot('86b',(S,l,d)=>{K.street(S,{});SHOWBUS(S,900,{open:1});GOAT(S,1274,1030,{s:.95,tie:1,still:l<.4?1:0});cam(S,1230,740,1.75)});
shot('86c',(S,l,d)=>{studio(S,{});D(S,720,960,{mood:'happy',look:[.8,.1],t:.2});GOAT(S,1220,980,{s:1.3,tie:1});cam(S,960,600,1.35)});
// ===== the last Monday
shot('87a',(S,l,d)=>{studio(S,{});GOAT(S,960,985,{s:1.45,jacket:'#F28A2E',tie:1});TVF(S);cam(S,960,570,1.35)});
shot('87b',(S,l,d)=>{town(S,{clear:1});S.bg(c=>put(c,1260,240,sin(l)*.05,2.2,c=>tsun(c)));S.cam([960,560,1.0],[960,540,1.1])});
shot('88a',(S,l,d)=>{PARK(S);GOAT(S,960,990,{s:1.3,jacket:'#F28A2E',tie:1});S.prop('c1',960,960,690,c=>tcloud(c,2,'#7288B4'),{ok:'a cloud'});S.over(c=>{c.translate(960,320);waterfall(c,l,150,130)});cam(S,960,560,1.25)});
shot('89a',(S,l,d)=>{K.kitchen(S,{});Y(S,960,960,{mood:'sus',look:[.6,0],r:[17,-97,2.5,'fist',-1],l_:[-17,-97,.64,'fist',1]});S.over(c=>{ink(c,poly([[918,848],[934,806],[986,806],[1002,848]]),dark('#3F9E3C',.04),{lw:4.5,d:5});line(c,[[960,808],[960,846]],2.6,dark('#3F9E3C',.55))});cam(S,960,690,2.0)});
shot('90a',(S,l,d)=>{K.kitchen(S,{});PUDDLE(S,1046,966,.55+.35*P(l,0,d),104);DN(S,1130,960,{as:'dadw',mood:'innocent',look:[.45,-.8],l_:[-86,-150,1.75,'open'],wet:{l:1.2}});Y(S,700,965,{mood:'sus',look:[.9,-.4],t:.4});cam(S,930,560,1.5)});
shot('90b',(S,l,d)=>{K.kitchen(S,{});S.soft=1;S.item(1050,c=>K.deskFront(c,-300,2220,560,1010,{col:'#D99A62'}));
 S.over(c=>{c.fillStyle='rgba(60,20,40,.22)';c.fill(ov(566,822,150,20));put(c,560,800,1.571,2.3,c=>keyP(c));
  const w=P(l,0,d);c.fillStyle='rgba(143,216,250,.8)';c.strokeStyle='#3C86B8';c.lineWidth=5;const q=sp([[1290-60*w,872],[1420,846],[1600+50*w,862],[1640+60*w,892],[1500,920],[1330-40*w,908]]);c.fill(q);c.stroke(q);line(c,[[1380,868],[1450,860]],6,'rgba(255,255,255,.8)')});
 S.glow(1062,[760,380,2300,1000],c=>{c.fillStyle='rgba(60,20,40,.2)';c.fill(ov(1210,824,330,26));put(c,1140,690,0,[-1.12,1.12],c=>K.bigHand(c,'paper',{th:-.5,skin:'#FFBE92',slv:'#F26A12',wet:1}))},{flat:1});
 S.over(c=>{for(let i=0;i<8;i++){const u=(l*.9+i/8)%1,x=1390+(i%4)*76;c.save();c.translate(x,lerp(796,872,u*u));c.globalAlpha=min(1,(1-u)*6);wdrop(c,15);c.restore()}});S.cam([960,700,1.12],[985,712,1.2])});
shot('91a',(S,l,d)=>{K.kitchen(S,{});DN(S,960,960,{as:'dadw',mood:'smirk',look:[-.6,.1],talk:voice(S),wet:{l:1},r:[190,-330,-1.57,'point']});cam(S,960,480,1.9)});
shot('91b',(S,l,d)=>{PARK(S);GOAT(S,860,990,{s:1.2,jacket:'#F28A2E',tie:1});S.prop('c1',860,960,800,c=>tcloud(c,1.5,'#7288B4'),{ok:'a cloud'});S.over(c=>{for(let i=0;i<10;i++){const u=(l*1.1+i/10)%1;c.fillStyle='#8FD8FA';c.strokeStyle=INK;c.lineWidth=4;const q=ov(790+hsh(i,3)*140,250+((l*1.1+hsh(i))%1)*210,8,13);c.fill(q);c.stroke(q)}});GIANT(S,1370,lerp(660,-420,ss(P(l,.5,1.4))),'rock',null,{k:.82,slv:'#F28A2E'});cam(S,1040,540,1.08)});
