// ltk-009, part d: lines 112 to 155. Read BRIEF.md first
import*as K from'./kit.js';const{shot,D,DP,DN,N,CO,LA,MA,voice,moods,arms,put,ink,line,tube,rr,ov,poly,sp,text,INK,dark,light,ALL,BELOW,BIRD,BLOW,BLUELIGHT,BOAT,CAPS,CARD,CASE,CASECH,CC,CLAP,CROWD,DADK,DOG,DUO,EATS,FEET,FIGHT,FOLK,GIANT,GOAT,INBED,INWATER,LADDER,LADY2,LIVE,LR,MAP,MITT,NB,NIGHT,NIGHTBED,OLD4,RAFT,ROOF,SIDEPOOL,SILL,SITD,SMALL,SPLASH,SUNH,SUNH2,SUNLIGHT,SUNM,THIEF,THUMB,TORN,TOWER,TOWER2,TOWERS,TVF,TW,TWO,TWR,WIND,Y,bowP,cam,cardP,cl,cornerP,dark2,flake,goat,lockers,mapP,pool,raft,rain,snowF,studio,suitcase,tcloud,town,tsun,tube2,tube3,waterfall,whistleP,windowView}=K;
// ---------- helpers of part d
const{lg,rg}=K.T,BOLT=[[14,-52],[-34,8],[-4,8],[-16,52],[36,-12],[4,-12]],GR=['#4A4F7A','#5E648F','#3A3F66'];
const bolt=(c,x,y,s=1,a=0)=>put(c,x,y,a,s,c=>ink(c,poly(BOLT),'#FFE98A',{lw:5}));
// lightning at the seconds of the list, soft end, never more than three a second
const flash=(l,L,T=.22)=>max(0,...L.map(t=>l>=t&&l<t+T?1-(l-t)/T:0));
const FLASH=(S,k,m=.6)=>{if(k>0)K.dim(S,k*m,'235,240,255')};
const mul=(S,k,col=[84,92,158])=>S.bg(c=>{c.globalCompositeOperation='multiply';c.fillStyle=`rgb(${col.map(v=>lerp(255,v,k)).join()})`;c.fillRect(-300,-400,2700,2300)});
const COLD=S=>{S.light={...S.light,key:'#BFD4FF',rim:'#CFE8FF',dk:'#140C50',shade:.4}};
const sky=(c,l,y=60,k=1)=>{for(let i=0;i<15;i++)put(c,-160+i*165+sin(l*.8+i)*14,y+hsh(i)*120*k,0,2.1+hsh(i,2)*.9,c=>tcloud(c,1,GR[i%3]))};
const STORMPOOL=(S,o={})=>{pool(S,{t:'storm',...o});mul(S,.62);S.bg(c=>sky(c,S.l));COLD(S)};
const rainB=(S,k=1)=>S.bg(c=>{for(let i=0;i<70*k;i++){const x=-100+hsh(i,2)*2200,y=(hsh(i,3)*1400+S.l*1500)%1500-200;line(c,[[x,y],[x-10,y+40]],4,'rgba(191,233,255,.8)',0)}});
const puddles=S=>S.bg(c=>{for(const[x,y,r]of[[420,900,150],[1420,930,190],[930,1030,230],[1720,1010,120]]){c.fillStyle='rgba(120,170,230,.55)';c.fill(ov(x,y,r,r*.13));c.strokeStyle='rgba(255,255,255,.75)';c.lineWidth=4;const q=(S.l*.5+x*.01)%1;c.globalAlpha=1-q;c.stroke(ov(x,y,r*q*.8,r*.1*q));c.globalAlpha=1}});
const EVE=(S,o={})=>{pool(S,{t:'eve',party:1,...o});puddles(S)};
const mic=(c,a=-.5)=>put(c,0,0,a,1,c=>{ink(c,rr(-14,-12,70,24,9),'#3A3F63',{lw:6});ink(c,ov(74,0,27),'#B9C4D8',{lw:6});line(c,[[60,-10],[88,10]],3);line(c,[[62,12],[88,-10]],3)});
const contract=c=>{ink(c,rr(-50,-66,100,132,6),'#FFFDF2');for(let i=0;i<4;i++)line(c,[[-32,-40+i*20],[32,-40+i*20]],5,'#8A93C4',0);ink(c,ov(22,46,13),'#E8463A',{lw:4,sh:0})};
// the hands in front of the chest: a clap that never covers a face
const isKid=id=>['kid1','kid2','nina','you'].includes(id);
const clap=(id,l,k=1,p=0)=>{const y=isKid(id)?-112:-196,a=(8+abs(sin(l*11+p))*30)*k+(1-k)*24;return{r:[a,y,-1.35,'open'],l_:[-a,y,-1.79,'open']}};
// a crowd: list [id,x,y,own], f(id,x,i) gives the rest
const PPL=(S,L,f)=>L.forEach(([id,x,y,e],i)=>S.person(id,x,y,{...(id=='nina'?{t:.35}:id=='you'?{as:'youp',age:9}:{}),seed:i,...f(id,x,i),...e}));
const to=(x,x1,y=0)=>[clamp((x1-x)/300,-1,1),y];
// the suitcase on Friday, 1.4 times as big in front of us, with a lid that opens a little (o.gap) and a seam that bursts (o.rip 0..1)
const BOX=(c,o={})=>{const w='#B5713E',d='#7E4A28',b=o.bulge??1,g=o.gap||0,X=i=>-50+i*20;c.fillStyle='rgba(44,24,104,.25)';c.fill(ov(14,4,190,16));
 if(g>1){ink(c,rr(-156,-116-g,312,30+g,6),'#BFEBFF',{lw:6,sh:0});for(const x of[-96,0,104])put(c,x,-108-g*.35,0,.42,c=>tcloud(c,1,'#8FA0C4'))}
 ink(c,rr(-170,-108,340,108,16),w,{lw:8,hi:.16});for(const x of[-126,126])ink(c,rr(x-13,-110,26,112,3),d,{lw:5,sh:0});put(c,0,-g,g*.0009,1,c=>ink(c,rr(-170,-128,340,34,12),w,{lw:7}));
 ink(c,sp([[-66-b*18,-8],[-74-b*24,-50],[-56,-80-b*18],[56,-80-b*18],[74+b*24,-50],[66+b*18,-8]]),'#9A5C32',{lw:6});const y=-80-b*18,n=(o.rip||0)*6;
 if(n>.05)ink(c,sp([[-60,y+4],[-60+n*20,y-2-n*2],[-58+n*20,y+10],[-60+n*10,y+12+n*5],[-60,y+14]]),o.lit?'#DFF6FF':'#1E1638',{lw:5,sh:0});
 for(let i=0;i<6;i++)if(i>=n)line(c,[[X(i),y+2],[X(i)+8,y+22]],6,'#FFF1D6');else if(!o.lit)line(c,[[X(i),y-2],[X(i)-6+hsh(i)*14,y-20]],4,'#FFF1D6',0)};
