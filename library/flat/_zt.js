import*as Z from'/channels/last-to-know/videos/005-autopilot-night/scenes/zoo.js';import*as X from'/library/flat/index.js';
export const SHEETS={
 a:(c,t)=>Z.zoo(c,'out',{t,ring:1},R=>{}),b:(c,t)=>Z.zoo(c,'in',{t},R=>{Z.sultan(R,{t});R.card(.6,0,.6,g=>Z.gus(g,{t}),{sh:1})}),
 d:(c,t)=>Z.zoo(c,'inWide',{t,m:8,piece:1},R=>{Z.sultan(R,{t});R.card(1.2,0,.8,g=>Z.gus(g,{t}),{sh:1});R.card(.6,0,4.6,g=>Z.ruth(g,{t}),{sh:1})}),
 e:(c,t)=>Z.zoo(c,'hatch',{t,m:20,hatch:.6},R=>{}),f:(c,t)=>Z.zoo(c,'hatchLow',{t,m:25,hatch:1},R=>{Z.put(R,'lioness',.9,-2.5,{t,pose:'stand'})}),
 g:(c,t)=>Z.zoo(c,'outDoor',{t,m:12,door:.9},R=>{R.card(2.5,0,4.6,g=>Z.ruth(g,{t}),{sh:1})}),h:(c,t)=>Z.zoo(c,'house',{t,m:0},R=>{R.card(6.0,0,3.8,g=>Z.gus(g,{t,back:1}),{sh:1})}),
 i:(c,t)=>Z.zoo(c,'path',{t,m:27},R=>{Z.put(R,'lioness',2.2,7.2,{t,pose:'stand'})}),j:(c,t)=>Z.zoo(c,'in',{t,m:'day'},R=>{Z.sultan(R,{t});[['lioness',-.2,-2.2],['lioness2',1.6,-1.6],['male',3,-2.2]].forEach(([w,x,z])=>Z.put(R,w,x,z,{t,pose:'lie',h:.8}));R.card(-.9,0,3.9,g=>Z.girl(g,{t,back:1}),{sh:1})}),
 k:(c,t)=>Z.zoo(c,'fromHatch',{t,m:24},R=>{Z.sultan(R,{t})})};
