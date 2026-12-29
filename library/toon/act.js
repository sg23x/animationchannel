// ACTING (30 December 2026): timed performances for people of the cartoon look. handbook/08_DRAWING.md, "Acting". Runnable: library/toon/acting/videos/example/scenes/a.js
// In a scene:  import*as K from'./kit.js';const{ACT}=K;     (lit/kit.js gives ACT to every film)
// Everything is a plain function of l, the second in the shot. Nothing is remembered from picture to picture, so a jump to a frame gives the same frame as playing up to it.
// Nothing here loops and nothing moves by itself: after its last key a track stands still. A held pose is a choice, not a fault.
export const EASE={ss:k=>k*k*(3-2*k),lin:k=>k,in:k=>k*k,out:k=>1-(1-k)*(1-k),snap:k=>1-(1-k)**4,back:k=>1+2.2*(k-1)**3+1.2*(k-1)**2};
const num=(a,b,k)=>typeof a=='number'?a+(b-a)*k:a.map((v,i)=>typeof v=='number'?v+((b[i]??v)-v)*k:k<.5?v:b[i]);
const seg=(l,K)=>{let i=0;while(i<K.length-1&&l>=K[i+1][0])i++;const T=min(K[i][2]??.2,(K[i+1]?.[0]??1e9)-K[i][0]);return[i,!i||T<=0?1:clamp((l-K[i][0])/T),K[i][3]||'ss']};
// track(l,[[0,0],[.5,.4,.35,'back'],[1.4,0]])   keys = [second it STARTS to change, new value, how long the change takes (.2), ease]. Between the keys it holds exactly.
// Numbers and lists of numbers. A change is always finished before the next key begins, so nothing ever snaps.
export const track=(l,K)=>{const[i,u,e]=seg(l,K);return u>=1?K[i][1]:num(K[i-1][1],K[i][1],EASE[e](u))};
// the same for a hand (gesture names, [x,y,angle,kind], at(…)) and for a face
export const hands=(l,K)=>{const[i,u,e]=seg(l,K);return u>=1?K[i][1]:{a:K[i-1][1],b:K[i][1],k:EASE[e](u),e:1}};
export const face=(l,K)=>{const[i,u]=seg(l,K.map(q=>[q[0],q[1],q[2]??.13]));return u>=1?K[i][1]:[K[i-1][1],K[i][1],u]};
// a hand that goes to a real place in the world and stays there, whatever the body does (lean, dip, mirrored, any size). Without a the fingers point over the thing, from the side the arm comes from. to = the name of what it touches: the guard then says "reach" when the hand does not arrive
export const at=(px,py,o={})=>({w:[px,py],ang:o.a,kind:o.kind||'grip',el:o.el,to:o.to});
// perform(l,{mood:[[0,'ok'],[1.2,'shock']],lean:[[0,0],[1.2,-.1,.12]],r:[[0,'down'],[.4,at(640,690,{to:'cloud'}),.3]],talk:voice(S)})  →  what S.person takes.
// Every list of keys becomes its value at second l; everything else goes through as it is (talk, seat, roll, back …)
export const perform=(l,P)=>{const o={};for(const k in P){const v=P[k];o[k]=Array.isArray(v)&&Array.isArray(v[0])&&typeof v[0][0]=='number'&&v[0].length>1&&!['held','grip'].includes(k)?(k=='mood'?face:k=='r'||k=='l_'?hands:track)(l,v):v}return o};
// puts movements on top of each other: lean, dip, nod … are added, everything else of the later one wins
const SUM=['lean','dip','nod','tilt','hunch','hipx','pitch','t'];
export const add=(...L)=>L.reduce((a,b)=>{const o={...a};for(const k in b||{})o[k]=SUM.includes(k)&&typeof a[k]=='number'?a[k]+b[k]:b[k];return o},{});
// ---------- the clock of a performance
// beats(S,[['look',.35],['reach',.35],['press',.35,{at:said(S,'squeeze')}],['laugh',.8,{min:.6}]])  →  {look:0, reach:…, press:…, laugh:…, len:{…}, tight}
// Names with their natural length. at = a cue (a word, a sound) it must start on. The LAST beat is the payoff: a short shot shortens the others first and never goes under its min; a long shot gives it all the time that is left, as a hold, nothing is repeated.
export const beats=(S,L)=>{const d=S.d,n=L.length,T=L.map(q=>q[1]),st=[],cue=L.map(q=>q[2]?.at!=null?clamp(q[2].at,0,d):null),F=[0];cue.forEach((c,i)=>{if(c!=null&&i)F.push(i)});let tight=1;
 F.forEach((i,g)=>{const e=F[g+1]??n,a=cue[i]??0,b=e<n?cue[e]:d,A=max(0,b-a),last=e==n,mn=last?min(L[n-1][2]?.min??min(.5,T[n-1]),A):0,I=[];for(let j=i;j<e;j++)I.push(j);const sum=I.reduce((s,j)=>s+T[j],0);
  if(sum<=A)T[!last&&g==0?i:e-1]+=A-sum;                                    // time left: before the first cue it waits at the start, else the last beat holds
  else if(!last){const k=A/sum;tight=min(tight,k);for(const j of I)T[j]*=k}
  else{const rest=sum-T[n-1],want=max(mn,min(T[n-1],A-rest*.7)),k=rest?min(1,max(0,(A-want)/rest)):1;if(rest)tight=min(tight,k);for(const j of I)T[j]=j==n-1?A-rest*k:T[j]*k;if(!rest)tight=min(tight,A/sum)}
  let t=a;for(const j of I){st[j]=t;t+=T[j]}});
 const o={len:{},end:d,tight};L.forEach(([k],i)=>{o[k]=st[i];o.len[k]=T[i];S.marks.push(st[i],min(d,st[i]+T[i]*.5))});S.marks.push(d-.03);if(tight<.55)S.note(`TIGHT: only ${Math.round(tight*100)}% of the time the movement needs. Leave a beat out or make the picture longer`);return o};
