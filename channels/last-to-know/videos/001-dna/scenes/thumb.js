// Thumbnails of video 1, drawn in 1280 x 720 units. THUMBS[1]: one face, two men. THUMBS[2]: the photo in front of Dad
{const NAVY='#0D1730',NV2='#17264A',INK='#0A0F22',RED='#A8342C';
const poly=(c,p,f)=>pg(c,p,f),line=(c,p,w,f,o)=>br(c,p,w,f,o);
const txt=(c,s,x,y,z,f,al='left')=>{c.font=z+'px "League Gothic"';c.letterSpacing='0px';c.textAlign=al;c.textBaseline='alphabetic';c.fillStyle=INK;c.fillText(s,x+6,y+6);c.fillStyle=f;c.fillText(s,x,y)};
const paperTex=(c,a=.05)=>{const n=cvs(640,360,g=>{const d=g.createImageData(640,360),r=rng(11);for(let i=0;i<d.data.length;i+=4){const v=r()*255;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}g.putImageData(d,0,0)});c.save();c.globalCompositeOperation='overlay';c.globalAlpha=a;c.drawImage(n,0,0,1280,720);c.restore()};
// head units -> frame. head origin, scale as in the brief: eyes y 302, chin y 534
const HX=935.4,HY=332,HS=1.06,H=(c,f)=>at(c,HX,HY,0,HS,f),hp=(x,y)=>[HX+x*HS,HY+y*HS];
const CUT=[[932,-10],[928,180],[940,310],[932,410],[950,730]];
const YNG={...YOUNG,sk:'#C4B8A6',lt:'#ECE2CE',sh:'#7C7268',dp:'#322C2C',ln:'#120F14',wh:'#EFE8DA',ir:'#2E2C34'},DAN={...DAY,wh:'#FFFDF4',ir:'#3E7FA8'};
// four pancakes on a plate. drawn whole, the shadow half is laid over it later
const EL=(x,y,rx,ry,n=40)=>Array.from({length:n},(_,i)=>{const a=i/n*TAU,k=1+.012*sin(a*5+x);return[x+cos(a)*rx*k,y+sin(a)*ry*k]});
const plate=c=>{poly(c,EL(796,692,176,20),'#6E5A48');poly(c,EL(790,678,190,25),'#CDB48C');poly(c,EL(790,671,190,24),'#FFF1D0');poly(c,EL(790,672,150,16),'#E2CFA6');poly(c,[[800,672],[900,662],[975,668],[968,682],[900,692],[810,690]],'#B79C76');line(c,[[606,664],[640,652],[700,648]],4,'#FFFFFF')};
const stack=c=>{for(let i=0;i<4;i++){const x=790+[4,-7,6,-2][i],y=652-i*27,rx=[140,137,139,133][i],h=17,O='#4A2012';poly(c,EL(x,y+h,rx+5,29),O);poly(c,EL(x,y,rx+5,29),O);c.fillStyle=O;c.fillRect(x-rx-5,y,2*rx+10,h);
 poly(c,EL(x,y+h,rx,24),'#C9793A');c.fillStyle='#C9793A';c.fillRect(x-rx,y,2*rx,h);clipP(c,[[x+36,y-30],[x+rx+10,y-30],[x+rx+10,y+60],[x+20,y+60]],()=>{poly(c,EL(x,y+h,rx,24),'#8E4A22');c.fillStyle='#8E4A22';c.fillRect(x-rx,y,2*rx,h)});line(c,[[x-rx+4,y+14],[x-rx*.5,y+32],[x,y+36]],5,'#F0A85A');
 poly(c,EL(x,y,rx,24),i==3?'#FFD27C':'#E8A652');if(i==3){poly(c,EL(x+4,y+1,rx-18,18),'#F2B45C');poly(c,EL(x-6,y-2,rx-26,14),'#FFD27C');for(let j=0;j<9;j++)line(c,[[x-88+j*20,y-6+hsh(j)*12],[x-74+j*20,y-9+hsh(j)*12]],3,'#D98E44')}}
 // golden syrup and butter
 const y=571;sm(c,[[716,568],[752,558],[820,556],[866,564],[872,576],[850,584],[848,612],[838,622],[828,610],[826,588],[770,590],[762,604],[750,606],[744,588],[720,580]],'#E89A2C');sm(c,[[728,568],[760,561],[812,560],[800,568],[750,574]],'#FFD98A');line(c,[[834,588],[835,612]],4,'#FFD98A');
 poly(c,[[754,556],[800,546],[842,556],[798,570]],'#FFF0AE');poly(c,[[754,556],[798,570],[798,584],[754,570]],'#FFE27A');poly(c,[[798,570],[842,556],[842,569],[798,584]],'#D9A93E')};
// his hand on the left rim: fingers go under before the plate, the thumb lies on top after it
const handUnder=c=>{for(const[i,q]of[[0,[[560,706],[630,712],[716,704]]],[1,[[556,694],[620,702],[694,696]]]])fing(c,q,40,32,DAN,{crease:[.5]})};
const handOver=c=>{const M=[[516,652],[556,640],[592,646],[616,664],[622,690],[606,712],[570,728],[520,730]];sm(c,M,DAN.sk);clipP(c,M,()=>{sm(c,[[510,700],[560,694],[606,690],[630,676],[640,740],[510,740]],DAN.sh);sm(c,[[520,652],[556,643],[588,650],[570,660],[530,664]],DAN.lt)},1);line(c,[[604,712],[570,728],[530,731]],5,DAN.dp);fing(c,[[566,664],[612,650],[668,658]],42,30,DAN,{nail:1,crease:[.55]});for(const[x,y]of[[552,676],[570,690]])line(c,[[x,y],[x+20,y+6],[x+36,y+2]],3.6,DAN.sh)};
const sleeveP=(c)=>{ // upper arm and forearm in plaid, cuff buttoned to the hand
 const A=[[560,760],[470,760],[468,700],[500,650],[552,616],[640,604],[690,690],[600,760]];c.save();plaid(c,A,.5,560,690,FL);clipP(c,A,()=>{poly(c,[[560,690],[690,640],[700,760],[540,760]],'rgba(50,8,30,.45)');for(const q of[[[500,690],[540,668],[600,660]],[[520,640],[570,648],[620,632]]])line(c,q,9,'rgba(50,8,30,.55)')});c.restore();
 at(c,520,692,.02,1,()=>{const Q=[[-34,-50],[2,-46],[10,0],[4,46],[-32,54]];poly(c,Q,'#C94A3A');clipP(c,Q,()=>{poly(c,[[-40,8],[20,10],[20,70],[-40,70]],'#7E2430');poly(c,[[-40,-60],[20,-60],[20,-32],[-40,-34]],'#E66A4C')});line(c,[[2,-46],[11,0],[4,46]],6,'#3A1024');c.fillStyle='#FFF1D0';c.beginPath();c.arc(-14,-14,6.5,0,TAU);c.fill();c.fillStyle='#8E6A4A';c.fillRect(-16,-16,4,4)})};
const cap=c=>H(c,()=>{const b='#2F5D9E',d='#1C3B6B',l='#4F83C8',K='#0E1C38';
 // hard shadow of the peak over brow and temple
 poly(c,[[-117,-84],[60,-100],[60,-62],[-10,-58],[-60,-50],[-118,-56]],'#8E4A3C');
 const C=[[-112,-112],[-110,-164],[-94,-208],[-58,-240],[-4,-253],[40,-253],[40,-104]];poly(c,C,b);clipP(c,C,()=>{poly(c,[[-114,-112],[-112,-170],[-94,-212],[-56,-242],[-26,-249],[-66,-204],[-84,-120]],l);poly(c,[[-18,-254],[40,-254],[40,-104],[-24,-104],[-8,-180]],d);line(c,[[-14,-252],[-66,-202],[-84,-112]],3.4,d,{flat:1});for(let i=0;i<7;i++)line(c,[[-24-i*9,-240+i*8],[-28-i*9,-232+i*8]],2.2,'#BFD6F4')});
 c.fillStyle=l;c.beginPath();c.ellipse(-6,-253,17,8,0,0,TAU);c.fill();c.fillStyle=K;c.beginPath();c.arc(-88,-176,4.4,0,TAU);c.fill();
 c.fillStyle=K;c.beginPath();c.ellipse(-41,-170,35,36,0,0,TAU);c.fill();c.fillStyle='#FFFBEA';c.beginPath();c.ellipse(-43,-173,33,34,0,0,TAU);c.fill();clipP(c,EL(-43,-173,33,34),()=>{poly(c,[[-20,-210],[0,-210],[0,-130],[-40,-130]],'#D3C8B4');c.strokeStyle='#D0382C';c.lineWidth=4;for(const s of[-1,1]){c.beginPath();c.arc(-43+s*38,-173,24,s>0?2.0:-1.14,s>0?4.28:1.14);c.stroke();for(let i=-2;i<3;i++){const a=(s>0?PI:0)+i*.36,x=-43+s*38+cos(a)*24,y=-173+sin(a)*24;line(c,[[x-6,y-2],[x+6,y+2]],3,'#D0382C')}}});
 const B=[[-198,-86],[-184,-104],[-150,-118],[-96,-126],[-40,-125],[40,-122],[40,-88],[-40,-88],[-120,-66],[-184,-62]];poly(c,B,b);clipP(c,B,()=>{poly(c,[[-200,-80],[-120,-90],[-40,-100],[40,-99],[40,-50],[-200,-50]],K);poly(c,[[-190,-96],[-150,-118],[-96,-127],[-60,-126],[-104,-112],[-170,-92]],l);for(let i=0;i<3;i++)line(c,[[-182+i*12,-90-i*4],[-110+i*8,-106-i*4],[-10,-108-i*5]],2.4,d)});line(c,[[-112,-124],[-40,-124],[40,-121]],5,K,{flat:1})});
const hat=c=>H(c,()=>{const f='#3E3E4A',d='#23222C',l='#646474';poly(c,[[-20,-92],[118,-90],[112,-66],[46,-56],[-20,-56]],'#2A2424');
 poly(c,[[96,-108],[128,-108],[142,-58],[124,-46],[120,-20],[106,-32],[104,-70]],'#17131A');for(let i=0;i<7;i++)line(c,[[106+i*4,-100],[112+i*4,-70],[109+i*2.4,-36]],4,i%3?'#2A2630':'#4A4650');
 const C=[[-40,-244],[-4,-252],[38,-280],[92,-246],[126,-108],[-40,-108]];poly(c,C,f);clipP(c,C,()=>{poly(c,[[38,-284],[100,-250],[130,-100],[70,-100],[66,-206]],d);poly(c,[[-40,-250],[-4,-254],[36,-282],[50,-226],[16,-214],[4,-160],[-40,-150]],l);line(c,[[-6,-250],[22,-226],[40,-196]],8,d);poly(c,[[-40,-150],[126,-152],[134,-108],[-40,-108]],'#8A2C2C');poly(c,[[64,-152],[126,-152],[134,-108],[66,-108]],'#4A1519');poly(c,[[72,-154],[98,-156],[104,-106],[76,-106]],'#6A2022')});
 const B=[[-40,-124],[-6,-122],[60,-122],[150,-114],[198,-88],[150,-86],[60,-88],[-40,-88]];poly(c,B,f);clipP(c,B,()=>{poly(c,[[-40,-99],[60,-99],[200,-92],[200,-70],[-40,-70]],'#15141C');poly(c,[[-40,-126],[60,-124],[140,-116],[60,-112],[-40,-112]],l)})});
const wrinkles=c=>H(c,()=>{ // Dad only: smile corner, laugh lines, warm rim of lamp light
 line(c,[[-80,101],[-89,97],[-95,88]],6,DAN.ln);line(c,[[-98,72],[-101,84],[-95,96]],3.6,DAN.dp);line(c,[[-96,4],[-78,12],[-54,6]],4,DAN.dp);line(c,[[-92,12],[-76,20],[-58,16]],3,DAN.sh);
 poly(c,[[-117,14],[-110,20],[-107,46],[-96,82],[-88,122],[-80,146],[-86,146],[-95,112],[-103,78],[-114,44]],'#FFF0C4');poly(c,[[-117,-50],[-108,-46],[-101,-34],[-106,-14],[-112,6],[-117,14],[-109,-14],[-107,-34]],'#FFF0C4')});
const head=(c,dark)=>H(c,()=>face(c,dark?YNG:DAN,{cap:dark?0:1,fed:dark?1:0,tash:dark?0:1,smile:.35,look:-.05,brow:dark?.55:0,open:dark?.94:1.06}));
const man=(c,dark)=>{if(dark)head(c,1); // the whole figure once in each version; the caller clips it at the cut
 if(!dark){const T=[[905,520],[846,556],[760,580],[640,604],[560,640],[520,760],[1020,760],[1020,520]];c.save();plaid(c,T,.06,800,660,FL);clipP(c,T,()=>{poly(c,[[838,566],[1020,540],[1020,760],[900,760]],'rgba(50,8,30,.40)');poly(c,[[640,700],[960,700],[1020,620],[1020,760],[620,760]],'rgba(50,8,30,.5)');for(const q of[[[640,630],[700,668],[720,740]],[[850,590],[830,640],[850,730]]])line(c,q,11,'rgba(50,8,30,.5)')});c.restore()}
 else{const T=[[880,600],[966,584],[1052,512],[1110,556],[1206,596],[1290,640],[1300,760],[880,760]];poly(c,T,'#454553');clipP(c,T,()=>{for(let i=0;i<13;i++)line(c,[[1010+i*24,520],[1016+i*25,760]],2.6,'#77778A',{flat:1});poly(c,[[1120,560],[1300,640],[1300,760],[1180,760],[1160,660]],'rgba(6,6,16,.45)')});
  poly(c,[[900,566],[966,580],[1050,512],[1062,548],[1014,650],[968,740],[900,740]],'#F4EEDF');poly(c,[[1010,572],[1058,530],[1062,548],[1014,650],[968,740],[982,650]],'#A79F94');line(c,[[966,582],[992,626],[1010,650]],5,'#4A4450');poly(c,[[900,584],[966,582],[984,612],[968,642],[986,760],[900,760]],'#8A2A2C');poly(c,[[968,648],[986,760],[964,760],[952,650]],'#4A1418');for(let i=0;i<4;i++)line(c,[[930,680+i*26],[986,656+i*26]],6,'#5A181C');line(c,[[930,650],[968,647]],5,'#3A0E12');
  poly(c,[[1050,522],[1086,548],[1112,618],[1066,626],[1084,644],[986,760],[968,740],[1012,640]],'#5E5E6E');poly(c,[[1086,548],[1112,618],[1066,626],[1084,644],[986,760],[1010,760],[1110,652],[1090,632],[1130,626],[1100,552]],'#23232C');line(c,[[1052,524],[1010,644],[970,742]],5,'#191820')}
 H(c,()=>{if(!dark)pg(c,[[-34,150],[104,80],[116,190],[90,240],[0,300],[-60,250],[-44,214]],DAN.sh);});if(!dark)head(c,0);
 if(dark)hat(c);else{H(c,()=>poly(c,[[-60,214],[-40,196],[-16,236],[20,300],[-40,280]],DAN.dp));wrinkles(c);cap(c);
  // shirt collar
  poly(c,[[884,536],[852,556],[880,616],[946,636],[962,612],[912,574]],'#E0604A');poly(c,[[880,616],[946,636],[956,622],[896,594]],'#8E2A2C');line(c,[[884,536],[912,574],[962,612]],6,'#3A1024')}};
const cutClip=(c,right)=>{c.beginPath();if(right){c.moveTo(1290,-10);c.lineTo(932,-10)}else{c.moveTo(-10,-10);c.lineTo(932,-10)}for(const p of CUT)c.lineTo(...p);c.lineTo(right?1290:-10,730);c.closePath();c.clip()};
const T1=c=>{c.fillStyle=NAVY;c.fillRect(0,0,1280,720);
 // stairwell: a wedge of lamp light on the wall, treads from above
 poly(c,[[560,-10],[900,-10],[900,730],[600,730]],'#101D3C');for(let i=0;i<5;i++){const y=560+i*34+i*i*1.2,h=20+i*3,x=590-i*22;poly(c,[[-10,y],[x,y],[x-16,y+h],[-10,y+h]],i==0?'#1D305C':NV2);poly(c,[[-10,y],[x,y],[x-2,y+3.5],[-10,y+3.5]],'#33508A');poly(c,[[-10,y+h],[x-16,y+h],[x-20,y+h+6],[-10,y+h+6]],'#080E20')}
 // the red wall
 const W=[[880,-10],[1290,-10],[1290,730],[950,730]];poly(c,W,RED);clipP(c,W,()=>{poly(c,[[870,-10],[1130,-10],[1290,250],[1290,560],[1100,730],[870,730]],'#C23E32');for(let i=0;i<9;i++){c.fillStyle='rgba(70,8,18,.13)';c.fillRect(960+i*42,0,15,720)}});
 const L=cvs(2560,1440,()=>{}),g=L.getContext('2d');g.scale(2,2);
 const half=dark=>{g.save();g.clearRect(0,0,1280,720);cutClip(g,dark);man(g,dark);if(!dark)sleeveP(g);handUnder(g);if(1){g.save();plate(g);
   g.restore();stack(g);if(!dark)handOver(g)}
  if(dark){g.globalCompositeOperation='source-atop';g.globalAlpha=.56;g.fillStyle='#0E1540';g.fillRect(0,0,1280,720)}g.restore();g.globalAlpha=1;g.globalCompositeOperation='source-over';c.drawImage(L,0,0,1280,720)};
 // cast shadow of the figure on the wall is not drawn: the right half has no light. shadow of the stack on the shirt:
 half(true);c.save();cutClip(c,true);H(c,()=>{for(const q of[[[2,-30],[7,-36],[10,-28],[7,-22]],[[33,-36],[41,-33],[44,-27],[34,-22]]])poly(c,q,'#A6ACD4');c.fillStyle='#E4E8FF';c.fillRect(14,-35,6,6)});c.restore();half(false);
 paperTex(c,.06);
 txt(c,'HE\u2019S',48,246,176,'#FFF1D0');txt(c,'DOWNSTAIRS',48,412,176,'#FFC95C')};
// ---------- 2: the old photo held in front of Dad's head ----------
const T2=c=>{c.fillStyle=NAVY;c.fillRect(0,0,1280,720);
 poly(c,[[0,0],[150,0],[90,720],[0,720]],NV2);poly(c,[[300,0],[420,0],[380,720],[230,720]],'#121F42');
 const W=[[820,-10],[1290,-10],[1290,730],[982,730]];poly(c,W,'#CE5E38');clipP(c,W,()=>{for(let j=0;j<9;j++)for(let i=0;i<7;i++){const x=810+i*88+(j%2)*44,y=j*84;c.fillStyle=(i+j*2)%5==0?'#DE7446':'#D56840';c.fillRect(x+4,y+4,80,76)}c.fillStyle='#9A3E2A';for(let j=0;j<9;j++)c.fillRect(800,j*84-2,490,5);poly(c,[[1130,-10],[1290,-10],[1290,730],[1220,730]],'rgba(80,16,30,.35)');
  c.fillStyle='#4A2012';c.fillRect(1010,150,280,16);for(const[x,w,h,f,g]of[[1050,54,84,'#F2D9A0','#C79A5C'],[1122,44,64,'#4F8A80','#2E5C58'],[1184,60,98,'#F6E8C8','#C9B087']]){poly(c,[[x,150-h],[x+w,150-h],[x+w,150],[x,150]],f);poly(c,[[x+w*.6,150-h],[x+w,150-h],[x+w,150],[x+w*.6,150]],g);c.fillStyle='#4A2012';c.fillRect(x-3,150-h-10,w+6,11)}});
 // shoulders, arms
 const F2=['#C94A3A','#8E2A2C','#F0BC62',...FL.slice(3)],B=[[500,420],[330,452],[196,520],[120,740],[1160,740],[1086,520],[950,452],[780,420]];c.save();plaid(c,B,.03,640,600,F2);clipP(c,B,()=>{poly(c,[[880,430],[1180,500],[1180,740],[960,740]],'rgba(50,8,30,.42)');for(const q of[[[300,520],[322,620],[300,740]],[[980,520],[960,620],[990,740]],[[220,560],[250,600],[236,700]],[[1050,560],[1030,630],[1060,720]]])line(c,q,14,'rgba(50,8,30,.55)')});c.restore();
 // apron with straps
 poly(c,[[452,430],[506,424],[520,560],[470,560]],'#F6E8C8');poly(c,[[778,424],[828,430],[812,560],[764,560]],'#D3BD93');const A=[[430,508],[850,508],[842,740],[414,740]];poly(c,A,'#F6E8C8');clipP(c,A,()=>{poly(c,[[740,500],[860,500],[860,740],[786,740]],'#D3BD93');line(c,[[446,560],[470,640],[458,720]],9,'#D3BD93');line(c,[[430,512],[640,517],[850,512]],7,'#C4402F',{flat:1})});line(c,[[430,508],[420,620],[414,740]],6,'#4A2012');line(c,[[850,508],[846,620],[842,740]],6,'#4A2012');
 // tea towel on the right shoulder
 const TW=[[862,436],[938,448],[984,474],[972,690],[892,700],[880,540]];poly(c,TW,'#E9F0EA');clipP(c,TW,()=>{poly(c,[[930,440],[990,470],[990,710],[940,710]],'#A9BDBE');for(const y of[640,660])c.fillStyle='#2F5D9E',c.fillRect(860,y,140,9)});
 // shadow of the photo on his chest, hard
 at(c,640,262,-2*PI/180,1,()=>{c.fillStyle='rgba(26,8,26,.62)';c.fillRect(-186,-230,392,482)});
 // the apron words, bold and printed
 c.font='178px "League Gothic"';c.textAlign='center';c.textBaseline='alphabetic';c.letterSpacing='4px';c.fillStyle='#8E2620';c.fillText('#1 DAD',643,706);c.fillStyle='#D0402C';c.fillText('#1 DAD',639,702);c.letterSpacing='0px';
 // edges of Dad behind the photo: his ear and cap edge peep out on the right
 {const S={...YOU};fing(c,[[352,470],[398,392],[470,330]],62,50,S,{crease:[.45]});fing(c,[[330,500],[384,430],[470,384]],62,50,S,{crease:[.45]})}
 // the photo
 at(c,640,262,-2*PI/180,1,()=>{c.fillStyle='#F0E7D2';c.fillRect(-196,-240,392,480);poly(c,[[196,-240],[196,240],[-196,240],[-190,234],[190,234],[190,-240]],'#B5A88C');c.save();c.beginPath();c.rect(-172,-216,344,372);c.clip();c.fillStyle='#A79E8A';c.fillRect(-172,-216,344,372);poly(c,[[40,-216],[172,-216],[172,156],[-20,156]],'#857C6B');for(let i=0;i<8;i++){c.fillStyle='rgba(40,34,34,.13)';c.fillRect(-172+i*46,-216,14,372)}
  at(c,8,4,0,.93,()=>{const T=[[-90,150],[-190,196],[-240,260],[-240,420],[260,420],[256,250],[190,190],[120,140]];pg(c,T,'#3A3A44');clipP(c,T,()=>{for(let i=0;i<20;i++)line(c,[[-240+i*26,140],[-240+i*26,420]],2.6,'#6A6A78',{flat:1});pg(c,[[110,130],[260,180],[260,420],[130,420]],'rgba(8,8,16,.5)')});
   pg(c,[[-34,150],[104,80],[116,190],[90,240],[0,280],[-60,240]],YNG.sh);face(c,YNG,{fed:1,tash:0,smile:.1,look:0,brow:.7,open:.95});
   pg(c,[[-80,196],[-34,176],[24,236],[110,164],[136,190],[60,330],[0,340],[-50,280]],'#F0EADA');pg(c,[[24,236],[110,164],[136,190],[60,330],[30,330]],'#A9A294');pg(c,[[4,232],[40,232],[50,262],[34,280],[50,420],[0,420],[12,280],[-2,258]],'#4A2226');pg(c,[[-80,196],[-130,220],[-110,290],[0,420],[10,340],[-50,280]],'#55555F');pg(c,[[136,190],[170,214],[150,290],[60,420],[44,340]],'#22222A')});
  at(c,-172,-216,0,1,()=>{for(let i=0;i<150;i++){c.fillStyle=i%2?'rgba(255,250,230,.16)':'rgba(30,20,20,.12)';c.fillRect(hsh(i,1)*344,hsh(i,2)*372,2+hsh(i,3)*18,1.6)}});c.restore();
  poly(c,[[-172,-216],[-60,-216],[-172,-40]],'rgba(255,255,255,.14)');c.fillStyle='#8A8170';c.fillRect(-150,180,240,13);c.fillRect(-150,204,170,13);
  poly(c,[[196,-240],[150,-240],[196,-196]],'#C9BDA2');poly(c,[[150,-240],[196,-196],[158,-200]],'#FFF8E6')});
 // your hand from the bottom left, thumb in front
 const S={...YOU};sleeveC(c,318,560,2.52,92,'hoodie',DAY,760,64);const Q=HOOD;
 const M=[[432,412],[392,420],[344,460],[296,520],[284,574],[322,616],[386,600],[436,552],[468,496]];sm(c,M,S.sk);clipP(c,M,()=>{sm(c,[[476,470],[420,540],[340,580],[290,570],[300,650],[480,620]],S.sh);sm(c,[[430,398],[394,406],[342,456],[300,520],[318,526],[370,466],[430,430]],S.lt)},1);line(c,[[324,616],[388,600],[438,550]],6,S.dp);line(c,[[352,470],[372,508],[366,548],[338,586]],5,S.sh);line(c,[[392,560],[372,576],[348,582]],4,S.dp);
 fing(c,[[392,470],[446,436],[512,418]],70,52,S,{nail:1,crease:[.5]});line(c,[[380,500],[420,490],[450,470]],5,S.dp);
 paperTex(c,.06)};
window.THUMBS={1:T1,2:T2}}
