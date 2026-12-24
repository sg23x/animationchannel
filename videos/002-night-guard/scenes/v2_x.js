// second version, fixes after the check with a picture every half second. Loaded last: a shot here replaces the same id in the other files
import{shot,span,said,N,T,soft,vig,dust,once,lobbyNight,LOBBY_CAMS,lobbyDoor,DOOR_CAMS,corridor4,office4,basementDoor,BUILDING_CAMS,rayFront,rayFull,rayBack,rayRun,rayPull,rayPhones,stretcherCover,bossFront,bossFull,bossBack,bossShape,guardBack,guardSit,guardStand,guardRun,guardPush,womanBack,jacketSleeve,GK}from'/library/stage.js';
const GR={con:1.12,sat:1.08},mv=(l,d)=>{const k=clamp(l/d);return .5*k+.5*ss(k)};
const mix6=(a,b,k)=>N.cam(...a.map((v,i)=>lerp(v,b[i],k)));
const pj=(cam,x,y,z)=>{cam.updateMatrixWorld();const v=new T.Vector3(x,y,z).project(cam);return[(v.x+1)*960,(1-v.y)*402]};
// every drawn card in a set off: sets are shared with the other artists
const clean=S=>{S.s.traverse(m=>{if(m.isMesh&&m.customDepthMaterial&&m.parent===S.s)m.visible=false});for(const k in S.C||{})S.C[k].m.visible=false};
// a drawn person in a set. feet at p, 1000 px = 1 m. top: renderOrder above the glass (solid behind a pane)
const put=(S,cam,name,p,f,{w=1.6,h=2.15,px=620,cast=false,ry,foot=.05,top=2}={})=>{S.CB=S.CB||{};const k=name+w+'_'+h+'_'+px,q=S.CB[k]=S.CB[k]||N.card(S,w,h,round(w*px),round(h*px),0,0,0,{cast:1});q.m.visible=true;q.m.castShadow=cast;q.m.renderOrder=top;q.m.position.set(p[0],p[1]+h/2-foot,p[2]);q.m.rotation.set(0,ry??atan2(cam.position.x-p[0],cam.position.z-p[2]),0);q.draw(g=>{g.translate(w*px/2,(h-foot)*px);g.scale(px/1000,px/1000);f(g)});return q};
const show=(c,S,cam,o={},x=0,y=0)=>{c.drawImage(N.render(S.s,cam,{...GR,...o}),x,y);clean(S)};
const hall=(o={})=>{const S=lobbyNight();S.reset();clean(S);S.clock(...(o.clock||[5,57,30]));S.phone(o.hook??0);S.receiver(o.rec??1);if(o.sky)S.sky(o.sky);if(o.chair===null)S.chair(null);return S};
const door=(l,o={})=>{const S=lobbyDoor();S.reset();clean(S);S.street(o.street??1);S.sky(o.sky??0);S.police(o.police??0,l);return S};
// a still 3D picture out of focus, rendered once
const blurred=(key,b,f)=>once('v2b_'+key,()=>{const src=f(),o=cvs(960,402,g=>g.drawImage(src,0,0,960,402));return cvs(960,402,g=>{g.filter=`blur(${b/2}px)`;g.drawImage(o,-16,-7,992,416)})});
const bgd=(c,k,l,d,{z=1.06,z1=1.12,dx=16,dy=0}={})=>{const u=ss(l/d),s=lerp(z,z1,u);c.drawImage(k,960-960*s+dx*(u-.5)*2,402-402*s+dy*(u-.5)*2,1920*s,804*s)};
const dark=(c,a,col='4,5,18')=>{c.fillStyle=`rgba(${col},${a})`;c.fillRect(0,0,1920,804)};
const mul=(c,col,a=1)=>{c.save();c.globalAlpha=a;c.globalCompositeOperation='multiply';c.fillStyle=col;c.fillRect(0,0,1920,804);c.restore()};
// the mouth moves on the words of this shot
const say=(id,l,d,who)=>{const q=span(id);let v=0;if(!q||abs(q.t1-q.t0-d)>.03)return l>.3&&l<d-.35?.25+.45*abs(sin(l*9.3)*cos(l*3.1)):0;for(const s of q.subs||[])if(!who||s.who==who)for(const w of s.w){const a=w.s-q.t0,b=w.e-q.t0;if(l>a-.03&&l<b)v=max(v,(.22+.5*abs(sin((l-a)*11+.5)))*ss(P(l,a-.03,a+.06))*(1-ss(P(l,b-.09,b))))}return v};
const breath=(c,l,x,y,a=.3,s=1,dx=-1)=>{for(let i=0;i<5;i++){const u=(l*.42+i*.2)%1;soft(c,x+dx*(30+u*60)*s+sin(i*2+l)*16*s,y-u*170*s,(40+u*130)*s,'196,214,240',a*sin(PI*u))}};
const streaks=(c,x,a=.12)=>{c.save();c.globalAlpha=a;pg(c,[[x,0],[x+230,0],[x-70,804],[x-300,804]],'#A8C4EC');pg(c,[[x+280,0],[x+330,0],[x+30,804],[x-20,804]],'#A8C4EC');c.restore()};
const at2=(c,x,y,s,f,r=0)=>at(c,x,y,r,s,f);
const LAMPSIDE=(c,x,y,r,a=.24)=>soft(c,x,y,r,'255,170,80',a);
const liftBg=()=>blurred('lift',14,()=>{const S=hall({clock:[5,57,40],chair:null});S.lift(1);return N.render(S.s,N.cam(34,1.2,1.5,-.9,2.3,1.5,-4.2),GR)});
const BZ=-.36;
const front=()=>blurred('front',13,()=>{const S=hall({clock:[5,58,0],chair:null});return N.render(S.s,N.cam(34,-.1,1.5,-1.4,.1,1.5,4),GR)});
const deskTop=(c,o={})=>{const n=o.n;pg(c,[[-1500,o.y||760],[1500,o.y||760],[1900,1500],[-1900,1500]],n?'#3A2230':'#7A3F22');pg(c,[[-1500,o.y||760],[1500,o.y||760],[1510,(o.y||760)+12],[-1510,(o.y||760)+12]],n?'#6A4650':'#D08A4A');for(let i=0;i<9;i++)br(c,[[-1500,800+i*46],[-300,806+i*50],[1500,796+i*48]],5,n?'#2A1826':'#5C2C1A',{flat:1})};
const shape=(g,f,col,w=1600,h=2200)=>{const o=once('v2b_shp',()=>cvs(1600,2200,()=>{})),q=o.getContext('2d');q.setTransform(1,0,0,1,0,0);q.globalCompositeOperation='source-over';q.globalAlpha=1;q.clearRect(0,0,w,h);q.translate(w/2,h-100);f(q);q.setTransform(1,0,0,1,0,0);q.globalCompositeOperation='source-atop';q.fillStyle=col;q.fillRect(0,0,w,h);g.drawImage(o,-w/2,-(h-100))};
// ————— the boss —————
// s119 black from the first frame, seen through the opening doors
shot('s119',(c,l,d)=>{const S=hall({clock:[5,57,20],chair:null}),op=ss(P(l,-.9,.95)),st=P(l,1.7,3.4),n=2,ph=n*PI*st,adv=st-.6*sin(TAU*n*st)/(TAU*n),z=lerp(-4.5,-3.3,adv),k=mv(l,d),cam=mix6([36,1.75,1.35,-.55,2.6,1.3,-4.2],[29,1.95,1.25,-.75,2.64,1.22,-4.2],k);S.lift(op);S.arrow(1);S.lamp(.8);show(c,S,cam);
 const f=pj(cam,2.65,0,z),t=pj(cam,2.65,1,z),m=f[1]-t[1],L=pj(cam,2.65-.52*op,1,-4.2)[0],R=pj(cam,2.65+.52*op,1,-4.2)[0],q=pj(cam,2.65,1.4,-4.3);soft(c,q[0],q[1],560,'200,232,255',.2*op);
 const a=pj(cam,2.2,0,z+1.7),b=pj(cam,2.85,0,z+1.7);c.save();c.globalAlpha=.55*op;c.filter='blur(3px)';pg(c,[[f[0]-m*.14,f[1]],[f[0]+m*.14,f[1]],b,a],'#04060F');c.restore();
 c.save();if(st<=0){c.beginPath();c.rect(L,0,R-L,804);c.clip()}at(c,f[0],f[1],0,m/1000,()=>bossShape(c,{t:l,p:NIGHT,walk:sin(PI*st)**.4||0,ph,rim:.95,rimCol:'#DFF4FF',rimSide:-1,k:0}));c.restore();dust(c,l,26,'#D8ECFF',[q[0]-300,100,600,640]);vig(c,.6,q[0],400)});
