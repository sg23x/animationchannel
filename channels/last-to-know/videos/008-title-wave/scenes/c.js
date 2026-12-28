import*as K from'./kit.js';
// lines 53 to 89: the small jar, arm wrestling, the night in the shed and the giant jar, the cupboard, the cake
const{shot,you,gramps,him,mom,dad,TABLE,TURN,yard,said,moods,arms,walk,glass,glassC,bigHand,WORD,fxAt,dim,put,ink,line,text,sp,poly,rr,ov,tube,INK,COAT,BONE,CAST,skull,person,jar,bigJar,icecream,cake,towel,scythe,dust,pow,shine,stars,light,dark,vgrad,hourglass}=K;
const talk=(S,l,a,b)=>l>=a&&l<b?K.voice(S):0;
// ---------- the open blue door of the house, as big as in life (for JAR). x = left edge of the opening, floor line y 860
const FRONT=(S,x)=>{S.bg(c=>{ink(c,rr(x-150,-1100,2600,1966,0),'#FFB46B',{lw:9,sh:0});for(let j=0;j<17;j++)line(c,[[x-146,-1000+j*110],[2800,-1000+j*110]],4,'#E08F45',0);
  ink(c,rr(x-26,196,330,670,8),'#FFF4DC',{lw:7});ink(c,rr(x,222,278,644,4),'#4B2F63',{lw:7,sh:0});c.fillStyle='#6A4385';c.fillRect(x+4,226,270,300);ink(c,rr(x-60,852,420,30,8),'#C9C3D6',{lw:7});ink(c,rr(x+420,300,240,260,8),'#fff');ink(c,rr(x+438,318,204,224,4),'#8AD6F8',{lw:5,sh:0})});
 S.item(862,c=>{ink(c,poly([[x+150,206],[x+330,168],[x+330,912],[x+150,874]]),'#2FA7E8',{lw:8,d:18});for(const[a,b]of[[258,520],[570,820]])ink(c,poly([[x+176,a],[x+306,a-26],[x+306,b+18],[x+176,b]]),'#59C2F4',{lw:5,sh:0})})};
// ---------- THE THUMBNAIL: you walk to the house with the giant jar, yawning. o: cam [[x,y,z],[x,y,z]], x0 (where you start), speed, g (changes for Grandpa), jar (changes for bigJar)
export const JAR=(S,l,d,o={})=>{const X=1545,Y=976,Z=1.3,x0=o.x0??838,sp_=o.speed??84;yard(S,{house:0,shed:0});K.wallSleeper(S);FRONT(S,X);
 const st=K.stride({...CAST.you,age:9,pose:'walk'})*S.size*Z,w=walk(S,{as:'you',id:'you',age:9,s:Z},[[x0,Y],[x0+sp_*(d+1),Y]],{speed:sp_}),n0=w.p.ph??0;
 S.bg(c=>{ink(c,poly([[-800,912],[X+60,882],[X+330,882],[X+330,1022],[-800,1022]]),'#D8B27E',{lw:7,sh:0});for(let i=-8;i<20;i++)ink(c,rr(-60+i*118,922+(i&1)*3,108,84,14),['#F1DDB4','#E8CFA0','#F6E6C4'][(i+30)%3],{lw:5,d:9})});
 // every step breaks a slab
 const step=(i)=>({x:x0+2*st*i+st,t:i*2*st/sp_});
 for(let i=-3;i<8;i++){const q=step(i),k=i<0?1:clamp((l-q.t+.02)/.14);if(k<=0)continue;S.item(918,c=>{c.translate(q.x+8,Y+2);c.fillStyle='#5A3A2A';c.fill(ov(0,4,64*k,17*k));K.crack(c,k,.62);for(const[a,b,r,z]of[[-62,-2,-.3,1],[58,4,.32,1],[-30,20,.16,.8],[40,-14,-.2,.75]]){const p=l-q.t;const h=i<0?0:Math.max(0,sin(clamp(p/.34)*Math.PI))*26;put(c,a*k,b-h,r*k,z,c=>ink(c,poly([[-26,-10],[20,-13],[28,8],[-20,13]]),'#F1DDB4',{lw:5}))}});if(i>=0)fxAt(S,q.x,Y+2,c=>dust(c,l-q.t,.7))}
 for(let i=0;i<8;i++)if(step(i).t<d)S.shake(step(i).t,5,9);
 S.item(859,c=>put(c,X-58,866,0,1.1,c=>scythe(c,1,.05)));
 const ph=n0*Math.PI*4,js=.5,sw=.035*sin(ph*.5);
 you(S,w.x,w.y,9,{...w.p,s:Z,t:.3,mood:'yawny',l_:[-46,-192+3*sin(l*3),-1.35,'open',-1],arm:1.5,armsFront:[1],r:[176,-268+3*sin(ph),-.1,'fist',1],held:[{h:'r',f:(c,L)=>{c.fillStyle='rgba(27,25,80,.18)';c.fill(ov(0,272,104,11));bigJar(c,js,{hang:1,who:1,a:sw,hands:1,look:[.7*sin(l*2.2),-.3],mood:'panic',...o.jar},L)}}]});
 gramps(S,X+92,861,o.pale||0,{t:-.42,armsFront:[-1],l_:'shush',r:'down',mood:moods(l,[0,'sus'],[d*.55,'smirk']),look:[-1,.25],...o.g});
 S.item(863,c=>{for(let i=0;i<4;i++)ink(c,rr(X+128,556+i*24,50,25,12),'#F2BE93',{lw:6,sh:.06})});
 const C=o.cam||[[1105,682,1.17],[1115,692,1.235]];S.cam(C[0],C[1])};
