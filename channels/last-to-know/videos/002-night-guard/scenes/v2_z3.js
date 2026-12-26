// round 4: the race to the door, always from your side, in the real room
import{shot,said,span,N,T,soft,vig,dust,once,basementDoor,loadingRoom,BUILDING_CAMS as BC,guardBack,guardStand,rayFront,radioBelt,GK}from'/library/stage.js';
const O={con:1.1,sat:1.08},pic=(c,S,cam,o={})=>c.drawImage(N.render(S.s,cam,{...O,...o}),0,0);
const cm=(a,b,k,sh=[0,0])=>{const q=a.map((v,i)=>lerp(v,(b||a)[i],k));q[4]+=sh[0];q[5]+=sh[1];return N.cam(...q)};
const pr=(cam,x,y,z)=>{cam.updateMatrixWorld();const v=new T.Vector3(x,y,z).applyMatrix4(cam.matrixWorldInverse),d=-v.z,f=402/Math.tan(cam.fov*PI/360);return[960+v.x*f/d,402-v.y*f/d,f/d]};
const clear=S=>{for(const k in S.cs||{})S.cs[k].m.visible=false};
const mul=(c,col)=>{c.save();c.globalCompositeOperation='multiply';c.fillStyle=col;c.fillRect(0,0,1920,804);c.restore()};
const bas=(S,l,o={})=>{clear(S);S.lamp(o.lamp??1);S.bulb(l+(o.t0||0),o.w??.35);S.door(o.door??0);S.lock(o.lock??0)};
const load=(S,l,o={})=>{clear(S);S.gate(o.gate??.72);S.key(o.key??1);S.dim(o.dim??1);S.low(o.low??0);S.slit(o.slit??0);S.cart(o.cart??0);S.paper(o.paper??l)};
const shade=(c,a,col='4,5,16')=>{c.fillStyle=`rgba(${col},${a})`;c.fillRect(0,0,1920,804)};
const blurred=(key,b,f)=>once('z3_'+key,()=>{const src=f();return cvs(960,402,g=>{g.drawImage(src,0,0,960,402);const k=cvs(960,402,()=>{});const q=k.getContext('2d');q.drawImage(g.canvas,0,0);g.filter=`blur(${b/2}px)`;g.drawImage(k,-14,-6,988,414)})});
const bgd=(c,k,l,{z=1.05,dx=14,dy=5,z1=z}={},d=5)=>{const u=l/d-.5,s=lerp(z,z1,l/d);c.drawImage(k,960-960*s+dx*u*2,402-402*s+dy*u*2,1920*s,804*s)};
const mv=(l,d)=>{const k=clamp(l/d);return .5*k+.5*ss(k)};
const say=(id,l,d,who)=>{const q=span(id);let v=0;if(!q||abs(q.t1-q.t0-d)>.03)return l>.3&&l<d-.35?.25+.45*abs(sin(l*9.3)*cos(l*3.1)):0;for(const s of q.subs||[])if(!who||s.who==who)for(const w of s.w){const a=w.s-q.t0,b=w.e-q.t0;if(l>a-.03&&l<b)v=max(v,(.22+.5*abs(sin((l-a)*11+.5)))*ss(P(l,a-.03,a+.06))*(1-ss(P(l,b-.09,b))))}return v};
const puff=(c,x,y,u,s=1,col='200,170,130')=>{if(u<=0||u>=1)return;for(let i=0;i<7;i++){const a=PI+hsh(i,3)*PI,r=(60+hsh(i)*160)*outc(u)*s;soft(c,x+cos(a)*r,y+sin(a)*r*.6,(50+80*u)*s,col,.34*(1-u))}};
const grit=(c,x,y,u,n=16,w=500,h=700,col='#D8C4A0')=>{if(u<=0||u>=1)return;for(let i=0;i<n;i++){const X=x+(hsh(i,4)-.5)*w*(1+u*.5),Y=y+hsh(i,7)*60+u*u*h*(.6+.8*hsh(i,9));at(c,X,Y,u*8+i,1-u*.5,()=>pg(c,[[-8,-4],[7,-6],[9,5],[-5,6]],i%2?col:'#8E7660'))}};

