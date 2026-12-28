c.fillStyle='#FFC02E';c.fillRect(0,0,1920,1080);glow(480,560,800,'rgba(255,255,220,.8)');c.save();c.beginPath();c.moveTo(1010,0);c.lineTo(1920,0);c.lineTo(1920,1080);c.lineTo(910,1080);c.closePath();c.clip();c.fillStyle='#3A1E8A';c.fillRect(0,0,1920,1080);glow(1480,540,800,'rgba(160,100,255,.9)');c.restore();
sticker(c=>put(c,1455,2790,0,4.8,c=>death(c,{mood:'strain',sweat:1,tears:1,t:-.35,look:[-1,.1],tilt:-.04},1)),10);
sticker(c=>put(c,470,1950,0,5.0,c=>person(c,{...CAST.you,age:9,t:.35,mood:'bored',look:[1,-.1]},1)),10);
sticker(c=>{put(c,520,970,-.12,2.5,c=>{ink(c,sp([[-90,-30],[0,-70],[90,-30],[96,10],[-96,10]]),'#F1C27A',{lw:7});ink(c,sp([[-104,8],[-50,22],[0,8],[50,24],[104,8],[96,30],[-96,30]]),'#6CC24A',{lw:5});ink(c,rr(-94,26,188,20,6),'#E8574A',{lw:5});ink(c,sp([[-98,46],[98,46],[90,84],[-90,84]]),'#F1C27A',{lw:7})})},8);
T("DON'T BLINK.",960,130,210,'#FFE03A',-.02);