shot('76b',(S,l,d)=>JAR(S,l,d));
// ---------- helpers
// the place of a hand (in the units of the figure) so that it is at the world point p. o: rot, up, lean, seat, s, death:1, age / as
const aim=(S,x,y,p,o={})=>{const s=(o.s||1)*S.size,rt=(a,b,r)=>[a*cos(r)-b*sin(r),a*sin(r)+b*cos(r)];let[a,b]=rt((p[0]-x)/s,(p[1]-y+(o.up||0))/s,-(o.rot||0));if(o.death){b-=o.seat?210-o.seat/s:0;[a,b]=rt(a,b+200,-(o.lean||0));b-=200}else if(o.lean){const M=K.measure({...(CAST[o.as||'you']),...o}),h=o.seat?o.seat/s:M.leg;[a,b]=rt(a,b+h,-o.lean);b-=h}return[a,b]};
// night or silence: everything dark, only a soft circle of light at x,y (world)
const spot=(S,x,y,r,k,col='14,18,52')=>S.over(c=>{const g=c.createRadialGradient(x,y,r*.25,x,y,r);g.addColorStop(0,`rgba(${col},0)`);g.addColorStop(1,`rgba(${col},${k})`);c.fillStyle=g;c.fillRect(-2000,-2000,6000,5200)});
// night, but with strong colors: everything is multiplied, warm at x,y, deep blue outside
const night=(S,x,y,r,a='#FFE6A8',b='#363F8C')=>S.over(c=>{const g=c.createRadialGradient(x,y,r*.12,x,y,r);g.addColorStop(0,a);g.addColorStop(1,b);c.globalCompositeOperation='multiply';c.fillStyle=g;c.fillRect(-2000,-2000,6000,5200)});
const glowAt=(S,x,y,r,a=.4,col='255,226,130')=>S.over(c=>{const g=c.createRadialGradient(x,y,4,x,y,r);g.addColorStop(0,`rgba(${col},${a})`);g.addColorStop(1,`rgba(${col},0)`);c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r)});
// a fist that lifts n fingers (n may be 2.4: the third is coming up)
const count=(c,n,sk='#F2BE93',s=1.5)=>put(c,0,0,0,s,c=>{for(let i=0;i<4;i++){const k=clamp(n-i),L=lerp(8,40,k);c.save();c.rotate(-.42+i*.28);ink(c,rr(-8,-14-L,16,L+8,8),sk,{lw:5.5,sh:0});c.restore()}ink(c,ov(0,0,24,21),sk,{lw:5.5});for(let i=0;i<4;i++)if(n-i<.3)line(c,[[-14+i*9,-12],[-13+i*9,-3]],3.5,dark(sk,.3));ink(c,rr(-20,-2,32,15,7),sk,{lw:5,sh:0})});
// the lid of the small jar alone
const lidC=(c,s=1)=>put(c,0,0,0,s,c=>{ink(c,rr(-54,-15,108,30,8),'#EF3B33',{lw:6,hi:.2});for(let i=-4;i<5;i++)line(c,[[i*11,-9],[i*11,8]],3,'#A3151A',0)});
// the small jar without its lid, in the same place
const jarOpen=(c,s,o={})=>put(c,0,0,0,s,c=>{c.save();c.beginPath();c.rect(-300,-126,600,400);c.clip();jar(c,1,o);c.restore();ink(c,ov(0,-124,47,9),'#DDF6C8',{lw:6,sh:0})});
const lockC=(c,s=1)=>put(c,0,0,0,s,c=>{for(const[w,q]of[[15,INK],[7,'#C9D3E3']]){c.strokeStyle=q;c.lineWidth=w;c.stroke(sp([[-12,-6],[-12,-24],[0,-34],[12,-24],[12,-6]],false))}ink(c,rr(-21,-8,42,36,7),'#FFC21E',{lw:5});c.fillStyle=INK;c.fill(ov(0,8,4.5,4.5));c.fillRect(-2,8,4,11)});
// an upright piano, 0,0 = middle of its underside, 440 wide, 330 high
const pianoC=(c,s=1,a=0)=>put(c,0,0,a,s,c=>{ink(c,rr(-206,-330,412,318,8),'#7A3E2C',{hi:.12,d:20});ink(c,rr(-222,-346,444,28,8),'#8E4B36',{hi:.15});ink(c,rr(-176,-292,352,90,6),'#8E4B36',{lw:5,sh:0});ink(c,rr(-226,-176,452,34,6),'#8E4B36');ink(c,rr(-206,-196,412,26,4),'#fff',{lw:5,sh:0});for(let i=1;i<20;i++)line(c,[[-206+i*20.6,-194],[-206+i*20.6,-172]],2.5,INK,0);for(let i=0;i<19;i++)if(![2,6,9,13,16].includes(i)){c.fillStyle=INK;c.fillRect(-190+i*20.6,-196,11,14)}ink(c,rr(-170,-126,340,86,6),'#8E4B36',{lw:5,sh:0});for(const x of[-196,164])ink(c,rr(x,-142,32,132,4),'#7A3E2C');ink(c,rr(-214,-20,428,20,5),'#5E2E20')});
// an arm that lies in front of everything (when the person stands behind a table): shoulder a, hand b
const farm=(c,a,b,o={})=>{const X=b[0]-a[0],Y=b[1]-a[1],D=hypot(X,Y)||1,h=sqrt(max(0,((o.len||190)/2)**2-(D/2)**2))*(o.bend??1),e=[a[0]+X/2-Y/D*h,a[1]+Y/2+X/D*h];tube(c,[a,e,b],o.w||38,o.col||'#FFF3DC');put(c,b[0],b[1],o.a||0,1.25,c=>{ink(c,ov(0,0,22,21),o.sk||'#F2BE93',{lw:5.5});line(c,[[9,-9],[12,0],[9,9]],4,dark(o.sk||'#F2BE93',.3))})};
const POP=(S,x,y,t,w='POP!',s=.8)=>fxAt(S,x,y,c=>pow(c,S.l-t,w,s));

// ==================== 53 to 58: the small jar
shot('53a',(S,l,d)=>{K.kitchen(S,{table:1,tx0:660,tx1:1260,night:1});const t=[said(S,'counts'),said(S,'on'),said(S,'fingers'),said(S,'Four')],n=t.reduce((a,b)=>a+ss(P(l,b,b+.18)),0),b=[1132,630],f=[1040+0,640];
 gramps(S,1000,850,.22,{t:-.1,mood:moods(l,[0,'bored'],[said(S,'Four'),'sad']),look:l<said(S,'Four')?[.6,.1]:[-.5,.55],r:[...aim(S,1000,850,b),-1.57,'fist'],held:[{h:'r',front:1,f:c=>count(c,n)}],l_:'front'});
 glass(S,830,935,176,.34,{on:'table'});S.cam([970,630,1.35],[1010,555,2.02]);
 night(S,1000,520,820)});
const KIT2=(S,o)=>{K.kitchen(S,{...o})};
shot('54a',(S,l,d)=>{KIT2(S,{});const k=ss(P(l,said(S,'hands')-.05,said(S,'hands')+.45)),Y=950,g=[lerp(1085,985,k),lerp(700,716,k)],q=ss(P(l,said(S,'jar'),said(S,'jar')+.3));
 you(S,800,Y,8,{t:.45,mood:moods(l,[0,'bored'],[said(S,'jar'),'ok']),look:[.6,-.3],armsFront:[1],r:{a:'down',b:[...aim(S,800,Y,[g[0]-62,g[1]-10],{age:8}),.2,'open'],k:q},l_:'down'});
 S.prop('jar',g[0],Y+1,Y+1-g[1]-60,c=>jar(c,.92),{mv:'held',by:'gramps'});
 gramps(S,1190,Y+2,0,{t:-.42,armsFront:[-1],mood:moods(l,[0,'smirk'],[said(S,'pickles'),'happy']),look:[-.8,.4],l_:[...aim(S,1190,Y+2,[g[0]+64,g[1]+6]),3.1,'open'],r:[...aim(S,1190,Y+2,[g[0]+70,g[1]+42]),3,'open'],lean:-.05*k});
 S.cam([1000,650,1.45],[985,655,1.6])});
shot('54b',(S,l,d)=>{KIT2(S,{});const t=said(S,'will');gramps(S,960,950,0,{t:-.12,tilt:.09*ss(P(l,t-.1,t+.25)),mood:moods(l,[0,'proud'],[.32,'soft']),talk:talk(S,l,.05,d-.1),look:[-.15,.3],r:[70,-190,-.2,'open'],l_:[-70,-190,3.3,'open']});
 S.prop('jar',960,951,190,c=>jar(c,1),{mv:'held',by:'gramps'});
 S.over(c=>{const u=back(P(l,t-.05,t+.3));if(u<=0)return;c.globalAlpha=.95;c.strokeStyle=INK;c.lineWidth=20;c.stroke(ov(960,350-8*u+3*sin(l*5),74*u,17*u));c.strokeStyle='#FFD93B';c.lineWidth=10;c.stroke(ov(960,350-8*u+3*sin(l*5),74*u,17*u))});if(l>t+.2)fxAt(S,960,420,c=>shine(c,l-t,150,'#FFF3B0'));S.cam([960,560,2],[960,545,2.3])});
