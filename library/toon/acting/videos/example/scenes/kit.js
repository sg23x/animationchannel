import'/library/toon/frizzo.js';                 // ALWAYS the first line: the natural people, Frizzo as "you"
export*from'/library/toon/lit/kit.js';
import*as K from'/library/toon/lit/kit.js';
const{ink,rr,ov,line,sp}=K;
export const sponge=(c,q=[1,1])=>{c.scale(...q);ink(c,rr(-62,-34,124,68,14),'#FFC531',{lw:5});for(const[x,y,r]of[[-40,-12,6],[-14,8,8],[16,-14,6],[42,10,7],[34,-18,4],[-44,18,4]]){c.fillStyle='#D99A1E';c.fill(ov(x,y,r,r*.8))}};
export const cup=c=>{ink(c,sp([[34,-24],[58,-22],[56,12],[32,14]]),'#4FA9E2',{lw:5});ink(c,rr(-36,-40,72,82,12),'#4FA9E2',{lw:5});line(c,[[-24,-18],[24,-18]],6,'#fff')};
export const box=c=>{ink(c,rr(-120,-96,240,96,8),'#D9A066',{lw:6});ink(c,rr(-132,-112,264,26,6),'#C4864B',{lw:6});ink(c,ov(0,-99,96,9),'#4A2E1E',{lw:4,sh:0})};
