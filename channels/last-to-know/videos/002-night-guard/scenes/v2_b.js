// second version, artist b: Ray and the boss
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

// ————— s14 the boss tells it: Nora walks home, somebody broad stands at the corner —————
shot('s14',(c,l,d)=>{const S=corridor4();clean(S);S.reset?.();S.led?.(0);S.line?.(0);S.shadow?.(0,-1);S.prints?.(0);S.rake?.(0);S.door?.(0);const k=mv(l,d),cam=mix6([34,.05,1.55,-2.2,.1,1.12,-9],[31,.0,1.55,-2.5,.1,1.15,-9],k),z=lerp(-5.4,-8.3,l/d);
 put(S,cam,'nora',[.12,0,z],g=>womanBack(g,{t:l,p:DAY,walk:1,rim:.9,rimCol:'#FFE2A8',rimSide:-1}),{w:1.1,h:1.95,px:700,cast:true});show(c,S,cam);
 c.save();c.globalCompositeOperation='overlay';c.globalAlpha=.55;c.fillStyle='#F0A850';c.fillRect(0,0,1920,804);c.restore();mul(c,'#FFD8A0',.75);const q=pj(cam,.12,1.2,z);soft(c,q[0],q[1],430,'255,214,140',.34);
 // the corner in front of us and the broad man who waits there
 const m=lerp(60,0,outc(P(l,.2,1.8)));c.save();c.filter='blur(3px)';at(c,1560+m,860+sin(l*1.6)*3,0,.8,()=>GK.rimmed(c,{rim:.75,rimCol:'#D98A3C',rimSide:-1,rimW:9},c=>{const o=once('v2b_man',()=>cvs(1000,1300,g=>{g.translate(500,1830);rayBack(g,{t:0,p:NIGHT,arm:'down',rim:0});g.setTransform(1,0,0,1,0,0);g.globalCompositeOperation='source-atop';g.fillStyle='#0D0608';g.fillRect(0,0,1000,1300)}));c.drawImage(o,-500,-900)}));c.fillStyle='#140A08';c.fillRect(1668,0,300,804);c.fillStyle='#5A3416';c.fillRect(1656,0,14,804);c.restore();
 const e=c.createRadialGradient(900,400,470,900,400,1120);e.addColorStop(0,'rgba(40,18,6,0)');e.addColorStop(1,'rgba(36,15,6,.96)');c.fillStyle=e;c.fillRect(0,0,1920,804)});

// ————— s17 his hand on the handle —————
shot('s17',(c,l,d)=>{const bg=blurred('s26',12,()=>{const S=door(0);return N.render(S.s,N.cam(24,.2,1.62,1.75,.42,1.6,-.6),GR)}),a=said('s17','closes')-.5,u=ss(P(l,a,a+.6)),g=ss(P(l,a+.45,a+.85)),k=mv(l,d),tr=l>a+1?sin(l*52)*exp(-((l-a-1)%.7)*5)*4:0;bgd(c,bg,l,d,{z:1.16,z1:1.2});
 const z=lerp(.8,.92,k),X=lerp(1130,1190,k)+tr,Y=lerp(392,428,k),b=-640,H=[lerp(-430,-520,u),lerp(740,330,u)];at(c,X,Y,0,z,()=>{
  const bar=(y0,y1)=>{pg(c,[[b-26,y0],[b+26,y0],[b+26,y1],[b-26,y1]],'#7C8698');pg(c,[[b-26,y0],[b-10,y0],[b-10,y1],[b-26,y1]],'#FFD9A0');pg(c,[[b+9,y0],[b+26,y0],[b+26,y1],[b+9,y1]],'#3C4458')};
  rayFront(c,{t:l,p:NIGHT,p2:LAMP,side:-1,rim:.7,arm:'noL',look:lerp(-.3,-.8,u),ly:lerp(.1,.7,u),nod:.4*u});for(const y of[-330,900]){c.fillStyle='#4A556C';c.fillRect(b-60,y,50,30)}bar(-520,1100);
  const q=GK.ruC(LAMP),S=GK.skF(LAMP,GK.RD),E=[lerp(-446,-420,u),lerp(520,640,u)],r=atan2(H[1]-E[1],H[0]-E[0]);GK.rimmed(c,{rim:.7,rimCol:'#FFC476',rimSide:-1,rimW:9},c=>{GK.slv(c,[-344,204],E,H,[108,84,64],q,{lx:-1});if(u<.75)at(c,H[0]+cos(r)*26,H[1]+sin(r)*26,r-PI/2,1.05,()=>downH(c,S,1));else at(c,b,322,.04,1.06,()=>GK.gripV(c,S,LAMP,{k:g}));GK.cuffP(c,H[0],H[1],r,60,q)})});
 streaks(c,1640,.1);soft(c,X+b*z,Y+322*z,240,'255,196,110',.2*g);vig(c,.62,960,430)});

// ————— s19 he pulls, you push: the door from its edge —————
shot('s19',(c,l,d)=>{const pl=said('s19','pulls'),pu=said('s19','push'),nm=said('s19','doesn’t'),A=ss(P(l,pl-.1,pl+.25)),kk=lerp(0,1,P(l,pu-.35,pu+.65)),hit=l>pu?exp(-(l-pu)*4):0,bg=blurred('s19',9,()=>{const S=door(0);S.cut(1);const r=N.render(S.s,N.cam(...DOOR_CAMS.side),GR);return cvs(1920,804,g=>{g.translate(1920,0);g.scale(-1,1);g.drawImage(r,0,0)})});
 bgd(c,bg,l,d,{z:1.1,z1:1.14});const gr=c.createLinearGradient(0,0,960,0);gr.addColorStop(0,'rgba(255,150,60,.3)');gr.addColorStop(1,'rgba(255,150,60,.08)');c.fillStyle=gr;c.fillRect(0,0,960,804);c.fillStyle='rgba(8,16,60,.34)';c.fillRect(960,0,960,804);
 const z=.8+.02*mv(l,d),gx=960+(A*sin(l*47)*1.6+hit*sin(l*70)*9),gy=1540;
 // the pane: steel frame on top, a long clear edge, the two of them on both sides
 const pane=()=>{c.save();c.globalAlpha=.42;c.fillStyle='#A9CDEE';c.fillRect(gx-11,-10,22,820);c.restore();c.fillStyle='#E6F4FF';c.fillRect(gx-13,-10,5,820);c.fillStyle='#4F6C9C';c.fillRect(gx+9,-10,5,820);c.fillStyle='#2A3142';c.fillRect(gx-26,-10,52,66);c.fillStyle='#4A556C';c.fillRect(gx-26,-10,12,66)};
 at(c,gx+18+(330)*z,gy-60,0,z,()=>rayPull(c,{t:l,p:NIGHT,dir:-1,k:A,rim:.75,rimCol:'#FFC476',rimSide:1,bar:1,talk:.15*A}));
 for(const y of[250,700]){c.fillStyle='#6C7890';c.fillRect(gx+8,y,24,20)}pane();
 at(c,gx-14-350*z,gy-60,0,z,()=>guardPush(c,{t:l,p:LAMP,k:kk,labW:300,labX:lerp(-20,-90,ss(kk)),rim:.7,rimSide:-1}));if(hit>.05)for(let i=0;i<3;i++){c.globalAlpha=hit*.7;br(c,[[gx-30-i*6,330-i*50],[gx-90-i*30,300-i*66]],7,'#FFE6B8')}c.globalAlpha=1;vig(c,.6,960,380)});