const breath=(c,l,x,y,a=.3,s=1,dx=-1)=>{for(let i=0;i<5;i++){const u=(l*.42+i*.2)%1;soft(c,x+dx*(30+u*60)*s+sin(i*2+l)*16*s,y-u*170*s,(40+u*130)*s,'196,214,240',a*sin(PI*u))}};
const HX=-.5,HZ=-2;
// the gap between the leaf and the frame on the picture. E: a point on the free edge
const gap=(cam,v)=>{const an=1.75*v,E=(y,o=0)=>pr(cam,HX+cos(an)+sin(an)*o,y,HZ+sin(an)-cos(an)*o),J=y=>pr(cam,.5,y,HZ-.02),G=[E(.02,-.035),E(2.05,-.035),J(2.05),J(.02)].map(q=>[q[0],q[1]]);return{an,E,J,G,x:(G[0][0]+G[3][0])/2,w:G[3][0]-G[0][0]}};
const flare=(c,x,y,r,a=1)=>{c.save();c.globalCompositeOperation='screen';soft(c,x,y,r*7,'150,190,255',.2*a);soft(c,x,y,r*3,'214,232,255',.6*a);soft(c,x,y,r*1.2,'255,255,255',a);c.fillStyle='#FFFFFF';c.globalAlpha=a;c.beginPath();c.arc(x,y,r*.5,0,TAU);c.fill();c.globalAlpha=.4*a;for(const[A,L]of[[.05,8],[PI/2+.05,5],[.8,3.4],[-.75,3.4]])at(c,x,y,A,1,()=>{pg(c,[[-r*L,0],[0,-r*.1],[r*L,0],[0,r*.1]],'#CFE2FF')});c.restore()};
// the man in the dark behind the gap: k 0 far, 1 right behind the door. his lamp bobs
const manIn=(c,cam,q,l,k,{lamp=1,z0=-5,z1=-2.5}={})=>{const z=lerp(z0,z1,k),n=l*1.7*TAU,bo=abs(sin(n/2))*.05,gx=(HX+cos(q.an)+.47)/2+.02,cz=(z-cam.position.z)/(HZ+.12-cam.position.z),a=pr(cam,cam.position.x+(gx-cam.position.x)*cz,0,z),m=a[2]/1000,X=a[0]+sin(n/2)*18*m,Y=a[1]-bo*a[2],lx=X-150*m+sin(n/2)*40*m,ly=Y-1120*m+cos(n)*36*m;pg(c,q.G,'#050812');clipP(c,q.G,()=>{soft(c,X,Y-1100*m,900*m+120,'84,120,196',.62);
 at(c,X,Y,sin(n/2)*.02,m,()=>{sm(c,[[-110,-1610],[-96,-1740],[0,-1790],[96,-1740],[110,-1610],[70,-1500],[210,-1440],[310,-1330],[330,-900],[316,-400],[306,60],[290,140],[-290,140],[-306,60],[-316,-400],[-330,-900],[-310,-1330],[-210,-1440],[-70,-1500]],'#03040B');br(c,[[-106,-1610],[-94,-1738],[0,-1788],[94,-1738],[108,-1610]],14,'#8FB2F0');br(c,[[-326,-900],[-306,-1330],[-206,-1440],[-72,-1500]],14,'#8FB2F0');br(c,[[326,-900],[306,-1330],[206,-1440],[72,-1500]],14,'#8FB2F0')});if(lamp>0)flare(c,lx,ly,lerp(12,34,k),lamp)},1);return[lx,ly]};
