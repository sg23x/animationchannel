// for all three scene files: import{…}from'./common.js'
export{shot,said,span}from'/library/stage.js';export*from'/library/flat/index.js';
import{youAre,CAM_B,DEFN}from'/library/flat/index.js';youAre('guard');DEFN.lvl=1;
export const go=(a,b,k)=>a.map((v,i)=>lerp(v,b[i],k));                 // slow camera move from camera a to camera b
export const push=(a,k,s=.12)=>{const x=a.slice();for(const i of[0,1,2])x[i]=lerp(a[i],a[i+3],k*s);return x};   // push in towards what the camera looks at
export const C=CAM_B;
export const RAYP=[.55,-4.62];      // Ray behind the glass, s4 to s33