// ————— s26 knuckles on the glass, red eyes —————
shot('s26',(c,l,d)=>{const bg=blurred('s26',12,()=>{const S=door(0);return N.render(S.s,N.cam(24,.2,1.62,1.75,.42,1.6,-.6),GR)}),k=mv(l,d),taps=[.55,.93,1.31],kn=taps.reduce((a,t)=>max(a,1-abs(P(l,t-.14,t+.14)*2-1)),0),up=1-ss(P(l,2.0,2.9)),cr=said('s26','crying');bgd(c,bg,l,d,{z:1.1,z1:1.2});
 const z=lerp(1.16,1.85,ss(P(l,1.5,d))),X=lerp(1010,1010,k),Y=lerp(560,760,ss(P(l,1.5,d)));at(c,X,Y,0,z,()=>rayFront(c,{t:l*.8,p:NIGHT,p2:LAMP,side:-1,rim:.6,arm:'knock',knock:kn,kx:-70-(1-up)*60,ky:-180+(1-up)*620,look:-.05,ly:.05,brow:lerp(.6,1,k),tear:ss(P(l,cr-1.8,cr-.4)),nod:.25*k}));
 // where he touches the pane a ring of light runs out
 const hx=X+(-372-70+16)*z,hy=Y+(196-180-46)*z;for(const t of taps){const u=P(l,t,t+.55);if(u>0&&u<1){soft(c,hx,hy,170,'230,240,255',.55*(1-u))}}
 streaks(c,1560,.1);breath(c,l,X-60*z,Y-100*z,.14,1.5);vig(c,.66,960,400)});

// ————— the fog on the glass —————
const LVs=[[[0,0],[0,1],[.62,1]],[[.62,0],[0,0],[0,1],[.64,1]],[[0,.5],[.5,.48]],[[0,1],[.33,0],[.66,1]],[[.13,.64],[.54,.62]],[[0,0],[.33,1],[.66,0]],[[.62,0],[0,0],[0,1],[.64,1]],[[0,.5],[.5,.48]]],LXs=[0,1,1,2,2,3,4,4];
const LP=(s,p,i)=>[LXs[s]*158+p[0]*124+(hsh(s,i)-.5)*10,p[1]*300+(hsh(s,i+5)-.5)*16-LXs[s]*5],LEN=LVs.map(s=>s.slice(1).reduce((b,p,i)=>b+hypot(p[0]-s[i][0],p[1]-s[i][1]),0)),TOT=LEN.reduce((a,b)=>a+b,0);
// fogged pane with LEAVE written up to w. x, y: top left of the word, s: size, edge: where the fog ends on the right
const pane=(w,x,y,s,{fill=.66,edge=9999,t=1}={})=>{const o=once('v2b_fog',()=>cvs(1920,804,()=>{})),g=o.getContext('2d'),r=rng(6);g.setTransform(1,0,0,1,0,0);g.globalCompositeOperation='source-over';g.globalAlpha=1;g.clearRect(0,0,1920,804);const q=g.createRadialGradient(x+380*s,y+150*s,60,x+380*s,y+150*s,1250);q.addColorStop(0,`rgba(168,188,218,${fill})`);q.addColorStop(1,`rgba(104,128,172,${fill})`);g.fillStyle=q;g.fillRect(0,0,1920,804);
 for(let i=0;i<240;i++){const X=r()*1920,Y=r()*804,z=2+r()*4;g.globalAlpha=.4*r()+.1;g.fillStyle=i%3?'#D6E4F6':'#6C86AE';g.beginPath();g.ellipse(X,Y,z*.8,z,0,0,TAU);g.fill()}
 g.globalCompositeOperation='destination-out';g.lineCap=g.lineJoin='round';let left=clamp(w)*TOT;const pts=[];LVs.forEach((v,k)=>{if(left<=0)return;g.globalAlpha=.94;g.lineWidth=42*s;g.beginPath();g.moveTo(...[LP(k,v[0],0)].flatMap(p=>[x+p[0]*s,y+p[1]*s]));for(let i=1;i<v.length&&left>0;i++){const L=hypot(v[i][0]-v[i-1][0],v[i][1]-v[i-1][1]),u=min(1,left/L),p=mix(LP(k,v[i-1],i-1),LP(k,v[i],i),u);g.lineTo(x+p[0]*s,y+p[1]*s);left-=L;if(u==1&&v[i][1]>.9)pts.push([x+p[0]*s,y+p[1]*s,k*3+i])}g.stroke()});
 const D=pts.map(([X,Y,i])=>[X,Y,(50+hsh(i,2)*130)*s*min(1,.3+t*.09*(1+hsh(i,3))),i]);for(const[X,Y,L,i]of D){g.globalAlpha=.85;g.lineWidth=(6+hsh(i,4)*5)*s;g.beginPath();g.moveTo(X,Y);g.lineTo(X+3,Y+L);g.stroke()}if(edge<2500){const e=g.createLinearGradient(edge-260,0,edge+60,0);e.addColorStop(0,'rgba(0,0,0,0)');e.addColorStop(1,'rgba(0,0,0,1)');g.globalAlpha=1;g.fillStyle=e;g.fillRect(edge-260,0,3000,804)}
 g.globalCompositeOperation='source-over';for(const[X,Y,L]of D){g.globalAlpha=.8;g.fillStyle='#E8F2FF';g.beginPath();g.ellipse(X+3,Y+L+4,5*s,7*s,0,0,TAU);g.fill()}return o};
// s29 he breathes on the glass
shot('s29',(c,l,d)=>{const bg=blurred('s26',12,()=>{const S=door(0);return N.render(S.s,N.cam(24,.2,1.62,1.75,.42,1.6,-.6),GR)}),a=said('s29','breathes')-.1,f=outc(P(l,a,d-.35)),k=mv(l,d);bgd(c,bg,l,d,{z:1.2,z1:1.26});const z=lerp(1.5,1.64,k),x=1010,y=lerp(700,752,k),mx=x-38*z,my=y-76*z;
 at(c,x,y,0,z,()=>rayFront(c,{t:l*.6,p:NIGHT,p2:LAMP,side:-1,rim:.5,look:-.05,ly:.1,brow:1,talk:l>a-.2?.42*ss(P(l,a-.2,a+.1))*(1-.5*ss(P(l,d-1,d))):0,tear:1}));streaks(c,1600,.1);
 // it starts at his mouth and grows on the pane, thick in the middle, with small drops
 const o=once('v2b_br',()=>cvs(960,402,()=>{})),g=o.getContext('2d');g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,960,402);g.scale(.5,.5);const R=lerp(30,760,f);for(let i=0;i<34;i++){const an=i*2.4,rr=sqrt(i/34),X=mx+cos(an)*R*rr*.95,Y=my+sin(an)*R*rr*.62,r=lerp(60,300,f)*(.7+hsh(i)*.5),q=g.createRadialGradient(X,Y,0,X,Y,r);q.addColorStop(0,`rgba(176,196,226,${.46*min(1,f*3)})`);q.addColorStop(1,'rgba(176,196,226,0)');g.fillStyle=q;g.fillRect(X-r,Y-r,2*r,2*r)}c.drawImage(o,0,0,1920,804);
 for(let i=0;i<150;i++){const an=hsh(i,2)*TAU,rr=sqrt(hsh(i,5));if(rr>f*1.05)continue;c.globalAlpha=.55*(1-rr*.8);c.fillStyle=i%3?'#E4EEFB':'#8FA8CC';c.beginPath();c.ellipse(mx+cos(an)*rr*720,my+sin(an)*rr*450,2+hsh(i,3)*3,3+hsh(i,3)*4,0,0,TAU);c.fill()}c.globalAlpha=1;vig(c,.6,960,420)});