// his light through the gap: a wedge on the floor and a haze in the air
const wedge=(c,cam,q,a,k,z1=.6)=>{if(a<=0)return;const L=[.24,-3.6+k],P0=[HX+cos(q.an),HZ+sin(q.an)],P1=[.47,HZ],f=(p,z)=>{const u=(z-L[1])/(p[1]-L[1]);return pr(cam,L[0]+(p[0]-L[0])*u,.004,z).slice(0,2)},Q=[pr(cam,P0[0],.004,P0[1]).slice(0,2),pr(cam,P1[0],.004,P1[1]).slice(0,2),f(P1,z1),f(P0,z1)];c.save();c.globalCompositeOperation='screen';c.filter='blur(5px)';const g=c.createLinearGradient(0,Q[0][1],0,Q[2][1]);g.addColorStop(0,`rgba(190,215,255,${.75*a})`);g.addColorStop(1,`rgba(120,160,240,${.12*a})`);pg(c,Q,g);c.filter='blur(16px)';const T=pr(cam,.42,1.9,HZ),h=q.G;pg(c,[h[1],h[2],[h[2][0]+(h[2][0]-T[0]+120)*1.4,h[2][1]+160],Q[2],Q[3],h[0]],`rgba(120,160,240,${.13*a})`);c.restore()};
const edgeLit=(c,q,a=1)=>{pg(c,[q.E(.03,-.038),q.E(2.05,-.038),q.E(2.05,0),q.E(.03,0)].map(v=>[v[0],v[1]]),`rgba(214,230,255,${a})`)};
const you=(c,cam,x,z,o={},r=0,dy=0)=>{const f=pr(cam,x,0,z),m=f[2]/1000;c.save();c.globalAlpha=.55;c.filter='blur(6px)';c.beginPath();c.ellipse(f[0]-30*m,f[1]+6,300*m,40*m,0,0,TAU);c.fillStyle='#0A0408';c.fill();c.restore();at(c,f[0],f[1]-dy*f[2],r,m,()=>guardStand(c,{p:NIGHT,rim:1,rimSide:1,rimCol:'#CFE0FF',led:.3,...o}));return f};
// running away from us: one leg carries, the other kicks up behind so that we see the sole
const runBack=(c,ph,o)=>GK.rimmed(c,{rim:1,rimSide:1,rimCol:'#CFE0FF',rimW:8},c=>{const q=GK.trou(NIGHT),up=[-1,1].map(e=>max(0,sin(ph+(e>0?PI:0)))),bo=-abs(cos(ph))*46,sw=sin(ph)*.05,hy=-880+bo;
 const leg=(e,k)=>{const h=[e*72+sin(ph)*10,hy],K=[e*(80+22*k),-455+bo*.5-40*k],A=[e*lerp(52,66,k),lerp(-70,-420,k**.8)];GK.slv(c,h,K,mix(K,A,.4),[98,76,66],q,{lx:1});GK.slv(c,K,mix(K,A,.55),A,[74,66,50],k>.3?{c:q.c,l:q.l,d:q.d,k:q.k}:q,{lx:1});
  if(k>.25){const H=lerp(40,104,k);sm(c,el(A[0],A[1]+H*.55,54,H,16),'#0B0814');sm(c,el(A[0],A[1]+H*.55,45,H*.88,16),'#6A4A3A');sm(c,el(A[0]+10,A[1]+H*.6,32,H*.74,14),'#4A3230');for(let i=-2;i<3;i++)br(c,[[A[0]-32,A[1]+H*(.55+i*.28)],[A[0]+32,A[1]+H*(.55+i*.28)]],6,'#1C1218',{flat:1})}
  else{sm(c,[[A[0]-46,A[1]-6],[A[0]+46,A[1]-6],[A[0]+56,-20],[A[0]+50,2],[A[0]-50,2],[A[0]-56,-20]],'#261A20');br(c,[[A[0]-50,-6],[A[0]+50,-6]],12,'#0B0814',{flat:1});br(c,[[A[0]-26,A[1]+8],[A[0]-30,-26]],8,'#75503F')}};
 const i=up[0]>up[1]?0:1;leg(i?-1:1,0+up[i?0:1]);leg(i?1:-1,up[i]);
 pg(c,[[-166,hy-20],[166,hy-20],[158,hy+80],[60,hy+110],[-60,hy+110],[-158,hy+80]],q.c);at(c,sin(ph)*14,-1480+bo,sw,1,()=>guardBack(c,{...o,p:NIGHT,rim:0,rimSide:1,legs:0,runA:1,swing:sin(ph)*1.15}))});
// s61 you run at the door that stands open, a light comes at it from the other side
shot('s61',(c,l,d)=>{const S=basementDoor(),u=l/d,v=.42,n=l*1.55*TAU,zy=lerp(1.15,-.75,u),zc=zy+lerp(2.55,2.3,u),b=.03*abs(sin(n));bas(S,l,{w:.35,door:v});const cam=N.cam(50,lerp(.62,.94,ss(u*1.3))+.012*sin(n),1.66+b,zc,lerp(.2,.22,u),lerp(.98,.86,u)+b*.6,-2);pic(c,S,cam);const q=gap(cam,v),k=lerp(.0,.8,u);manIn(c,cam,q,l,k,{});edgeLit(c,q,.85);wedge(c,cam,q,lerp(.55,1,u),k,zy+.1);
 {const f=pr(cam,lerp(-.12,-.2,u),0,zy),m=f[2]/1000;c.save();c.globalAlpha=.55;c.filter='blur(6px)';c.beginPath();c.ellipse(f[0]-30*m,f[1]+6,300*m,40*m,0,0,TAU);c.fillStyle='#0A0408';c.fill();c.restore();at(c,f[0],f[1],0,m,()=>runBack(c,n,{t:l,led:.3,turn:.12,nod:.8}))}flareSpill(c,q,cam,.25+.3*u);vig(c,.6,960,380)});