// s120 the radio is in the picture from the start
shot('s120',(c,l,d)=>{const a=said('s120','lifts')-.25,u=ss(P(l,a,a+1)),k=mv(l,d),z=lerp(lerp(1.02,1.1,k),1.95,ss(P(l,a-.1,a+1.2))),X=lerp(1010,1050,k),Y=lerp(150,445,ss(P(l,a-.1,a+1.1))),on=.45+.25*sin(l*5);bgd(c,liftBg(),l,d,{z:1.15,z1:1.2,dx:-20});dark(c,.2);
 at(c,X,Y,0,z,()=>bossFront(c,{t:l,p:NIGHT,p2:LAMP,side:-1,rim:.8,rimCol:'#D6EEFF',rimSide:1,arm:'radio',lift:u,led:lerp(on,1,ss(P(l,a+.9,a+1.05))),smile:0,look:-.3}));
 const g=c.createLinearGradient(0,0,0,300);g.addColorStop(0,'rgba(4,5,14,.95)');g.addColorStop(1,'rgba(4,5,14,0)');c.fillStyle=g;c.fillRect(0,0,1920,300);vig(c,.62,1000,460)});
// s124 his whole head is in the picture
shot('s124',(c,l,d)=>{const S=hall({clock:[5,58,10]}),k=mv(l,d),cam=mix6([38,2.35,1.66,-1.75,-.1,1.06,-1.72],[35,2.3,1.62,-1.8,-.1,1.08,-1.76],k);S.chair(.0,-2.18,.35);put(S,cam,'you',[.05,0,-2.12],g=>guardSit(g,{t:l*.6,arm:'desk',turn:-.95,rim:1,rimSide:-1,shrug:.15}),{w:1.5,h:1.9,px:800});show(c,S,cam);const q=pj(cam,1,1.2,-1.14);LAMPSIDE(c,q[0],q[1],480,.2);
 at(c,330-24*k,1700,0,.9,()=>bossBack(c,{t:l,p:NIGHT,turn:.6,rim:.9,rimSide:1}));vig(c,.5,1150,400)});