const PX=980,PY=972,PK=1.4;
const FRI=(S,o={})=>pool(S,{party:1,bow:1,...o});
// Dad sits on the left end of the suitcase, the pocket with the thread is free beside him
const SITF=(S,o={},b={})=>{FRI(S);S.solid('cs',PX-238,PX+238,PY,149,null,{dep:20});S.glow(PY,[700,740,1290,1000],c=>put(c,PX,PY,0,PK,c=>BOX(c,b)),{foot:[PX,PY]});D(S,820,974,{pose:'sit',seat:149,...o})};
// the loose thread: from the seam (right end) through the points
const TH=[PX+52*PK,PY-94*PK];
const thread=(S,P,w=9,y=1200)=>S.item(y,c=>{line(c,P,w+9,INK);line(c,P,w,'#FFF1D6',0)});
const tvcam=c=>{for(const z of[-70,0,70]){line(c,[[0,-250],[z,0]],15,INK);line(c,[[0,-250],[z,0]],8,'#5A6076',0)}ink(c,rr(-90,-380,190,130,16),'#4A4F6B',{lw:8});ink(c,poly([[-90,-350],[-160,-376],[-160,-262],[-90,-284]]),'#2F3448',{lw:7});ink(c,ov(-30,-404,36),'#5A6076',{lw:7});ink(c,ov(52,-404,36),'#5A6076',{lw:7})};
// ---------- the changing room, the same in every picture: window in the middle (o.w rain hail wind boom calm eve), clock, a lamp that swings (o.sw), the others far behind (o.far)
const WIN=(S,o={})=>{const l=S.l,w=o.w||'rain',e=o.eve??(w=='eve'?1:0),fl=o.fl||0;S.bg(c=>{c.save();const q=rr(816,156,288,178,5);c.clip(q);c.fillStyle=K.mixc(K.mixc('#2A2F66','#F08A78',e),'#EAF0FF',fl);c.fillRect(800,140,320,210);if(w!='calm')for(let i=0;i<6;i++)put(c,820+i*60+sin(l+i)*8,176+hsh(i)*26,0,.85,c=>tcloud(c,1,K.mixc(GR[i%3],'#C98AA8',e*.7)));if(fl>.05)bolt(c,950+(o.bx||0),250,1.6);
  if(w=='rain'||w=='boom')for(let i=0;i<20;i++){const y=(hsh(i,3)*220+l*620)%240;line(c,[[816+hsh(i)*296,130+y],[808+hsh(i)*296,160+y]],4,'#BFE9FF',0)}
  if(w=='hail')for(let i=0;i<26;i++){const u=(l*2.6+hsh(i))%1;c.fillStyle='#fff';c.strokeStyle=INK;c.lineWidth=3;const q=ov(806+hsh(i,2)*310-u*34,140+u*215,10);c.fill(q);c.stroke(q)}
  if(w=='wind')for(let i=0;i<12;i++){const x=(hsh(i)*420+l*1500)%420+760;line(c,[[x,160+hsh(i,2)*170],[x+80,150+hsh(i,2)*170]],6,'#EAF6FF',0)}
  c.restore();c.strokeStyle='#F1F3FF';c.lineWidth=8;c.stroke(rr(822,162,276,166,4));line(c,[[960,162],[960,328]],15,INK);line(c,[[960,162],[960,328]],8,'#F1F3FF',0)});
 S.bg(c=>{put(c,1270,128,0,1,c=>{ink(c,ov(0,0,84),'#FFFDF4',{lw:10});for(let i=0;i<12;i++)line(c,[[cos(i*.5236)*70,sin(i*.5236)*70],[cos(i*.5236)*58,sin(i*.5236)*58]],5);const m=-1.57+(o.min||0)/60*6.283,h=-1.57+(4+(o.min||0)/60)/12*6.283;line(c,[[0,0],[cos(m)*56,sin(m)*56]],8);line(c,[[0,0],[cos(h)*36,sin(h)*36]],11)})});
 S.bg(c=>put(c,690,-60,sin(l*2.3)*.025+(o.sw||0)*sin(l*8),1,c=>{line(c,[[0,-300],[0,250]],8);ink(c,ov(0,302,26),'#FFE9A0',{lw:6,sh:0});ink(c,sp([[-24,236],[24,236],[74,300],[-74,300]]),'#F2B636',{lw:8})}));S.air(c=>{const x=690-sin((o.sw||0)*sin(l*8))*300;c.fillStyle=rg(c,x,250,10,520,'rgba(255,196,110,.34)','rgba(255,170,80,0)');c.fill(ov(x,250,520))})};
