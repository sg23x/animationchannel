// PROMISE AND PICTURE: a picture that says "both bend over the suitcase" must have a body that bends. Used by acts.py. Not the guard: this looks for what is MISSING, the guard for what cannot be.
// The promise = the words of shots.md (see) or S.does('bend',{who,to}) in the scene. The measure = the people themselves, in the world, before the camera: a camera move is never acting.
// It only warns. A held pose is fine: S.still('why'). It cannot see faces, timing or whether something is funny: look at the strip.
import{look}from'./stage.js';
const V={bend:/\b(bends?|bending|ducks?|ducking|stoops?|leans?|leaning|bows?|crouch\w*)\b/i,squeeze:/\b(squeez\w*|press(es|ing)?|crush\w*|grips?|pinch\w*)\b/i,'look up':/\blooks? up\b|\blifts (his|her|your|the) head\b/i,reach:/\b(reach\w*|grabs?|takes?|picks? up|puts?|push(es)?|pulls?|throws?|catch\w*)\b/i,walk:/\b(walks?|runs?|running|walking)\b/i};
const d2=(a,b)=>hypot(a[0]-b[0],a[1]-b[1]),span=L=>{let m=0;for(const a of L)for(const b of L)m=max(m,d2(a,b));return m};
const need={
 bend:(T,H)=>{const v=T.filter(p=>p.hd&&p.hip).map(p=>[(p.hd[0]-p.hip[0])/p.H,(p.hd[1]-p.hip[1])/p.H]);if(!v.length)return null;const m=span(v),bent=T.some(p=>abs(p.lean)>.2||p.dip>.25||p.pose=='crouch'),drop=span(T.filter(p=>p.hip).map(p=>[0,p.hip[1]/p.H]));return m>=.07||bent||drop>.07?0:`the upper body moves ${(m*100).toFixed(1)}% of his height against the hips (7% is a small bend). Looking down is not bending: ACT.bend`},
 'look up':T=>T.some(p=>p.pitch>.3||p.look&&p.look[1]<-.45)?0:'neither the head goes back (pitch) nor the eyes go up',
 reach:T=>{const v=['r','l'].map(k=>span(T.filter(p=>p.h&&p.h[k]&&p.hip).map(p=>[(p.h[k][0]-p.hip[0])/p.H,(p.h[k][1]-p.hip[1])/p.H])));return max(...v)>=.08?0:`no hand moves against the body (${(max(...v)*100).toFixed(1)}% of his height). ACT.grab or ACT.hands`},
 walk:T=>T.some(p=>p.pose=='walk'||p.pose=='run')?0:'nobody has the pose walk or run'};
const squeeze=(L,to)=>{const ids=[...new Set(L.flatMap(w=>w.props.filter(p=>p.sq!=null&&(!to||p.id==to)).map(p=>p.id)))],why=[];if(!ids.length)return'nothing gives way: no thing with sq (S.prop(…,{sq:g.sq(l)}))'+(to?` called ${to}`:'');
 for(const id of ids){const Q=L.map(w=>[w,w.props.find(p=>p.id==id)]).filter(q=>q[1]),s=Q.map(q=>q[1].sq),m=max(...s);if(m-min(...s)<.08&&m<.08){why.push(`${id} keeps its shape`);continue}
  const near=Q.filter(q=>q[1].sq>m*.8).some(([w,p])=>w.people.some(a=>a.h&&['r','l'].some(k=>a.h[k]&&hypot(a.h[k][0]-p.x,a.h[k][1]-(p.y-p.z))<(p.r||90)+12)));if(near)return 0;why.push(`${id} gives way, but no hand is on it at that moment`)}return why.join('; ')};
export const check=q=>{const d=q.t1-q.t0,n=max(12,round(d*15)),w0=look(q,min(.04,d/2)),U=[...Array(n)].map((_,i)=>d*(i+.5)/n).concat(w0.marks).filter(t=>t>=0&&t<d).sort((a,b)=>a-b),L=U.map(t=>look(q,t)),see=q.see||'',P=[],W=[],eyes=[];
 for(const v in V)if(V[v].test(see))P.push({v,said:see.match(V[v])[0]});for(const u of w0.does)if(!P.some(p=>p.v==u.v&&!u.who))P.push(u);
 const still=L.map(w=>w.still).find(Boolean),cam=w0.cw?w0.cw.kind:'old';
 for(const p of P){if(still){eyes.push(`"${p.v}" promised, but on purpose still: ${still}`);continue}const ids=[...new Set(L.flatMap(w=>w.people.filter(a=>!a.baby&&(!p.who||a.id==p.who)).map(a=>a.id)))];
  if(p.v=='squeeze'){const r=ids.length?squeeze(L,p.to):null;r===null?eyes.push('"squeeze": nobody I can measure (a big hand?)'):r&&W.push(`"${p.said||p.v}": ${r}`);continue}if(!need[p.v]){eyes.push(`"${p.v}": I have no measure for it`);continue}
  const R=ids.map(i=>[i,need[p.v](L.map(w=>w.people.find(a=>a.id==i)).filter(Boolean))]).filter(r=>r[1]!==null);if(!R.length){eyes.push(`"${p.said||p.v}": nobody I can measure (a big hand, a crowd, a thing?)`);continue}
  // "both": everybody. Otherwise one is enough
  const all=/\bboth\b/i.test(see)&&p.v=='bend'&&!p.who,bad=R.filter(r=>r[1]);if(all?bad.length:bad.length==R.length)for(const[i,m]of all?bad:bad.slice(0,1))W.push(`"${p.said||p.v}": ${i}: ${m}`)}
 return{id:q.id,promises:P.map(p=>p.v),warn:[...new Set(W)],eyes,cam,why:w0.cw?.why||''}};
