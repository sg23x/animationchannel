// The emperor's room and the red door as real rooms in metres (main agent, 26 December 2026)
// room3(c,cam,{t,lamp:[0..1,0..1],open:0..1,gray:0..1,water:m,glow},R=>…)   x right, y up, z towards the red door. Coffin in the middle
// front3(c,cam,{t,open,gold,shadow},R=>…)   outside: the red house front with the door in the back wall
import*as A from'./art.js';import*as K from'/library/flat/index.js';import{silk,roll}from'./place3.js';
const{tone,mixc,glow,F,EL,RR,LN,brush,soft,RGBA}=K,{add,flick,flame,GOLD,LITE}=A;
export const CAM3={
 foot:[-2.9,1.25,2.6,.3,.95,-2.2,66],lowside:[-3.6,.75,.9,1.6,1.15,-2.4,70],high:[.2,4.1,3.6,0,.4,-1.2,74],door:[0,1.5,-3.3,0,1.35,5,64],wide:[0,1.6,4.9,0,1.35,-4,70],floor:[2.6,.42,3.2,-1.1,1.0,-2.6,72]};
// a hanging silk on a plane q: x middle, y0 lower edge, w, h. d: 0 whole 1 gray and torn
const cloth=(q,x,y0,w,h,col,{g=0,t=0,n=6,seed=0}={})=>{const cc=mixc(col,'#5A5048',g*.9),gd=mixc('#E8B65A','#6E6254',g),L=x-w/2,m=8,edge=i=>y0+.05*sin(i*2.1+seed)+(g>0?g*h*.62*hsh(i,seed+3):0),sw=.012*sin(t*.9+seed);
 for(let i=0;i<m;i++){const a=L+w*i/m,b=L+w*(i+1)/m;q.poly([[a,y0+h],[b+.004,y0+h],[b+sw+.004,edge(i+1)],[a+sw,edge(i)]],tone(cc,[.80,1.02,1.14,.92,.78,1.0,1.12,.86][(i+seed)%8]))}
 if(g<.75)for(let r=0;r<n;r++)for(let k=0;k<3;k++){const X=L+w*(k+.5+(r%2?.16:-.12))/3,Y=y0+h*(.93-r*.86/(n-.4)),R=min(w/8.5,.15);if(Y-R<edge(floor((X-L)/w*m))+.03||hsh(r*3+k,seed+9)<g*1.2)continue;q.circ(X,Y,R,gd,1);q.circ(X+.012,Y-.006,R*.68,tone(cc,.96),1);q.circ(X+R*.2,Y,R*.34,gd,1)}
 q.rect(L-.05,y0+h-.02,w+.1,.07,mixc('#B07A34','#5A4A3A',g*.5))};