shot('54c',(S,l,d)=>{KIT2(S,{});const t=said(S,'open'),X=880,Y=950,j=[1062,842],k=P(l,t,d);
 S.prop('jar',j[0],Y+1,Y+1-j[1],c=>l<t?jar(c,.95):jarOpen(c,.95),{mv:'held',by:'you'});
 you(S,X,Y,8,{t:-.35,look:[-.9,-.4],mood:'bored',l_:[...aim(S,X,Y,[j[0]-50,j[1]-56],{age:8}),.2,'open'],r:[...aim(S,X,Y,[j[0]+40,j[1]-120-46*ss(P(l,t,t+.12))],{age:8}),-2.2,'fist',1],arm:1.1});
 if(l>=t)S.over(c=>put(c,j[0]+60+260*k,j[1]-150-300*k+260*k*k,k*7,.95,c=>lidC(c)));
 POP(S,1215,640,t,'POP!',.62);S.cam([985,710,2.05],[995,705,2.2])});
shot('55a',(S,l,d)=>{K.kitchen(S,{table:1});const t=said(S,'lock'),u=ss(P(l,0,t)),v=ss(P(l,t+.16,d)),h=[985+120*v,700-70*(1-u)-60*v];
 gramps(S,1000,880,0,{t:-.1,lean:-.06,mood:moods(l,[0,'focus'],[t+.05,'smirk']),look:[-.2,.7],l_:[...aim(S,1000,880,[880,735]),.4,'open'],r:'down',noArm:'r'});S.item(934,c=>farm(c,[1062,628],[lerp(l<t+.1?h[0]-20:985,1110,v),lerp(l<t+.1?h[1]-92:612,600,v)],{len:250,bend:1,a:2.2}));
 S.prop('jar',960,931,176,c=>jar(c,1.45,{chain:1}),{on:'table',zy:931});
 S.item(932,c=>put(c,l<t+.1?h[0]-24:961,l<t+.1?h[1]-55+5:650,l<t?.18*sin(l*14)*(1-u):0,1.5,c=>lockC(c)));
 if(l>t)fxAt(S,960,650,c=>shine(c,l-t,90,'#FFF3B0'));S.cam([970,610,1.85],[965,625,2.05])});
shot('55b',(S,l,d)=>{K.kitchen(S,{table:1});const t=said(S,'open'),k=P(l,t,d),jt=l<t?2*sin(l*70)*P(l,0,t):0;
 you(S,800,890,8,{t:-.2,look:[-.7,-.5],mood:'bored',r:[...aim(S,800,890,[985+jt,572],{age:8}),1.2,'fist',1],l_:'chin',arm:1.3,up:0});
 S.prop('jar',985+jt,931,176,c=>l<t?jar(c,1.15,{chain:1,lock:1}):jarOpen(c,1.15),{on:'table',ok:'the jar shakes in your hand',zy:931});
 if(l>=t){S.over(c=>put(c,985+330*k,650-60*k+150*k*k,k*9,1.2+3.6*k,c=>lockC(c)));S.over(c=>put(c,1000-60*k,590-330*k,k*8,1.1,c=>lidC(c)));for(let i=0;i<7;i++)S.over(c=>put(c,985+cos(i*2.1)*420*k,650+sin(i*2.1)*300*k+160*k*k,i+k*9,1.3,c=>ink(c,rr(-10,-6,20,12,6),'#D3DBE8',{lw:4,sh:0})))}
 POP(S,1190,480,t,'POP!',.7);S.cam([960,640,1.7],[960,640,1.8])});
shot('56a',(S,l,d)=>{K.living(S,{sofa:0,night:1});const a=.045*sin(l*2.6);
 const w=walk(S,{as:'gramps',id:'gramps'},[[1200,985],[1700,985]],{t0:.25,speed:190});
 S.solid('piano',620,1060,900,515,c=>{c.fillStyle='rgba(27,25,80,.3)';c.fill(ov(840,902,250,22));put(c,840,900,0,1.15,c=>jar(c,1));put(c,840,728,a,1.05,c=>pianoC(c))},{dep:30});
 S.over(c=>{c.fillStyle='rgba(190,215,255,.16)';c.fill(poly([[1330,130],[1630,130],[1010,1060],[430,1060]]))});
 gramps(S,w.x,w.y,0,{...w.p,mood:'smirk',look:l<1?[-.4,0]:[-1,.1],armsFront:[1],r:[92,-236+8*sin(l*12),-.6,'open'],l_:[26,-226-8*sin(l*12),-.6,'open']});
 if(abs(a)>.02)fxAt(S,840,740,c=>{for(const s of[-1,1])line(c,[[s*215,-10],[s*250,-34]],7,'#fff')});
 S.cam([960,620,1.12],[985,640,1.3]);night(S,1180,560,1150,'#D5E2FF','#3F4A9C');glowAt(S,1480,280,330,.5,'210,228,255')});
shot('57a',(S,l,d)=>{KIT2(S,{});const k=P(l,0,d),j=2+9*k,q=sin(l*52)*j*.004;const red=K.mixc('#EFBE92','#F0483A',.75*ss(P(l,.1,d*.8)));
 gramps(S,600,900,0,{t:.4,mood:moods(l,[0,'ok'],[said(S,'hands'),'smirk']),look:[.9,.2],r:'back',l_:'back'});
 dad(S,1010,955,{skin:red,t:-.06,tilt:q*1.6,lean:q,mood:moods(l,[0,'focus'],[said(S,'both'),'puff'],[said(S,'towel'),'angry']),look:[0,.7],sweat:1,held:[{h:'b',x:0+sin(l*60)*j*.4,y:-168,f:c=>{jar(c,1.05);c.scale(1.12,1.12);ink(c,sp([[-62,-136],[-30,-148],[30,-148],[62,-136],[74,-92],[50,-70],[20,-104],[-20,-100],[-52,-66],[-74,-94]]),'#fff',{lw:5})}}],r:[62,-318,3.6,'fist',1],l_:[-72,-226,.3,'fist',1]});
 fxAt(S,1010,430,c=>{for(const s of[-1,1])for(let i=0;i<3;i++){const u=(l*2.1+i/3)%1;if(l<said(S,'both'))continue;c.globalAlpha=min(1,(1-u)*2);ink(c,ov(s*(130+u*110),-30-u*70,14+u*22,12+u*18),'#fff',{lw:4,sh:0});c.globalAlpha=1}});
 S.over(c=>{if(l>said(S,'hands'))put(c,1068,352,.1,1+.15*sin(l*20),c=>{for(const p of[[[-20,-8],[-7,-7],[-8,-20]],[[20,-8],[7,-7],[8,-20]],[[-20,8],[-7,7],[-8,20]],[[20,8],[7,7],[8,20]]])line(c,p,7,'#C21F1F')})});
 S.cam([990,600,1.5],[1000,560,1.8])});
shot('57b',(S,l,d)=>{KIT2(S,{});
 gramps(S,1240,850,0,{t:-.4,mood:'smirk',look:[-.8,.9],r:'hip',l_:'hip'});you(S,620,850,8,{t:.35,mood:'bored',look:[.7,.8]});
 S.item(940,c=>{c.fillStyle='rgba(27,25,80,.2)';c.fill(ov(930,972,350,26))});
 dad(S,1190,946,{pose:'lie',t:.1,noSh:1,mood:moods(l,[0,'shock'],[said(S,'lie'),'sleep']),skin:'#F2A083',r:'out',l_:'down',tilt:.1});
 S.prop('jar',480,1000,0,c=>jar(c,1.15));fxAt(S,650,800,c=>stars(c,l,90));S.cam([900,700,1.3],[880,712,1.4])});
