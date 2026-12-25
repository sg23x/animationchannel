// The First Emperor: everything that is drawn more than once. Picture is 1920 x 804. Colors of the channel: near black and deep red outside, gold inside.
import{shot as reg,said}from'/library/stage.js';import{sh,F,EL,RR,LN,brush,tone,mixc,glow,fade,soft,lit,RGBA,clipTo,clipR}from'/library/flat/index.js';
export const INK='#0E0509',MAR='#1B0A12',DRED='#3A1016',RED='#B3261F',EMB='#E0662A',GOLD='#FFC14D',LITE='#FFE7A8',BONE='#EFE3C8',CLAY='#B48A66',CLAYD='#6A4632';
const M={};export const memo=(k,w,h,f)=>M[k]||(M[k]=cvs(w,h,f));
export const LG=(c,s,sp=2)=>{c.font=`${s}px "League Gothic"`;c.letterSpacing=sp+'px';c.textBaseline='alphabetic'};
export const txt=(c,s,x,y,size,col=BONE,{al='center',a=1,sp=2,shd=1}={})=>{c.save();c.globalAlpha*=a;LG(c,size,sp);c.textAlign=al;if(shd){c.shadowColor='rgba(0,0,0,.85)';c.shadowBlur=size*.22}c.fillStyle=col;c.fillText(s,x,y);c.restore()};
export const vgrad=(c,x,y,w,h,st)=>{const g=c.createLinearGradient(0,y,0,y+h);st.forEach(([k,col])=>g.addColorStop(k,col));c.fillStyle=g;c.fillRect(x,y,w,h)};
export const vig=(c,a=.62,x=960,y=402,r=1180)=>{const g=c.createRadialGradient(x,y,r*.32,x,y,r);g.addColorStop(0,'rgba(6,2,6,0)');g.addColorStop(1,`rgba(6,2,6,${a})`);c.fillStyle=g;c.fillRect(-200,-200,2320,1204)};
export const add=(c,f)=>{c.save();c.globalCompositeOperation='screen';f();c.restore()};
// slow camera: from [x,y,zoom] to [x,y,zoom], the point x,y is in the middle of the picture
export const cam=(c,k,a,b,f)=>{const q=a.map((v,i)=>i==2?v*pow(b[2]/v,k):lerp(v,b[i],k));c.save();c.translate(960,402);c.scale(q[2],q[2]);c.translate(-q[0],-q[1]);f(q);c.restore()};
export const flick=(t,s=0)=>.86+.09*nz(t*7,s)+.05*nz(t*17,s+3);
// darkness with a hole of light in it (torch). x,y in the picture
const DK=cvs(480,201,()=>{});
export const torch=(c,x,y,r,{dark=.93,warm=.34,col='#FFB45A',sq=.92}={})=>{const g=DK.getContext('2d');g.globalCompositeOperation='copy';g.fillStyle=`rgba(5,2,6,${dark})`;g.fillRect(0,0,480,201);g.globalCompositeOperation='destination-out';g.save();g.translate(x/4,y/4);g.scale(1,sq);const q=g.createRadialGradient(0,0,r*.06,0,0,r/4);q.addColorStop(0,'rgba(0,0,0,1)');q.addColorStop(.45,'rgba(0,0,0,.86)');q.addColorStop(.75,'rgba(0,0,0,.36)');q.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=q;g.fillRect(-r/4,-r/4,r/2,r/2);g.restore();c.save();c.setTransform(1,0,0,1,0,c.canvas.height>900?138:0);c.drawImage(DK,0,0,1920,804);c.restore();if(warm)add(c,()=>glow(c,x,y,r*.85,col,warm))};
// drifting dust or sparks
export const motes=(c,t,n,{x=0,y=0,w=1920,h=804,col=LITE,s=3,up=12,side=10,a=.5,seed=1}={})=>{c.save();c.fillStyle=col;for(let i=0;i<n;i++){const X=x+((hsh(i,seed)*w+t*side*(.4+hsh(i,seed+1))+30*sin(t*.7+i))%w+w)%w,Y=y+(((hsh(i,seed+2)*h-t*up*(.4+hsh(i,seed+3)))%h)+h)%h,z=s*(.35+hsh(i,seed+4));c.globalAlpha=a*(.35+.65*abs(sin(t*(.5+hsh(i,7))+i)));c.beginPath();c.arc(X,Y,z,0,TAU);c.fill()}c.restore()};
export const mist=(c,t,y,h,col='#8A4A4A',a=.2,seed=0)=>{c.save();for(let i=0;i<7;i++){const w=900+500*hsh(i,seed),x=((hsh(i,seed+1)*2600+t*(14+20*hsh(i,seed+2)))%3000)-500;soft(c,x,y+h*(hsh(i,seed+3)-.5),w*.6,h*.6,col,a)}c.restore()};
export const flame=(c,x,y,s,t,seed=0)=>{at(c,x,y,0,s,()=>{const w=k=>8*nz(t*6+k,seed)*k;add(c,()=>glow(c,0,-20,150,'#FF9A3C',.5*flick(t,seed)));F(c,[[-16,0],[-20,-26],[-8+w(.6),-52],[w(1.6),-92-10*nz(t*9,seed)],[12+w(.7),-50],[20,-24],[14,0]],'#E8622A');F(c,[[-10,0],[-12,-20],[w(.8),-60-6*nz(t*11,seed)],[12,-18],[9,0]],'#FFC14D');F(c,[[-5,-2],[-6,-14],[w(.3),-34],[6,-12],[4,-2]],'#FFF1C8')})};
export const fire=(c,x,y,w,h,t,n=16,seed=0)=>{add(c,()=>glow(c,x,y-h*.3,max(w,h)*1.1,'#FF6A24',.5*flick(t,seed)));for(let i=0;i<n;i++){const u=(i+.5)/n,k=sin(PI*u)*.75+.25;flame(c,x-w/2+w*u,y+6*hsh(i,2),h/95*k*(.7+.5*hsh(i,seed+5)),t+i*1.7,seed+i)}for(let i=0;i<n*2;i++){const q=(t*(.25+.3*hsh(i,8))+hsh(i,9))%1;c.save();c.globalAlpha=(1-q)*.9;EL(c,x+(hsh(i,3)-.5)*w*1.1+40*sin(t*2+i)*q,y-q*h*2.6,3.5*(1-q*.5),3.5*(1-q*.5),'#FFB04A');c.restore()}};
// ---------- the clay soldier. Feet at 0,0, 1000 high. o: head 1/0, arms 'both' 'left' 'none', paint 0..1, kneel, weapon
const plate=(c,x,y,w,h,col)=>{RR(c,x,y,w,h,7,col);c.fillStyle='rgba(255,236,205,.20)';c.fillRect(x+3,y+2,w-6,4);c.fillStyle='rgba(20,6,4,.34)';c.fillRect(x+2,y+h-5,w-4,5);EL(c,x+w/2,y+h*.45,3.4,3.4,'rgba(30,10,6,.5)')};
export const soldier=(c,o={})=>{const{head=1,arms='both',paint=0,seed=0,helm=0}=o,m=(a,b)=>paint?mixc(a,b,paint):a,cl=m(CLAY,CLAY),d=CLAYD,ar=m('#A07A5A','#3A3442'),rb=m('#A88262','#2E6E5A'),sc=m('#A9805E','#B3362C'),sk=m(CLAY,'#E0A684'),hr=m('#7C563E','#241A1E'),tr=m('#9C7556','#8A4A78');
 RR(c,-150,-34,300,36,6,m('#8C684C','#7C5A44'));                                            // plinth
 for(const s of[-1,1]){F(c,[[s*18,-330],[s*104,-330],[s*96,-180],[s*88,-70],[s*30,-70],[s*24,-180]],tr);F(c,[[s*24,-86],[s*92,-86],[s*118,-46],[s*110,-30],[s*18,-30]],m('#6E4C38','#2A2024'));for(let i=0;i<4;i++)LN(c,[[s*28,-190+i*26],[s*92,-182+i*26]],4,'rgba(40,16,10,.35)')}
 F(c,[[-150,-470],[150,-470],[190,-300],[176,-282],[60,-296],[0,-286],[-60,-296],[-176,-282],[-190,-300]],rb);for(let i=-3;i<4;i++)LN(c,[[i*42,-460],[i*52,-296]],6,'rgba(30,10,8,.25)');
 const arm=(s,kind)=>{if(kind=='stump'){F(c,[[s*132,-770],[s*196,-748],[s*206,-660],[s*150,-640]],ar);EL(c,s*178,-650,32,18,'#3C2018');return}F(c,[[s*128,-776],[s*196,-752],[s*216,-640],[s*206,-520],[s*150,-520],[s*140,-650]],rb);for(let i=0;i<3;i++)for(let j=0;j<2;j++)plate(c,s>0?140+j*34:-206+j*34,-764+i*38,31,35,ar);
  if(s>0){F(c,[[150,-560],[206,-540],[186,-470],[96,-452],[90,-506]],rb);EL(c,84,-480,36,34,sk);EL(c,84,-480,14,14,'#2A1410')}else{F(c,[[-208,-540],[-150,-540],[-148,-440],[-196,-436]],rb);EL(c,-172,-414,28,38,sk);LN(c,[[-184,-396],[-182,-376]],8,sk);LN(c,[[-166,-396],[-164,-374]],8,sk)}};
 arm(1,arms=='none'||arms=='left'?'stump':'');arm(-1,arms=='none'||arms=='right'?'stump':'');
 F(c,[[-140,-780],[-60,-812],[60,-812],[140,-780],[150,-620],[140,-440],[-140,-440],[-150,-620]],ar,false);
 for(let r=0;r<7;r++)for(let k=0;k<6;k++){const w=44;plate(c,-132+k*w,-772+r*47,w-3,45,(r+k)%5==0?tone(ar,.92):ar)}
 LN(c,[[-136,-470],[136,-470]],22,m('#74503A','#5A2A1E'));RR(c,-24,-486,48,32,5,m('#8E6A4C','#C79A4A'));
 F(c,[[-78,-800],[-52,-846],[52,-846],[78,-800],[40,-768],[-40,-768]],sc);LN(c,[[-50,-812],[0,-786],[52,-812]],7,'rgba(40,12,8,.4)');
 if(head){at(c,0,-912,(hsh(seed,3)-.5)*.05,1,()=>{F(c,[[-34,40],[34,40],[40,84],[-40,84]],tone(sk,.8));const w=1+.08*(hsh(seed,1)-.5);
   F(c,[[-62*w,-40],[-56*w,-86],[-20,-108],[20,-108],[56*w,-86],[62*w,-40],[60*w,10],[44*w,50],[18,74],[-18,74],[-44*w,50],[-60*w,10]],sk);
   EL(c,-64*w,-4,10,22,tone(sk,.82));EL(c,64*w,-4,10,22,tone(sk,.82));
   if(helm)F(c,[[-72,-26],[-70,-88],[-30,-124],[30,-124],[70,-88],[72,-26],[40,-50],[-40,-50]],m('#8E6A4E','#2C2832'));else{F(c,[[-66*w,-34],[-62*w,-92],[-22,-120],[24,-120],[62*w,-92],[66*w,-34],[46,-62],[-46,-62]],hr);at(c,26+10*hsh(seed,4),-126,.35,1,()=>{EL(c,0,0,30,26,hr);LN(c,[[-22,12],[20,14]],8,sc)})}
   for(const s of[-1,1]){brush(c,[[s*10,-26],[s*28,-36],[s*48,-26]],9,tone(sk,.55));F(c,[[s*12,-12],[s*28,-20],[s*46,-11],[s*28,-5]],m(tone(CLAY,.62),'#F2E6D2'));if(paint>.4)EL(c,s*28,-12,5.5,5.5,'#1C1214')}
   F(c,[[-7,-16],[7,-16],[14,18],[0,25],[-14,18]],tone(sk,.86));brush(c,[[-30,35],[-12,28],[0,31],[12,28],[30,35]],9,hr);brush(c,[[-16,46],[0,49],[16,46]],8,m(tone(CLAY,.56),'#A8443A'));if(hsh(seed,6)>.5)brush(c,[[0,58],[0,72]],10,hr)})}
 else{EL(c,0,-836,34,14,'#2E1610')}};
