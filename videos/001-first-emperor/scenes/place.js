// The places of the film. site(): the one map of the whole tomb, always the same geometry, so nobody gets lost
import*as A from'./art.js';import{F,EL,RR,LN,brush,tone,mixc,glow,fade,soft,lit,RGBA,clipTo,clipR}from'/library/flat/index.js';
const{memo,txt,vgrad,add,flick,motes}=A,GOLD=A.GOLD,LITE=A.LITE;
export const stars=(c,t,n=90,h=330,seed=3)=>{c.save();for(let i=0;i<n;i++){c.globalAlpha=(.25+.6*hsh(i,seed))*(.7+.3*sin(t*(1+2*hsh(i,5))+i));EL(c,hsh(i,seed+1)*1920,hsh(i,seed+2)*h,1.1+1.7*hsh(i,seed+4),1.1+1.7*hsh(i,seed+4),'#F4E6CF')}c.restore()};
const SKY={night:[[0,'#0B0714'],[.55,'#25102A'],[.82,'#4A1822'],[1,'#7A2A22']],dawn:[[0,'#2A1C3C'],[.45,'#7A3448'],[.75,'#D8693E'],[1,'#FFC27A']],day:[[0,'#7FA0AE'],[.6,'#C9C7A8'],[1,'#F0DFB4']],sepia:[[0,'#8D7552'],[.6,'#C4A878'],[1,'#E6D2A2']]};
// ground line y=400, hill top y=170, chamber 820..1100 x 612..716
export const G=400,HILL=[[470,402],[560,372],[700,300],[812,214],[866,180],[1054,180],[1108,214],[1220,300],[1360,372],[1450,402]],CH=[820,612,280,104];
const inHill=(x,y)=>x<866?y>lerp(402,184,ss(clamp((x-480)/400))):x>1054?y>lerp(184,402,ss(clamp((x-1054)/400))):y>184;
const TR=[];for(let i=0;i<520;i++){const x=476+hsh(i,1)*968,y=188+hsh(i,2)*212;if(inHill(x,y-9))TR.push([x,y,3.5+4.5*hsh(i,3)*(.7+.5*(y-180)/220)])}TR.sort((a,b)=>a[1]-b[1]);
const trees=(c,k,col)=>{TR.forEach(([x,y,s],i)=>{const q=clamp((x-520)/860),cc=tone(col,.55+.75*q+.18*hsh(i,4));F(c,[[x-s,y],[x-s*.8,y-s*1.1],[x,y-s*2.3],[x+s*.8,y-s*1.1],[x+s,y]],cc)})};
export const youTiny=(c,x,y,s,t,{torch=1,dir=1}={})=>{if(torch)add(c,()=>{glow(c,x+dir*15*s,y-31*s,120*s,'#FFB45A',.75*flick(t));F(c,[[x+dir*14*s,y-34*s],[x+dir*150*s,y-74*s],[x+dir*150*s,y+4*s]],'rgba(255,190,110,.10)',false)});at(c,x,y,0,[s*dir,s],()=>{F(c,[[-7,-2],[-6,-22],[6,-22],[8,-2],[2,-2],[0,-16],[-2,-2]],'#0A0508',false);F(c,[[-8,-18],[-8,-38],[0,-43],[8,-38],[8,-18]],'#120910');EL(c,0,-47,5,6,'#120910');LN(c,[[5,-36],[14,-31]],4,'#120910');if(torch)EL(c,15,-31,2.4,2.4,'#FFF0C8')})};
// o: sky, x (0..1 what is under the hill), stair, water, ch (chamber lit), gate, way, tunnels, labels, laser, leak, scan 0..1, tomb (coffin)
// the ditch around the tomb, cut open: k digs it down, f fills it with clay (F32)
export const DITCH=[254,1666,704];
export const ditch=(c,k,f)=>{if(k<=0)return;const y=lerp(G,DITCH[2],k);for(const x of[DITCH[0],DITCH[1]]){const w=u=>34-10*u;F(c,[[x-w(0),G-2],[x+w(0),G-2],[x+w(k),y],[x-w(k),y]],'#0A0406',false);
  if(f>0){const t=lerp(y,G+16,f),q=(t-G)/(DITCH[2]-G);c.save();c.beginPath();c.moveTo(x-w(q),t);c.lineTo(x+w(q),t);c.lineTo(x+w(k),y);c.lineTo(x-w(k),y);c.closePath();c.clip();c.fillStyle='#5F8078';c.fillRect(x-40,t,80,y-t);for(let i=0;i<13;i++){const Y=G+16+i*24;c.fillStyle='rgba(18,34,34,.40)';c.fillRect(x-40,Y,80,4);c.fillStyle='rgba(196,226,212,.20)';c.fillRect(x-40,Y+4,80,3)}c.restore()}}};