shot('58a',(S,l,d)=>{K.kitchen(S,{table:0});const t=said(S,'fingers'),tw=ss(P(l,said(S,'open'),t)),k=back(P(l,t,t+.25)),h=-70*k+(l<t?0:-4*sin(l*4));
 S.solid('tt',300,1620,1060,200,c=>{ink(c,rr(-400,852,2900,60,16),'#E2A45C',{hi:.18});ink(c,rr(-400,908,2900,900,4),'#B9824F',{sh:.2})});
 S.item(1061,c=>{c.translate(960,860);jarOpen(c,3)});
 S.item(1062,c=>{const x=960+6*sin(l*30)*(l<t?tw:0),y=860-405+h;put(c,x,y,-.1*k,3,c=>lidC(c));c.save();c.translate(x+12,y-196);c.rotate(1.57+.16*sin(tw*Math.PI*3)*(l<t?1:0));c.scale(.74,.74);bigHand(c,'scissors',{});c.restore()});
 fxAt(S,960,470,c=>{if(l>t){c.globalAlpha=1-P(l,t+.3,t+.8);for(let i=0;i<9;i++){const a=-Math.PI*(i+.5)/9;line(c,[[cos(a)*230,sin(a)*110],[cos(a)*(300+50*k),sin(a)*170*k]],10,'#fff')}c.globalAlpha=1}});
 POP(S,1330,420,t,'POP',.9);S.cam([960,560,1.12],[960,540,1.22])});
shot('58b',(S,l,d)=>{KIT2(S,{});const t=said(S,'such'),Y=955,p=[990,770],pt=9*abs(sin(l*9))*(l<t?1:0),tr=ss(P(l,t-.1,t+.12));
 gramps(S,1120,Y,0,{t:-.3,armsFront:[-1],mood:moods(l,[0,'sad'],[t+.15,'smirk'],[said(S,'hands'),'happy']),look:l<t+.1?[-.5,.6]:[-.2,-.05],l_:[...aim(S,1120,Y,p),2.9,'fist'],r:'back'});
 you(S,855,Y+3,8,{t:lerp(.45,-.45,tr),armsFront:[1],mood:moods(l,[0,'sad'],[t,'soft']),look:l<t-.05?[.7,-.4]:[-.7,-.2],r:[...aim(S,855,Y+3,[p[0]-8,p[1]-20-pt],{age:8}),.3,'open'],arm:1.15});
 S.cam([1000,660,1.7],[1030,620,2])});

// ==================== 59 to 69: arm wrestling in the garden
// the red headband around his hood: the same place as his head. o as given to him
const band=(S,x,y,o={},l=0)=>S.item((o.zy??y)+.2,c=>{const s=(o.s||1)*S.size,dy=o.pose=='sit'?210-o.seat/s:0,R=88;c.translate(x,y-(o.up||0));if(o.rot)c.rotate(o.rot);c.scale(s,s);c.translate(0,dy-200);c.rotate(o.lean||0);c.translate((o.t||0)*8,200-452+sin(l*1.6)*2);c.rotate(o.tilt||0);
 const w=sin(l*9)*8;ink(c,sp([[R*1.02,-R*.62],[R*1.5,-R*.95+w],[R*1.62,-R*.68+w],[R*1.12,-R*.42]]),'#E8463A',{lw:5});ink(c,sp([[R*1.0,-R*.58],[R*1.42,-R*.3-w],[R*1.36,-R*.08-w],[R*1.0,-R*.38]]),'#C93A30',{lw:5});
 ink(c,sp([[-R*1.09,-R*.6],[-R*.5,-R*.86],[0,-R*.94],[R*.5,-R*.86],[R*1.09,-R*.6],[R*1.12,-R*.3],[R*.55,-R*.55],[0,-R*.63],[-R*.55,-R*.55],[-R*1.12,-R*.3]]),'#E8463A',{lw:6,hi:.2})});
// the place of the match. H = where the two hands are. o: H, me (you), him, g (Grandpa, 0 = not there), pale, sand, mode 'sit' | 'flag' (he hangs on your arm like a flag, rot), place
const AW=(S,l,o={})=>{const H=o.H||[955,640],yx=745,hx=1190,Y=955,seat=112,hs=92,f=o.mode=='flag',rt=o.rot??-1.3,s=S.size;yard(S,{...o.place});K.gtable(S,'table',960,930,{w:150});K.stool(S,'stoolL',yx,945,{h:seat});K.stool(S,'stoolR',hx,945,{h:hs});
 if(o.g!==0)gramps(S,o.gpx??1010,o.gpy??800,o.pale||0,{...o.g});if(o.glass!==0)glass(S,o.gx??1050,935,170,o.sand??.5,{on:'table'});
 you(S,yx,Y,9,{pose:'sit',seat,t:.25,mood:'bored',arm:1.32,...o.me,armsFront:[1],r:[...aim(S,yx,Y,H,{age:9,seat,lean:o.me?.lean}),-1.2,'fist']});
 let q={band:1,mood:'strain',...o.him},x=hx;
 if(f){const L=575*s;x=H[0]-sin(rt)*L;const y=H[1]+cos(rt)*L;q={...q,rot:rt,up:Y+1-y,t:-.3,r:[16,-572,-1.57,'fist'],l_:[-14,-574,-1.57,'fist'],hem:-40,ok:'he hangs on your arm',noSh:1};S.item(700,c=>{c.fillStyle='rgba(27,25,80,.16)';c.fill(ov(x-260,Y+6,300,16))})}
 else{q={...q,pose:'sit',seat:hs,t:-.3};const a=aim(S,x,Y+1,[H[0]+6,H[1]],{...q,death:1});q.l_=[...a,-2.2,'fist'];q.r=q.both?q.both:q.r||'lap'}
 him(S,x,Y+1,q);band(S,x,Y+1,q,l)};
const ice=(k=1,s=1)=>({h:'l',front:0,f:c=>put(c,0,-26,-.12,s*1.15,c=>icecream(c,1,k))});
shot('59a',(S,l,d)=>{AW(S,l,{sand:.95,pale:.05,g:{mood:'ok',look:[0,.6]},gpx:960,gx:1050,me:{look:[.8,0],mood:'ok',l_:'front'},him:{mood:'focus',look:[-1,0]}});S.cam([965,590,1.3],[965,580,1.4])});
shot('59b',(S,l,d)=>{yard(S,{shed:0});const t=said(S,'headband'),X=960,Y=955,seat=92;K.stool(S,'stoolR',X,945,{h:seat});const u=ss(P(l,.1,t)),j=l>t?5*sin((l-t)*60)*Math.exp(-(l-t)*9):0,q={pose:'sit',seat,t:-.05,band:1,mood:moods(l,[0,'focus'],[t,'angry']),look:[0,.1],tilt:j*.01,l_:[-96-16*u,-452,-1.2,'fist'],r:[112+34*u,-470-10*u,-1.9,'fist']};him(S,X,Y,q);band(S,X,Y,q,l);if(l>t)fxAt(S,960,470,c=>shine(c,l-t,190,'#fff'));S.cam([960,470,2.05],[960,455,2.4])});
shot('60a',(S,l,d)=>{AW(S,l,{g:0,glass:0,me:{t:.12,mood:moods(l,[0,'bored']),l_:'chin',tilt:-.07,talk:talk(S,l,.1,said(S,'you',0)+0>0?said(S,'you',1)-.02:.8),look:[.5+.3*sin(l*2),-.35]},him:{mood:'strain'}});S.cam([790,610,2.15],[780,600,2.35])});
shot('61a',(S,l,d)=>{const j=1+P(l,0,d)*1.6;AW(S,l,{g:0,glass:0,H:[955+sin(l*47)*3*j,640+cos(l*53)*2*j],him:{t:-.2,sweat:1,mood:moods(l,[0,'strain'],[said(S,'minutes'),'panic']),lean:sin(l*55)*.008*j,tilt:sin(l*61)*.016*j,look:[-.8,.1]}});for(let i=0;i<5;i++)fxAt(S,1190,470,c=>{const u=(l*1.5+i*.2)%1,a=-2.6+i*.55;ink(c,sp([[0,-13],[8,4],[0,12],[-8,4]].map(p=>[p[0]+cos(a)*(130+u*120),p[1]+sin(a)*(110+u*90)+u*u*90])),'#9ADCFF',{lw:4,sh:0})});WORD(S,'4 MINUTES',{t:said(S,'four'),y:170,size:130});S.cam([1130,540,1.95],[1150,530,2.15])});
shot('62a',(S,l,d)=>{const t=said(S,'both'),k=ss(P(l,t,t+.3)),j=1+2*k,le=.3*ss(P(l,said(S,'pulls')-.1,said(S,'hard')+.2)),H=[955+sin(l*47)*2*j,640+cos(l*53)*2*j],q={lean:le+sin(l*50)*.006*j,seat:92,pose:'sit',death:1};
 const b=aim(S,1190,956,[H[0]+34,H[1]+30],q);AW(S,l,{H,sand:.6,pale:.35,gpx:985,g:{mood:moods(l,[0,'ok'],[t,'sad']),look:[-.2,.7]},gx:1055,me:{mood:'bored',look:[.7,-.3],l_:'front'},him:{t:-.3,sweat:1,lean:q.lean,mood:moods(l,[0,'strain'],[t,'panic']),both:{a:'lap',b:[...b,-2.2,'fist'],k}}});S.cam([1000,585,1.35],[1035,572,1.47])});