const SPR=(o,k)=>memo('sol'+k,460,1080,g=>{g.translate(230,1060);lit(g,q=>soldier(q,o),[-230,-1060,460,1080],{a:.62,b:7,l:.4})});
export const V=[{seed:1},{seed:2,helm:0},{seed:3},{seed:4,helm:1},{seed:5},{seed:6}],B=[{seed:1,head:0},{seed:3,arms:'none'},{seed:4,head:0,arms:'left'},{seed:5,arms:'left'},{seed:2,head:0,arms:'none'}];
export const spr=(i,br=0,p=0)=>{const k=(br?'b'+i%5:'v'+i%6);if(p=='dark')return memo('dk'+k,460,1080,g=>{g.drawImage(spr(i,br,0),0,0);g.globalCompositeOperation='source-in';g.fillStyle='#120608';g.fillRect(0,0,460,1080)});return SPR(br?{...B[i%5],paint:p}:{...V[i%6],paint:p},k+'p'+p)};
// rows of soldiers, you stand between them. z: how far you have walked in metres. eye: height of the eyes. light: how far the torch reaches
export const army=(c,z,{broken=0,eye=1.5,f=900,far=17,gap=1.3,lane=1.1,x0=0,hor=330,cols=5,paint=0,light=1}={})=>{vgrad(c,0,0,1920,804,[[0,'#0B0306'],[.40,'#150708'],[.47,'#1E0C0A'],[1,'#54301F']]);
 for(let i=-3;i<4;i++){const X=i*lane*2;c.fillStyle='rgba(20,8,6,.30)';c.beginPath();c.moveTo(960+(X-.45-x0)*f/far,hor+f*eye/far);c.lineTo(960+(X+.45-x0)*f/far,hor+f*eye/far);c.lineTo(960+(X+.45-x0)*f/1.1,hor+f*eye/1.1);c.lineTo(960+(X-.45-x0)*f/1.1,hor+f*eye/1.1);c.fill()}
 const n0=floor(z/gap),L=[];for(let r=floor(far/gap);r>=0;r--){const Z=(n0+r+1)*gap-z;if(Z<.3)continue;for(let k=cols;k>=1;k--)for(const s of[-1,1])L.push([Z,s*(k-.36)*lane+(hsh(r+n0,k)-.5)*.08,(n0+r+1)*13+k*7+(s>0?3:0)])}
 for(const[Z,X,q]of L){const S=f/Z,x=960+(X-x0)*S,y=hor+eye*S,h=1.9*S,w=h*460/1080;if(x<-w||x>1920+w)continue;const br=hsh(q,5)<broken,j=floor(hsh(q,9)*30),im=spr(j,br,paint),dk=spr(j,br,'dark');const fall=br&&hsh(q,6)<.35;c.save();c.fillStyle='rgba(8,2,3,.5)';c.beginPath();c.ellipse(x,y,w*.42,w*.09,0,0,TAU);c.fill();c.translate(x,y);if(fall){c.translate(0,-w*.2);c.rotate(1.5*(X>0?1:-1));c.translate(0,h*.42)}c.drawImage(im,-w/2,-h*1060/1080,w,h);const d=clamp((Z*light-1.6)/(far*.62));c.globalAlpha*=pow(d,.7);c.drawImage(dk,-w/2,-h*1060/1080,w,h);c.restore()}};