const paint=(q,x,y,w,h,g=0)=>{q.rect(x-w/2,y,w,h,mixc('#D9BE8E','#6E6456',g));q.rect(x-w/2-.05,y+h,w+.1,.07,'#8A5A26');q.rect(x-w/2-.05,y-.07,w+.1,.07,'#8A5A26');if(g>.9)return;for(let i=0;i<3;i++){const b=y+h*(.12+.22*i);q.poly([[x-w*.42,b],[x-w*.2,b+h*.2],[x-w*.02,b+h*.08],[x+w*.2,b+h*.26],[x+w*.42,b]],mixc(['#6E7A5A','#8A7A4E','#A08A5E'][i],'#5E564A',g))}q.circ(x+w*.24,y+h*.84,w*.08,mixc('#B3362C','#5E564A',g))};
// one leaf of the red door on a plane, from hinge x0 to the crack x1
const leaf=(q,x0,x1,y0,y1,k=1,col='#5A1C18')=>{const w=x1-x0,W=abs(w);q.rect(min(x0,x1),y0,W,y1-y0,tone(col,k));for(let r=0;r<7;r++)for(let i=0;i<4;i++){const x=x0+w*(i+.62)/4.5,y=y0+(y1-y0)*(r+.6)/7.2;q.circ(x,y,.105*min(1,W/1.2),tone('#7A5426',k),1,.105);q.circ(x-.012,y+.014,.066*min(1,W/1.2),tone('#D9A24A',k),1,.066);q.circ(x-.026,y+.03,.022*min(1,W/1.2),tone('#FFEBB4',k),1,.022)}};
const ring=(q,x,y,k=1)=>{q.circ(x,y,.12,tone('#8A5A2A',k));q.circ(x,y+.012,.07,tone('#D9A24A',k));const n=26,ro=.15,ri=.112,p=[];for(let i=0;i<=n;i++)p.push([x+cos(i/n*TAU)*ro,y-.15+sin(i/n*TAU)*ro]);for(let i=n;i>=0;i--)p.push([x+cos(i/n*TAU)*ri,y-.15+sin(i/n*TAU)*ri]);q.poly(p,tone('#F0C060',k))};
export const DW=2.6,DH=3.3;   // the door in metres
export const room3=(c,cam,o={},f)=>{const{t=0,lamp=[0,0],open=0,gray=0,water=0,amb='#3A2228',front=0}=o,R=new K.Room(c,cam),G=x=>typeof gray=='function'?gray(x):gray;R.amb=amb;
 R.shell({w:9,d:12,h:4.7,floor:'#7A4A32',wall:'#6A2A20',wall2:'#5E241C',wall3:'#642820',ceil:'#2A1012',skirt:'#2E1210'});
 R.floor(q=>{for(let i=0;i<9;i++)for(let j=0;j<12;j++)q.rect(-4.5+i+.012,-6+j+.012,.976,.976,tone('#8A5638',.86+.26*hsh(i,j)));q.rect(-1.0,-6,2,4.2,'#8E2F22',.8);q.rect(-.92,-6,.06,4.2,'#D9A24A',.8);q.rect(.86,-6,.06,4.2,'#D9A24A',.8)});
 const beams=q=>{q.rect(-6,3.95,12,.2,'#2E1210');q.rect(-6,3.93,12,.035,'#C08A44')};
 R.on('back',q=>{beams(q);paint(q,-.95,1.35,1.35,2.2,G(0));paint(q,.95,1.35,1.35,2.2,G(0));cloth(q,-3.0,.75,1.5,3.0,'#B3362C',{g:G(1),t,seed:1});cloth(q,3.0,.75,1.5,3.0,'#C08A2E',{g:G(2),t,seed:4})});
 R.on('left',q=>{beams(q);cloth(q,3.6,.75,1.7,3.0,'#2E6E5A',{g:G(3),t,seed:2});cloth(q,.6,.75,1.7,3.0,'#B3362C',{g:G(4),t,seed:5});cloth(q,-2.4,.75,1.7,3.0,'#3E5A7A',{g:G(5),t,seed:3})});
 R.on('right',q=>{beams(q);cloth(q,-3.6,.75,1.7,3.0,'#8A4A78',{g:G(6),t,seed:6});cloth(q,-.6,.75,1.7,3.0,'#C08A2E',{g:G(7),t,seed:7});cloth(q,2.4,.75,1.7,3.0,'#8A4A78',{g:G(8),t,seed:8})});
 // the door, seen from inside
 R.on('front',q=>{beams(q);q.rect(-DW/2-.22,0,DW+.44,DH+.22,'#3A1612');q.rect(-DW/2-.1,0,DW+.2,DH+.1,'#7A4A2A');const w=DW/2*(1-open*.92);if(open>0){q.rect(-DW/2,0,DW,DH,'#1A1016');q.rect(-DW/2,0,DW,DH,'#FFE9C0',min(1,open*3));o.out&&o.out(q)}q.rect(-DW/2,0,w,DH,'#4A1816');q.rect(DW/2-w,0,w,DH,'#4A1816');for(const s of[-1,1])for(let r=0;r<4;r++)q.rect(s<0?-DW/2+.08:DW/2-w+.08,.25+r*.8,max(0,w-.16),.14,'#6E3A22');if(!open)q.rect(-.012,0,.024,DH,o.line?'#FFE2A8':'#0A0305')});
 // pillars
 for(const x of[-2.35,2.35])for(const z of[-3.9,3.2]){R.cyl(x,0,z,.3,.27,.14,'#8A6A4A',{sh:0,id:'base'+x+z});R.cyl(x,.14,z,.2,.19,4.56,'#7A2620',{sh:0,id:'pillar'+x+z})}
 // the coffin on two steps
 R.one('coffin',()=>{R.box(0,0,-1.1,4.5,.22,2.9,'#6A3E28',{topCol:'#7E4C30',front:q=>q.rect(-2.25,.19,4.5,.03,'#C98A44'),left:q=>q.rect(-1.45,.19,2.9,.03,'#C98A44')});R.box(0,.22,-1.1,3.7,.2,2.1,'#7A4A30',{topCol:'#8A5638',sh:0,front:q=>q.rect(-1.85,.17,3.7,.03,'#C98A44'),left:q=>q.rect(-1.05,.17,2.1,.03,'#C98A44')});
  const bos=n=>q=>{q.rect(-n*.29,.05,n*.58,.05,'#C98A44');for(let i=0;i<n;i++){const x=(i-(n-1)/2)*.52;q.circ(x,.42,.14,'#8A5A26');q.circ(x-.012,.432,.10,'#D9A24A');q.circ(x-.035,.46,.036,'#FFEBB4')}};
  R.box(0,.42,-1.1,2.7,.82,1.05,'#5E1A18',{sh:0,front:bos(5),back:bos(5),left:bos(2),right:bos(2)});R.box(0,1.24,-1.1,2.96,.2,1.28,'#8A2A22',{sh:0,topCol:'#7A2420',front:q=>{q.rect(-1.48,.15,2.96,.05,'#E8B65A');q.rect(-1.48,0,2.96,.025,'#E8B65A')},back:q=>q.rect(-1.48,.15,2.96,.05,'#E8B65A'),left:q=>q.rect(-.64,.15,1.28,.05,'#E8B65A'),right:q=>q.rect(-.64,.15,1.28,.05,'#E8B65A')})});
 // bronze pots right, chests with scrolls left
 if(!o.bare){for(const[x,z,s]of[[3.55,-4.6,1],[3.5,-3.1,1.2],[3.6,-1.5,.95]])R.one('pot'+z,()=>{for(let i=0;i<3;i++)R.cyl(x+cos(i*2.1+.5)*.2*s,0,z+sin(i*2.1+.5)*.2*s,.045,.05,.24*s,'#6E4A20',{sh:0});R.cyl(x,.24*s,z,.2*s,.36*s,.18*s,'#9A6E2E',{sh:0});R.cyl(x,.42*s,z,.36*s,.34*s,.24*s,'#A87A34');R.cyl(x,.66*s,z,.39*s,.39*s,.06*s,'#D9A24A',{sh:0,topCol:'#4A2E14'})});
  for(const[z,col]of[[-4.7,'#4A1C16'],[-3.2,'#3E2A1A']])R.box(-3.6,0,z,1.0,.56,1.15,col,{front:q=>{q.rect(-.5,.5,1,.05,'#C98A44');q.rect(-.5,.02,1,.05,'#C98A44')},right:q=>{q.rect(-.57,.5,1.14,.05,'#C98A44');q.circ(0,.3,.08,'#D9A24A')},kids:R=>R.card(-3.6,.56,z,g=>{for(let i=0;i<3;i++)for(let j=0;j<3-i;j++)roll(g,-430+j*285+i*142,-70-i*118,270,60,mixc(['#C79A4A','#B3362C','#2E6E5A','#8A4A78','#3E5A7A','#A85A2E'][(i*3+j)%6],'#5A5048',G(9)))})})}
 // two lamps on stands
 [[-1.9,.55],[1.9,.55]].forEach(([x,z],i)=>{const k=lamp[i]||0;R.one('stand'+i,()=>{R.cyl(x,0,z,.2,.16,.05,'#4A2A18',{sh:0});R.cyl(x,.05,z,.028,.028,1.15,'#5A3420',{sh:0});R.cyl(x,1.2,z,.08,.19,.09,'#B07A34',{sh:0,topCol:'#5A3418'})});if(k>.01){R.card(x,1.3,z,g=>{g.save();g.globalAlpha=min(1,k*1.6);flame(g,0,0,1.5*(.35+.65*k),t,i*7);g.restore()},{near:.1});R.light(x,1.6,z,4.6,'#FFB866',1.0*k*flick(t,i));R.light(x,1.5,z,1.8,'#FFE0A8',.6*k)}});
 f&&f(R);
 if(water>0){R.over(()=>{});const wl=[];R.obj.push({k:-1e3,f:()=>{const wa=ss(P(water,.0,.16));c.save();c.globalAlpha=1;R.poly([[-4.5,water,6],[4.5,water,6],[4.5,water,-6],[-4.5,water,-6]],'#3F93A6',.70*wa);for(let i=0;i<110;i++){const x=-4.4+8.8*hsh(i,1),z=-5.9+11.8*hsh(i,2),w=.25+.5*hsh(i,3),q=x+.12*sin(t*1.1+i);R.poly([[q-w,water+.004,z],[q,water+.004,z+.03],[q+w,water+.004,z],[q,water+.004,z-.03]],i%3?'#A8E4EE':'#FFFFFF',.42*wa+.30*wa*sin(t*2+i))}c.restore()}})}
 R.draw({vig:o.vig??.45});return R};
