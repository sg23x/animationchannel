c.fillStyle='#FFB65C';c.fillRect(0,0,1920,1080);for(let i=0;i<16;i++){c.fillStyle='#F7A544';c.fillRect(i*130,0,62,1080)}
ink(c,rr(1000,60,800,1100,16),'#FFF4DC',{lw:14});ink(c,rr(1050,110,700,1100,8),'#3E2A9A',{lw:12,sh:0});c.save();c.beginPath();c.rect(1050,110,700,1000);c.clip();const g=c.createRadialGradient(1400,520,40,1400,520,620);g.addColorStop(0,'#B99BFF');g.addColorStop(1,'#2A1670');c.fillStyle=g;c.fillRect(1000,60,800,1100);c.restore();
sticker(c=>{put(c,1770,1230,.03,2.5,c=>scythe(c,1));put(c,1400,1500,0,2.35,c=>death(c,{mood:'happy',t:-.15,look:[-.9,.4],r:[40,-210,-.4,'fist'],l_:[-96,-206,.2,'fist'],band:0,held:[{h:'b',x:-30,y:-236,f:c=>{ink(c,rr(-100,-66,200,124,10),'#E8463A',{lw:7});ink(c,rr(-82,-48,164,88,6),'#FFE03A',{lw:5});text(c,'GAMES',0,-2,48,INK,{f:'Lucky',edge:0})}}]},1))},9);
sticker(c=>put(c,450,1400,0,3.25,c=>person(c,{...CAST.you,age:9,t:.35,mood:'bored',look:[.95,-.25],talk:.6,r:'hip',l_:'down'},1)),9);
sticker(c=>put(c,870,1180,0,1.55,c=>person(c,{...CAST.gramps,t:-.3,mood:'smirk',look:[.2,.1],r:'shush',l_:'down'},1)),7);
T('YOU AGAIN?',640,140,220,'#FFE03A',-.03);