// s127 over your shoulder, low: he stands above you, his hand is still open
shot('s127',(c,l,d)=>{const S=hall({clock:[5,58,30],chair:null}),k=mv(l,d),cam=mix6([31,.62,1.22,-3.0,.14,1.36,0],[29,.58,1.2,-2.95,.14,1.38,0],k);S.receiver(1);put(S,cam,'boss',[.1,0,BZ-.12],g=>at(g,0,0,0,[-1,1],()=>bossFull(g,{t:l,p:LAMP,side:1,rim:.8,rimSide:1,arm:'give',giveK:lerp(1,.86,ss(P(l,1,d))),smile:0,brow:-.5,look:-.25,ly:.7})),{w:1.4,h:2.05,px:950});show(c,S,cam);const q=pj(cam,1,1.2,-1.14);LAMPSIDE(c,q[0],q[1],480);at(c,470-20*k,640,0,1.55,()=>guardBack(c,{t:l,p:NIGHT,arm:'desk',turn:.4+.12*sin(l*2.2),rim:.9,rimSide:-1}));vig(c,.5,1100,380)});
// s128 his head and his finger: along the desk
shot('s128',(c,l,d)=>{const S=hall({clock:[5,58,40],chair:null}),k=mv(l,d),h=said('s128','door')-.05,n=said('s128','book')-.05,tp=[h,n].reduce((a,t)=>max(a,sin(PI*P(l,t-.34,t))),0),cam=mix6([47,1.2,1.42,-1.62,-.38,1.3,-1.05],[43,1.15,1.4,-1.62,-.38,1.3,-1.07],k);S.receiver(1);
 put(S,cam,'boss',[-.3,-.1,-.86],g=>at(g,0,0,0,[-1,1],()=>bossFull(g,{t:l,p:LAMP,side:1,rim:.8,rimSide:-1,arm:'tap',tapK:tp,smile:.25,brow:-.2,look:0,ly:lerp(.7,.1,ss(P(l,n-.4,n))),talk:.75*say('s128',l,d)})),{w:1.5,h:2.05,px:1000});show(c,S,cam);const r=pj(cam,-.24,.88,-1.22);soft(c,r[0],r[1],190,'255,70,50',.28+.1*sin(l*5));LAMPSIDE(c,300,60,900,.2);vig(c,.5,900,380)});