// ---------- people of long ago: dark shapes with a rim of light
export const robe=(c,o={})=>{const{col='#1B0C14',rim='#C9783A',hat='bun',s=1,arm=0,seed=0}=o;F(c,[[-120,0],[-150,-220],[-128,-520],[-96,-640],[-40,-690],[40,-690],[96,-640],[128,-520],[150,-220],[120,0]],col);F(c,[[-96,-640],[-170,-560],[-190,-330],[-120,-300],[-90,-470]],tone(col,1.12));F(c,[[96,-640],[170,-560],[190,-330],[120,-300],[90,-470]],tone(col,.9));LN(c,[[-30,-690],[0,-600],[36,-690]],9,tone(col,1.7));F(c,[[-126,-420],[126,-420],[122,-386],[-122,-386]],tone(col,1.5),false);RR(c,-30,-740,60,70,20,tone('#8A5A3C',.6));EL(c,0,-782,54,66,'#8A5A3C');
 if(hat=='bun'){F(c,[[-56,-790],[-50,-842],[0,-862],[50,-842],[56,-790],[30,-818],[-30,-818]],'#0E070A');EL(c,0,-872,24,20,'#0E070A')}
 if(hat=='official'){F(c,[[-60,-800],[-58,-850],[58,-850],[60,-800]],'#0C0608');F(c,[[-40,-846],[-30,-920],[60,-930],[56,-846]],'#130A0E');LN(c,[[-86,-856],[86,-862]],10,'#0C0608')}
 if(hat=='crown'){RR(c,-52,-850,104,36,4,'#0C0608');F(c,[[-92,-862],[92,-862],[104,-846],[-104,-846]],'#171017',false);c.fillStyle=GOLD;c.fillRect(-100,-850,200,5);for(const q of[-1,1])for(let i=0;i<6;i++){const x=q*(34+i*11);LN(c,[[x,-846],[x,-776+4*i]],2.5,'#E8C987');for(let j=0;j<4;j++)EL(c,x,-836+j*16,4,4,j%2?'#C03A2A':'#F1DDAE')}}
 if(rim){c.save();c.globalAlpha=.5;brush(c,[[-150,-220],[-170,-400],[-168,-560],[-96,-644]],8,rim);brush(c,[[-52,-770],[-54,-810],[-46,-842]],7,rim);c.restore()}};
export const emperor=(c,o={})=>robe(c,{col:'#1D0A10',hat:'crown',...o});
// the historian. A round face, seen from the front, gray thin beard, black hat