const flareSpill=(c,q,cam,a)=>{const m=pr(cam,.36,1.15,HZ);c.save();c.globalCompositeOperation='screen';soft(c,m[0],m[1],520,'120,160,240',a);c.restore()};
// s62 the gap in the middle, his lamp and his shape close behind it
shot('s62',(c,l,d)=>{const S=basementDoor(),u=l/d,k=ss(u),v=.34;bas(S,l,{w:.25,door:v});const cam=cm([33,1.0,1.5,.55,.3,1.2,-2],[26,.98,1.47,.4,.3,1.22,-2],k,[0,.008*sin(l*9)*(1-k)]);pic(c,S,cam);const q=gap(cam,v);manIn(c,cam,q,l,lerp(.6,1,u),{z1:-2.6});edgeLit(c,q,.8);wedge(c,cam,q,1,.6+.4*u,-.2);flareSpill(c,q,cam,.34+.14*u);
 at(c,lerp(330,290,k),lerp(470,480,k)+sin(l*9)*6*(1-k),0,1.1,()=>guardBack(c,{t:l*1.6,led:.2,turn:.35,labW:330,rimSide:1,rim:1,rimCol:'#CFE0FF',shrug:.25+.1*sin(l*6)}));vig(c,.62,1050,380)});
// his fingers round the edge of the leaf
const fingers=(c,q,a)=>{const e=q.E(1.22,-.03),m=e[2]/1000*.78;c.save();c.globalAlpha=1;at(c,e[0]+30*m+a*90*m,e[1],0,m*1.15,()=>{const S=GK.skF(NIGHT,GK.RD);GK.gripV(c,{...S,sk:'#B08478',lt:'#E0BCA8'},NIGHT)});c.restore()};
// s63 open, moving, shut
shot('s63',(c,l,d)=>{const S=basementDoor(),h=min(said('s63','against')+.06,d-.55),t0=h-.36,w=ss(P(l,.1,t0-.18)),r=inc(P(l,t0-.2,t0+.02)),p=P(l,t0,h),v=.42*(1-(p<1?.25*p+.75*p*p*p:1)),hit=l>h?exp(-(l-h)*5):0,j=hit*sin((l-h)*70);bas(S,l,{w:l>h?.8*exp(-(l-h)*.8)+.2:.25,door:v});const k=mv(l,d),cam=N.cam(lerp(45,41,k),.98,1.6+.03*j,lerp(1.15,1.0,k),.06+.02*j,1.05+.035*j,-2);
 c.save();c.translate(j*16,j*12);c.drawImage(N.render(S.s,cam,{...O}),-26,-12,1972,828);const on=v>.004?ss(v/.1):0,q=gap(cam,v);
 c.save();if(v>.004){manIn(c,cam,q,l*.35,1,{z1:-2.4});edgeLit(c,q,1);wedge(c,cam,q,on,1,-.1);flareSpill(c,q,cam,.4*on);if(l<t0+.2)fingers(c,q,ss(P(l,t0+.02,t0+.2)))}c.restore();
 // you: back, then the whole body into the steel
 const an=1.75*v,dz=HZ+.5*sin(an)+.34,za=lerp(-.72,-.34,w),z=l<t0-.2?za:lerp(-.34,dz,r),zz=l>t0?dz:z,x=lerp(lerp(-.5,-.62,w),-.33,r),ln=lerp(lerp(.02,-.13,w),.24,r)-.05*hit;you(c,cam,x,zz,{t:l*1.4,turn:lerp(.2,.45,r),shrug:.5*r,labW:350,arm:r>.5?'close':'down',walk:l<t0&&w>.05&&w<.95?.6:0,ph:l*9,rimCol:on>.3?'#CFE0FF':'#FFC476'},ln);
 if(l>h){const D=pr(cam,0,2.1,-1.95),u=P(l,h,h+.95);soft(c,D[0]+90,D[1]+260,700,'255,226,180',.4*(1-P(l,h,h+.16)));for(let i=0;i<4;i++){const a=pr(cam,-.55+i*.37,2.08,-1.93);puff(c,a[0],a[1]+10,u,1.1)}for(const y of[.4,1,1.6]){const a=pr(cam,.55,y,-1.93);puff(c,a[0],a[1],u,.9)}grit(c,D[0],D[1],u,26,620,640,'#E8D8B8')}c.restore();vig(c,.6,960,390)});