const tip=u=>{let left=clamp(u,0,.9999)*TOT;for(let k=0;k<LVs.length;k++){const v=LVs[k];if(left>LEN[k]){left-=LEN[k];continue}for(let i=1;i<v.length;i++){const q=hypot(v[i][0]-v[i-1][0],v[i][1]-v[i-1][1]);if(left<=q)return mix(LP(k,v[i-1],i-1),LP(k,v[i],i),left/q);left-=q}}return LP(7,[.5,.48],1)};
// his bare hand from the street side, one finger on the glass, arm and hand in one piece. x, y: the fingertip
const fingerArm=(c,x,y,s,p,l)=>at(c,x,y,0,s,()=>{const q=GK.ruC(p),S=GK.skF(p,GK.RD),H=[196,150],E=[560,620];GK.slv(c,[980,1100],E,H,[120,96,66],q,{lx:-1});GK.cuffP(c,H[0],H[1],atan2(H[1]-E[1],H[0]-E[0]),64,q);sm(c,[[70,50],[170,20],[236,120],[214,190],[150,196],[96,130]],S.sk);sm(c,[[76,90],[150,120],[214,150],[210,196],[150,200],[96,140]],S.sh);at(c,98,-20,0,1,()=>GK.pointY(c,S))});
// s30 he writes, backwards for him, so that you can read it
shot('s30',(c,l,d)=>{const bg=blurred('s30',16,()=>{const S=door(0);return N.render(S.s,N.cam(22,.35,1.6,1.75,.5,1.6,-.6),GR)}),a=said('s30','write')-.5,w=P(l,a,d-.3),k=mv(l,d);bgd(c,bg,l,d);const s=1.72,X=300-24*k,Y=150;
 at(c,1600,700,0,1.6,()=>rayFront(c,{t:l*.7,p:NIGHT,arm:'noL',rim:.5,look:lerp(-.6,.2,w),ly:.4}));dark(c,.45,'16,26,60');c.drawImage(pane(w,X,Y,s,{t:.4+l*.3}),0,0);
 const q=tip(w),out=1-ss(P(l,a-.5,a-.05))+ss(P(l,d-.25,d+.3));fingerArm(c,X+q[0]*s+out*160,Y+q[1]*s+out*190,1.02,LAMP,l);vig(c,.5,960,400)});
// s32 at you, then behind you
const pointUs=(c,S)=>{pg(c,[[60,-44],[60,50],[-30,48],[-30,-44]],S.sh);const M=[[24,-46],[-50,-64],[-104,-56],[-122,-14],[-112,50],[-66,72],[14,54]];sm(c,M,S.sk);clipP(c,M,()=>{sm(c,[[40,12],[-60,24],[-140,22],[-140,90],[40,90]],S.sh);sm(c,[[10,-42],[-54,-58],[-100,-50],[-86,-30],[-20,-24]],S.lt)},1);for(const[y,w]of[[56,30],[30,34],[2,37]])fing(c,[[-84,y-4],[-132,y+6],[-122,y+22],[-86,y+18]],w,w-3,S,{crease:[]});fing(c,[[-84,-38],[-170,-46],[-262,-34]],44,60,S,{nail:1,crease:[.3,.62]});fing(c,[[-24,-18],[-80,0],[-122,-8]],42,33,S,{nail:1,crease:[.6]})};
shot('s32',(c,l,d)=>{const bg=blurred('s30',16,()=>{const S=door(0);return N.render(S.s,N.cam(22,.35,1.6,1.75,.5,1.6,-.6),GR)}),a=said('s32','points')-.15,b=said('s32','then')-.1,k=mv(l,d),u1=back(P(l,a,a+.35),1.2),u2=ss(P(l,b,b+.45));bgd(c,bg,l,d);const z=lerp(1.12,1.2,k),X=1370,Y=440;c.drawImage(pane(1,330,130,.98,{fill:.6,edge:1130,t:8+l}),0,0);
 at(c,X,Y,0,z,()=>{if(l<b)rayFront(c,{t:l,p:NIGHT,p2:LAMP,side:-1,rim:.6,mood:'urgent',arm:l<a?'down':'you',py:lerp(430,150,u1),look:-.05});else{const px=lerp(-330,-452,u2),py=lerp(230,40,u2)+sin(l*2.3)*4;rayFront(c,{t:l,p:NIGHT,p2:LAMP,side:-1,rim:.6,mood:'urgent',arm:'point',px,py,pr:.1,look:lerp(-.05,-.9,u2),ly:-.15,talk:.25*u2})}});
 streaks(c,1760,.1);at(c,96-20*k,700,0,1.7,()=>guardBack(c,{t:l,p:NIGHT,arm:'down',turn:lerp(.4,.55,k),rimSide:1,rim:.8,radio:0,shrug:.2*u2}));vig(c,.55,1100,380)});
// ————— s40 Ray on the dark street, phone at his ear (used twice) —————
const wall=()=>once('v2b_wall',()=>cvs(2400,900,g=>{const r=rng(5);g.fillStyle='#22304E';g.fillRect(0,0,2400,900);for(let y=0;y<9;y++)for(let x=-1;x<14;x++){const X=x*180+(y%2)*90,Y=y*84;g.fillStyle=['#263657','#2A3B5E','#213050','#2E4064'][floor(r()*4)];g.fillRect(X+4,Y+4,172,76)}
 for(let i=0;i<2;i++){const X=150+i*1200;g.fillStyle='#0E162B';g.fillRect(X-22,60,640,650);g.fillStyle='#2A3A5C';g.fillRect(X,120,596,590);for(let j=0;j<20;j++){g.fillStyle=j%2?'#31446A':'#243352';g.fillRect(X,120+j*30,596,28)}g.fillStyle='#4A3A56';g.fillRect(X-30,40,656,74);g.fillStyle='#8A5A62';g.fillRect(X-30,40,656,14);for(let j=0;j<8;j++){g.fillStyle=j%2?'#5A4460':'#3A2E4C';g.fillRect(X-30+j*82,54,82,60)}}
 for(const X of[640,1500]){g.fillStyle='#10192E';g.fillRect(X,0,26,900);g.fillStyle='#3C5078';g.fillRect(X,0,7,900);for(const y of[180,520])g.fillRect(X-8,y,42,16)}g.fillStyle='#3A2A30';g.fillRect(1340,120,130,190);g.fillStyle='#B9A88A';g.fillRect(1350,130,110,170);g.fillStyle='#6A3A34';g.fillRect(1362,146,86,34);g.fillStyle='#8A7C66';for(let i=0;i<5;i++)g.fillRect(1362,196+i*18,60+(i%3)*12,7);g.fillStyle='#141D33';g.fillRect(0,700,2400,200);g.fillStyle='#33466C';g.fillRect(0,700,2400,10)}));
shot('s40',(c,l,d)=>{const v=l*230,k=mv(l,d),z=lerp(1.02,1.1,k),w=wall(),o=v%2400;c.save();c.filter='blur(4px)';for(const e of[-1,0,1])c.drawImage(w,o+e*2400-300,-60);c.restore();
 // street lamps pass by behind the camera: his lit side breathes with them, the eyes stay readable. he walks
 const ph=(l*.5+.15)%1,lit=.62+.38*sin(PI*ph)**2,LX=lerp(-300,2200,ph);soft(c,LX,60,900,'255,180,90',.5);dark(c,.12);const st=l*TAU*.95,X=1010+sin(st*.5)*22,Y=500-abs(sin(st*.5))*30;
 at(c,X,Y,sin(st*.5)*.02,z,()=>rayFront(c,{t:l,p:NIGHT,p2:LAMP,side:-1,lit,rim:.9,rimCol:'#FFC476',arm:'phone',on:.16,look:-.35,ly:.05,open:1,talk:say('s40',l,d),nod:.15*sin(st),shake:.05*sin(l*2)}));
 breath(c,l,X-60*z,Y-90*z,.26,1.5);vig(c,.66,960,380)});
