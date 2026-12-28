// THE GUARD of the cartoon look: the same hard rule as library/flat/guard.js (owner, 25 December 2026: "These kinds of mistakes can never happen. At any cost."). Looks at every frame as data.
import{look,missing}from'./stage.js';
const r1=v=>v.toFixed(1),over=(a,b,c,d)=>min(b,d)-max(a,c);
const one=(w,add,t)=>{
 w.people.forEach((p,i)=>{const me=p.id;if(p.ok&&!/^(on|in) /.test(p.ok)){return}
  if(w.floor&&!p.on&&!p.ride&&(p.y<w.floor[0]-1||p.y>w.floor[1]+1))add(t,'floats',`${me} stands outside the floor (y ${r1(p.y)}, floor ${w.floor})`);
  if(p.on){const s=w.solids.find(q=>q.id==p.on);if(!s)add(t,'floats',`${me} stands on "${p.on}", but it is not there`);else if(p.x<s.x0-6||p.x>s.x1+6||p.pose!='hop'&&p.pose!='sit'&&abs(p.up-s.h)>10&&!p.hop)add(t,'floats',`${me} stands beside or above ${p.on} (height ${r1(p.up)}, it is ${r1(s.h)} high)`)}
  if(p.pose=='sit'&&!p.baby){const s=w.solids.find(q=>p.x>q.x0-12&&p.x<q.x1+12&&abs(q.y-p.y)<Math.max(60,q.dep+30)&&abs(q.h-(p.seat||0))<16);if(!s)add(t,'floats',`${me} sits on air (seat ${r1(p.seat||0)}, x ${r1(p.x)}, y ${r1(p.y)})`)}
  else w.solids.forEach(q=>{if(q.soft||q.id==p.on)return;if(p.up<q.h-8&&abs(p.y-q.y)<q.dep/2+3&&over(p.x-p.w*.36,p.x+p.w*.36,q.x0,q.x1)>8)add(t,'through',`${me} stands in ${q.id} (x ${r1(p.x)}, y ${r1(p.y)})`)});
  w.people.forEach((u,j)=>{if(j>i&&!u.ok&&!p.on&&!u.on&&abs(u.y-p.y)<16&&abs(u.up-p.up)<60&&abs(u.x-p.x)<(p.w+u.w)*.36)add(t,'through',`${me} and ${u.id} stand inside each other`)})});
 w.props.forEach(q=>{if(q.ok)return;if(q.mv=='held'){const p=w.people.find(a=>a.id==q.by);if(!p)add(t,'floats',`${q.id} is held by ${q.by}, who is not there`);else if(p.h&&!['r','l'].some(k=>p.h[k]&&hypot(p.h[k][0]-q.x,p.h[k][1]-(q.y-q.z))<120*p.s))add(t,'floats',`${q.id} is not in the hand of ${q.by}`)}
  else if(!q.mv&&q.z>6&&!q.on)add(t,'floats',`${q.id} hangs in the air (${r1(q.z)} high). Say on, or mv`);if(q.on){const s=w.solids.find(a=>a.id==q.on)||w.props.find(a=>a.id==q.on)||q.on=='wall';if(!s)add(t,'floats',`${q.id} lies on "${q.on}", but it is not there`);else if(s!==true&&s.x0!=null&&!q.mv&&(q.x<s.x0-14||q.x>s.x1+14||abs(q.z-s.h)>14))add(t,'floats',`${q.id} lies beside or above ${q.on} (height ${r1(q.z)}, it is ${r1(s.h)} high)`)}})};