const FAR=[['sci1',150,0],['wom1',330,1],['kid1',470,0],['man1',610,1],['aunt',1240,1],['coach',1400,0],['kid2',1530,1],['mail',1660,0],['lady',1810,1]];
const ROOM=(S,o={})=>{lockers(S,{dark:1,bench:0});if(o.far){const p=S.paint;S.set(S.key+'far'+o.far,c=>{p(c);for(const[id,x,q]of FAR){c.save();c.translate(x,800+q*14);c.scale(.98,.98);K.person(c,{...CASTK(id),mood:o.far,look:to(x,960,-.4),seed:x},x);c.restore()}c.fillStyle='rgba(38,40,110,.42)';c.fillRect(-300,300,2600,560)})}WIN(S,o)};
const CASTK=id=>K.CAST[id];
// ---------- 112 to 118: Friday
shot('112a',(S,l,d)=>{town(S,{bow:1});[['kid1',905,1060,.6],['wom1',1035,1030,.6],['man1',930,930,.5],['kid2',1010,900,.5],['mail',955,820,.4]].forEach(([id,x,y,s],i)=>{const w=K.walk(S,{as:id,id,s},[[x,y],[lerp(x,960,.4),y-230]],{speed:230*s,s});S.person(id,w.x,w.y,{...w.p,s,...(i%2?{}:{r:'up'})})});S.cam([960,590,1.12],[960,660,1.4])});
shot('112b',(S,l,d)=>{FRI(S);S.prop('tvc',1500,968,0,c=>{tvcam(c);c.fillStyle=l%1<.6?'#FF5A4A':'#7A2A3A';c.fill(ov(66,-352,11))},{s:1.15,lit:[230,520,130,14]});LA(S,640,960,{mood:'happy',look:[.9,.1],t:.25,r:[96,-262,-1.1,'fist'],held:[{h:'r',f:c=>mic(c,-.9)}]});GOAT(S,1060,985,{s:1.25,tie:1,ex:4});cam(S,1040,620,1.3)});
shot('113a',(S,l,d)=>{FRI(S);const g=abs(sin(l*6.2))**.7*24*(1-.25*(l/d))+3,hy=PY-(122+g)*PK;S.solid('cs',PX-238,PX+238,PY,149,null,{dep:20});S.air(c=>{c.fillStyle=rg(c,PX,820,10,420,`rgba(130,205,255,${.2+g*.018})`,'rgba(110,190,255,0)');c.fill(ov(PX,820,420))});D(S,PX-10,952,{mood:'puff',pose:'crouch',look:[0,.9],nod:.6,lean:0,r:[...K.toHand(S,PX-10,952,PX+110,hy-6),.9,'open'],l_:[...K.toHand(S,PX-10,952,PX-130,hy-6),2.24,'open']});S.glow(PY,[700,700,1290,1000],c=>put(c,PX,PY,0,PK,c=>BOX(c,{gap:g,bulge:.9+g*.012})),{foot:[PX,PY]});thread(S,[TH,[TH[0]+46,PY-86],[TH[0]+26,PY-40],[TH[0]+62,PY+6]]);cam(S,970,690,1.5)});
shot('113b',(S,l,d)=>{const u=ss(P(l,1.05,1.45)),px=lerp(640,610,u),py=lerp(770,520,u);SITF(S,{mood:moods(l,[0,'puff'],[.7,'happy']),look:[0,0],...K.holds(S,'card','dad',820,974,'l',px,py,c=>{c.scale(1.35,1.35);cardP(c,'sun')})},{bulge:1.1});thread(S,[TH,[TH[0]+46,PY-86],[TH[0]+26,PY-40],[TH[0]+62,PY+6]]);S.cam([870,690,1.32],[830,640,1.45])});
shot('114a',(S,l,d)=>{FRI(S);CO(S,960,980,{mood:moods(l,[0,'ok'],[.55,'wow']),mk:1.25,look:[0,-.5],l_:arms(l,[0,[-60,-190,-1.2,'fist']],[.25,[-92,-268,-1.0,'open'],.25]),r:[96,-196,-1.4,'fist'],held:[{h:'r',f:c=>{ink(c,rr(-14,-92,96,128,8),'#C98A4F',{lw:6});ink(c,rr(-6,-78,80,106,4),'#FFFDF2',{lw:4,sh:0});for(let i=0;i<4;i++)line(c,[[6,-58+i*22],[60,-58+i*22]],5,'#8A93C4',0)}}]});cam(S,960,540,1.75)});
shot('114b',(S,l,d)=>{LADDER(S);const u=ss(P(l,.15,.75)),fx=lerp(900,935,u),fy=lerp(1090,812,u);S.item(800,c=>{tube(c,[[840,1500],[860,1300],[fx,fy+96]],118,'#F9CDA2',{lw:10});ink(c,sp([[fx-62,fy+110],[fx-76,fy+20],[fx-60,fy-44],[fx+50,fy-50],[fx+72,fy+20],[fx+58,fy+110]]),'#F9CDA2',{lw:9});for(let i=0;i<5;i++)ink(c,ov(fx-52+i*27,fy-52-(i==4?16:abs(i-3)<2?8:0),i==4?21:14,i==4?28:20),'#F9CDA2',{lw:8,sh:0});for(let i=0;i<5;i++){c.fillStyle='#FFE9D6';c.fill(ov(fx-52+i*27,fy-62-(i==4?18:abs(i-3)<2?8:0),i==4?11:7,i==4?10:7))}});S.shake(.75,7,9);S.cam([960,860,1.3],[960,740,1.42])});
shot('114c',(S,l,d)=>{FRI(S);const L=[['sci1',230,880],['wom1',500,890],['man1',770,880],['mail',1110,885],['aunt',1390,880],['sci2',1660,890],['kid1',360,1010],['nina',640,1020],['lady',910,1000],['kid2',1190,1020],['coach',1490,1000]];PPL(S,L,(id,x,i)=>({mood:i%3==1?'wow':'ok',look:[clamp((960-x)/900,-.6,.6)*ss(P(l,0,.4)),-ss(P(l,.05+i*.03,.35+i*.03))],tilt:0,nod:-.5}));cam(S,940,640,1.3)});
shot('115a',(S,l,d)=>{FRI(S);PPL(S,[['man1',380,955],['kid1',600,985],['kid2',1330,985],['mail',1560,955]],(id,x)=>({mood:'wow',look:[x<960?-.4:.4,-1],t:x<960?-.2:.2,nod:-.6}));GOAT(S,960,995,{s:1.45,tie:1,ex:lerp(0,9,ss(P(l,1.2,1.5))),ey:lerp(0,5,ss(P(l,1.2,1.5)))});cam(S,960,650,1.4)});
shot('115b',(S,l,d)=>{SITF(S,{mood:'happy'},{bulge:1.1});const s=sin(l*2.6),k=sin(l*2.6-.7);thread(S,[TH,[TH[0]+44+s*4,PY-100],[TH[0]+18+s*10,PY-62],[TH[0]+58+k*17,PY-30]],8);cam(S,1050,885,2.55,1.14)});
shot('115c',(S,l,d)=>{FRI(S);const u=back(P(l,.25,.6)),n=960,z=1.5;GOAT(S,n,985,{s:z,tie:1,ex:8,ey:4,shine:1});S.over(c=>{for(const s of[-1,1])put(c,n+(s*33+8)*z,985-362*z,l*.8,u*(1+.14*sin(l*9)),c=>{c.fillStyle='#fff';c.strokeStyle=INK;c.lineWidth=3;const q=poly([[0,-25],[5,-5],[25,0],[5,5],[0,25],[-5,5],[-25,0],[-5,-5]]);c.stroke(q);c.fill(q)})});cam(S,960,470,2.5,1.16)});
shot('116b',(S,l,d)=>{const r=clamp((l-.38)/.62),t=l>.32?1:ss(P(l,0,.32)),p=l>.32?sin((l-.32)*15)*7:0,gx=1500,mx=gx-4,my=985-250*1.3+p*1.3,sx=lerp(TH[0],PX-52*PK,r),sy=TH[1];SITF(S,{mood:'happy',look:[-.5,-.2],...K.holds(S,'card','dad',820,974,'l',610,520,c=>{c.scale(1.35,1.35);cardP(c,'sun')})},{bulge:1.2,rip:r});
 S.prop('goat',gx,985,0,c=>goat(c,{chew:l,tie:1,nod:p,shine:1,ex:-9,ey:5}),{s:1.3,lit:[221,676,221,18]});thread(S,[[sx,sy],[lerp(sx,mx,.35),lerp(lerp(sy,my,.35)+90,lerp(sy,my,.35),t)],[lerp(sx,mx,.7),lerp(lerp(sy,my,.7)+110,lerp(sy,my,.7),t)],[mx,my]],8);
 S.over(c=>{for(let i=0;i<6;i++){const u=l-(.38+(5-i)*.103);if(u>0&&u<.5)put(c,PX+(-46+i*20)*PK+(hsh(i)-.3)*200*u,sy-420*u+900*u*u,u*14,1,c=>{line(c,[[-10,-8],[10,8]],13,INK);line(c,[[-10,-8],[10,8]],7,'#FFF1D6',0)})}});S.cam([1040,690,1.22],[1080,720,1.36])});
