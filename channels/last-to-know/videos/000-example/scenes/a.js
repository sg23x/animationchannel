import{shot,N,T,soft,vig,dust,shafts,once,face2,nightKitchen,livingNight,lightRoom,page,ui}from'/library/stage.js';
// 1. a room from a new angle, "you" at the table
shot(1,(c,l,d)=>{const S=nightKitchen(),k=ss(l/d),cam=N.cam(40,lerp(-1.9,-1.7,k),1.95,lerp(2.3,2.1,k),.2,.95,-.5);S.you.m.position.set(-.02,.9,.9);face2(S.you.m,cam);S.you.draw(g=>youBack(g,{t:l,r:.7}));S.scr.draw(g=>ui(g,0));c.drawImage(N.render(S.s,cam,{con:1.12,sat:1.08}),0,0);soft(c,1500,260,460,'255,170,80',.2);dust(c,l,40,'#BFE0FF',[330,120,760,640]);vig(c,.5)},{fi:.6});
// 2. Dan at the window, lamp on
shot(2,(c,l,d)=>{const S=livingNight(),k=ss(l/d);lightRoom(S,0,false);const cam=N.cam(30,1.5,1.5,lerp(1.4,1.2,k),-.5,1.2,-2);S.dad.m.position.set(-.47,.975,-1.55);face2(S.dad.m,cam);S.dad.draw(g=>at(g,750,1930,0,1,()=>dadBack(g,{t:l,reach:.2,rim:.3})));c.drawImage(N.render(S.s,cam,{con:1.1,sat:1.08}),0,0);soft(c,700,300,560,'255,180,100',.25);vig(c,.6)});
// 3. a 2D close-up: camera drifts over the newspaper
shot(3,(c,l,d)=>{const k=ss(l/d);c.fillStyle='#0C1016';c.fillRect(0,0,1920,804);at(c,960,402,-.02,lerp(1.5,1.7,k),()=>c.drawImage(page(),-1200,-700));vig(c,.6)},{fo:.4});
