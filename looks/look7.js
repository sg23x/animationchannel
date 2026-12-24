// Look 7: STICKMAN. Black stick figures without faces, strong evening light. Everything is told by movement.
const K7='#120D16',st=(c,p,w=30)=>ln(c,p,{w,col:K7,sm:false});
const L7={close(c,t){const g=c.createLinearGradient(0,0,0,860);g.addColorStop(0,'#17133F');g.addColorStop(.55,'#4B2A86');g.addColorStop(1,'#D9527F');c.fillStyle=g;c.fillRect(0,0,1920,1080);c.fillStyle='rgba(255,196,140,.30)';c.beginPath();c.arc(1430,560,430,0,TAU);c.fill();
 c.fillStyle=K7;c.fillRect(0,850,1920,230);
 // door: the only light
 c.fillRect(1130,120,600,740);c.fillStyle=fl(t)>.35?'#FFFFFF':'#FFE9AE';c.fillRect(1160,150,540,710);rain(c,1160,150,540,700,t,40,'rgba(120,60,110,.5)',5);c.fillStyle=K7;c.fillRect(1418,150,24,710);
 c.save();c.globalAlpha=.8;c.fillStyle='#FFD98A';pathP(c,[[1160,860],[1700,860],[1560,1080],[760,1080]]);c.fill();c.restore();
 const jump=ss(P(t,1.55,1.72)),fall=1-exp(-max(0,t-1.72)*3)*abs(cos((t-1.72)*9)),k=jump,hy=-150*sin(PI*P(t,1.55,2.05))*1;
 if(here(t)){const s=1+.03*sin(t*2);at(c,1290,850,0,1,()=>{st(c,[[-46,0],[0,-230]],34);st(c,[[46,0],[0,-230]],34);st(c,[[0,-230],[0,-420]],38);st(c,[[0,-400],[-84,-300],[-92,-170]],30);st(c,[[0,-400],[104,-400],[118,-520]],30);c.fillStyle=K7;c.beginPath();c.arc(0,-500,84*s,0,TAU);c.fill();F(c,[[-80,-480],[-60,-400],[0,-356],[60,-400],[80,-480]],K7);[-30,22].forEach(x=>EL(c,x-6,-512,15,9,'#fff'))});
  c.save();c.globalAlpha=.9;c.fillStyle=K7;pathP(c,[[1250,860],[1340,860],[1150,1010],[1030,1010]]);c.fill();c.beginPath();c.ellipse(1040,1030,86,34,-.2,0,TAU);c.fill();c.restore()}
 // desk, lamp, phone
 c.fillStyle=K7;c.fillRect(150,640,760,34);c.fillRect(190,670,34,190);c.fillRect(836,670,34,190);F(c,[[226,470],[316,470],[360,556],[182,556]],K7,false);c.fillRect(264,550,14,92);c.save();c.globalAlpha=.4;c.fillStyle='#FFE9AE';pathP(c,[[190,558],[352,558],[430,640],[110,640]]);c.fill();c.restore();F(c,[[700,640],[850,640],[826,576],[724,576]],'#C8202B',false);
 // you: sits, then jumps up and lets the phone fall
 at(c,520,850+hy,0,1,()=>{const b=2*sin(t*2.2),H=lerp(-420,-470,k),X=lerp(0,-40,k);st(c,[[X-lerp(60,70,k),0],[X-lerp(70,34,k),lerp(-150,-120,k)],[X,lerp(-190,-230,k)]],32);st(c,[[X+lerp(60,46,k),0],[X+lerp(70,40,k),lerp(-150,-120,k)],[X,lerp(-190,-230,k)]],32);st(c,[[X,lerp(-190,-230,k)],[X-10*k,H+b]],36);
  st(c,[[X-6,H+24+b],[X-lerp(80,130,k),lerp(-300,-500,k)],[X-lerp(30,150,k),lerp(-232,-640,k)]],28);st(c,[[X-6,H+24+b],[X+lerp(104,120,k),lerp(-370,-520,k)],[X+lerp(92,130,k),lerp(-476,-650,k)]],28);
  c.fillStyle=K7;c.beginPath();c.arc(X-8*k,H-84+b,80,0,TAU);c.fill();F(c,[[X-76,H-120+b],[X-70,H-176+b],[X,H-196+b],[X+70,H-176+b],[X+76,H-120+b]],'#1D5B3A',false);RR(c,X+30-60*0,H-128+b,86,16,8,'#1D5B3A')});
 const px=lerp(616,690,k),py=t<1.6?384+2*sin(t*2.2):lerp(384,806,min(1,pow(max(0,t-1.6)*1.9,2)));at(c,px,py,t<1.6?.08:.08+min(1.5,(t-1.6)*4),.9,()=>sh(c,HS,'#C8202B',{w:0}));ln(c,curl([px,py+80],[776,600],8,9),{w:5,col:'#C8202B'});
 if(k>.2&&t<2.3)[[-1,-.9],[-.5,-1.2],[.2,-1.25],[.9,-1]].forEach(([x,y])=>ln(c,[[480+x*130,330+y*60+hy],[480+x*190,330+y*130+hy]],{w:12,col:'#FFE9AE'}))}};