shot('117a',(S,l,d)=>{const t0=.3,k=ss(P(l,.35,.95));FRI(S);mul(S,k*.72);S.bg(c=>{if(k>0)for(let i=0;i<15;i++){const a=ss(P(l,.42+abs(i-7)*.03,.95+abs(i-7)*.03));if(a>0)put(c,lerp(PX,-160+i*165,a),lerp(800,40+hsh(i)*150,a),0,.3+a*(1.9+hsh(i,2)*.8),c=>tcloud(c,1,GR[i%3]))}});S.light={...S.light,shade:.36};
 S.solid('cs',PX-238,PX+238,PY,149,null,{dep:20});S.air(c=>{const q=ss(P(l,.05,.35));c.fillStyle=rg(c,PX,830,10,640,`rgba(150,215,255,${.9*q})`,'rgba(110,190,255,0)');c.fill(ov(PX,830,640))});S.glow(PY,[700,700,1290,1000],c=>put(c,PX,PY,0,PK,c=>BOX(c,{bulge:1.3+ss(P(l,0,.3))*.7,rip:1,lit:1})),{foot:[PX,PY]});
 const u=clamp((l-.02)/.62),x=lerp(800,390,u),up=u<1?max(0,lerp(150,0,u*u)+4*150*u*(1-u)):0;D(S,x,985,{up,rot:u<1?-sin(u*3.14)*.3:0,mood:'shock',mk:1.5,look:[.9,-.2],r:'up',l_:'up',sq:.16*sin(P(l,.64,.9)*3.14)});
 S.over(c=>{for(let i=0;i<20;i++){const v=l-t0-i*.028;if(v<0)continue;const a=-1.57+(hsh(i)-.5)*1.5,q=v*(1150+hsh(i,3)*600);if(q<1500)put(c,PX+cos(a)*q,840+sin(a)*q,v*2*(hsh(i,4)-.5),.25+min(2.4,v*4.2),c=>i%4==3?bolt(c,0,0,.8):tcloud(c,1,GR[i%3]))}});S.shake(.3,20,2.6);S.cam([PX+10,850,2.3],[900,560,1.04],{t1:1.0})});
