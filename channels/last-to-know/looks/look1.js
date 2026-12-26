// Look 1: PAINT. Thick shaky line, round heads, stick arms, flat colors.
const K1={wall:'#3C4865',floor:'#262F45',night:'#141A2B',wood:'#A06A3C',top:'#C08650',green:'#3E8E5A',skin:'#F6E3C8',ray:'#C9D3DC',paper:'#F3EAD2',red:'#DE3B33',yel:'#FFD45E'};
const p1={w:9,j:4};
const head1=(c,x,y,r,o)=>{const{skin=K1.skin,look=0,ly=0,open=1,mouth='o',brow=1,hair='you',s=1,wide=0,t=0}=o;at(c,x,y,o.r||0,r/100,()=>{const w=9*(o.lw||1)/(r/100),q={w,j:4/(r/100),s};
 if(hair=='ray'){sh(c,el(0,0,98,106,14),skin,q);const b=[[-97,10],[-88,70],[-60,128],[-22,150],[10,158],[48,142],[82,96],[97,10],[70,34],[34,26],[0,34],[-34,26],[-70,34]];sh(c,b,'#E8E6E0',{...q,s:s+3});[-90,90].forEach((a,i)=>sh(c,[[a-14,-52],[a+14,-50],[a+12,0],[a-10,4]],'#E8E6E0',{...q,s:s+5+i}))}
 else{sh(c,el(0,0,102,100,14),skin,q);sh(c,[[-100,-28],[-92,-84],[-52,-122],[-40,-104],[-10,-138],[2,-112],[36,-134],[46,-106],[84,-104],[84,-74],[104,-36],[70,-58],[30,-52],[-10,-66],[-50,-46]],'#2A2320',{...q,s:s+3})}
 const e=wide?25:19;[-36,36].forEach((a,i)=>{const X=a+look*12;if(open<.3)ln(c,[[X-e,2],[X,8],[X+e,2]],{...q,s:s+8+i});else{sh(c,el(X,0,e,(wide?28:23)*open,10),'#fff',{...q,w:w*.72,s:s+8+i,j:q.j*.6});c.fillStyle='#14110F';c.beginPath();c.arc(X+look*(e-9)*.8,ly*8+1,wide?6.5:9,0,TAU);c.fill()}
  if(brow!=null){const m=i?1:-1;ln(c,[[X-m*20,-38-brow*13],[X+m*20,-38+brow*3]],{...q,w:w*1.15,s:s+12+i})}});
 const mx=look*14,my=54;if(mouth=='o')sh(c,el(mx,my,13+3*nz(t*7),17+4*nz(t*6,4),10),'#5A1E1E',{...q,s:s+20});else if(mouth=='teeth'){sh(c,box(mx-32,my-10,64,24,2),'#fff',{...q,s:s+20,w:w*.8});ln(c,[[mx-30,my+2],[mx+30,my+2]],{...q,w:w*.5,s:s+21});[-12,10].forEach(a=>ln(c,[[mx+a,my-9],[mx+a,my+13]],{...q,w:w*.5,s:s+22}))}else ln(c,[[mx-24,my+4],[mx,my],[mx+24,my+6]],{...q,s:s+20});
 if(o.sweat){const u=(t*.55)%1;c.save();c.globalAlpha=1-u*u;sh(c,[[88,-60+u*60],[98,-40+u*60],[88,-30+u*60],[78,-40+u*60]],'#9BD8F2',{...q,w:w*.6,j:0});c.restore()}})};
