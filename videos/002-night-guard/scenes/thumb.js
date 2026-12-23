// Thumbnail of video 2, drawn in 1280 x 720 units: the red phone, your hand on the receiver, a man's shadow on the wall
import{N,lobbyNight,soft,redPhone,receiverHand,GK}from'/library/stage.js';
const T1=c=>{
 // the wall: dark lobby panelling, one pool of lamp light from the lower left
 c.fillStyle='#0E1A38';c.fillRect(0,0,1280,720);const pool=el(900,300,640,520,40);sm(c,pool,'#2A3A66');sm(c,el(980,290,520,420,40),'#C9812F');sm(c,el(1010,280,420,340,40),'#EFA544');
 c.globalAlpha=.55;for(const x of[250,520,790,1060,1330])pg(c,[[x,0],[x+12,0],[x+12,560],[x,560]],'#5A2E1E');for(const x of[262,532,802,1072]){c.strokeStyle='#7A421F';c.lineWidth=5;c.strokeRect(x+34,40,190,440)}c.globalAlpha=1;
 // his shadow: head and broad shoulders, right behind the phone
 const sh=[[960,600],[968,500],[1000,424],[1070,380],[1132,352],[1144,318],[1114,280],[1102,206],[1118,142],[1160,104],[1212,102],[1254,138],[1268,204],[1254,276],[1226,316],[1234,350],[1300,378],[1400,430],[1440,600]];sm(c,sh,'#0A1026');
 // desk
 pg(c,[[0,560],[1280,530],[1280,720],[0,720]],'#7A3A1C');pg(c,[[0,560],[1280,530],[1280,548],[0,580]],'#D9813A');for(let i=0;i<9;i++)br(c,[[i*170-60,600+(i%3)*34],[i*170+90,594+(i%3)*34],[i*170+260,600+(i%3)*34]],6,'#4E2214');
 // phone and hand
 const px=790,py=596,s=.68,hx=752,hy=286;at(c,px,py,0,s,()=>redPhone(c,{t:0,p:DAY,hook:0,lift:1,cord:[(hx-px)/s-440,(hy-py)/s+110]}));
 GK.rimmed(c,{rim:1,rimCol:'#FFE0A0',rimSide:1,rimW:6,rimUp:0},c=>at(c,hx,hy,.0,.7,()=>receiverHand(c,{t:0,p:DAY,cord:0,swing:0})));
 // words
 const g=c.createLinearGradient(0,0,560,0);g.addColorStop(0,'rgba(8,12,30,.95)');g.addColorStop(.7,'rgba(8,12,30,.72)');g.addColorStop(1,'rgba(8,12,30,0)');c.fillStyle=g;c.fillRect(0,0,560,720);
 c.textAlign='left';c.textBaseline='alphabetic';const w=(t,y,z,f)=>{c.font=z+'px "League Gothic"';c.fillStyle='#070B1C';c.fillText(t,46,y+8);c.fillText(t,44,y+4);c.fillStyle=f;c.fillText(t,38,y)};w('DON’T',300,300,'#FFF4DC');w('ANSWER',560,250,'#FFC63A')};
export const THUMBS={1:T1};