// s129 both hands on the desk, then he comes closer
shot('s129',(c,l,d)=>{const k=ss(P(l,.2,d)),z=lerp(.6,.98,k),pr=said('s129','prison');bgd(c,front(),l,d,{z:1.1,z1:1.24,dx:-16});at(c,960,lerp(300,486,k),0,[-z,z],()=>bossFront(c,{t:l,p:NIGHT,p2:LAMP,side:1,rim:.75,rimSide:1,arm:'lean',smile:lerp(.2,.5,ss(P(l,pr-.3,pr+.4))),brow:-.15,talk:.7*say('s129',l,d),look:-.1,ly:.1,tilt:.04,nod:.5,desk:c=>deskTop(c)}));LAMPSIDE(c,140,300,760,.26);vig(c,.6,960,360)});
// s132 you lean back, he has his head in the picture
shot('s132',(c,l,d)=>{const S=hall({clock:[5,58,58]}),k=mv(l,d),u=ss(P(l,.1,1)),cam=mix6([36,1.75,1.55,-3.35,-.2,1.2,-1.35],[32,1.7,1.52,-3.3,-.16,1.2,-1.4],k);S.chair(.03,-2.2,.45);
 put(S,cam,'boss',[-.1,0,lerp(BZ,BZ+.35,u)],g=>at(g,0,0,.02*u,[-1,1],()=>bossFull(g,{t:l,p:NIGHT,p2:LAMP,side:1,rim:.9,rimSide:1,arm:'down',shock:.9,brow:.4,look:0,ly:.4})),{w:1.3,h:2.05,px:760});put(S,cam,'you',[.05,0,-2.12],g=>at(g,0,0,-.05*u,1,()=>guardSit(g,{t:l*.7,arm:u<.5?'desk':'down',turn:-.55,rim:1,rimSide:-1,lean:lerp(0,.12,u)})),{w:1.5,h:1.9,px:800});show(c,S,cam);const q=pj(cam,1,1.2,-1.14);LAMPSIDE(c,q[0],q[1],480,.2);vig(c,.5,960,400)});
// s134 he runs through the lobby, coat flying, then he tears at the handle
const coatRun=(c,t,ph)=>{const f=.5+.5*sin(ph*2),y0=-1440;pg(c,[[-60,y0],[-190,y0+70],[-250,y0+330],[-262-f*26,-900],[-350-f*70,-590-f*46],[-300-f*60,-500-f*26],[-130,-470],[70,-500],[150,-880],[170,-1250],[120,-1400]],'#1C1F33');pg(c,[[-190,y0+70],[-250,y0+330],[-262-f*26,-900],[-350-f*70,-590-f*46],[-318-f*66,-566-f*40],[-214,-900],[-170,-1180]],'#555F8A');pg(c,[[-150,-470],[60,-520],[110,-760],[-40,-700]],'#10121F');br(c,[[-120,-1180],[-160,-860],[-250-f*40,-540]],10,'#090A14');br(c,[[20,-1160],[0,-860],[-60,-540]],9,'#090A14')};
shot('s134',(c,l,d)=>{const S=hall({clock:[5,59,10],chair:null}),T=1.3;if(l<T){const u=l/T,z=lerp(-1.2,3.6,u),cam=N.cam(40,-3.1,1.25,z,.4,1.18,z+.25);show(c,S,cam);dark(c,.2);const ph=l*15,X=lerp(860,1010,u),Y=770;c.save();c.globalAlpha=.5;c.filter='blur(6px)';c.beginPath();c.ellipse(X,Y+8,210,18,0,0,TAU);c.fillStyle='#03040C';c.fill();c.restore();
  at(c,X,Y,.03,.42,()=>GK.rimmed(c,{rim:1,rimCol:'#FFC476',rimSide:-1,rimW:10},c=>{shape(c,q=>guardRun(q,{t:l,ph:l*1.75,p:NIGHT,dir:1,speed:1.1,rim:0}),'#171A2C');coatRun(c,l,ph)}));for(let i=0;i<7;i++){const y=120+hsh(i,3)*600,x=((hsh(i)*2400-l*3400)%2600+2600)%2600-300;c.globalAlpha=.16;c.fillStyle='#BFD4FF';c.fillRect(x,y,260,4);c.globalAlpha=1}vig(c,.6,960,400);return}
 const m=l-T,pl=ss(P(m,0,.2)),k=ss(m/(d-T)),y=(m-.12)/.56,jr=y>0?max(0,sin((y%1)*PI))**.7:0,cam=mix6([27,-.4,1.35,-.1,0,1.25,5],[23,-.25,1.35,.3,0,1.25,5],k);S.handle(.8*jr);
 put(S,cam,'boss',[0,0,4.55],g=>at(g,0,0,-.05*jr,1,()=>bossBack(g,{t:l,p:NIGHT,rim:1,rimSide:-1,arm:'pull',pull:pl*(.35+.65*jr)})),{w:1.6,h:2.2,px:760,cast:true});show(c,S,cam,{},jr*9*sin(l*60),0);const q=pj(cam,-.92,2.7,7.4);soft(c,q[0],q[1],330,'255,186,92',.2);vig(c,.55,960,400)});