shot('62b',(S,l,d)=>{const t=said(S,'leave'),k=back(P(l,.1,t+.2)),rt=lerp(-1.18,-1.52,k)+.05*sin(l*13);AW(S,l,{mode:'flag',rot:rt,H:[950,600+4*sin(l*13)],sand:.55,pale:.4,gpx:610,gpy:750,g:{s:.86,mood:'shock',look:[.9,0],t:.3},glass:1,gx:960,me:{mood:'bored',look:[.8,-.2],l_:'front'},him:{mood:'panic',tilt:.5,sweat:1}});for(let i=0;i<4;i++)S.over(c=>line(c,[[1500+i*60,470+i*34-40*k],[1650+i*50,480+i*34-60*k]],8,'rgba(255,255,255,.85)'));S.cam([1130,575,1.18],[1145,570,1.27])});

shot('63a',(S,l,d)=>{const a=sin(l*7.2),H=[1010+34*a,560-26*abs(a)],rt=-1.42+.2*sin(l*7.2-.9);yard(S,{wall:0});
 // SLEEP stands beside the shed, still
 K.sleeper(S,415,792,{s:.92});
 mom(S,1745,775,{s:.86,t:-.3,mood:'happy',l_:'wave',r:'hip'});
 K.stool(S,'stoolL',850,945,{h:112});you(S,850,955,9,{s:1.12,pose:'sit',seat:112,t:.25,mood:'yawny',l_:'yawn',arm:1.35,armsFront:[1],r:[...aim(S,850,955,H,{age:9,seat:112,s:1.12}),-1.5+.3*a,'fist']});
 const Z=.86,L=575*S.size*Z,x=H[0]-sin(rt)*L,y=H[1]+cos(rt)*L,q={s:Z,rot:rt,up:965-y,t:-.3,tilt:.5,band:1,mood:'panic',sweat:1,r:[16,-572,-1.57,'fist'],l_:[-14,-574,-1.57,'fist'],hem:-40,noSh:1,ok:'he hangs on your arm'};him(S,x,965,q);band(S,x,965,q,l);
 S.cam([1050,615,1.13],[1055,615,1.18])});
shot('64a',(S,l,d)=>{const lk=abs(sin(l*4.2));AW(S,l,{g:0,glass:0,H:[955+sin(l*47)*3,640],me:{t:.1,mood:'bored',tilt:-.1+.05*lk,look:[-.6,.5],l_:[-66,-142-10*lk,-1.4,'fist'],held:[ice(1,.92)]},him:{mood:'panic',sweat:1,tilt:sin(l*50)*.02,look:[-.9,.2]}});S.item(955.6,c=>{c.translate(725,703);c.rotate(.5);ink(c,rr(-42*lk,-11,14+42*lk,22,11),'#F47C85',{lw:4.5,sh:0})});S.cam([880,620,1.75],[850,612,2])});
shot('64b',(S,l,d)=>{yard(S,{shed:0,wall:0});const t=said(S,'hated');K.gtable(S,'table',960,985,{w:260});glass(S,1130,990,170,lerp(.46,.4,l/d),{on:'table',s:1.05});gramps(S,930,860,.5,{t:.05,mood:moods(l,[0,'focus'],[t,'angry']),look:[-.95,.45],sweat:l>t?1:0,r:'cross',l_:'cross'});
 // the ice cream, big and happy in front of him
 S.over(c=>{const k=.06*sin(l*4.2);put(c,570,700,-.1+k,2.9,c=>icecream(c,1,1));c.save();c.translate(570,790);tube(c,[[-330,260],[-150,150],[-8,20]],78,'#37A862');ink(c,ov(0,8,46,42),'#F9CDA2',{lw:8});for(const y of[-12,6,24])line(c,[[14,y],[40,y+2]],6,'#C99B77');c.restore()});fxAt(S,570,560,c=>shine(c,l,120,'#fff'));
 S.cam([900,570,1.5],[880,580,1.8])});
// very close: the two hands over the table. a = how far yours goes down (radians), j = trembling
const HANDS=(S,l,a,j)=>{yard(S,{shed:0,wall:0,house:0});S.item(1,c=>{c.fillStyle='rgba(255,255,255,.2)';c.fillRect(-2000,-2000,6000,5200)});S.solid('tt',300,1620,1060,200,c=>{ink(c,rr(-900,872,3800,60,16),'#E9A85C',{hi:.18});ink(c,rr(-900,930,3800,900,4),'#C98A4F',{sh:.2})});
 S.item(1062,c=>{c.translate(960+sin(l*51)*j,900+cos(l*43)*j*.4);c.rotate(a);const arm=(dir,k,o)=>{c.save();c.scale(dir,1);c.translate(-46,-452);c.rotate(-1.02);bigHand(c,'rock',o);c.restore()};arm(1,'rock',{});c.save();c.translate(-4,8);c.scale(-1,1);c.translate(-40,-440);c.rotate(-1.02);bigHand(c,'rock',{bone:1,band:1});c.restore()})};
shot('65a',(S,l,d)=>{const t=said(S,'moves'),k=ss(P(l,t,t+.2)),j=2+P(l,0,t)*7;HANDS(S,l,-.075*k,j*(1-k*.4));for(let i=0;i<3;i++)fxAt(S,1250,330+i*60,c=>{const u=(l*1.3+i*.33)%1;c.translate(u*60,u*u*120);ink(c,sp([[0,-17],[11,6],[0,16],[-11,6]]),'#9ADCFF',{lw:5,sh:0})});if(k>.5)fxAt(S,770,430,c=>{for(const y of[-60,0,60])line(c,[[-20,y],[-80,y+8]],11,'#fff')});S.cam([960,540,1.3],[955,490,1.75])});
shot('66a',(S,l,d)=>{HANDS(S,l,-.075,3);const t=said(S,'centimeter'),u=back(P(l,.02,.26));S.item(1063,c=>{c.translate(585,1100-560*u);ink(c,rr(-80,-230,150,900,10),'#FFE08A',{lw:8});for(let i=0;i<24;i++)line(c,[[70,-200+i*34],[70-(i%4?34:62),-200+i*34]],i%4?5:8,INK,0);for(let i=0;i<5;i++)text(c,String(8-i),-32,-198+i*136,46,INK,{edge:0});ink(c,ov(-86,120,42,64,.2),'#DDE0E8',{lw:8});tube(c,[[-520,420],[-300,240],[-120,136]],74,'#E2E4EA')});
 S.item(1064,c=>{if(l>t-.05){c.globalAlpha=1;const g=back(P(l,t-.05,t+.15));c.translate(706,500);c.scale(g,g);for(const y of[-40,40])line(c,[[-36,y],[52,y]],9,'#E8463A',0);line(c,[[8,-34],[8,34]],9,'#E8463A',0)}});
 WORD(S,'1 CENTIMETER!',{t:t,y:190,size:130});S.cam([880,530,1.35],[870,520,1.48])});
