// own tall drawings of the short version (only the tall page loads this file)
import*as X from'./common.js';import*as S from'/library/stage.js';
const{shot}=X;const box=(c,x,y,w,h,r,f)=>{c.beginPath();c.roundRect(x,y,w,h,r);c.fillStyle=f;c.fill()};
// the screen in the office, upright: the video of the front door is already running, the man comes into the picture
shot('s3b',(c,l,d)=>{const u=clamp(l/d),k=lerp(1,1.07,ss(u));c.fillStyle='#8E8270';c.fillRect(0,-600,1920,2200);box(c,600,-190,150,190,6,'#E9DFC4');box(c,770,-160,110,140,6,'#F2C31E');box(c,1090,-190,190,170,6,'#C6DAE2');c.fillStyle='#6B4A33';c.fillRect(0,900,1920,700);c.fillStyle='#7E5A3E';c.fillRect(0,900,1920,16);
 c.save();c.translate(960,430);c.scale(k,k);c.translate(-960,-430);box(c,915,780,90,130,0,'#20232B');box(c,830,890,260,30,10,'#15171D');box(c,610,60,700,740,22,'#15171D');c.beginPath();c.rect(634,84,652,690);c.clip();c.save();c.translate(960,429);c.scale(.86,.86);c.translate(-905,-402);const[r,L,D]=S.raw('s4',lerp(.15,1.35,u),4.3);r.f(c,L,D);c.restore();
 c.fillStyle='rgba(8,10,16,.0)';c.font='700 27px "Oswald"';c.letterSpacing='0px';c.textBaseline='alphabetic';c.fillStyle='#FFFFFF';c.textAlign='left';c.fillText('FRONT DOOR',656,126);c.font='700 40px "Oswald"';c.textAlign='right';c.fillText('4:30 PM',1266,132);c.restore()});
