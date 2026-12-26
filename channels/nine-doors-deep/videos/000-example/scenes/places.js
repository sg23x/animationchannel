// every camera of every place in library/places.js: shots 101 and up, in the order of PLACE_CAMS
import{shot,N,PLACE_CAMS}from'/library/stage.js';import*as PL from'/library/old/places.js';
const BG={fieldDay:0x9fd0dc,river1998:0x1a222c},O={fieldDay:{con:1.05,sat:1.08}};
const ANIM={hallNight:(S,i,k,l)=>{S.lamp(i==2?0:1);S.glow(i==2?1:0);S.door(i==1?.0:0)},garageNight:(S,i,k,l)=>S.swing(i==5?l*3:0),streetNight:(S,i,k)=>{S.beams(i==3||i==5?1:.9);S.lampWin(1);S.kitWin(1);S.carX(0,-4.6);S.carX(1,-11.2)},river1998:(S,i,k,l)=>{S.water(l);S.smoke(l)},table1998:(S,i,k,l)=>S.smoke(l)};
let n=0;for(const p of['hallNight','garageNight','bedroomNight','streetNight','river1998','table1998','fieldDay']){const base=101+10*n++;(PLACE_CAMS[p]||[]).forEach((q,i)=>shot(base+i,(c,l,d)=>{const S=PL[p]();ANIM[p]&&ANIM[p](S,i,l/d,l);c.drawImage(N.render(S.s,N.cam(...q.slice(1)),{con:1.1,sat:1.08,bg:BG[p],...O[p]}),0,0)}))}
// what moves: the front door opens on the night street, the bulb swings, the living room lamp goes off as the cars roll in
const put=(c,S,q,o={})=>c.drawImage(N.render(S.s,N.cam(...q),{con:1.1,sat:1.08,...o}),0,0);
shot(107,(c,l,d)=>{const S=PL.hallNight();S.lamp(1);S.glow(0);S.door(ss(l/d*1.4));put(c,S,[36,.1,1.5,1.9,-.3,1.25,-2.6])});
shot(117,(c,l,d)=>{const S=PL.garageNight();S.swing(l);put(c,S,[46,-.6,1.65,2.7,-.3,1.05,-2])});
shot(137,(c,l,d)=>{const S=PL.streetNight(),k=ss(l/d);S.lampWin(l<d*.5?1:0);S.kitWin(1);S.beams(1);S.carX(0,lerp(-9,1.4,k));S.carX(1,lerp(-16,-5.4,k));put(c,S,[36,-2,2.4,10.5,-1,1.9,-6])});