shot('67a',(S,l,d)=>{yard(S,{wall:0});const t=said(S,'sit'),k=ss(P(l,t-.15,t+.35)),h=lerp(150,96,k)+7*sin((l-t)*16)*Math.exp(-(max(0,l-t-.3))*5)*(l>t+.3?1:0),X=880,Y=920,le=.05-.16*k;
 // an old garden chair with a cloth that gives way
 S.solid('chairG',X-90,X+90,Y-8,h,c=>{for(const s of[-1,1]){line(c,[[X+s*120,Y+4],[X-s*110,Y-184]],19,INK,0);line(c,[[X+s*120,Y+4],[X-s*110,Y-184]],10,'#C98A4F',0);line(c,[[X+s*124,Y-184],[X+s*138,Y-440]],19,INK,0);line(c,[[X+s*124,Y-184],[X+s*138,Y-440]],10,'#C98A4F',0)}ink(c,sp([[X-132,Y-430],[X+132,Y-430],[X+122,Y-250],[X+118,Y-184],[X+40,Y-h-4],[X,Y-h+4],[X-40,Y-h-4],[X-118,Y-184],[X-122,Y-250]]),'#F47C85',{lw:7});for(const x of[-96,-48,0,48,96]){c.fillStyle='rgba(255,255,255,.75)';c.fillRect(X+x-9,Y-418,18,220)}},{soft:1});
 gramps(S,X,Y,.55+.35*k,{pose:'sit',seat:h,t:.05,lean:le,tilt:-.1*k,mood:moods(l,[0,'scared'],[t+.2,'sad']),look:[lerp(.8,.1,k),lerp(.2,-.6,k)],r:[-26,...[lerp(-168,-140,k)],3.3,'open'],l_:'down',sweat:1});
 K.gtable(S,'table',1230,935,{w:150});glass(S,1180,940,170,.1,{on:'table'});S.cam([960,640,1.6],[930,640,1.85])});
shot('68a',(S,l,d)=>{const t=said(S,'finish'),mk=ss(P(l,t-.22,t))*(1-ss(P(l,t+.3,t+.55)));AW(S,l,{g:0,glass:0,H:[948+sin(l*47)*3,642],me:{t:.05,mood:moods(l,[0,'bored'],[t-.05,'wow'],[t+.2,'puff'],[said(S,'cream'),'proud']),look:[-.3,.4],l_:[lerp(-72,-22,mk),lerp(-132,-150,mk),-1.4,'fist'],held:[{h:'l',f:c=>{const z=1-ss(P(l,t+.02,t+.16));if(z>0)put(c,0,-20,-.1,1.05*z,c=>icecream(c,1,.2))}}]},him:{mood:'panic',sweat:1}});for(let i=0;i<6;i++)if(l>t+.1)fxAt(S,735,690,c=>{const u=clamp((l-t-.1)/.5);c.globalAlpha=1-u;ink(c,rr((i-2.5)*22*(1+u*2),u*u*150-u*40,13,10,3),'#E7A85A',{lw:3.5,sh:0})});S.cam([770,620,2.3],[770,615,2.5])});
shot('68b',(S,l,d)=>{const t0=said(S,'hand')+.05,t=said(S,'goes'),k=P(l,t0,t)**2.4,H=[lerp(948,1068,k),lerp(585,765,k)],rt=lerp(-1.36,-1.5,k)-(l>t?.06*sin((l-t)*30)*Math.exp(-(l-t)*7):0);
 AW(S,l,{mode:'flag',rot:rt,H,sand:.04,pale:.85,gpx:610,gpy:750,gx:885,g:{s:.86,t:.3,mood:moods(l,[0,'scared'],[t+.1,'shock'],[t+.6,'happy']),look:[.9,.2]},me:{mood:'bored',look:[.7,.2],l_:'front'},him:{mood:moods(l,[0,'panic'],[t,'shock']),tilt:.45,sweat:1}});
 POP(S,1180,560,t,'THUD!',1);fxAt(S,1080,770,c=>dust(c,l-t,1.7));fxAt(S,1500,900,c=>dust(c,l-t-.05,1.5));S.shake(t,26,6);S.cam([1100,585,1.2],[1110,590,1.27])});
shot('69a',(S,l,d)=>TURN(S,l,d,{set:'garden',band:1,left:.05,say:l<said(S,'says')?1:0,k:.95}));

// ==================== 70 to 76: the night in the shed
// the same shed as in the garden, but near
const SHEDX=(S,o={})=>{yard(S,{time:'night',shed:0,wall:0,house:0,sx:1560});const X=1040,Y=960,k=2.3,w=[X-128*k,Y-230*k,96*k,86*k];S.solid('shed',X-150*k,X+150*k,Y-60,900,c=>{put(c,X,Y,0,k,c=>K.shedC(c,{night:1,lit:o.lit}));c.save();c.clip(rr(...w,8));o.sil&&o.sil(c,w);c.restore();line(c,[[w[0]+w[2]/2,w[1]],[w[0]+w[2]/2,w[1]+w[3]]],12,INK,0);line(c,[[w[0],w[1]+w[3]/2],[w[0]+w[2],w[1]+w[3]/2]],12,INK,0);c.strokeStyle=INK;c.lineWidth=15;c.stroke(rr(...w,8))},{dep:20});
 if(o.lit)glowAt(S,w[0]+w[2]/2,w[1]+w[3]/2,420,.42);return w};
const SHADE='#6B4A1E';
shot('70a',(S,l,d)=>{const up=.5+.5*sin(l*5.2);SHEDX(S,{lit:1,sil:(c,w)=>{c.translate(w[0]+w[2]/2,w[1]+w[3]);c.fillStyle=SHADE;c.fill(sp([[-62,20],[-56,-60],[-44,-128],[0,-168],[44,-128],[56,-60],[62,20]]));c.strokeStyle=SHADE;c.lineCap='round';c.lineWidth=20;for(const s of[-1,1]){const y=lerp(-50,-160,up);c.stroke(poly([[s*48,-52],[s*86,-40],[s*82,y]],false));c.fillRect(s*82-26,y-7,52,14);for(const q of[-1,1])c.fill(ov(s*82+q*22,y,8,17))}c.lineWidth=9;c.stroke(sp([[48,-122],[68,-132+up*10],[84,-118]],false))}});
 for(let i=0;i<3;i++)fxAt(S,860+cos(l*2.2+i*2)*150,520+sin(l*3.1+i*2.4)*90,c=>{c.fillStyle='#FFF6D8';for(const s of[-1,1])c.fill(ov(s*6,0,7,4+3*abs(sin(l*30+i)),s*.5))});S.cam([960,470,1],[880,520,1.75])});