// s46 the corner of the building: he stands, one lamp from the right, he shakes his head
shot('s46',(c,l,d)=>{const k=mv(l,d),z=lerp(1.2,1.28,k),bg=blurred('s46',12,()=>cvs(1920,804,g=>{const q=g.createLinearGradient(0,0,0,804);q.addColorStop(0,'#0C1430');q.addColorStop(1,'#1C2A50');g.fillStyle=q;g.fillRect(0,0,1920,804);const r=rng(9);for(let i=0;i<9;i++){const x=i*230-60,h=260+r()*330;g.fillStyle=i%2?'#131D3C':'#0F1732';g.fillRect(x,804-h-90,210,h+90);for(let a=0;a<4;a++)for(let b=0;b<9;b++)if(r()<.24){g.fillStyle=r()<.8?'#E8A84A':'#8FB4E0';g.fillRect(x+22+a*46,804-h-60+b*52,26,30)}}g.fillStyle='#0A1024';g.fillRect(0,700,1920,104)}));bgd(c,bg,l,d,{z:1.08,z1:1.14,dx:-20});soft(c,1640,90,620,'255,186,96',.62);soft(c,1640,90,120,'255,230,180',.9);dark(c,.08);
 const no=said('s46','did')+.35,sh=l>no?sin((l-no)*5.2)*exp(-(l-no)*.5):0;at(c,780,lerp(566,600,k),0,z,()=>rayFront(c,{t:l,p:NIGHT,p2:LAMP,side:1,rim:.9,rimSide:1,rimCol:'#FFC476',arm:'phone',on:.16,look:.1-.5*sh,ly:.25,talk:say('s46',l,d),shake:sh,nod:.25}));breath(c,l,720,560,.24,1.5);vig(c,.64,860,380)});
// s4 a solid man, warm light from one side, the phone at his ear
shot('s4',(c,l,d)=>{const bg=blurred('s26',12,()=>{const S=door(0);return N.render(S.s,N.cam(24,.2,1.62,1.75,.42,1.6,-.6),GR)}),k=mv(l,d),z=lerp(.78,1.02,k),X=lerp(1090,1060,k),Y=lerp(372,474,k);bgd(c,bg,l,d,{z:1.1,z1:1.18});
 at(c,X,Y,0,z,()=>rayFront(c,{t:l*.8,p:NIGHT,p2:LAMP,side:-1,rim:.7,arm:'phone',on:.4,look:-.1,ly:.1,talk:0}));
 // the steel frame of the door in front of him: he stands outside
 for(const x of[470,1690]){c.fillStyle='#1B2236';c.fillRect(x-34,0,68,804);c.fillStyle='#5C6884';c.fillRect(x-34,0,12,804);c.fillStyle='#0E1322';c.fillRect(x+20,0,14,804)}streaks(c,1500,.1);breath(c,l,X-60*z,Y-60*z,.16,1.3);vig(c,.64,1040,400)});

// ————— s44 the list on his phone —————
shot('s44',(c,l,d)=>{const bg=blurred('s44',18,()=>{const S=door(0);return N.render(S.s,N.cam(30,-1.2,1.5,.4,-2.2,1.2,-3),GR)}),tn=said('s44','tonight')-.1,e=ss(P(l,tn,tn+.4)),k=mv(l,d);bgd(c,bg,l,d,{z:1.1,z1:1.16});dark(c,.35);const S=GK.skF(LAMP,GK.RD),q=GK.ruC(LAMP);
 at(c,lerp(1000,990,k)+sin(l*1.3)*4,lerp(392,372,ss(P(l,.6,tn+.4)))+sin(l*1.7)*4,.035,lerp(.82,.86,k),()=>{
  // arm, palm behind the phone
  GK.slv(c,[1100,1050],[760,820],[330,400],[170,150,112],q,{lx:-1});GK.cuffP(c,330,400,atan2(-420,-430),110,q);sm(c,[[120,60],[300,120],[390,260],[360,420],[240,470],[60,400]],S.sh);
  c.fillStyle='#0B0C14';c.beginPath();c.roundRect(-286,-432,572,1000,46);c.fill();c.fillStyle='#3A4056';c.beginPath();c.roundRect(-286,-432,10,1000,5);c.fill();c.save();c.beginPath();c.roundRect(-262,-404,524,944,26);c.clip();c.fillStyle='#EAF2F8';c.fillRect(-262,-404,524,944);c.fillStyle='#24506E';c.fillRect(-262,-404,524,104);c.fillStyle='#fff';c.font='62px "League Gothic"';c.letterSpacing='3px';c.textAlign='left';c.textBaseline='middle';c.fillText('CALLS FROM NORA',-232,-350);
  [['MON','9:02 PM'],['TUE','9:10 PM'],['WED','8:57 PM']].forEach(([a,b],i)=>{const y=-240+i*112;c.fillStyle=i%2?'#EAF2F8':'#DCE8F1';c.fillRect(-262,y-56,524,112);c.fillStyle='#2F9A5E';c.beginPath();c.arc(-206,y,22,0,TAU);c.fill();c.strokeStyle='#fff';c.lineWidth=6;c.beginPath();c.moveTo(-196,y-10);c.lineTo(-214,y+8);c.moveTo(-214,y-5);c.lineTo(-214,y+8);c.lineTo(-201,y+8);c.stroke();c.fillStyle='#1C2434';c.font='68px "League Gothic"';c.fillText('NORA',-164,y+3);c.textAlign='right';c.fillStyle='#4A5C74';c.fillText(b,236,y+3);c.textAlign='left'});
  const y=112;c.fillStyle=`rgba(${round(lerp(220,255,e))},${round(lerp(232,214,e))},${round(lerp(241,204,e))},1)`;c.fillRect(-262,y-64,524,128);c.fillStyle=e>.5?'#B02A22':'#1C2434';c.font='72px "League Gothic"';c.fillText('TONIGHT',-236,y+3);c.strokeStyle=e>.5?'#B02A22':'#8A98AC';c.lineWidth=7;c.setLineDash([22,16]);c.beginPath();c.moveTo(20,y+22);c.lineTo(236,y+22);c.stroke();c.setLineDash([]);c.restore();
  if(e>0){c.strokeStyle=`rgba(224,60,48,${e*(.7+.3*sin(l*7))})`;c.lineWidth=9;c.strokeRect(-256,y-60,512,120)}
  // fingertips round the left edge, the thumb under the empty line
  for(let i=0;i<4;i++){const y=226+i*78,q=[[-292,y-30],[-262,y-34],[-226,y-26],[-212,y+2],[-226,y+28],[-262,y+34],[-292,y+32]];sm(c,q,S.sk);clipP(c,q,()=>{pg(c,[[-300,y+8],[-200,y+12],[-200,y+50],[-300,y+50]],S.sh);sm(c,el(-232,y-6,16,15),S.lt)},1);br(c,[[-292,y+32],[-250,y+35],[-216,y+18]],5,S.dp)}const tx=lerp(150,96,e),ty=lerp(330,214,e);fing(c,[[400,420],[290,lerp(400,340,e)],[tx,ty]],122,92,S,{nail:1,crease:[.56]})});
 soft(c,980,300,620,'190,226,255',.14);vig(c,.66,980,400)});