// ---------- the house front with the red door, from outside
export const FCAM={wide:[0,1.6,3.4,0,1.7,-4,66],side:[-1.5,1.55,-1.1,.55,1.45,-4,58],low:[.5,.5,.2,-.2,1.9,-4,70],near:[0,1.62,-1.35,0,1.5,-4,62]};
export const front3=(c,cam,o={},f)=>{const{t=0,open=0,gold=1,amb='#4A2A2A',crack=0}=o,R=new K.Room(c,cam);R.amb=amb;
 R.shell({w:13,d:8,h:6.2,floor:'#6A4430',wall:'#7A2A20',wall2:'#1E0E12',wall3:'#1E0E12',ceil:'#0C0508',skirt:'#3A1612'});
 R.floor(q=>{for(let i=0;i<13;i++)for(let j=0;j<8;j++)q.rect(-6.5+i+.012,-4+j+.012,.976,.976,tone('#7E5238',.84+.3*hsh(i,j)))});
 R.on('back',q=>{for(let i=0;i<14;i++)q.rect(-6.5+i*.95,0,.03,4.4,'#5A1C16');q.rect(-6.5,4.1,13,.34,'#3A1612');q.rect(-6.5,4.06,13,.05,'#D9A24A');for(let i=0;i<18;i++)q.circ(-6.2+i*.73,4.27,.1,i%2?'#2E6E5A':'#3E5A7A');for(const s of[-1,1]){for(let r=0;r<5;r++)for(let k=0;k<4;k++)q.rect(s*2.95-.62+k*.33,1.35+r*.42,.26,.34,'#2A1012');q.rect(s*2.95-.72,1.2,.05,2.3,'#C98A44');q.rect(s*2.95+.7,1.2,.05,2.3,'#C98A44');q.rect(s*2.95-.72,1.18,1.47,.05,'#C98A44');q.rect(s*2.95-.72,3.48,1.47,.05,'#C98A44')}
  q.rect(-DW/2-.34,0,DW+.68,DH+.34,'#3A1612');q.rect(-DW/2-.14,0,DW+.28,DH+.14,'#8A5230');q.rect(-DW/2-.14,DH+.1,DW+.28,.04,'#E8B65A');q.rect(-DW/2,0,DW,DH,open>0?'#FFD98A':'#0A0305');o.inside&&o.inside(q);
  const w=DW/2*(1-open*.9);leaf(q,-DW/2,-DW/2+w,0,DH,1-.25*open);leaf(q,DW/2,DW/2-w,0,DH,1-.25*open);if(!open)q.rect(-.014,0,.028,DH,crack?mixc('#0A0305','#FFE2A8',crack):'#0A0305');ring(q,-DW/2+w-.2,1.52);ring(q,DW/2-w+.2,1.52);o.shade&&o.shade(q)});
 for(const x of[-1.95,1.95,-4.3,4.3]){R.cyl(x,0,-3.3,.32,.28,.16,'#8A6A4A',{sh:0,id:'fb'+x});R.cyl(x,.16,-3.3,.21,.2,6.04,'#8A2A20',{sh:0,id:'fp'+x})}
 f&&f(R);R.draw({vig:o.vig??.5});return R};
// the shape of you on a wall: q plane, x middle, y feet, s height in metres
export const shade=(q,x,y,s,a=.72)=>{const S=samp([[-.15,0],[-.165,.40],[-.20,.46],[-.262,.52],[-.285,.66],[-.262,.765],[-.19,.812],[-.12,.835],[-.135,.875],[-.128,.93],[-.085,.985],[0,1.012],[.085,.985],[.128,.93],[.135,.875],[.12,.835],[.19,.812],[.262,.765],[.285,.66],[.262,.52],[.20,.46],[.165,.40],[.15,0]],false,5);q.poly(S.map(v=>[x+v[0]*s*.93,y+v[1]*s]),'#0A0306',a)};