// inside: boards, a shelf, a lamp that swings. o: day, off (the lamp is out)
const SHEDIN=(S,l,o={})=>{S.floor=[780,1040];S.bg(c=>{c.fillStyle='#B07A4E';c.fillRect(-900,-1000,3800,1780);for(let x=-900;x<2900;x+=120)line(c,[[x,-1000],[x,780]],6,'#8E5C38',0);for(let i=0;i<20;i++){c.strokeStyle='#8E5C38';c.lineWidth=4;c.stroke(ov(-800+i*187+hsh(i)*60,-100+hsh(i,2)*800,9,15))}c.fillStyle='#8A5F42';c.fillRect(-900,780,3800,1400);for(let j=0;j<6;j++)line(c,[[-900,800+j*j*14+j*40],[2900,800+j*j*14+j*40]],5,'#6E4830',0);line(c,[[-900,780],[2900,780]],8,INK,0);
  ink(c,rr(1360,150,290,250,6),o.day?'#CDEFFF':'#26306E',{lw:9});if(!o.day){c.fillStyle='#FFF3C4';c.fill(ov(1560,230,34));c.fillStyle='#fff';for(let i=0;i<7;i++)c.fill(ov(1380+i*36,180+hsh(i)*180,3))}line(c,[[1505,150],[1505,400]],10,INK,0);line(c,[[1360,275],[1650,275]],10,INK,0);
  ink(c,rr(240,330,520,24,5),'#8E5C38');for(let i=0;i<5;i++)put(c,300+i*96,330,0,.62,c=>i%2?ink(c,poly([[-50,-70],[50,-70],[36,0],[-36,0]]),'#D9734A',{lw:9}):jar(c,1));
  for(const[x,f]of[[330,0],[420,1],[520,2]]){line(c,[[x,420],[x,680]],16,INK,0);line(c,[[x,420],[x,680]],8,'#C98A4F',0);if(f==0)ink(c,sp([[x-34,660],[x+34,660],[x+26,740],[x,762],[x-26,740]]),'#AEB9CC');if(f==1)for(let i=-2;i<3;i++)line(c,[[x+i*14,674],[x+i*18,740]],7,INK,0);if(f==2)ink(c,rr(x-42,668,84,40,6),'#E8705F')}});
 const a=.09*sin(l*1.9);S.over(c=>put(c,960,-60,a,1,c=>{line(c,[[0,-900],[0,170]],7,INK,0);ink(c,sp([[-58,226],[-28,170],[28,170],[58,226]]),'#37A862',{hi:.2});ink(c,ov(0,236,24,24),o.off?'#8A93A8':'#FFF0A8',{lw:6,sh:0})}));
 if(!o.off&&!o.day)glowAt(S,960+a*-250,190,760,.42)};
const headbandC=(c,s=1)=>put(c,0,0,0,s,c=>{ink(c,sp([[-80,-6],[-40,-30],[20,-26],[64,-8],[40,12],[-30,16]]),'#E8463A',{lw:6});ink(c,sp([[60,-10],[112,-28],[118,-6],[66,6]]),'#C93A30',{lw:5})});
shot('71a',(S,l,d)=>{SHEDIN(S,l);const X=960,Y=955,t1=said(S,'strong'),t2=said(S,'trains'),t3=said(S,'secret'),q={t:lerp(.05,.35,ss(P(l,t3+.45,d))),band:1,tilt:.12*sin(l*3.4)*(l<t1?1:0)+.0,lean:.2*sin((l-t2)*6)*ss(P(l,t2,t2+.25))*(1-ss(P(l,t3-.1,t3+.1))),mood:moods(l,[0,'focus'],[t1,'proud'],[t2,'focus'],[t3,'sus'],[t3+.5,'focus']),look:l<t1?[.2,0]:l<t2?[-.8,.2]:l<t3+.1?[0,0]:[l<t3+.45?-1:1,.1],
  l_:arms(l,[0,[-150,-470,-1.9,'fist'],.2],[.55,[-140,-330,3.4,'fist'],.25],[1.05,[-150,-480,-1.9,'fist'],.25],[t1,[-128,-468,-1.1,'fist'],.25],[t2,'up',.3],[t3,'down',.3]),r:arms(l,[0,[140,-330,-.3,'fist'],.2],[.55,[150,-470,-1.2,'fist'],.25],[1.05,[140,-330,-.3,'fist'],.25],[t1,[-52,-396,3.1,'point'],.25],[t2,'up',.3],[t3,[26,-392,-1.57,'point'],.3],[t3+.62,'down',.25])};
 him(S,X,Y,q);band(S,X,Y,q,l);if(l>t1+.2&&l<t2)fxAt(S,810,430,c=>shine(c,l-t1,80,'#FFF3B0'));S.cam([960,590,1.35],[960,560,1.62])});
shot('71b',(S,l,d)=>{SHEDIN(S,l);const t=said(S,'jar'),X=600,Y=955,q={t:.4,band:1,mood:moods(l,[0,'shock'],[said(S,'Grandpa'),'focus']),look:[.9,-.4],r:'down',l_:arms(l,[0,'down'],[said(S,'Grandpa'),'chin',.25])};him(S,X,Y,q);band(S,X,Y,q,l);
 S.solid('big',870,1330,Y-8,480,c=>{c.fillStyle='rgba(27,25,80,.3)';c.fill(ov(1100,Y,270,22));c.translate(1100,Y);bigJar(c,1.22,{},l)});fxAt(S,1100,640,c=>shine(c,l,250,'#fff'));S.cam([980,800,1.55],[960,600,1.3])});
shot('72a',(S,l,d)=>{SHEDIN(S,l);const k=P(l,0,d),j=1+k*7,Y=955,ja=sin(l*46)*.0022*j,lk=.025*k+.004*sin(l*60)*j*.3;S.solid('big',640,1160,Y-8,480,c=>{c.fillStyle='rgba(27,25,80,.3)';c.fill(ov(900,Y,270,22));c.translate(900,Y);bigJar(c,1.22,{a:ja,lid:lk},l)});
 const F=[1158,835],q={rot:.42+.03*sin(l*50)*k,up:120,t:-.35,band:1,sweat:1,mood:moods(l,[0,'strain'],[said(S,'He',1),'panic']),tilt:-.14+sin(l*55)*.012*j,ok:'his sandals push against the jar',noSh:1,look:[-.9,0]},g=dx=>[...aim(S,F[0],Y,[1085+dx,474+dx*.5+sin(l*46)*j*.4],{rot:q.rot,up:120,death:1}),3.3,'fist'];him(S,F[0],Y,{...q,l_:g(0),r:g(16)});band(S,F[0],Y,q,l);
 S.sh=[sin(l*71)*j*.7,cos(l*83)*j*.6];S.cam([1080,590,1.25],[1110,540,1.55])});