// ---------- ready performances. Each gives keys for perform or numbers for add. Take one where the story earns it, never as decoration
// a look to the side: the eyes go first, one brow rises, then a one-sided smile, then the eyes are back on the target: decided.
// target, aside = places in the world. t0 begins, t1 = the decision
export const scheme=(t0,t1,target,aside,o={})=>{const m=lerp(t0,t1,.34),b=lerp(t0,t1,.72),k=o.brow??1;return{eye:[[0,o.from||target],[t0,target,.12],[m,aside,.12,'snap'],[b,target,.14]],brows:[[0,[0,0]],[t0+.06,[0,k],.16],[b+.05,[k*.15,k*.7],.16]],mood:[[0,o.mood||'ok'],[m,o.wary||'sus'],[b+.04,'smirk',.18]],tilt:[[0,0],[b+.06,o.tilt??.05,.2]]}};
// reach, grip, press, let go. hand = keys for r or l_; press(l) 0..1 = how hard; squash(l) = [sx,sy] for the thing; sq(l) for S.prop({sq}). give = the thing gives way downwards (px) and the hand goes with it
export const grab=(b,px,py,o={})=>{const G=(x,y,k)=>at(x,y,{a:o.a,kind:k,el:o.el,to:o.to}),g=o.give??8,K=[[0,o.from||'down'],[b.reach,G(px-(o.side||1)*(o.gap??34),py-(o.up??14),'open'),o.T??(b.grip-b.reach)*.9],[b.grip,G(px,py,'grip'),min(.12,(b.press-b.grip)*.8)],[b.press,G(px,py+g,'grip'),.14,'out']];if(b.release!=null){K.push([b.release,G(px,py,'grip'),.12]);K.push([b.release+.14,o.then||'down',.3])}
 const press=l=>track(l,[[0,0],[b.press,1,.16,'back'],...(b.release!=null?[[b.release,0,.26,'back']]:[])]);return{hand:K,press,sq:l=>.3*press(l),squash:l=>[1+.16*press(l),1-.3*press(l)]}};
// a shock goes through the body in this order: shoulders, head, knees and back, and last what the hand holds. rec = when he has himself under control again. Numbers: body for add(), thing {dy,rot} for what he holds
export const flinch=(l,t,o={})=>{const k=o.k??1,d=o.dir??-1,rec=o.rec??t+.75,T=o.T??.42;return{body:{hunch:k*track(l,[[0,0],[t,1,.07,'out'],[rec,0,T]]),nod:k*track(l,[[0,0],[t+.03,1.1,.09,'out'],[rec+.06,0,T]]),dip:k*track(l,[[0,0],[t+.05,o.dip??.34,.12,'out'],[rec+.1,0,T]]),lean:k*d*track(l,[[0,0],[t+.05,.1,.12,'out'],[rec+.08,0,T]])},thing:{dy:k*track(l,[[0,0],[t+.11,46,.16,'back'],[rec+.18,0,T]]),rot:k*track(l,[[0,0],[t+.11,.3,.18,'back'],[rec+.18,o.end??0,T]])}}};
// both feet stay, the knees give, the hips go back, the upper body comes over: towards dir (1 = right side of the picture). The head goes first. Second person: the same with a later t and another k
export const bend=(l,t,o={})=>{const k=o.k??1,d=o.dir??1,T=o.T??.42,up=o.up,Z=(a,dt=0,e='ss')=>track(l,[[0,0],[t+dt,a,T,e],...(up!=null?[[up+dt,0,T]]:[])]);return{lean:d*Z(.46*k,.05,'back'),dip:Z(.42*k,.05),hipx:-d*Z(20*k,.03),nod:Z(.9*k),pitch:-Z(.25*k)}};
// he sees it, does not understand, looks away, stands there … and understands. After t+see+pause nothing moves any more: the silent hold is the joke. snap = the second the hold begins to count
export const doubleTake=(t,thing,away,o={})=>{const s=t+(o.see??.34),q=s+(o.pause??.55);return{snap:q,keys:{eye:[[0,away],[t,thing,.16],[s,away,.2],[q,thing,.09,'snap']],mood:[[0,o.mood||'ok'],[q,o.shock||'shock',.08]],hunch:[[0,0],[q+.02,.45,.09,'out']],lean:[[0,0],[q+.02,(o.dir??-1)*.05,.1,'out']]}}};
// three ways to listen that do not look like each other. side: where the speaker stands, 1 = right
export const listen=(kind,side=1)=>({in:{t:side*.45,lean:side*.09,nod:.25,r:side>0?'down':'chin',l_:side>0?'chin':'down'},closed:{t:side*.3,lean:-side*.05,tilt:-side*.05,r:'cross',l_:'cross'},hip:{t:side*.38,tilt:side*.08,[side>0?'l_':'r']:'hip',[side>0?'r':'l_']:'down'}})[kind];
// how a hearty laugh shakes the shoulders: three times, smaller each time, then quiet
export const chuckle=(l,t,k=1)=>{const u=(l-t)/.2;return u<=0||u>=3?{}:{hunch:k*.4*(1-u/3)*sin(u%1*Math.PI),nod:-k*.35*(1-u/3)*sin(u%1*Math.PI)}};