// s139 the same man as before: dark hair, long dark coat
shot('s139',(c,l,d)=>{const S=hall({clock:[6,25,0],chair:null,hook:1,rec:0,sky:1}),k=mv(l,d),cam=mix6([36,.5,1.55,4.75,-.35,1.1,9],[32,.4,1.5,5.0,-.4,1.12,9],k),z=lerp(6.1,7.7,l/d);S.street(0);S.glass(1);S.lamp(0);S.police(.25,l*.35);const ph=l*6.4;
 const o={t:l,rim:1,rimCol:'#FFBE86',rimSide:1};put(S,cam,'boss',[-.35+.02*sin(ph),-.05,z],g=>at(g,0,-abs(sin(ph))*22,sin(ph)*.012,1,()=>bossBack(g,{...o,p:NIGHT,cuffed:1,walk:1.3,ph,nod:.7})),{w:1.2,h:2.1,px:700});for(const e of[-1,1])put(S,cam,'cop'+e,[-.35+e*.66,-.05,z+.12],g=>at(g,0,-abs(sin(ph+e))*22,sin(ph+e)*.012,1,()=>shape(g,q=>guardStand(q,{t:l+e,p:NIGHT,walk:1.1,ph:ph+(e>0?1.2:.4),rim:0}),'#10152A')),{w:1.2,h:2.1,px:700});show(c,S,cam);const q=pj(cam,-1.5,2.6,12);soft(c,q[0],q[1],1000,'255,170,104',.3);vig(c,.5,960,400)},{});
// s138 out into the morning: one at each end, Ray beside her
shot('s138',(c,l,d)=>{const S=hall({clock:[6,20,0],chair:null,hook:1,rec:0,sky:1}),k=mv(l,d),x=lerp(.75,-.35,l/d),cam=mix6([34,.35,1.2,1.9,.05,1.0,6],[31,.2,1.18,2.1,-.02,1.0,6],k),ph=l*4.6;S.street(0);S.glass(1);S.lamp(.2);S.arrow(0);S.neon(0);
 for(const[e,o]of[[1.32,0],[-1.32,.9]])put(S,cam,'p'+e,[x+e,0,5.62],g=>at(g,0,-abs(sin(ph+o))*14,sin(ph+o)*.012,1,()=>shape(g,q=>guardStand(q,{t:l+o,p:NIGHT,walk:.8,ph:ph+o,rim:0}),'#141A30')),{w:1.2,h:2.1,px:620,ry:PI});
 put(S,cam,'st',[x,0,5.5],g=>stretcherCover(g,{t:l,p:DAY,roll:.8,ray:1,rayX:120,walk:.7,rim:.9,rimCol:'#FFC08A',rimSide:-1,tear:.6}),{w:2.5,h:2.05,px:760,ry:PI});show(c,S,cam);const q=pj(cam,0,2.4,9);soft(c,q[0],q[1],1000,'255,176,110',.26);dust(c,l,26,'#FFE2B8',[500,100,1000,560]);vig(c,.5,960,400)});