shot('117b',(S,l,d)=>{town(S,{t:'storm',clear:1});mul(S,.35);const F=[.35,1.32,1.62],f=flash(l,F,.3);S.bg(c=>{const u=P(l,.35,1.25);if(u<1)for(let i=0;i<9;i++){const x=180+i*175,v=max(0,u-abs(i-4)*.02);c.save();c.globalAlpha=1-ss(P(u,.55,1));c.translate(x+87,350);c.translate((i-4)*70*v,900*v*v);c.rotate((i-4.2)*.28*v);c.translate(-x-87,-350);c.beginPath();c.rect(x-1,-60,177,900);c.clip();bowP(c);c.restore()}});S.bg(c=>sky(c,l,10,1.2));
 S.bg(c=>{F.forEach((t,i)=>{if(l>=t&&l<t+.3)for(const[x,y,s]of[[[960,400,4.2]],[[420,430,3.4],[1130,400,3]],[[250,400,3],[760,430,3.6],[1290,410,3.4],[1690,430,3]]][i])bolt(c,x,y,s,(hsh(x)-.5)*.3)})});FLASH(S,f,.4);rain(S,1.1);S.shake(.35,14,4);S.shake(1.32,12,4);cam(S,960,520,1.08)});
shot('118a',(S,l,d)=>{STORMPOOL(S);rainB(S);for(const[id,x,y,s,t0]of[['kid2',-60,860,.8,.1],['man1',2050,840,.8,.2],['wom1',-420,850,.8,.2],['kid1',2420,870,.8,.1]]){const w=K.walk(S,{as:id,id,s},[[x,y],[x<960?x+3000:x-3000,y]],{run:1,t0,s,speed:640});S.person(id,w.x,w.y,{...w.p,s,mood:'scared'})}const b=l>1.1;CO(S,960,985,{mood:b?'puff':moods(l,[0,'shock'],[.8,'angry']),blow:1,look:[0,0],r:'hip'});S.over(c=>{const k=ss(P(l,1.0,1.3));for(const s of[-1,1]){c.fillStyle=`rgba(255,70,50,${.4*k})`;c.fill(ov(960+s*70,985-372,34,26))}});if(b)BLOW(S,960,985);else S.over(c=>put(c,964,985-392,0,1.15,c=>{ink(c,rr(-14,-11,60,22,6),'#FFD34D',{lw:5});ink(c,ov(50,6,20),'#FFD34D',{lw:5});c.fillStyle=INK;c.fill(ov(50,6,6))}));FLASH(S,flash(l,[.35,1.9]),.35);rain(S,.7);cam(S,970,540,1.8)});
shot('118b',(S,l,d)=>{ROOM(S,{w:'rain'});[['kid1',300,880],['wom1',60,850],['man1',620,860],['kid2',-200,890],['mail',-420,850]].forEach(([id,x,y])=>{const w=K.walk(S,{as:id,id},[[x,y],[x+2700,y]],{run:1});S.person(id,w.x,w.y,{...w.p,mood:'shock'})});{const w=K.walk(S,{as:'dadw',id:'dad'},[[-60,960],[2600,960]],{run:1});D(S,w.x,w.y,{...w.p,mood:'scared',r:[70,-170,0,'fist'],l_:[30,-150,0,'fist']});S.prop('case',w.x+96,961,170,c=>suitcase(c,{torn:1}),{s:.8,mv:'held',by:'dad',lit:[160,150,160,14]})}CO(S,1330,1030,{s:1.06,t:-.2,mood:'wow',talk:voice(S),look:[-.7,.1],r:'out'});cam(S,1000,620,1.25)});
shot('119a',(S,l,d)=>{LR(S,{bench:0});D(S,960,970,{mood:'happy',talk:voice(S),...K.holds(S,'sun','dad',960,970,'r',1110,560,c=>K.SUNM(c,.8))});Y(S,620,980,{mood:'scared',look:[.7,-.4]});cam(S,860,560,1.5)});
shot('119b',(S,l,d)=>{LR(S,{bench:0});S.over(c=>{c.save();c.beginPath();c.rect(812,152,296,186);c.clip();for(let i=0;i<34;i++){const u=(l*2.6+hsh(i))%1;c.fillStyle='#fff';c.strokeStyle=INK;c.lineWidth=3;const q=ov(790+hsh(i,2)*330-u*30,140+u*210,11);c.fill(q);c.stroke(q)}c.restore();for(const[a,b]of[[900,220],[1030,280]]){for(let i=0;i<6;i++)line(c,[[a,b],[a+cos(i*1.05+.3)*42,b+sin(i*1.05+.3)*42]],5,'#fff',0)}});S.shake(.05,10,2);S.cam([960,330,1.33],[960,325,1.38])});
shot('119c',(S,l,d)=>{LR(S,{bench:0});D(S,960,970,{mood:'puff',look:[.6,-.6]});Y(S,620,980,{mood:'shock',look:[.7,-.4]});S.shake(.4,14,3);cam(S,880,560,1.45)});
shot('120a',(S,l,d)=>{LR(S,{bench:0});D(S,960,970,{mood:'scared',talk:voice(S),...K.holds(S,'nd','dad',960,970,'r',1110,640,c=>{line(c,[[-6+sin(l*40)*3,-60],[6,30]],9,'#E9F0F8');line(c,[[-6,-56],[60,-20],[50,60]],5,'#FFF1D6')})});cam(S,980,500,1.8)});
shot('121a',(S,l,d)=>{K.bedroom(S,{night:1});K.stool&&K.stool(S,'st',1300,960,{h:120});S.prop('tc',1300,961,120,c=>tcloud(c,.42,'#DDE6F4'),{on:'st'});cam(S,1290,800,2.2)});
shot('122a',(S,l,d)=>{TWO(S,{talk:voice(S)});cam(S,780,640,2.0)});
shot('122b',(S,l,d)=>{TWO(S,{talk:voice(S)},{mood:'shock'});cam(S,960,560,1.5)});
shot('123a',(S,l,d)=>{TWO(S,{},{mood:'shock',noBlink:1});cam(S,1130,490,1.8)});
shot('123b',(S,l,d)=>{TWO(S,{},{mood:'soft',talk:voice(S)});cam(S,1130,480,2.1)});
shot('124a',(S,l,d)=>{TWO(S,{mood:'ok',talk:voice(S)});cam(S,780,640,2.2)});
shot('125a',(S,l,d)=>{THUMB(S,{t:'storm'});cam(S,960,540,1.05)});
shot('125b',(S,l,d)=>{TWO(S,{mood:'soft',talk:voice(S)},{mood:'soft'});cam(S,960,570,1.7)});
shot('126a',(S,l,d)=>{LR(S,{bench:0});if(l<.18||(l>.35&&l<.45))K.dim(S,.75,'235,240,255');S.shake(.03,18,3);S.cam([960,300,1.6],[960,290,1.7])});
shot('126b',(S,l,d)=>{ALL(S,'scared',[0,-.8],{pose:'crouch'});Y(S,960,985,{mood:'scared'});cam(S,960,700,1.25)});
shot('127a',(S,l,d)=>{TWO(S,{mood:'scared'},{mood:'wow',look:[0,-.3]});cam(S,1130,480,1.9)});
shot('128a',(S,l,d)=>{ALL(S,'scared',[0,-.2]);Y(S,960,985,{mood:'ok',talk:voice(S),look:[0,0]});cam(S,960,660,1.6)});
shot('128b',(S,l,d)=>{ALL(S,'sus',[0,.1]);Y(S,960,985,{mood:'ok',talk:voice(S)});cam(S,960,620,1.2)});
shot('129a',(S,l,d)=>{ALL(S,'scared',[0,-.8]);Y(S,960,985,{mood:'scared'});if(l<.18)K.dim(S,.75,'235,240,255');S.shake(.03,18,4);cam(S,960,600,1.3)});
shot('129b',(S,l,d)=>{TWO(S,{},{mood:'soft',talk:voice(S)});cam(S,1130,480,2.0)});
shot('130a',(S,l,d)=>{TWO(S,{mood:'smirk',talk:voice(S)},{mood:'wow'});cam(S,850,620,1.8)});
shot('130b',(S,l,d)=>{town(S,{t:'storm',clear:1});S.over(c=>{const k='#4A4F7A';ink(c,sp([[560,420],[620,250],[900,190],[1230,240],[1340,380],[1310,480],[600,490]]),k,{lw:9,hi:.2});ink(c,rr(560,430,790,90,30),'#F4F7FF',{lw:9});for(let i=0;i<13;i++)ink(c,rr(596+i*58,430,24,52,4),INK,{lw:0,sh:0});for(const z of[640,960,1260])ink(c,rr(z-16,520,32,130,12),k,{lw:8})});if(l<.12||(l>.3&&l<.38))K.dim(S,.5,'235,240,255');cam(S,960,420,1.15)});
shot('131a',(S,l,d)=>{LR(S,{bench:0});CROWD(S,975,[['kid1',330],['wom1',500,-40],['man1',1420,-40],['kid2',1590],['coach',1270,-70]],'sus',[-.3,0]);Y(S,960,985,{mood:'happy',look:[-.7,0]});N(S,690,985,{mood:'laugh',r:'up',l_:'up'});cam(S,760,640,1.6)});
shot('132a',(S,l,d)=>{ALL(S,'happy',[0,-.8]);Y(S,960,985,{mood:'happy'});if(l<.18)K.dim(S,.75,'235,240,255');S.shake(.03,14,4);cam(S,960,600,1.3)});
shot('132b',(S,l,d)=>{LR(S,{bench:0});N(S,960,985,{mood:'laugh',talk:voice(S),r:'up'});cam(S,960,620,1.8)});
shot('132c',(S,l,d)=>{town(S,{t:'storm',clear:1});S.over(c=>put(c,960,700,0,1.35,c=>{const k='#5E648F';ink(c,sp([[-190,-20],[-170,-150],[-40,-200],[90,-160],[170,-40],[120,20],[-120,30]]),k,{lw:7,hi:.2});ink(c,sp([[-60,-190],[-80,-300],[0,-350],[80,-300],[60,-190],[0,-160]]),k,{lw:7,hi:.2});for(const s of[-1,1]){ink(c,sp([[s*30,-330],[s*50,-400],[s*96,-420],[s*70,-340]]),'#8F96BC',{lw:6});ink(c,ov(s*28,-270,14,10),'#FFE98A',{lw:5,sh:0})}}));if(l<.12)K.dim(S,.5,'235,240,255');cam(S,960,420,1.15)});
shot('133a',(S,l,d)=>{ALL(S,'laugh',[0,0]);Y(S,960,985,{mood:'laugh'});cam(S,960,600,1.25)});
shot('133b',(S,l,d)=>{lockers(S,{dark:1,bench:0});CROWD(S,985,[['kid1',330],['wom1',520,-40],['man1',1420,-40],['kid2',1600],['nina',700]],'laugh');Y(S,960,995,{mood:'laugh'});S.over(c=>{c.translate(960,245);ink(c,ov(0,0,120),'#FFFDF4',{lw:12});for(let i=0;i<12;i++)line(c,[[cos(i*.5236)*100,sin(i*.5236)*100],[cos(i*.5236)*86,sin(i*.5236)*86]],6);const a=-1.571+l/d*4.19;line(c,[[0,0],[cos(a)*78,sin(a)*78]],9);line(c,[[0,0],[cos(-1.571+l/d*.35)*50,sin(-1.571+l/d*.35)*50]],12)});cam(S,960,560,1.2)});
shot('134a',(S,l,d)=>{ALL(S,'puff',[0,-.9]);Y(S,960,985,{mood:'puff',look:[0,-.9]});cam(S,960,600,1.35)});
shot('135a',(S,l,d)=>{town(S,{t:'eve',clear:1});S.prop('tc',960,960,720,c=>tcloud(c,.8,'#8F96BC'),{ok:'a cloud'});cam(S,960,360,1.6)});
shot('135b',(S,l,d)=>{lockers(S,{dark:1,bench:0});GOAT(S,960,985,{s:1.4,still:l<.9?1:0});CROWD(S,975,[['kid1',420],['nina',620],['man1',1420,-40],['kid2',1600]],'sus',[0,0]);cam(S,960,590,1.4)});
shot('135c',(S,l,d)=>{lockers(S,{dark:1,bench:0});CASE(S,960,1000,0,{open:1,torn:1});cam(S,960,880,2.3)});
shot('136a',(S,l,d)=>{pool(S,{t:'eve'});LA(S,960,960,{mood:'ok',talk:voice(S)});cam(S,960,520,1.7)});
shot('136b',(S,l,d)=>{LADY2(S,{talk:voice(S),r:[190,-250,-.2,'fist']});cam(S,940,520,1.6)});
shot('137a',(S,l,d)=>{LADY2(S,{},{mood:'sus',talk:voice(S),look:[.4,.6],...K.holds(S,'card','dad',1160,960,'r',1310,680,c=>K.cardP(c,''))});cam(S,1180,500,1.9)});
shot('137b',(S,l,d)=>{LADY2(S,{},{mood:'happy',look:[0,0]});cam(S,1160,450,2.2)});
shot('138a',(S,l,d)=>{pool(S,{t:'eve'});CROWD(S,960,[['kid1',430],['wom1',640,-30],['man1',1290,-30],['kid2',1510]],'ok');Y(S,960,985,{mood:'happy',r:[40+abs(sin(l*13))*26,-150,-1.4,'open'],l_:[-40-abs(sin(l*13))*26,-150,-1.7,'open']});cam(S,960,620,1.7)});
shot('138b',(S,l,d)=>{pool(S,{t:'eve'});CROWD(S,960,FOLK,'laugh',[0,0],{r:[40+abs(sin(l*13))*26,-190,-1.4,'open'],l_:[-40-abs(sin(l*13))*26,-190,-1.7,'open']});cam(S,960,600,1.25)});
shot('139a',(S,l,d)=>{LADY2(S,{},{mood:'soft',look:[sin(l*5),-.2]});cam(S,1160,460,1.9)});
shot('139b',(S,l,d)=>{pool(S,{t:'eve'});D(S,960,960,{mood:'soft',look:[.4,.3],skin:'#F59C86'});cam(S,960,440,2.2)});
shot('140a',(S,l,d)=>{LADY2(S,{mood:'proud',talk:voice(S),...K.holds(S,'ct','lady',720,960,'r',900,660,c=>{ink(c,rr(-50,-66,100,132,6),'#FFFDF2');for(let i=0;i<4;i++)line(c,[[-32,-40+i*22],[32,-40+i*22]],5,'#8A93C4',0)})});cam(S,900,520,1.5)});
shot('141b',(S,l,d)=>{pool(S,{t:'eve'});GOAT(S,960,985,{s:1.5,tie:1,card:'x',eat:clamp((l-.1)/.8)});cam(S,960,520,1.8)});
shot('142a',(S,l,d)=>{pool(S,{t:'eve'});CO(S,960,980,{mood:'laugh',talk:voice(S),r:'up',l_:'up'});cam(S,960,540,1.6)});
shot('143a',(S,l,d)=>{pool(S,{t:'eve'});Y(S,960,985,{mood:'shock',r:[54,-150,-1.4,'open'],l_:[-54,-150,-1.7,'open'],noBlink:1});cam(S,960,620,2.0)});
shot('144a',(S,l,d)=>{town(S,{even:1});rain(S,.25);S.cam([960,520,1.05],[960,520,1.14])});
shot('145a',(S,l,d)=>{LADDER(S);S.cam([960,760,1.15],[960,560,1.35])});
shot('145b',(S,l,d)=>{TWR(S,{},{mood:'happy'},{top:0});K.BIRD(S,900,1000,1);cam(S,1080,620,1.2,1.04)});
shot('146a',(S,l,d)=>{pool(S,{});Y(S,960,985,{mood:'sus',tilt:.14,talk:voice(S),look:[.5,0]});cam(S,960,620,2.0)});
shot('147a',(S,l,d)=>{TWR(S,{mood:'ok',look:[.8,.1]},{mood:'soft',look:[-.7,-.1]});cam(S,1150,440,1.2)});
shot('147b',(S,l,d)=>{pool(S,{});Y(S,960,985,{mood:'focus',r:[14,-236,-2.4,'pinch']});cam(S,960,620,2.2)});
shot('147c',(S,l,d)=>{pool(S,{});K.TOWER(S,820);D(S,1450,960,{mood:'happy',look:[-.6,-.6],t:-.3});Y(S,lerp(1010,1130,l/d),986,{up:396+K.hop(l,.08,d+.5,150),mood:'scared',r:'up',l_:'up',ok:'jumps off the end of the board',noSh:1});cam(S,1020,470,1.2,1.04)});
shot('148a',(S,l,d)=>{pool(S,{});S.over(c=>{for(let i=0;i<34;i++){const a=-1.57+(hsh(i)-.5)*1.9,v=520+hsh(i,2)*620,t=l,x=960+cos(a)*v*t,y=760+sin(a)*v*t+900*t*t;c.fillStyle=i%3?'#8FD8FA':'#fff';c.strokeStyle=INK;c.lineWidth=4;const q=ov(x,y,13+hsh(i,3)*12);c.fill(q);c.stroke(q)}});S.shake(.02,14,4);cam(S,960,620,1.3)});
shot('148c',(S,l,d)=>{pool(S,{});Y(S,960,985,{mood:moods(l,[0,'shock'],[.5,'laugh']),zy:640,noSh:1,ok:'in the water'});S.item(1300,c=>{c.fillStyle='#3BAEEA';c.fill(sp([[-500,800],[400,792],[960,806],[1500,792],[2500,800],[2500,1700],[-500,1700]]));for(let i=0;i<26;i++){const x=300+hsh(i,4)*1400,y=822+hsh(i,6)*200;line(c,[[x,y],[x+40,y-8],[x+84,y]],6,'rgba(255,255,255,.75)')}});cam(S,960,700,1.7)});
shot('149a',(S,l,d)=>{town(S,{snow:1,bow:1});snowF(S,1);cam(S,960,560,1.2)});
shot('149b',(S,l,d)=>{town(S,{flood:1,bow:1});cam(S,960,640,1.3)});
shot('149c',(S,l,d)=>{town(S,{clear:1});GIANT(S,960,520,'rock',c=>put(c,0,40,0,3.6,c=>tcloud(c,1,'#8FA0C4')),{k:1.7,hy:-190});cam(S,960,480,1.05)});
shot('150a',(S,l,d)=>{TWR(S,{mood:'laugh',r:'up',l_:'up',talk:voice(S)},{mood:'wow'});cam(S,1130,430,1.25)});
shot('151a',(S,l,d)=>{studio(S,{});GOAT(S,960,985,{s:1.45,jacket:'#F28A2E',tie:1});TVF(S);cam(S,960,570,1.35)});
shot('151b',(S,l,d)=>{town(S,{});S.cam([960,560,1.0],[960,540,1.1])});
shot('152a',(S,l,d)=>{pool(S,{});GOAT(S,960,990,{s:1.3,jacket:'#F28A2E',tie:1});S.prop('c1',960,960,690,c=>tcloud(c,2,'#8FA0C4'),{ok:'a cloud'});S.over(c=>{c.translate(960,320);waterfall(c,l,150,130)});cam(S,960,560,1.25)});
shot('153a',(S,l,d)=>{K.kitchen(S,{});Y(S,960,960,{mood:'sus',look:[.6,0],r:'hip',l_:'hip'});cam(S,960,640,1.8)});
shot('154a',(S,l,d)=>{K.kitchen(S,{});DN(S,1130,960,{as:'dadw',mood:'proud',look:[.2,-.9]});Y(S,700,965,{mood:'sus',look:[.9,-.4],t:.4});cam(S,930,560,1.5)});
shot('154b',(S,l,d)=>{K.kitchen(S,{});S.glow(1062,[300,-200,1600,1000],c=>{K.tube(c,[[1180,-260],[1120,120],[980,430]],250,'#F28A2E',{lw:11});ink(c,sp([[846,420],[1080,520],[1040,640],[810,540]]),dark2('#F28A2E'),{lw:10});ink(c,sp([[830,540],[1010,620],[960,780],[850,800],[770,700]]),'#EFBE92',{lw:10});for(let i=0;i<4;i++)ink(c,rr(780+i*46,730+i*12,44,110,22),'#EFBE92',{lw:8})});S.over(c=>{for(let i=0;i<9;i++){const u=(l*1.3+i/9)%1;c.fillStyle='#8FD8FA';c.strokeStyle=INK;c.lineWidth=5;const q=ov(840+(i%5)*56,650+(i%3)*20+u*420,17,27);c.fill(q);c.stroke(q)}});cam(S,960,560,1.12)});
shot('155a',(S,l,d)=>{K.kitchen(S,{});DN(S,960,960,{as:'dadw',mood:'smirk',look:[-.6,.1],talk:voice(S),r:[110,-330,-1.57,'point']});cam(S,960,480,1.9)});
shot('155c',(S,l,d)=>{pool(S,{});GOAT(S,860,990,{s:1.2,jacket:'#F28A2E',tie:1});S.prop('c1',860,960,800,c=>tcloud(c,1.5,'#8FA0C4'),{ok:'a cloud'});S.over(c=>{for(let i=0;i<10;i++){const u=(l*1.1+i/10)%1;c.fillStyle='#8FD8FA';c.strokeStyle=INK;c.lineWidth=4;const q=ov(790+i*15,250+u*210,8,13);c.fill(q);c.stroke(q)}});GIANT(S,1370,lerp(660,-420,ss(P(l,.55,1.5))),'rock',null,{k:.82,slv:'#F28A2E'});cam(S,1040,540,1.08)});
