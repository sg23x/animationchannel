#!/usr/bin/env python3
"""THE TESTS OF THE ACTING LIBRARY (about 1 minute). Run after every change of library/toon/.   python3 library/toon/acting/test.py
Pictures: videos/example (six performances), videos/reel (pictures of ltk-009 with acting), videos/evidence (promises kept and broken). Writes nothing into the repo."""
import sys,os,json,shutil,tempfile,subprocess
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))));sys.path[:0]=[R+'/library/tools',R+'/library/toon'];import film
from playwright.sync_api import sync_playwright
V='library/toon/acting/videos/';F=[]
def ok(name,good,why=''): print(('ok    ' if good else 'FAIL  ')+name+('' if good and not why else f'   {why}'),flush=True);good or F.append(name)
SEEK="""async()=>{const h=async s=>Array.from(new Uint8Array(await crypto.subtle.digest('SHA-1',new TextEncoder().encode(s)))).join(),bad=[];let n=0;for(const id of window.TL){const T=[.1,.3,.5,.7,.9],a=[];for(const u of T)a.push(await h(still(id,u)));for(const i of[3,0,4,2,1]){n++;if(await h(still(id,T[i]))!=a[i])bad.push(id+'@'+T[i])}}return[n,bad]}"""
FACT="""async()=>{const S=await import('/library/toon/stage.js');S.LOOK.frame=FR;const o={contact:0,n:0,feet:0,eyes:[],lock:[],crop:[]};for(const q of S.lines()){if(S.missing(q.id))continue;const d=q.t1-q.t0,n=40;let f0=null,c0=null;for(let i=0;i<n;i++){const w=S.look(q,d*(i+.5)/n);if(w.cw?.kind=='lock'){c0??=w.cam;if(Math.max(...w.cam.map((v,j)=>Math.abs(v-c0[j])))>1e-9||w.sh[0]||w.sh[1])o.lock.push(q.id)}
 for(const p of w.people){for(const u of p.touch){o.n++;const h=p.h[u.sd>0?'r':'l'];o.contact=Math.max(o.contact,Math.hypot(h[0]-u.w[0],h[1]-u.w[1]))}if(p.eye&&p.hd){const a=p.eye[0]-p.hd[0],b=p.eye[1]-p.hd[1];if(Math.hypot(a,b)>60&&(a*p.look[0]+b*p.look[1])/Math.hypot(a,b)/(Math.hypot(...p.look)||1)<.995)o.eyes.push(q.id+' '+p.id)}
  if(p.pose=='stand'&&p.f){f0??={};const k=[...p.f.r,...p.f.l];f0[p.id]??=k;o.feet=Math.max(o.feet,...k.map((v,j)=>Math.abs(v-f0[p.id][j])))}
  if(w.cw){const[x,y,z]=w.cam,h=p.hd;if(h&&(Math.abs(h[0]-x)+h[2]>960/z||Math.abs(h[1]-y)+h[2]*1.2>540/z))o.crop.push(q.id+' '+p.id)}}}}for(const k of['eyes','lock','crop'])o[k]=[...new Set(o[k])];return o}"""