export const site=(c,t,o={})=>{const{sky='night',x=0,stair=0,water=0,ch=x,way=0,tunnels=0,you=1,moon=1,tree=1,drain=0}=o,ng=sky=='night'||sky=='dawn';
 vgrad(c,-400,-500,2720,905,SKY[sky]);if(sky=='night')stars(c,t,120,300);
 if(moon&&sky=='night'){add(c,()=>glow(c,620,84,230,'#E8C9A0',.35));EL(c,620,84,44,44,'#F1DDBB');EL(c,606,76,8,8,'#DDC29A');EL(c,634,96,11,11,'#DDC29A')}
 if(sky=='dawn')add(c,()=>glow(c,1500,400,620,'#FFD08A',.7));
 const mt=ng?(sky=='dawn'?'#3E2233':'#1C0E1B'):sky=='day'?'#9FAE9B':'#A98F63';F(c,[[-500,402],[-100,330],[160,270],[420,310],[640,236],[900,140],[1130,92],[1330,150],[1560,214],[1800,170],[2060,260],[2400,402]],mt);F(c,[[900,140],[1130,92],[1230,122],[1160,190],[1210,280],[1000,260]],tone(mt,1.18));
 A.mist(c,t,372,60,sky=='day'?'#F0E3BE':'#8A3A34',.16,4);
 const hc=ng?(sky=='dawn'?'#2B1B22':'#160D14'):sky=='day'?'#6F7F4E':'#6E5A38';
 F(c,HILL.concat([[1450,420],[470,420]]),hc);c.save();pathS(c,HILL.concat([[1450,420],[470,420]]));c.clip();fade(c,1080,180,760,420,ng?'#7A3A2A':'#F2DFA0',.34,0);fade(c,560,180,960,420,'#000000',.35,0);c.restore();if(tree&&x<1){c.save();c.globalAlpha=1-x*.85;trees(c,1,ng?mixc(hc,'#5E3A34',.5):tone(hc,.85));c.restore()}
 // ground
 vgrad(c,-400,G,2720,700,[[0,ng?'#1A0D10':'#7A5F3A'],[.05,ng?'#160A0D':'#5E4529'],[1,ng?'#0A0407':'#2E1E12']]);
 if(x>0){c.save();c.globalAlpha=x;c.save();pathS(c,HILL.concat([[1450,404],[470,404]]));c.clip();c.fillStyle='#4A2A1E';c.fillRect(400,100,1200,320);for(let i=0;i<13;i++)LN(c,[[440,190+i*17],[1480,190+i*17+3*sin(i)]],3,'rgba(20,8,6,.30)');fade(c,960,170,960,410,'#FFB45A',.10,.0);c.restore();
  vgrad(c,-400,G,2720,640,[[0,'#5B3323'],[.14,'#472519'],[.45,'#2E1512'],[1,'#12070A']]);for(let i=0;i<9;i++){const p=[];for(let k=0;k<=12;k++)p.push([-200+k*200,440+i*46+9*sin(k*1.3+i*2.1)]);LN(c,p,3+(i%3)*2,'rgba(15,5,5,.32)',true)}for(let i=0;i<70;i++)EL(c,-200+hsh(i,1)*2300,425+hsh(i,2)*400,3+7*hsh(i,3),2+4*hsh(i,3),i%2?'rgba(120,78,52,.35)':'rgba(16,6,6,.4)');c.restore()}
 if(water>0){c.save();c.globalAlpha=water;[[466,12],[516,14],[566,12]].forEach(([y,h],j)=>{const w=(a,b)=>{const p=[];for(let k=0;k<=24;k++)p.push([lerp(a,b,k/24),y+3*sin(k*1.1+t*1.6+j)]);for(let k=24;k>=0;k--)p.push([lerp(a,b,k/24),y+h+3*sin(k*1.4-t*1.2+j)]);F(c,p,'#2E6E86');LN(c,p.slice(0,25),3,'#8FD0DC',true)};w(-300,drain?250:2200);if(drain)w(1674,2300)});c.restore()}
 if(drain>0){c.save();c.globalAlpha=drain;ditch(c,1,1);c.restore()}
 if(way>0){c.save();c.globalAlpha=way;LN(c,[[330,410],[640,664],[826,664]],36,'#0B0406');LN(c,[[330,396],[640,650],[826,650]],3,'rgba(255,193,77,.55)');LN(c,[[318,416],[630,682],[826,682]],3,'rgba(255,193,77,.35)');RR(c,616,630,16,56,3,o.gate?'#C99A5A':'#6E4A34');c.restore()}
 if(tunnels>0){c.save();c.globalAlpha=tunnels;for(const[a,b,d]of[[505,400,-1],[1415,402,1]]){LN(c,[[a+d*2,b-8],[a-d*46,b+44],[a-d*74,b+88]],20,'#080305');LN(c,[[a+d*2,b-8],[a-d*46,b+44],[a-d*74,b+88]],3,'rgba(255,96,60,.0)')}c.restore()}
 if(stair>0){c.save();c.globalAlpha=stair;const S=[];for(let i=0;i<=9;i++){S.push([690+i*21,398-i*14.6]);S.push([690+i*21,398-(i+1)*14.6])}const L=S.slice(0,19),R=L.map(([a,b])=>[1920-a,b]).reverse();const p=L.concat(R);c.beginPath();p.forEach((q,i)=>i?c.lineTo(...q):c.moveTo(...q));c.closePath();c.fillStyle='rgba(255,193,77,.20)';c.fill();c.strokeStyle=GOLD;c.lineWidth=5;c.lineJoin='miter';c.stroke();add(c,()=>glow(c,960,320,330,'#FFB03A',.25+.06*sin(t*2)));c.restore()}
 if(ch>0){c.save();c.globalAlpha=ch;add(c,()=>glow(c,960,664,360,'#FF9A3A',.42+.05*sin(t*1.7)));RR(c,CH[0]-12,CH[1]-12,CH[2]+24,CH[3]+24,5,'#2A130E');RR(c,...CH,3,'#0D0507');vgrad(c,CH[0],CH[1],CH[2],CH[3],[[0,'#23101C'],[.6,'#5A2A16'],[1,'#B4762E']]);RR(c,CH[0],CH[1]+86,CH[2],18,2,'#7A4A2C');['#2E7E62','#B3362C','#B3362C','#8A4A98','#C8952E'].forEach((q,i)=>{const x=[836,872,1020,1056,1040][i];if(i==4)return;RR(c,x,CH[1]+8,26,52,2,q);c.fillStyle='rgba(255,220,150,.30)';c.fillRect(x+4,CH[1]+8,4,50)});RR(c,CH[0]+4,CH[1]+5,CH[2]-8,3,1,'#C98A44');RR(c,904,CH[1]+82,112,7,1,'#8A5638');RR(c,914,CH[1]+75,92,8,1,'#A86A44');RR(c,922,CH[1]+46,76,30,2,'#7A221C');RR(c,916,CH[1]+39,88,8,2,'#A8382C');c.fillStyle=GOLD;c.fillRect(916,CH[1]+39,88,2.5);for(let i=0;i<5;i++)EL(c,932+i*14,CH[1]+61,4,4,GOLD);for(const x of[892,1028]){LN(c,[[x,CH[1]+86],[x,CH[1]+58]],2.5,'#5A3420');add(c,()=>glow(c,x,CH[1]+52,26,'#FFC060',.8));EL(c,x,CH[1]+53,2.6,5.5,'#FFE7A8')}c.restore()}
 if(o.scan!=null){const X=lerp(470,1450,o.scan);add(c,()=>{vgrad(c,X-3,120,6,300,[[0,'#7BE0D0'],[1,'#7BE0D0']]);const g=c.createLinearGradient(X-190,0,X,0);g.addColorStop(0,'rgba(90,220,200,0)');g.addColorStop(1,'rgba(90,220,200,.30)');c.fillStyle=g;c.fillRect(X-190,120,190,300)})}
 if(you)youTiny(c,o.yx??404,404,o.ys??1,t,{dir:o.yd??1});if(o.f)o.f()};