// ————— s53 the key to the basement —————
const brassKey=(c,K)=>{pg(c,[[-6,-9],[118,-9],[118,9],[-6,9]],K[0]);pg(c,[[-6,3],[118,3],[118,9],[-6,9]],K[2]);for(const[x,h]of[[8,20],[24,14],[40,24]])pg(c,[[x,6],[x+11,6],[x+11,6+h],[x,6+h]],K[0]);sm(c,el(150,0,46,40,16),K[0]);sm(c,el(150,0,18,15,12),'#141A30');br(c,[[112,-26],[140,-36],[176,-26]],6,K[1])};
const pinch=(c,S)=>{for(const[a,z]of[[60,0],[104,34]])fing(c,[[330,90+z],[200,60+a*.6],[130,80+a*.5]],70,54,S,{crease:[.5]});const M=[[190,-60],[300,-80],[420,20],[450,140],[400,240],[280,220],[180,130],[150,30]];sm(c,M,S.sk);clipP(c,M,()=>{sm(c,[[140,90],[280,110],[460,120],[460,260],[140,260]],S.sh);sm(c,[[200,-54],[296,-70],[390,14],[320,6],[230,-20]],S.lt)},1);fing(c,[[230,60],[130,40],[10,8]],72,50,S,{nail:1,crease:[.55]});fing(c,[[250,-40],[140,-92],[8,-22]],70,50,S,{nail:1,crease:[.4,.7]})};
shot('s53',(c,l,d)=>{const k=mv(l,d),kw=said('s53','key'),tn=kw+.25,tw=ss(P(l,tn,tn+.4)),op=ss(P(l,said('s53','basement')-.35,d+.2)),z=lerp(1,1.07,k);c.save();c.translate(960,402);c.scale(z,z);c.translate(-960-20*k,-402);
 c.save();c.filter='blur(1.5px)';c.drawImage(wall(),700,-80);c.restore();dark(c,.3);
 // doorway, then the slab that swings away from us
 const x0=170,x1=770;c.fillStyle='#0E1424';c.fillRect(x0-50,-40,x1-x0+100,900);c.fillStyle='#53617E';c.fillRect(x0-50,-40,18,900);c.fillStyle='#2E3A54';c.fillRect(x1+16,-40,34,900);c.fillStyle='#03040A';c.fillRect(x0,-10,x1-x0,900);
 const xe=lerp(x1,x0+330,op),dy=op*56,D=[[x0,-40],[xe,-40+dy],[xe,900-dy],[x0,900]];pg(c,D,'#6B7788');clipP(c,D,()=>{const w=xe-x0;pg(c,[[x0,-40],[x0+w*.42,-40],[x0+w*.2,900],[x0,900]],'#566274');c.fillStyle='#8A97A8';c.fillRect(xe-12,-40,12,960);for(const y of[330,640]){c.fillStyle='#4C5768';c.fillRect(x0,y,w,18);c.fillStyle='#8592A4';c.fillRect(x0,y,w,5)}for(let i=0;i<5;i++){c.fillStyle='#3A4456';c.beginPath();c.arc(x0+20,60+i*160,8,0,TAU);c.arc(xe-30,60+i*160,8,0,TAU);c.fill()}
  c.save();c.translate(x0+w*.48,150);c.scale(w/(x1-x0),1);c.fillStyle='#10131E';c.fillRect(-214,-66,428,132);c.fillStyle='#F0C050';c.fillRect(-206,-58,412,116);c.fillStyle='#17141C';c.font='104px "League Gothic"';c.letterSpacing='8px';c.textAlign='center';c.textBaseline='middle';c.fillText('BASEMENT',4,6);c.restore();pg(c,[[xe-60,-60],[xe,-60],[xe,900],[xe-20,900]],`rgba(255,196,110,${.22*(1-op)})`)});
 // lock plate, key
 const lx=xe-64,ly=486,X=1290,Y=430;pg(c,[[lx-40,ly-70],[lx+40,ly-70],[lx+40,ly+80],[lx-40,ly+80]],'#3A4456');pg(c,[[lx-36,ly-66],[lx+36,ly-66],[lx+36,ly+70],[lx-36,ly+70]],'#A7B3C2');sm(c,el(lx,ly,22,22,14),'#D9A244');sm(c,el(lx,ly,9,13,10),'#1A1420');
 const inn=ss(P(l,.25,.9)),rx=X-op*150,kx=lx+8+(1-inn)*70,ky=ly-(1-inn)*12;
 // Ray: phone held between ear and shoulder, eyes on the lock
 at(c,rx,Y,0,1.02,()=>{rayFront(c,{t:l,p:NIGHT,p2:LAMP,side:-1,rim:.85,arm:'noL',look:-.7,ly:.55,tilt:.14,nod:.6,talk:say('s53',l,d)});at(c,146,-60,.42,1.25,()=>GK.cell(c,NIGHT,0,0))});
 at(c,kx,ky,tw*.12,[.8,.8*(1-abs(sin(tw*PI))*.35)],()=>brassKey(c,['#E8B04C','#FFE6A0','#9A6428']));GK.rimmed(c,{rim:.8,rimCol:'#FFC476',rimSide:-1,rimW:7},c=>{const q=GK.ruC(LAMP),S=GK.skF(LAMP,GK.RD),hr=.1+tw*.16,hx=kx+116,hy=ky+2,W=[hx+.56*(430*cos(hr)-120*sin(hr)),hy+.56*(430*sin(hr)+120*cos(hr))],E=[rx-330,Y+470];GK.slv(c,[rx-346,Y+214],[lerp(E[0],W[0]+120,.4),E[1]],W,[104,82,60],q,{lx:-1});at(c,hx,hy,hr,.56,()=>pinch(c,S));const E2=[lerp(E[0],W[0]+120,.4),E[1]];GK.cuffP(c,W[0],W[1],atan2(W[1]-E2[1],W[0]-E2[0]),60,q)});
 breath(c,l,rx-60,Y-90,.2,1.3);c.restore();soft(c,820,-40,700,'255,186,96',.3);vig(c,.62,960,400)});
// ————— s108 up the stairs —————
const stairWall=()=>once('v2b_stw',()=>cvs(1600,1000,g=>{const r=rng(9);g.fillStyle='#41597F';g.fillRect(0,0,1600,1000);for(let y=0;y<10;y++)for(let x=-1;x<9;x++){g.fillStyle=['#46608A','#4C6892','#3E5679','#526F9A'][floor(r()*4)];g.fillRect(x*200+(y%2)*100+4,y*100+4,192,92)}}));
shot('s108',(c,l,d)=>{const k=mv(l,d),v=l*600,z=lerp(.41,.44,k),X=lerp(800,1010,k),Y=lerp(790,784,k),w=stairWall(),sl=.6;c.save();c.filter='blur(1.5px)';for(let i=-1;i<3;i++)for(let j=-1;j<2;j++)c.drawImage(w,i*1600-(v%1600),j*1000+(v*sl%1000));c.restore();
 // everything on the slope moves down and to the left
 const at0=(x,y)=>{const px=x-v;return[px,Y-sl*(px-X)+y]},L=(x0,x1,y0,y1,f)=>pg(c,[[x0,Y-sl*(x0-X)+y0],[x1,Y-sl*(x1-X)+y0],[x1,Y-sl*(x1-X)+y1],[x0,Y-sl*(x0-X)+y1]],f);L(-20,1940,-520,-496,'#C9A23C');L(-20,1940,-500,-492,'#6E5520');for(let i=0;i<14;i++){const p=at0(i*420+200,-496);if(p[0]>-60&&p[0]<1980){c.fillStyle='#8A6C28';c.fillRect(p[0],p[1],12,30)}}
 // floor sign and a cold tube light pass
 for(let i=0;i<4;i++){const p=at0(900+i*1500,-760);if(p[0]>-400&&p[0]<2200){soft(c,p[0]+100,p[1]+20,620,'190,226,255',.42);c.fillStyle='#EAF6FF';c.fillRect(p[0],p[1],230,20);c.fillStyle='#1A2338';c.fillRect(p[0]-10,p[1]-12,250,12)}}
 const near=max(...[0,1,2,3].map(i=>{const p=at0(900+i*1500,-760);return exp(-(((p[0]+100-X)/520)**2))}));dark(c,.34*(1-near));
 // the steps he runs on
 {const sw=150,off=v%sw;for(let i=-2;i<16;i++){const x=i*sw-off,y=Y-sl*(x-X)-8;pg(c,[[x,y],[x+sw,y],[x+sw,y+900],[x,y+900]],i%2?'#1A2744':'#182440');c.fillStyle='#7F9CCB';c.fillRect(x,y,sw,9);c.fillStyle='#0E1730';c.fillRect(x,y+9,9,sw*sl)}}
 at(c,X,Y,-.05,z,()=>rayRun(c,{t:l,p:NIGHT,dir:1,speed:.95,rim:.75+.25*near,rimCol:'#CFE6FF',rimSide:1}));
 // shadows of the rail run over him, then the rail and the side of the stairs in front
 c.save();c.globalCompositeOperation='multiply';c.fillStyle='rgba(20,28,70,.42)';for(let i=0;i<16;i++){const x=((i*190-v*1.3)%2400+2400)%2400-200;pg(c,[[x,0],[x+46,0],[x+150,804],[x+104,804]],'rgba(24,32,80,.22)')}c.restore();
 vig(c,.62,X,380)});