const JARTOP=(c,w,lid,rot)=>{c.fillStyle=SHADE;c.fillRect(w[0]+42,w[1]+118,w[2]-84,120);c.fillRect(w[0]+56,w[1]+104,w[2]-112,24);c.save();c.translate(w[0]+w[2]/2,w[1]+96-lid);c.rotate(rot);c.fill(rr(-78,-18,156,34,8));c.restore()};
shot('72c',(S,l,d)=>{const t=said(S,'opens'),k=P(l,t,t+.3),w=SHEDX(S,{lit:1,sil:(c,w)=>JARTOP(c,w,l<t?3*abs(sin(l*40)):230*outc(k),l<t?.03*sin(l*47):1.4*k)});POP(S,1080,420,t,'POP!',.62);S.shake(t,14,8);if(l>t)fxAt(S,w[0]+w[2]/2,w[1]+w[3]/2,c=>{c.globalAlpha=1-P(l,t,t+.45);for(let i=0;i<12;i++){const a=i/12*6.283;line(c,[[cos(a)*(150+60*k),sin(a)*(140+60*k)],[cos(a)*(190+110*k),sin(a)*(180+110*k)]],10,'#FFE27A')}});S.cam([880,540,1.9],[885,530,2.1])});
shot('73a',(S,l,d)=>{const t=said(S,'closes'),on=l<t+.02,k=clamp((l-t+.3)/.3),bk=(l-t)%.62<.09&&l>t+.5;SHEDX(S,{lit:on,sil:(c,w)=>{if(on)JARTOP(c,w,230*(1-k*k),.9*(1-k));else{const u=ss(P(l,t+.16,t+.24));if(u>0)for(const s of[-1,1]){c.fillStyle='#35E0FF';c.fill(ov(w[0]+w[2]/2+s*30+6*sin((l-t)*4),w[1]+140,12,(bk?1.5:14)*u))}}}});S.shake(t,10,9);fxAt(S,1130,450,c=>{const u=back(P(l,t,t+.15));if(u>0)put(c,0,0,.06,u,c=>text(c,'CLACK',0,0,84,'#fff',{f:'Lucky',edge:18}))});S.cam([890,545,2.2],[930,520,1.45])});
shot('74a',(S,l,d)=>{SHEDIN(S,l,{off:1});S.solid('big',700,1220,947,480,c=>{c.fillStyle='rgba(27,25,80,.35)';c.fill(ov(960,957,300,24));c.translate(960,955);bigJar(c,1.3,{who:1,hands:1,mood:'shock',look:l<.45?[0,-1]:l<.95?[-.9,.1]:[0,.1],fog:.25+.25*sin(l*3)},l)});S.item(990,c=>{c.translate(1330,1000);headbandC(c,1.05)});night(S,960,660,900,'#DDE8FF','#2E3A8E');S.over(c=>{c.fillStyle='rgba(190,215,255,.13)';c.fill(poly([[1360,150],[1650,150],[1200,1060],[560,1060]]))});S.cam([975,690,1.25],[965,700,1.75])});
const bird=(c,l,i,col)=>put(c,0,0,0,1.15,c=>{const hp=abs(sin(l*5+i))*5,op=sin(l*9+i*2)>0?8:1;c.translate(0,-hp);ink(c,sp([[-26,-14],[-10,-34],[14,-34],[24,-16],[8,0],[-12,0]]),col,{lw:5,hi:.2});ink(c,poly([[-24,-16],[-46,-24],[-42,-8]]),col,{lw:5});ink(c,ov(16,-36,16,15),col,{lw:5,hi:.2});ink(c,poly([[29,-40],[46,-34-op*.5],[29,-33]]),'#FFC531',{lw:4,sh:0});ink(c,poly([[29,-34],[44,-32+op*.6],[28,-28]]),'#FFC531',{lw:4,sh:0});c.fillStyle=INK;c.fill(ov(19,-39,3.4))});
shot('75a',(S,l,d)=>{yard(S,{shedOpen:1});const w=walk(S,{as:'you',id:'you',age:9,s:1.2},[[1160,965],[500,965]],{speed:215});for(const[x,y,i,q]of[[520,650,0,'#5BB5E8'],[660,650,2,'#FFC531'],[925,560,1,'#F47C85']]){fxAt(S,x,y,c=>bird(c,l,i,q));fxAt(S,x+44,y-60,c=>K.notes(c,l+i,.7))}
 you(S,w.x,w.y,9,{...w.p,s:1.2,t:-.6,mood:moods(l,[0,'bored'],[said(S,'pickles'),'sus']),tilt:.06*sin(l*4),look:[-.7,l<1?.3:-.05],l_:[-30,-168,-1.2,'fist'],held:[{h:'l',front:1,f:c=>{line(c,[[-6,4],[16,-34]],13,INK);line(c,[[-6,4],[16,-34]],6,'#5BB5E8')}}],r:'down'});
 S.item(966,c=>{c.translate(w.x,w.y);for(const[a,b,r]of[[-24,-500,14],[-62,-474,10]]){}});S.cam([w.x*.55+350,640,1.5],[w.x*.55+345,640,1.62])});
// the big jar with him, one hand waves (the glass is in front of it)
const jarWave=(c,s,l,o={})=>{bigJar(c,s,{who:1,hands:0,...o},l);put(c,0,0,0,s,c=>{const a=.42*sin(l*13);for(const sd of[-1,1]){const x=sd*128,y=sd>0?-196:-150,g=sd>0?a:0;tube(c,[[sd*104,-92],[sd*142,-116],[x,y+22]],34,'#46378F',{lw:6});c.save();c.translate(x,y);c.scale(sd,1);c.rotate(g);for(const[r,L]of[[-1.95,36],[-1.62,44],[-1.28,42],[-.95,35]]){c.save();c.rotate(r);ink(c,rr(4,-7,L,14,7),BONE,{lw:4.5,sh:0});c.restore()}ink(c,ov(0,0,20,19),BONE,{lw:5,sh:0});if(sd>0){c.rotate(-2.75);ink(c,rr(8,-12,34,24,11),'#fff',{lw:5,sh:.08});line(c,[[19,-10],[22,10]],3,'#B9C4D8');line(c,[[30,-10],[33,10]],3,'#B9C4D8')}c.restore()}line(c,[[166,-300],[170,-120]],9,'rgba(255,255,255,.6)');ink(c,sp([[-140,-86],[0,-78],[140,-86],[136,-18],[0,-8],[-136,-18]]),'#FFF7E0',{lw:6,sh:.05});text(c,'PICKLES',0,-46,66,'#E11D1D',{f:'Lucky',edge:0})})};
const POSTS=(S,o={})=>S.over(c=>{for(const x of[o.a??330,o.b??1490])ink(c,rr(x,-1000,130,2400,0),'#9A6237',{lw:9,d:22});ink(c,rr(-900,-1000,(o.a??330)+900,2600,0),'#B5743F',{lw:9,sh:0});ink(c,rr((o.b??1490)+130,-1000,1500,2600,0),'#B5743F',{lw:9,sh:0});for(let i=0;i<8;i++){line(c,[[(o.a??330)-60-i*110,-1000],[(o.a??330)-60-i*110,1500]],6,'#8E5730',0);line(c,[[(o.b??1490)+200+i*110,-1000],[(o.b??1490)+200+i*110,1500]],6,'#8E5730',0)}});
shot('75b',(S,l,d)=>{SHEDIN(S,l,{off:1,day:1});S.solid('big',700,1220,947,480,c=>{c.fillStyle='rgba(27,25,80,.35)';c.fill(ov(960,957,300,24));c.translate(960,955);jarWave(c,1.3,l,{mood:'sweat',look:[0,0]})});S.item(990,c=>{c.translate(1290,1000);headbandC(c,.9)});night(S,960,700,900,'#FFFDF2','#8C86C8');S.over(c=>{c.fillStyle='rgba(255,244,190,.24)';c.fill(poly([[560,-300],[1000,-300],[1360,1200],[620,1200]]))});POSTS(S,{a:470,b:1330});S.cam([960,690,1.3],[960,690,1.4])});
shot('76a',(S,l,d)=>{yard(S,{shed:0,wall:0});you(S,960,955,9,{t:0,mood:moods(l,[0,'sus'],[said(S,'back')-.1,'ok']),look:[0,.05],tilt:.05*sin(l*7),r:arms(l,[0,[70,-190,-1.4,'open'],.12],[.12,'wave',.18]),l_:'down'});fxAt(S,730,560,c=>bird(c,l,1,'#5BB5E8'));POSTS(S,{a:560,b:1240});S.cam([960,680,1.85],[960,675,2])});