# any body, any lean, mirrored, turned: the hand is at the place, in the numbers and in the drawing (the places are within reach; too far away is the guard's "reach", see selftest)
BODY="""async()=>{const S=await import('/library/toon/stage.js'),A=await import('/library/toon/act.js');let m=0,n=0,held=0;const c=new OffscreenCanvas(1920,1080).getContext('2d');for(const as of['you','mom','dad','gran','gramps','friend'])for(const age of as=='you'?[4,9,11,16]:[null])for(const s of[.8,1.16])for(const flipX of[0,1])for(const lean of[-.4,0,.35])for(const dip of[0,.6])for(const[h,sd]of[['r',1],['l_',-1]]){S.W.on=1;S.W.people=[];S.W.props=[];const T=new S.Stage(c,.4,2,'x');const sz=s*T.size,H=S.measure({...S.CAST[as],...(age?{age}:{})}).H*sz,px=960+(flipX?-1:1)*sd*H*.17+lean*H*.4*1,py=950-H*.5+dip*H*.1;T.person('a',960,950,{as,...(age?{age}:{}),s,flipX,lean,dip,rot:.05,[h]:A.at(px,py),grip:{id:'t',h:h[0],f:()=>{}}});T.cam([960,540,1]);T.items.forEach(i=>i.f(c));const p=S.W.people[0],k=p.h[h[0]],t=S.W.props[0];n++;m=Math.max(m,Math.hypot(k[0]-px,k[1]-py));held=Math.max(held,Math.hypot(k[0]-t.x,k[1]-(t.y-t.z)));S.W.on=0}return[n,m,held]}"""
BEATS="""async()=>{const A=await import('/library/toon/act.js'),o=[];for(const d of[1,1.6,2.57,4,9])for(const at of[null,.4]){const S={d,marks:[],note:()=>{}},b=A.beats(S,[['a',.4],['b',.4,at?{at}:{}],['c',.5],['pay',.8,{min:.4}]]);o.push([d,at,b.len.pay,Math.abs(b.pay+b.len.pay-d)<1e-6,b.a<=b.b&&b.b<=b.c&&b.c<=b.pay,at==null||b.b==at])}return o}"""
with sync_playwright() as p:
    for v in('example','reel','evidence'):
        b,g,bad=film.page(p,V+v);E=[e for s in g.evaluate('guard(0,99)') for e in s['E']];ok(f'{v}: guard, every frame',not E and not bad and not g.evaluate('err'),str((E+bad)[:2]) if E or bad else '')
        if v!='evidence':
            n,q=g.evaluate(SEEK);ok(f'{v}: a jump to a frame gives the same frame ({n} pictures)',not q,' '.join(q))
            # with automatic framing on top: frame.py of a copy
            t=tempfile.mkdtemp();sys.argv=['x'];fr=json.loads(os.environ.get('FR','null'));o=g.evaluate(FACT.replace('FR','null'));ok(f'{v}: hands arrive ({o["n"]} contacts, farthest {o["contact"]:.2f} px)',o['n']>0 and o['contact']<2);ok(f'{v}: feet stay (farthest {o["feet"]:.2f} px)',o['feet']<.01);ok(f'{v}: eyes go to their place',not o['eyes'],' '.join(o['eyes']));ok(f'{v}: a locked camera is locked',not o['lock'],' '.join(o['lock']));ok(f'{v}: no head is cut',not o['crop'],' '.join(o['crop']))
        else:
            T={x['id']:x for x in g.evaluate('acts([])')};ok('evidence: broken promises warn, kept ones do not',all(bool(x['warn'])==i.startswith('bad') for i,x in T.items()),str({i:x['warn'] for i,x in T.items() if bool(x['warn'])!=i.startswith('bad')} or ''))
        if v=='example':
            n,m,h=g.evaluate(BODY);ok(f'{n} bodies: sizes, mirrored, leaning, knees bent: hand at its place ({m:.2f} px), thing in the hand ({h:.2f} px)',m<2 and h<.01);B=g.evaluate(BEATS);ok('beats: the payoff keeps its time in short and long pictures, the cue is exact',all(x[2]>=.39 and x[3] and x[4] and x[5] for x in B),str([x for x in B if not(x[2]>=.39 and x[3] and x[4] and x[5])] or ''))
        b.close()
    # automatic framing: a copy of the example inside library/toon (only there the page finds it), thrown away again
    c=R+'/'+V+'tmp_frame';shutil.rmtree(c,ignore_errors=True);shutil.copytree(R+'/'+V+'example',c)
    try:
        r=subprocess.run([sys.executable,R+'/library/toon/frame.py',V+'tmp_frame'],capture_output=True,text=True);t=open(c+'/scenes/frame.js').read();fr=json.loads(t[t.index('{'):t.rindex('}')+1]);b,g,bad=film.page(p,V+'tmp_frame');o=g.evaluate(FACT.replace('FR',json.dumps(fr)));b.close();ok(f'automatic framing: {len(fr)} pictures closer, still locked, no head cut',len(fr)>0 and not o['lock'] and not o['crop'],' '.join(o['lock']+o['crop']))
    finally: shutil.rmtree(c,ignore_errors=True)
print(f'\n{"ALL GOOD" if not F else str(len(F))+" FAILED: "+"; ".join(F)}');sys.exit(1 if F else 0)