// ————— s111 two phones —————
const emptyRoom=()=>once('v2b_room',()=>cvs(1920,804,g=>{g.filter='blur(5px)';g.fillStyle='#141D3A';g.fillRect(0,0,1920,804);const wx=(x,w)=>{g.fillStyle='#0A1024';g.fillRect(x-20,30,w+40,500);const q=g.createLinearGradient(0,40,0,520);q.addColorStop(0,'#16264C');q.addColorStop(1,'#3A5C92');g.fillStyle=q;g.fillRect(x,50,w,460);for(let i=0;i<16;i++){g.fillStyle=i%3?'#1B2C52':'#E8B25A';g.fillRect(x+16+hsh(i,x)*(w-50),210+hsh(i,x+3)*270,20,15)}g.fillStyle='rgba(8,12,30,.8)';for(let i=0;i<15;i++)g.fillRect(x,50+i*17,w,9);g.fillRect(x+w/2-6,50,12,460);g.fillStyle='#44577F';g.fillRect(x-30,520,w+60,22)};wx(120,430);wx(1400,430);
 g.fillStyle='#0D142A';g.fillRect(690,120,520,520);for(let j=0;j<4;j++){g.fillStyle='#2A3A60';g.fillRect(680,150+j*130,540,12)}g.fillStyle='#4A3A38';g.fillRect(740,208,150,72);g.fillStyle='#32466E';g.fillRect(1010,468,130,72);g.fillStyle='#0B1022';g.fillRect(0,640,1920,170);g.fillStyle='#2A3B63';g.fillRect(0,640,1920,9);g.fillStyle='#1C2848';pg(g,[[40,804],[70,600],[300,590],[330,804]],'#24345C')}));
shot('s111',(c,l,d)=>{const k=mv(l,d),z=lerp(.98,1.08,k),hr=said('s111','hear'),e8=said('s111','eight');c.drawImage(emptyRoom(),-30-30*k,-14,1990,834);c.save();c.globalAlpha=.16;for(let i=0;i<5;i++)pg(c,[[1330-i*4,120+i*74],[620+i*10,330+i*84],[640+i*10,366+i*84],[1330-i*4,150+i*74]],'#8FB4F0');c.restore();
 at(c,1000,lerp(392,384,k),0,z*.9,()=>rayPhones(c,{t:l,p:NIGHT,p2:LAMP,side:-1,rim:.8,gap:.35*(1-ss(P(l,hr-.6,hr))),talk:say('s111',l,d),look:lerp(-.1,.15,ss(P(l,.5,2))),ly:.12,nod:.3*pulse(l,e8-.1,.5)}));vig(c,.62,1000,380)});

// ————— the boss —————
const LAMPSIDE=(c,x,y,r,a=.24)=>soft(c,x,y,r,'255,170,80',a);
// s119 the elevator opens
shot('s119',(c,l,d)=>{const S=hall({clock:[5,57,20],chair:null}),op=ss(P(l,.05,1.5)),st=P(l,1.9,3.5),n=2,ph=n*PI*st,z=lerp(-4.62,-3.4,st-.6*sin(TAU*n*st)/(TAU*n)),k=mv(l,d),cam=mix6([36,1.75,1.35,-.55,2.6,1.3,-4.2],[29,1.95,1.25,-.75,2.64,1.22,-4.2],k);S.lift(op);S.arrow(1);S.lamp(.8);
 if(op>.02)put(S,cam,'shape',[2.65,0,z],g=>bossShape(g,{t:l,p:NIGHT,walk:sin(PI*st)**.4||0,ph,rim:.95,rimCol:'#DFF4FF',rimSide:-1,k:0}),{w:1.1,h:2.05,px:900});show(c,S,cam);
 const f=pj(cam,2.65,0,z),a=pj(cam,2.2,0,z+1.7),b=pj(cam,2.85,0,z+1.7),h=(pj(cam,2.65,1,z)[1]-f[1])*-1;c.save();c.globalAlpha=.6*op;c.filter='blur(3px)';pg(c,[[f[0]-h*.13,f[1]],[f[0]+h*.13,f[1]],b,a],'#04060F');c.restore();const q=pj(cam,2.65,1.4,-4.3);soft(c,q[0],q[1],700,'190,226,255',.1*op);dust(c,l,26,'#D8ECFF',[q[0]-300,100,600,640]);vig(c,.6,q[0],400)});
const liftBg=()=>blurred('lift',14,()=>{const S=hall({clock:[5,57,40],chair:null});S.lift(1);return N.render(S.s,N.cam(34,1.2,1.5,-.9,2.3,1.5,-4.2),GR)});
// s120 the radio goes up to his mouth, no eyes yet
shot('s120',(c,l,d)=>{const a=said('s120','lifts')-.25,u=ss(P(l,a,a+1)),k=mv(l,d),z=lerp(1.75,1.95,k),X=lerp(1010,1050,k),Y=lerp(130,445,ss(P(l,a-.1,a+1.1)));bgd(c,liftBg(),l,d,{z:1.15,z1:1.2,dx:-20});dark(c,.2);
 at(c,X,Y,0,z,()=>bossFront(c,{t:l,p:NIGHT,p2:LAMP,side:-1,rim:.8,rimCol:'#D6EEFF',rimSide:1,arm:'radio',lift:u,led:.3+.7*ss(P(l,a+.9,a+1.05)),smile:0,look:-.3}));
 // the dark still hides everything above the mouth
 const g=c.createLinearGradient(0,0,0,300);g.addColorStop(0,'rgba(4,5,14,.92)');g.addColorStop(1,'rgba(4,5,14,0)');c.fillStyle=g;c.fillRect(0,0,1920,300);vig(c,.62,1000,460)});