export const scene=(q,fps=24)=>{const E=new Map,add=(t,k,m)=>{const z=k+m.replace(/[-\d.]+/g,'#');if(!E.has(z))E.set(z,{id:q.id,t:+t.toFixed(2),kind:k,msg:m})},d=q.t1-q.t0,n=max(2,round(d*fps)),L=[],hand=new Set;
 if(missing(q.id))return{id:q.id,E:[{id:q.id,t:0,kind:'crash',msg:'this shot is not drawn'}],hand:[]};
 for(let i=0;i<n;i++)try{L.push(look(q,min(i/fps,d-.001)))}catch(e){return{id:q.id,E:[{id:q.id,t:+(i/fps).toFixed(2),kind:'crash',msg:String(e.stack||e).slice(0,260)}],hand:[]}}
 L.forEach((w,i)=>{const t=i/fps,b=L[i-1];w.notes.forEach(m=>m.startsWith('ERR ')?add(t,'word',m.slice(4)):hand.add(m));w.people.forEach(p=>p.ok&&hand.add(`${p.id}: ${p.ok}`));w.props.forEach(p=>{p.ok&&hand.add(`${p.id}: ${p.ok}`);p.pop&&hand.add(`${p.id} comes or goes: ${p.pop}`)});one(w,add,t);if(!b)return;
  if(hypot((w.cam[0]-b.cam[0]),(w.cam[1]-b.cam[1]))*w.cam[2]>95||abs(Math.log(w.cam[2]/b.cam[2]))>.09)add(t,'camera','the camera jumps inside a shot. A cut is a new shot');
  if(w.solids.length!=b.solids.length)add(t,'pops',`a thing of the place comes or goes (${b.solids.length} before, ${w.solids.length} after)`);else w.solids.forEach((s,j)=>{const o=b.solids[j];if(abs(s.x0-o.x0)>.6||abs(s.y-o.y)>.6)if(!s.soft)add(t,'glides',`${s.id} moves by itself`)});
  const pn=x=>x.map(a=>a.id).sort().join();if(pn(w.people)!=pn(b.people))add(t,'pops',`somebody appears or disappears: before ${pn(b.people)}, now ${pn(w.people)}`);
  for(const x of[w.props,b.props])x.forEach(p=>{if(!p.pop&&!(x===w.props?b:w).props.some(a=>a.id==p.id))add(t,'pops',`${p.id} appears or disappears in the middle of a shot`)});
  w.people.forEach(p=>{const o=b.people.find(a=>a.id==p.id);if(!o)return;const dx=p.x-o.x,dy=p.y-o.y,v=hypot(dx,dy)*fps,wk=p.pose=='walk'||p.pose=='run',me=p.id;
   if(v>2600)add(t,'jumps',`${me} jumps ${r1(v/fps)} px in one picture`);
   if(p.ride){hand.add(`${me} is moved: ${p.ride}`)}else if(!wk&&v>14&&!(o.pose=='walk'||o.pose=='run')&&!(p.up>2||o.up>2))add(t,'glides',`${me} glides ${r1(v)} px a second without walking. Use walk()`);
   if(wk&&o.pose==p.pose&&!p.ok){if(v<20&&!p.ride)add(t,'on the spot',`${me} walks on the spot`);const c=(p.ph-o.ph)*4*p.st,k=abs(c)>.01?hypot(dx,dy*1.6)/abs(c):9;if(v>=20&&(k<.78||k>1.3)&&!p.ride)add(t,'feet slide',`${me}: the feet slide (${k.toFixed(2)} instead of 1). Use walk()`);if(abs(dx)>abs(dy)*1.2&&v>=20&&sign(dx)!=sign(p.t||0))add(t,'wrong view',`${me} walks one way and looks the other way`)}
   if(abs(p.up-o.up)*fps>2600&&!p.ok)add(t,'jumps',`${me} jumps ${r1(abs(p.up-o.up))} px up or down in one picture`);
   if(p.up>4&&!p.on&&!p.ok&&!p.ride&&abs(p.up-o.up)<.02)add(t,'floats',`${me} hangs in the air`);
   if((p.pose=='sit')!=(o.pose=='sit')&&!p.ok)add(t,'jumps',`${me} sits down or gets up in one picture. Cut`);if((p.pose=='lie')!=(o.pose=='lie')&&!p.ok)add(t,'jumps',`${me} lies down or gets up in one picture. Cut`);
   if(p.h&&o.h&&p.back==o.back&&abs(p.t-o.t)<.3)for(const k of['r','l'])if(p.h[k]&&o.h[k]){const m=hypot(p.h[k][0]-o.h[k][0]-dx,p.h[k][1]-o.h[k][1]-dy+(p.up-o.up));if(m>p.H*.3)add(t,'snaps',`${me}: a hand jumps ${r1(m)} px in one picture. Ease it: arms(l,…)`);const E1=p.h['e'+k],E0=o.h['e'+k];if(E1&&E0){const n=hypot(E1[0]-E0[0]-dx,E1[1]-E0[1]-dy+(p.up-o.up));if(n>p.H*.17&&n>m*1.7)add(t,'flips',`${me}: an elbow jumps ${r1(n)} px in one picture, the hand only ${r1(m)}`)}}});
  w.props.forEach(p=>{const o=b.props.find(a=>a.id==p.id);if(!o||p.ok)return;const m=hypot(p.x-o.x,p.y-p.z-o.y+o.z);if(m>.7&&!p.mv&&!o.mv)add(t,'glides',`${p.id} moves by itself`);if(m>190)add(t,'jumps',`${p.id} jumps ${r1(m)} px in one picture`)})});
 return{id:q.id,E:[...E.values()],hand:[...hand],last:L.at(-1),first:L[0]}};