const phone1=(c,x,y,s,off=1)=>at(c,x,y,0,s,()=>{const q={...p1,w:9/s,sm:false};sh(c,[[-105,64],[105,64],[78,-34],[-78,-34]],K1.red,{...q,s:41});if(!off)sh(c,xf(HS,{y:-44,r:-PI/2}),K1.red,{...p1,w:9/s,s:42});else[-56,56].forEach((a,i)=>sh(c,box(a-15,-58,30,26,1),K1.red,{...q,s:43+i}));for(let i=0;i<9;i++){c.fillStyle='#F3EAD2';c.fillRect(-36+(i%3)*28,-20+floor(i/3)*24,18,14)}});
const room1=(c,t)=>{c.fillStyle=K1.wall;c.fillRect(0,0,1920,1080);sh(c,[[-20,800],[480,804],[960,798],[1500,803],[1940,800],[1940,1100],[-20,1100]],K1.floor,{...p1,sm:false,s:2})};
const door1=(c,x,y,w,h,t,f,o1=0)=>{sh(c,box(x-26,y-26,w+52,h+26),'#6B4A33',{...p1,sm:false,s:4});c.save();c.beginPath();c.rect(x,y,w,h);c.clip();c.fillStyle=o1&&fl(t)>.45?'#DDE8F5':K1.night;c.fillRect(x,y,w,h);f&&f();rain(c,x,y,w,h,t,46,'rgba(190,215,240,.55)',4);c.restore();sh(c,box(x,y,w,h),null,{...p1,sm:false,s:5});sh(c,box(x+w/2-13,y,26,h,3),'#6B4A33',{...p1,sm:false,s:6});[-44,44].forEach((a,i)=>ln(c,[[x+w/2+a,y+h*.5],[x+w/2+a,y+h*.68]],{...p1,w:14,col:'#E9C15A',s:7+i}));c.save();c.globalAlpha=.13;c.fillStyle='#fff';pathP(c,[[x+30,y+h*.5],[x+w*.3,y+10],[x+w*.4,y+10],[x+80,y+h*.6]]);c.fill();c.restore()};
const man1=(c,x,y,s,t,o={})=>at(c,x,y,0,s,()=>{const w=9/s*(o.lw||1),q={w,j:4/s};sh(c,[[-92,960],[-104,330],[-96,190],[-60,150],[0,142],[60,150],[96,190],[104,330],[92,960]],'#7D8894',{...q,s:61});ln(c,[[-90,200],[-128,330],[-116,450]],{...q,w:w*1.9,s:62});ln(c,[[90,200],[134,150],[128,60]],{...q,w:w*1.9,s:63});sh(c,el(128,52,24,28,9),K1.ray,{...q,s:64});sh(c,box(24,226,60,30,1),K1.paper,{...q,w:w*.7,sm:false,s:65});head1(c,0,20,112,{skin:K1.ray,hair:'ray',look:o.look??-1,wide:1,brow:-.2,mouth:'line',s:66,lw:(o.lw||1)/s,t,open:1})});
const L1={
 wide(c,t){room1(c,t);
  door1(c,1230,180,560,620,t,()=>{c.fillStyle='#4A4630';pathP(c,[[1690,215],[1560,800],[1850,800]]);c.fill();ln(c,[[1690,800],[1690,240]],{...p1,s:9});sh(c,el(1690,222,40,20,8),K1.yel,{...p1,s:10});here(t)&&man1(c,1352,395+3*sin(t*1.7),.8,t)},1);
  sh(c,el(960,190,72,72,14),K1.paper,{...p1,s:11});ln(c,[[960,190],[1000,196]],{...p1,s:12});ln(c,[[960,190],[966,136]],{...p1,s:13});
  sh(c,box(690,240,130,170,2),K1.paper,{...p1,sm:false,s:14,w:7});for(let i=0;i<5;i++)ln(c,[[712,272+i*26],[712+(i%2?70:86),272+i*26]],{...p1,w:5,s:15+i});
  const fl=1-.12*(hsh(floor(t*9),2)>.86),b=3*sin(t*2.1);c.save();c.fillStyle=fl<1?'#57563F':'#6E6842';pathP(c,[[150,470],[310,470],[700,745],[-160,745]]);c.fill();c.restore();
  // you
  sh(c,[[398,740],[402,610],[430,538+b],[520,515+b],[610,538+b],[640,610],[642,740]],K1.green,{...p1,s:21});ln(c,[[520,520+b],[522,620],[520,735]],{...p1,w:6,s:22});sh(c,[[560,590+b],[592,584+b],[596,612+b],[576,634+b],[558,614+b]],K1.yel,{...p1,w:6,s:23});
  head1(c,520,398+b,112,{look:lerp(-.3,1,seen(t)),brow:lerp(.5,1.2,seen(t)),mouth:t>1.75?'o':'line',wide:1,s:24,t,sweat:1,open:blink(t)});
  const sk=2*sin(t*31)*.6;at(c,644+sk,402+b,.08,.92,()=>sh(c,HS.map(q=>[q[0],q[1]]),K1.red,{...p1,s:30}));ln(c,[[626,580+b],[742,560+b],[712,430+b]],{...p1,w:17,s:31});sh(c,el(706+sk,410+b,25,29,9),K1.skin,{...p1,s:32});
  ln(c,[[414,580+b],[352,660],[430,722]],{...p1,w:17,s:33});
  sh(c,box(60,742,1000,44,4),K1.top,{...p1,sm:false,s:34});sh(c,box(90,786,940,230,4),K1.wood,{...p1,sm:false,s:35});[[130,820],[700,820]].forEach((q,i)=>{sh(c,box(q[0],q[1],290,150,2),'#8F5C32',{...p1,sm:false,w:7,s:36+i});sh(c,el(q[0]+145,q[1]+75,15,13,8),K1.yel,{...p1,w:6,s:38+i})});
  sh(c,el(438,732,25,22,9),K1.skin,{...p1,s:40});
  ln(c,curl([646,518+b],[862,690],9,13),{w:5,col:'#8E211C',s:44});phone1(c,880,682,.95);
  ln(c,[[230,740],[232,600],[230,500]],{...p1,w:12,s:46});sh(c,box(170,728,120,18,2),'#D8A544',{...p1,sm:false,s:47});sh(c,[[180,392],[280,392],[324,480],[136,480]],K1.yel,{...p1,sm:false,s:48});
 },
 close(c,t){c.fillStyle=K1.wall;c.fillRect(0,0,1920,1080);const b=5*sin(t*2.1),g=clamp(t/4);
  door1(c,1240,70,600,1100,t,()=>{here(t)&&man1(c,1392,350-10*g,1.08+.14*g,t,{look:-1,lw:1.1})},1);
  sh(c,[[180,1120],[220,930+b],[420,850+b],[700,836+b],[980,850+b],[1160,940+b],[1200,1120]],K1.green,{...p1,w:12,s:21});ln(c,[[700,850+b],[700,1100]],{...p1,w:9,s:22});
  head1(c,680,530+b,318,{look:lerp(-.25,1,fear(t)),brow:1.25,mouth:t>1.5?'teeth':'o',wide:1,s:24,t,sweat:1,open:blink(t),lw:1.35});
  const sk=3*sin(t*31);at(c,1030+sk,560+b,.1,2.35,()=>sh(c,HS,K1.red,{w:12/2.35,j:2,s:30}));ln(c,[[1120,1010+b],[1250,860+b],[1150,650+b]],{...p1,w:40,s:31});for(let i=0;i<4;i++)sh(c,el(1110+sk+i*3,478+b+i*52,50,30,9),K1.skin,{...p1,w:11,s:50+i});
 }};
