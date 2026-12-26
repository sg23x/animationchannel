// own tall drawings for the short version, when the window through the wide scene is not enough. c is 1080x1920, l and d are the scene's own seconds
import{tall,part}from'/library/tall.js';
import{said}from'/library/stage.js';
import{LN}from'/library/flat/index.js';
import*as A from'./art.js';
// the promise: the three words stand beside the door, inside the narrow picture
tall('i15',(c,l,d)=>{const w=(x,k=0)=>said('i15',x,k),e=w("it's",0)-.35,k=ss(P(l,e,e+.6));part(c,'i15',l,d,{cx:.5,z:.62});
 [['CLAY','clay',168,640],['WATER','water',912,760],['POISON','poison',168,900]].forEach(([s,q,x,y])=>{const a=P(l,w(q)-.1,w(q)+.12);if(a<=0||k>=1)return;c.save();c.globalAlpha=1-k;A.txt(c,s,x,y,130,'#F2F6F8',{a});const u=outc(P(l,w(q)+.15,w(q)+.45));if(u>0)LN(c,[[x-140,y-40],[lerp(x-140,x+140,u),y-52]],13,'#B3261F');c.restore()})});