// s121 his face
shot('s121',(c,l,d)=>{const k=mv(l,d),z=lerp(1.12,1.36,k);bgd(c,liftBg(),l,d,{z:1.06,z1:1.16});dark(c,.16);const on=say('s121',l,d);at(c,1040,lerp(585,630,k),0,z,()=>bossFront(c,{t:l,p:NIGHT,p2:LAMP,side:-1,rim:.7,rimCol:'#D6EEFF',rimSide:1,arm:'radio',led:.75+.25*sin(l*20),smile:.3,talk:.75*on,look:.12,ly:.05}));LAMPSIDE(c,200,300,700,.2);vig(c,.62,1000,360)});
// the camera looks from your side of the desk to the street: the lamp stands on the left
const BZ=-.36;
// s123 across the desk
shot('s123',(c,l,d)=>{const S=hall({clock:[5,58,0],chair:null}),k=mv(l,d),cam=mix6([30,-.16,1.5,-3.1,.12,1.27,0],[27,-.13,1.49,-3.05,.12,1.29,0],k);put(S,cam,'boss',[.3,0,BZ],g=>at(g,0,0,0,[-1,1],()=>bossFull(g,{t:l,p:NIGHT,p2:LAMP,side:1,rim:.8,rimSide:1,smile:.5,talk:.75*say('s123',l,d),look:-.1,ly:.25,tilt:-.05*ss(P(l,.2,1.2))})),{w:1.3,h:2.05,px:900});show(c,S,cam);const q=pj(cam,1,1.2,-1.14);LAMPSIDE(c,q[0],q[1],480);at(c,1560+16*k,690,0,1.62,()=>guardBack(c,{t:l,p:NIGHT,arm:'desk',turn:-.35,rim:.9,rimSide:-1}));vig(c,.5,900,380)});
// s124 you, from the end of the desk, his dark shoulder in front
shot('s124',(c,l,d)=>{const S=hall({clock:[5,58,10]}),k=mv(l,d),cam=mix6([36,2.35,1.62,-1.75,-.1,1.0,-1.72],[33,2.3,1.58,-1.8,-.1,1.02,-1.76],k);S.chair(.0,-2.18,.35);put(S,cam,'you',[.05,0,-2.12],g=>guardSit(g,{t:l*.6,arm:'desk',turn:-.95,rim:1,rimSide:-1,shrug:.15}),{w:1.5,h:1.9,px:800});show(c,S,cam);const q=pj(cam,1,1.2,-1.14);LAMPSIDE(c,q[0],q[1],480,.2);
 at(c,250-24*k,860,0,1.02,()=>{c.translate(0,900);const p=(g)=>bossBack(g,{t:l,p:NIGHT,turn:.6,rim:.9,rimSide:1});p(c)});vig(c,.5,1150,400)});
const front=()=>blurred('front',13,()=>{const S=hall({clock:[5,58,0],chair:null});return N.render(S.s,N.cam(34,-.1,1.5,-1.4,.1,1.5,4),GR)});
// s125 his face, polite. then the politeness goes
shot('s125',(c,l,d)=>{const g=said('s125','testify'),u=ss(P(l,g,g+.9)),k=mv(l,d),z=lerp(1.75,2.2,k);bgd(c,front(),l,d,{z:1.14,z1:1.26});at(c,930,lerp(760,850,k),0,[-z,z],()=>bossFront(c,{t:l,p:NIGHT,p2:LAMP,side:1,rim:.7,rimSide:1,smile:lerp(.32,0,u),brow:lerp(.75,-.55,u),talk:.75*say('s125',l,d),look:lerp(-.35,-.05,u),ly:lerp(.35,0,u),nod:lerp(.5,0,u),open:lerp(1,.86,u)}));LAMPSIDE(c,120,200,820,.24);mul(c,'#A8B4FF',.35*u);vig(c,lerp(.55,.78,u),930,400)});
// s126 his open hand over the log book
shot('s126',(c,l,d)=>{const S=hall({clock:[5,58,20],chair:null}),g=said('s126','give')-.35,u=ss(P(l,g,g+.6)),k=mv(l,d),cam=mix6([33,.0,1.6,-2.5,.08,1.27,-.4],[27,-.02,1.58,-2.45,.04,1.27,-.4],k);S.receiver(1);put(S,cam,'boss',[.22,-.04*u,lerp(BZ-.1,BZ-.22,u)],g=>at(g,0,0,0,[-1,1],()=>bossFull(g,{t:l,p:LAMP,side:1,rim:.8,rimSide:1,arm:u>.02?'give':'down',giveK:u,smile:0,brow:-.4,look:0,ly:.3,talk:.75*say('s126',l,d)})),{w:1.4,h:2.05,px:950});show(c,S,cam);const q=pj(cam,1,1.2,-1.14);LAMPSIDE(c,q[0],q[1],480);vig(c,.55,960,380)});
// s127 from behind you, low: he stands over you, the hand is still open
shot('s127',(c,l,d)=>{const S=hall({clock:[5,58,30],chair:null}),k=mv(l,d),cam=mix6([38,-.62,1.0,-3.15,.12,1.24,-.6],[36,-.58,.98,-3.1,.12,1.26,-.6],k);S.chair(-.12,-2.2,0);put(S,cam,'boss',[.42,0,BZ-.2],g=>at(g,0,0,0,[-1,1],()=>bossFull(g,{t:l,p:LAMP,side:1,rim:.8,rimSide:1,arm:'give',giveK:lerp(1,.9,ss(P(l,1.2,d))),smile:0,brow:-.5,look:-.25,ly:.7})),{w:1.4,h:2.05,px:900});put(S,cam,'you',[-.2,0,-2.05],g=>guardSit(g,{t:l,p:NIGHT,arm:'desk',turn:.3,rim:1,rimSide:-1}),{w:1.5,h:1.9,px:900});show(c,S,cam);const q=pj(cam,1,1.2,-1.14);LAMPSIDE(c,q[0],q[1],480);vig(c,.5,960,380)});
// s128 along the desk: his finger on the book, the receiver on your side of it
shot('s128',(c,l,d)=>{const S=hall({clock:[5,58,40],chair:null}),k=mv(l,d),h=said('s128','hands'),n=said('s128','name'),tp=[h,n].reduce((a,t)=>max(a,sin(PI*P(l,t-.28,t))),0),cam=mix6([40,.95,1.3,-1.42,-.35,1.08,-1.1],[35,.9,1.27,-1.42,-.35,1.07,-1.12],k);S.receiver(1);
 put(S,cam,'boss',[-.3,-.1,-.86],g=>at(g,0,0,0,[-1,1],()=>bossFull(g,{t:l,p:LAMP,side:1,rim:.8,rimSide:-1,arm:'tap',tapK:tp,smile:.25,brow:-.2,look:0,ly:lerp(.7,.1,ss(P(l,n-.4,n))),talk:.75*say('s128',l,d)})),{w:1.5,h:2.05,px:1000});show(c,S,cam);const r=pj(cam,-.24,.88,-1.22);soft(c,r[0],r[1],190,'255,70,50',.28+.1*sin(l*5));LAMPSIDE(c,300,60,900,.2);vig(c,.5,960,430)});
// s129 he leans over the desk
const deskTop=(c,o={})=>{const n=o.n;pg(c,[[-1500,o.y||760],[1500,o.y||760],[1900,1500],[-1900,1500]],n?'#3A2230':'#7A3F22');pg(c,[[-1500,o.y||760],[1500,o.y||760],[1510,(o.y||760)+12],[-1510,(o.y||760)+12]],n?'#6A4650':'#D08A4A');for(let i=0;i<9;i++)br(c,[[-1500,800+i*46],[-300,806+i*50],[1500,796+i*48]],5,n?'#2A1826':'#5C2C1A',{flat:1})};
shot('s129',(c,l,d)=>{const k=mv(l,d),z=lerp(.92,1.16,k),pr=said('s129','prison');bgd(c,front(),l,d,{z:1.1,z1:1.2,dx:-16});at(c,960,lerp(330,322,k),0,[-z,z],()=>bossFront(c,{t:l,p:NIGHT,p2:LAMP,side:1,rim:.75,rimSide:1,arm:'lean',smile:lerp(.25,.5,ss(P(l,pr-.3,pr+.4))),brow:-.15,talk:.7*say('s129',l,d),look:-.1,ly:.1,tilt:.04,nod:.5,desk:c=>deskTop(c)}));LAMPSIDE(c,140,300,760,.26);vig(c,.6,960,360)});
// s131 he understands
shot('s131',(c,l,d)=>{const u=ss(P(l,.05,.45)),k=mv(l,d),z=lerp(1.75,2.05,k);bgd(c,front(),l,d,{z:1.3,z1:1.44});at(c,1010,lerp(800,850,k),-.03,[-z,z],()=>bossFront(c,{t:l,p:NIGHT,p2:LAMP,side:1,rim:.7,rimSide:1,smile:0,shock:lerp(.15,.95,u),brow:lerp(-.3,.5,u),look:lerp(.5,-.1,u),ly:lerp(1,.05,u),nod:lerp(.8,-.2,u),talk:.5*say('s131',l,d)}));soft(c,1500,860,760,'255,60,44',.2);LAMPSIDE(c,100,200,760,.2);vig(c,.7,1000,380)});
// s132 you lean back
shot('s132',(c,l,d)=>{const S=hall({clock:[5,58,58]}),k=mv(l,d),a=said('s132','broke')-.2,u=ss(P(l,.1,1)),cam=mix6([33,1.75,1.5,-3.35,-.2,1.05,-1.35],[29,1.7,1.47,-3.3,-.16,1.07,-1.4],k);S.chair(.03,-2.2,.45);
 put(S,cam,'boss',[-.1,0,BZ],g=>at(g,0,0,0,[-1,1],()=>bossFull(g,{t:l,p:NIGHT,p2:LAMP,side:1,rim:.9,rimSide:1,arm:'down',shock:.8,brow:.3,look:0,ly:.4})),{w:1.3,h:2.05,px:760});put(S,cam,'you',[.05,0,-2.12],g=>guardSit(g,{t:l*.7,arm:u<.5?'desk':'down',turn:-.55,rim:1,rimSide:-1,lean:lerp(0,.07,u)}),{w:1.5,h:1.9,px:800});show(c,S,cam);const q=pj(cam,1,1.2,-1.14);LAMPSIDE(c,q[0],q[1],480,.2);vig(c,.5,960,400)});