// s64 the voice in the radio, and right beside it the lever that still stands upright on the shut door
shot('s64',(c,l,d)=>{const S=basementDoor(),k=mv(l,d),on=.25+.9*say('s64',l,d);bas(S,l,{w:.45,lock:0});const cam=cm([30,.62,1.34,.15,-.02,1.1,-2],[24,.6,1.3,-.05,.04,1.09,-2],k);pic(c,S,cam);const q=pr(cam,.24,1.08,-1.88);soft(c,q[0],q[1],330,'255,190,96',.26+.06*sin(l*6));shade(c,.08);
 at(c,lerp(-300,-330,k),lerp(40,52,k),0,.95,()=>radioBelt(c,{t:l,on:min(1,on)}));vig(c,.58,1150,400)});
// s66 his side: forehead and palm on the steel, the light of his phone from below
const steelWall=()=>once('z3_steel',()=>cvs(1920,804,g=>{const x1=1050,V=[1500,330],Y=(y,x)=>lerp(y,V[1],(x+60)/(V[0]+60)),q=(a,b,y0,y1,f)=>pg(g,[[a,Y(y0,a)],[b,Y(y0,b)],[b,Y(y1,b)],[a,Y(y1,a)]],f);
 q(-60,x1,-1400,2400,'#26324E');q(-60,170,-1400,2400,'#2E3C5C');q(660,x1,-1400,2400,'#1E2842');for(const[a,b]of[[-260,-120],[760,900]]){q(-60,x1,a,b,'#36466A');q(-60,x1,a,a+22,'#5E76A6');q(-60,x1,b-14,b,'#141C32')}
 for(const x of[20,190,350,500,640,765,870,965])for(const y of[-190,830]){const s=1-(x+60)/(V[0]+60),X=x,W=Y(y,x);g.fillStyle='#111930';g.beginPath();g.ellipse(X+4*s,W+6*s,26*s,30*s,0,0,TAU);g.fill();g.fillStyle='#54699A';g.beginPath();g.ellipse(X,W,22*s,26*s,0,0,TAU);g.fill();g.fillStyle='#93ACDE';g.beginPath();g.ellipse(X-6*s,W-8*s,8*s,9*s,0,0,TAU);g.fill()}
 const r=rng(4);for(let i=0;i<26;i++){const x=r()*800,y=-200+r()*1200;br(g,[[x,Y(y,x)],[x+30+r()*50,Y(y+14,x+50)]],2+r()*2,i%2?'#1A233C':'#3E5078',{flat:1})}
 pg(g,[[x1,-20],[x1+30,-20],[x1+30,824],[x1,824]],'#0C1222');pg(g,[[x1,-20],[x1+7,-20],[x1+7,824],[x1,824]],'#5E76A6')}));
shot('s66',(c,l,d)=>{const bg=blurred('ldr',12,()=>{const S=loadingRoom();load(S,0,{gate:.5});return N.render(S.s,N.cam(...BC.loadingRoom[0].slice(1)),O)}),k=mv(l,d),z=lerp(1.0,1.06,k),X=lerp(1010,985,k),Y=lerp(492,508,k),tk=say('s66',l,d);bgd(c,bg,l,{z:1.2,z1:1.26,dx:-14},d);shade(c,.3);
 c.save();c.translate(960,402);c.scale(lerp(1,1.05,k),lerp(1,1.05,k));c.translate(-960,-402);c.drawImage(steelWall(),0,0);c.restore();
 // his shadow and the cold light of the phone on the steel
 soft(c,X-420*z,Y+300*z,620,'120,170,240',.2+.03*sin(l*2.3));for(const[a,b,R,A]of[[-130,-330,170,.9],[-170,-220,230,.8],[-190,-60,260,.6],[-380,120,300,.5]])soft(c,X+a*z,Y+b*z,R*z,'4,6,16',A);
 // his fist rests on the steel after the two knocks
 at(c,X,Y,-.05,z,()=>rayFront(c,{t:l*.8,p:NIGHT,p2:MOON,side:-1,lit:.75,rim:.9,rimCol:'#9CC4FF',rimSide:-1,arm:['knock','phone'],knock:1,kx:-60,ky:-20,low:1,on:.9,mood:'worry',brow:1,open:lerp(.62,.78,tk),look:-.75,ly:.35,nod:.6+.25*tk,tilt:-.2,talk:.6*tk,tear:.6}));
 c.save();c.globalCompositeOperation='screen';soft(c,X+110*z,Y+330*z,430,'130,185,255',.62+.05*sin(l*2));c.restore();vig(c,.6,880,380)});
