// Look 9: PIXEL. Drawn on 160x90 dots and blown up 12 times, like an old game.
const PX=document.createElement('canvas');PX.width=160;PX.height=90;const px=PX.getContext('2d');
const pr=(x,y,w,h,c)=>{px.fillStyle=c;px.fillRect(round(x),round(y),round(w),round(h))},pe=(X,Y,a,b,c)=>{px.fillStyle=c;for(let y=-b;y<=b;y++){const w=round(a*sqrt(max(0,1-(y*y)/((b+.4)*(b+.4)))));px.fillRect(round(X)-w,round(Y+y),2*w+1,1)}};
const L9={close(c,t){const T=floor(t*8)/8,k=T>=1.625?1:0,b=round(sin(T*3)*.8),H=here(T);px.clearRect(0,0,160,90);pr(0,0,160,90,'#2B2D55');for(let y=0;y<90;y+=8)for(let x=(y/8%2)*8;x<160;x+=16)pr(x,y,15,7,'#30335F');for(let y=0;y<74;y++)for(let x=0;x<56;x++)if((x+y)%2==0&&hypot(x-4,y-34)<40+(floor(T*8)%5==0?-2:0))pr(x,y,1,1,'#5B4A63');pr(0,74,160,16,'#1B1C3A');pr(0,73,160,1,'#4A4E86');
 // lamp
 pr(8,40,2,30,'#8A6A3A');pr(2,28,14,12,'#FFD66B');pr(4,26,10,2,'#FFD66B');pr(2,38,14,2,'#E0A040');
 // door
 pr(97,4,60,86,'#5A3B30');pr(100,7,54,83,fl(T)>.4?'#DCE8FF':'#0E1230');pr(142,12,8,3,'#FFE9A0');for(let y=0;y<60;y++)for(let x=-y/5;x<y/5;x++)if((round(x)+y)%3==0)pr(146+x,15+y,1,1,'#3A3F5A');
 if(H){pr(103,56,24,34,'#66758A');pr(118,56,9,34,'#4C596E');pr(104,54,22,3,'#66758A');pr(120,61,6,3,'#F2EBD0');pe(114,34,11,14,'#A9BCC9');pr(119,24,6,20,'#7E93A5');pr(102,30,2,9,'#DDE3E6');pr(125,30,2,9,'#B9C3CB');pr(104,40,21,8,'#E9EDEE');pr(105,48,19,4,'#E9EDEE');pr(108,52,13,3,'#E9EDEE');pr(118,42,6,10,'#B9C3CB');pr(107,30,6,5,'#fff');pr(116,30,6,5,'#fff');pr(107,32,2,2,'#C81E2E');pr(116,32,2,2,'#C81E2E');pr(106,27,7,2,'#DDE3E6');pr(116,27,7,2,'#DDE3E6');pr(111,28,2,2,'#DDE3E6');pr(111,43,6,1,'#5B4A63');
  pr(131,46,8,9,'#A9BCC9');[131,133,135,137].forEach((x,i)=>pr(x,40+[2,0,0,1][i],1,7,'#A9BCC9'));pr(130,55,9,35,'#4C596E')}
 for(let i=0;i<26;i++){const x=100+floor(hsh(i,3)*54),y=7+floor((hsh(i,5)*83+T*90)%83);pr(x,y,1,3,'#6F86C9')}pr(126,7,3,83,'#5A3B30');pr(123,44,2,16,'#E9B949');pr(130,44,2,16,'#E9B949');
 // you
 pr(18,76+b,74,14,'#2F8F57');pr(24,73+b,60,3,'#2F8F57');pr(64,75+b,28,15,'#1F6B41');pr(48,66+b,16,10,'#D08A60');pr(44,73+b,10,5,'#4FBF7A');pr(60,73+b,10,5,'#1F6B41');
 pr(34,18+b,44,40,'#F4BE8E');pr(37,58+b,38,6,'#F4BE8E');pr(42,64+b,28,4,'#F4BE8E');pr(68,26+b,10,32,'#D9986C');pr(66,58+b,9,6,'#D9986C');pr(62,64+b,8,4,'#D9986C');pr(30,36+b,4,10,'#F4BE8E');pr(78,36+b,4,10,'#D9986C');
 pr(33,10+b,46,12,'#3A2430');pr(30,14+b,5,20,'#3A2430');pr(77,14+b,5,20,'#3A2430');pr(38,7+b,36,4,'#3A2430');[36,44,52,60,68].forEach((x,i)=>pr(x,21+b,5,3+i%2*3,'#3A2430'));pr(42,11+b,18,2,'#6E4458');
 const s=k?4:0,bl=((T+1.8)%3)<.13;[41,58].forEach(x=>{if(bl)pr(x+s,41+b,11,2,'#3A2430');else{pr(x+s,34+b,11,12+k,'#fff');pr(x+s+(k?7:3),38+b,k?3:4,k?3:4,'#16102A')}pr(x+s-1,29+b-k*2+(x<50?1:0),12,3,'#3A2430')});pr(56+s,46+b,3,5,'#C27C55');if(k){pr(48+s,54+b,16,8,'#5B1626');pr(49+s,55+b,14,2,'#fff');pr(49+s,60+b,14,1,'#fff')}else pr(50+s,57+b,10,2,'#8E4A3C');if(k){const u=floor((T*8)%6);pr(36,34+u*2+b,2,4,'#8FD8F5')}
 pr(84,34+b,10,8,'#E0383A');pr(86,42+b,8,18,'#E0383A');pr(84,60+b,10,8,'#E0383A');pr(91,34+b,3,34,'#A3202C');[44,48,52,56].forEach(y=>pr(83,y+b,12,3,'#E2A578'));pr(84,68+b,14,22,'#1F6B41');
 c.imageSmoothingEnabled=false;c.drawImage(PX,0,0,1920,1080);c.imageSmoothingEnabled=true}};