// a small sign with a line: what the viewer is looking at
export const label=(c,s,x,y,x2,y2,k=1,{size=44,col=LITE,al}={})=>{if(k<=0)return;const e=outc(k),X=lerp(x2,x,e),Y=lerp(y2,y,e);LN(c,[[x2,y2],[X,Y]],3,RGBA(col,.8));EL(c,x2,y2,7,7,col);txt(c,s,x+(x>x2?14:-14),y+size*.34,size,col,{al:al||(x>x2?'left':'right'),a:clamp(k*2-1)})};
// nine door frames, one behind the other
const leaf=(m)=>memo('leaf'+m,330,640,g=>{lit(g,q=>{q.fillStyle=m==9?'#8B2C26':'#5A1F1E';q.fillRect(0,0,330,640);for(let i=0;i<5;i++){q.fillStyle='rgba(0,0,0,.16)';q.fillRect(0,i*66,330,3);q.fillRect(i*66,0,3,640)}for(let r=0;r<8;r++)for(let k=0;k<4;k++){EL(q,48+k*78,60+r*74,17,17,'#7A5426');EL(q,45+k*78,56+r*74,11,11,'#D9A24A');EL(q,42+k*78,52+r*74,4,4,'#FFEBB4')}RR(q,0,0,330,14,0,'#8A5A2A');RR(q,0,626,330,14,0,'#8A5A2A')},[0,0,330,640],{a:.4,b:6,l:.3})});
// k: 0 shut … 1 open. In: what is behind
export const card=(c,t,n,name,d)=>{const k=ss(P(t,.95,max(1.9,d-.15)))*.94,z=1+.05*t/d+.10*inc(P(t,1.1,d));vgrad(c,0,0,1920,804,[[0,'#0C0408'],[1,'#1E0B0D']]);
 at(c,960,402,0,z,()=>{for(let i=7;i>=0;i--){const s=1+i*.17,w=700*s,h=664*s;c.fillStyle=mixc('#3A1412','#0E0508',i/7);c.fillRect(-w/2,-h/2-6,w,h+300);c.fillStyle=mixc('#6E3A20','#1A0A0C',i/7);c.fillRect(-w/2,-h/2-6,w,8);c.fillRect(-w/2,-h/2-6,8,h+300);c.fillRect(w/2-8,-h/2-6,8,h+300)}
  const w=330;c.save();c.beginPath();c.rect(-w,-320,2*w,640);c.clip();vgrad(c,-w,-320,2*w,640,[[0,'#FFF3CF'],[.5,'#FFC14D'],[1,'#B3521F']]);if(k>0)motes(c,t,40,{x:-w,y:-320,w:2*w,h:640,col:'#FFFFFF',a:.5});c.restore();
  // leaves turn inwards: they get narrower toward their hinge
  const u=1-k*.86;for(const s of[-1,1]){c.save();c.translate(s*w,0);c.transform(1,0,0,1,0,0);c.scale(s*u,1);c.translate(-w,0);c.drawImage(leaf(0),0,-320);const im=leaf(0);c.fillStyle=`rgba(8,2,4,${.15+.45*k})`;c.fillRect(0,-320,w,640);EL(c,w*.0+34,10,30,30,'#8A5A2A');c.strokeStyle='#E8B65A';c.lineWidth=9;c.beginPath();c.arc(34,34,26,0,TAU);c.stroke();c.restore()}
  c.fillStyle='rgba(0,0,0,.55)';if(k<.02)c.fillRect(-2,-320,4,640)});
 add(c,()=>glow(c,960,402,300+900*k,'#FFB84A',.10+.45*k));
 const q=outc(P(t,.12,.5)),f=1-P(t,d-.25,d);c.save();c.globalAlpha=q;txt(c,'DOOR',330,300,92,'#C88A4A',{sp:10});txt(c,String(n),330,610,360,GOLD,{sp:0});c.restore();
 const q2=outc(P(t,.35,.8));c.save();c.globalAlpha=q2;const L=name.split('\n');L.forEach((s,i)=>txt(c,s,1330,430+(i-(L.length-1)/2)*118,L.length>1?104:128,LITE,{al:'left',sp:4}));c.restore();
 row(c,n,t,960,762,1,q)};
// nine small doors: passed ones are open and lit
export const row=(c,n,t,x,y,s=1,a=1)=>{c.save();c.globalAlpha*=a;for(let i=1;i<=9;i++){const X=x+(i-5)*46*s,on=i<n,now=i==n;if(now)add(c,()=>glow(c,X,y,40*s,GOLD,.5+.2*sin(t*5)));RR(c,X-12*s,y-18*s,24*s,36*s,2,now?GOLD:on?'#B5742E':'#3A191A');if(!on&&!now){c.fillStyle='#1A0A0D';c.fillRect(X-.8,y-18*s,1.6,36*s)}if(on){RR(c,X-8*s,y-14*s,16*s,32*s,1,'#FFE0A0')}}c.restore()};
export const chip=(c,n,t,l)=>{if(!n)return;const a=.85;c.save();c.globalAlpha=a;RR(c,1566,24,268,40,20,'rgba(8,3,6,.55)');row(c,n,t,1700,44,.62,1);c.restore()};