// s134 he runs to the door
shot('s134',(c,l,d)=>{const S=hall({clock:[5,59,10],chair:null}),L=said('s134','locked')-.4,r=P(l,0,1.25),z=lerp(1.0,4.55,r-.0*r),pl=ss(P(l,1.2,1.45)),k=mv(l,d),jr=l>1.4?max(0,sin((l-1.4)*8.5)):0,cam=mix6([40,-.55,1.25,-.4,0,1.2,5],[25,-.3,1.35,.2,0,1.25,5],k);S.handle(.5*jr);
 put(S,cam,'boss',[.0,0,z],g=>bossBack(g,{t:l,p:NIGHT,rim:1,rimSide:-1,walk:l<1.25?1.25:0,ph:l*13,arm:l<1.25?'down':'pull',pull:pl*(.55+.45*jr)}),{w:1.4,h:2.1,px:760,cast:true});show(c,S,cam,{},jr*3,0);const q=pj(cam,-.92,2.7,7.4);soft(c,q[0],q[1],330,'255,186,92',.2);vig(c,.55,960,400)});
// s136 blue light
shot('s136',(c,l,d)=>{const S=hall({clock:[5,59,50],chair:null}),k=mv(l,d),cam=mix6([42,.75,.32,.6,-.02,1.25,5],[38,.65,.3,.9,-.02,1.28,5],k);S.lamp(.35);S.police(ss(P(l,0,.35)),l);S.street(.5);put(S,cam,'boss',[0,0,4.6],g=>bossShape(g,{back:1,t:l,p:NIGHT,arm:'pull',pull:lerp(.7,.15,ss(P(l,.4,1.6))),k:.06,rim:.95,rimCol:sin(l*9)>0?'#FF6A58':'#7FA8FF',rimSide:sin(l*9)>0?-1:1}),{w:1.4,h:2.1,px:860,cast:true});show(c,S,cam);
 // his shadow and the bars of the doors run over the floor towards us
 const b=.5+.5*sin(l*9),f=pj(cam,0,0,4.6),sw=lerp(-420,420,ss(b));c.save();c.globalAlpha=.55;c.filter='blur(4px)';pg(c,[[f[0]-46,f[1]],[f[0]+46,f[1]],[f[0]+260+sw,830],[f[0]-260+sw,830]],'#03040C');c.restore();const A=pj(cam,-1.9,1.6,8.6),B=pj(cam,1.9,1.6,8.8);soft(c,A[0],A[1],620,'70,120,255',.5*(1-b));soft(c,B[0],B[1],620,'255,50,44',.4*b);c.save();c.globalCompositeOperation='overlay';c.globalAlpha=.4;c.fillStyle=b>.5?'#B02034':'#2348D8';c.fillRect(0,0,1920,804);c.restore();vig(c,.55,960,400)});
// s138 out into the morning
const shape=(g,f,col,w=1600,h=2200)=>{const o=once('v2b_shp',()=>cvs(1600,2200,()=>{})),q=o.getContext('2d');q.setTransform(1,0,0,1,0,0);q.globalCompositeOperation='source-over';q.globalAlpha=1;q.clearRect(0,0,w,h);q.translate(w/2,h-100);f(q);q.setTransform(1,0,0,1,0,0);q.globalCompositeOperation='source-atop';q.fillStyle=col;q.fillRect(0,0,w,h);g.drawImage(o,-w/2,-(h-100))};
shot('s138',(c,l,d)=>{const S=hall({clock:[6,20,0],chair:null,hook:1,rec:0,sky:1}),k=mv(l,d),x=lerp(1.35,-.75,l/d),cam=mix6([40,.55,1.15,1.35,.1,1.05,6],[37,.35,1.12,1.6,-.05,1.06,6],k);S.street(0);S.glass(1);S.lamp(.2);S.arrow(0);S.neon(0);
 const wx=-1;put(S,cam,'st',[x,0,5.55],g=>at(g,0,0,0,[1,1],()=>stretcherCover(g,{t:l,p:DAY,roll:.8,ray:1,rayX:120,walk:.7,rim:.9,rimCol:'#FFC08A',rimSide:-1,tear:.6})),{w:2.5,h:2.05,px:620,ry:PI});for(const[e,o]of[[-1.42,0],[-1.8,.5]])put(S,cam,'p'+o,[x+e,0,5.5+o*.5],g=>shape(g,q=>guardRun(q,{t:l*.55+o,p:NIGHT,dir:-1,speed:.2,rim:0}),'#141828'),{w:1.5,h:2.05,px:560,ry:PI});show(c,S,cam);const q=pj(cam,0,2.4,9);soft(c,q[0],q[1],1000,'255,176,110',.26);dust(c,l,26,'#FFE2B8',[500,100,1000,560]);vig(c,.5,960,400)});
// s139 so he did it for her
shot('s139',(c,l,d)=>{const S=hall({clock:[6,25,0],chair:null,hook:1,rec:0,sky:1}),k=mv(l,d),cam=mix6([36,.5,1.55,4.75,-.35,1.1,9],[32,.4,1.5,5.0,-.4,1.12,9],k),z=lerp(6.1,7.35,ss(l/d)*.5+.5*l/d),wk=1-.6*ss(P(l,d-1,d));S.street(0);S.glass(1);S.lamp(0);S.police(.25,l*.35);
 const o={t:l,rim:.9,rimCol:'#FFBE86',rimSide:1};put(S,cam,'boss',[-.35,-.05,z],g=>bossBack(g,{...o,p:DAY,cuffed:1,walk:.8*wk,ph:l*5.4,nod:.6}),{w:1.2,h:2.1,px:700});for(const e of[-1,1])put(S,cam,'cop'+e,[-.35+e*.62,-.05,z+.12],g=>shape(g,q=>bossBack(q,{t:l+e,p:NIGHT,walk:.8*wk,ph:l*5.4+(e>0?1.2:.4),rim:0}),'#10152A'),{w:1.2,h:2.1,px:700});show(c,S,cam);const q=pj(cam,-1.5,2.6,12);soft(c,q[0],q[1],1000,'255,170,104',.3);vig(c,.5,960,400)},{});
