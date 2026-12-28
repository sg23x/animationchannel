#!/usr/bin/env python3
"""Cartoon look: the tall short version and the teaser, cut out of the finished film with the same voice.
python3 library/toon/short.py VIDEO SET [plan]      SET = shorts_full | teaser. "plan": only p1.json, no sound
Reads SET/plan.json: {"lines":["1","2","5-9"…], "card":2.5, "last":["words","on the card"], "end_yt":"…", "end_ig":"…", "music":["name",-33], "tops":[{"at":"5","t":["BIG","WORDS"],"len":1.6,"y":300}], "view":{"12a":{"cx":900,"z":1.2,"up":0}}, "gap":0.16, "own":[…]}
Needs timeline.json, lines.json and ~/cut/dry_VIDEO.wav from cut.py final (run it first). Writes SET/p1.json and SET/mix.m4a.
THE HARD RULE of cutting (owner, 26 December 2026): only whole lines, every word from its first to its last sound, no picture under 0.8 seconds, no change of picture inside a word, the last word over before the last card. The program stops when a plan breaks it."""
import sys,os,json,math,re,subprocess
import numpy as np,soundfile as sf
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));sys.path.insert(0,R+'/library/tools');import where
d=where.find(sys.argv[1]);S=sys.argv[2];FPS=24;SR=48000;fr=lambda t:round(t*FPS)/FPS;J=lambda f:json.load(open(f'{d}/{f}'))
A=J(S+'/plan.json');TL=[q for q in J('timeline.json') if q['id']!='close'];LN=J('lines.json');L=LN['lines'];ix={l['id']:i for i,l in enumerate(L)};use=[]
for x in A['lines']:
    a,_,b=str(x).partition('-')
    if a not in ix or b and b not in ix: sys.exit(f'STOP: no line {x}')
    use+=range(ix[a],ix[b or a]+1)
if use!=sorted(set(use)) and not A.get('mixed'): sys.exit('STOP: the lines must stand in the order of the film ("mixed":1 allows another order)')
STORY=TL[-1]['t1'];pre,post,gap=.1,.14,A.get('gap',.16)
# runs of lines that follow each other in the film keep their pauses (at most .5 s), between runs a clean cut
seg=[]
for k,i in enumerate(use):
    a,b=L[i]['t0'],L[i]['t1'];nx=L[i+1]['t0'] if i+1<len(L) else STORY;pv=L[i-1]['t1'] if i else 0
    s0=max(a-pre,(pv+a)/2 if i else 0);s1=min(b+post,(b+nx)/2)
    if A.get('hold',{}).get(L[i]['id']): s1=min(nx-.04,b+A['hold'][L[i]['id']])
    if seg and seg[-1]['i1']==i-1 and k and use[k-1]==i-1 and a-pv<=.5: seg[-1].update(i1=i,b=s1)
    else: seg.append(dict(i0=i,i1=i,a=s0,b=s1))
t=0;shots=[];groups=[];C=[]
for g in seg:
    a,b=fr(g['a']),fr(g['b'])
    if b<g['b']-1e-6: b+=1/FPS
    P=[]
    for q in TL:
        x,y=max(a,q['t0']),min(b,q['t1'])
        if y-x>1e-4: P.append([q['id'],x,y,q['t0'],q['t1']])
    # a picture under .8 s: the neighbour of the same run takes its place
    k=0
    while len(P)>1 and k<len(P):
        if P[k][2]-P[k][1]<.8:
            n=k+1 if k==0 or (k+1<len(P) and P[k+1][2]-P[k+1][1]>=P[k-1][2]-P[k-1][1]) else k-1;p=P.pop(k)
            if n>k: P[k].append(('pre',p[2]-p[1]))
            else: P[k-1].append(('post',p[2]-p[1]))
            k=0
        else: k+=1
    x=t
    for p in P:
        ex=sum(e[1] for e in p[5:]);n=p[2]-p[1]+ex;f0,f1=p[1],p[2]
        for kind,e in p[5:]:   # more of the same picture out of the film, if there is some
            if kind=='pre': f0=max(p[3],f0-e)
            else: f1=min(p[4]-.002,f1+e)
        v=A.get('view',{}).get(p[0],{});shots.append(dict(q=p[0],p0=round(x,4),p1=round(x+n,4),f0=round(f0,4),f1=round(f1,4),**v));x+=n
    for i in range(g['i0'],g['i1']+1):
        w=[dict(t=z['t'],s=z['s']-a+t,e=z['e']-a+t) for z in L[i]['words']];cur=[]
        for j,z in enumerate(w):
            cur.append(z);n=sum(len(y['t'])+1 for y in cur);nx=len(w[j+1]['t']) if j+1<len(w) else 99
            if j+1==len(w) or re.search(r'[.?!…]["”]?$',z['t']) or n+nx>24 or len(cur)>=4: groups.append(dict(s=cur[0]['s'],e=cur[-1]['e']+.2,w=cur));cur=[]
        C.append((L[i]['id'],L[i]['t0']-a+t,L[i]['t1']-a+t))
    g.update(a=a,b=b,at=t);t=fr(t+b-a)
for a,b in zip(groups,groups[1:]): a['e']=min(a['e'],b['s']-.01) if b['s']-a['e']<.3 else a['e']
card=fr(t+A.get('tail',.25));shots[-1]['p1']=card;end=fr(card+A.get('card',2.5));tops=[]
# "own":[{"at":"115","word":"what","x":"115t"}]: from this word on a picture that is only in the short version (shot id x in the scenes, not in the film)
for o in A.get('own',[]):
    a,b=[(s,e) for i,s,e in C if i==str(o['at'])][0];w=[z for g in groups for z in g['w'] if a-.2<=z['s']<=b and re.sub(r'\W','',z['t'].lower())==o['word']][0]['s'];c=fr(w-.03)
    k=[k for k,s in enumerate(shots) if s['p0']<c<s['p1']][0];s=shots[k];e=s['p1'];s.update(f1=round(s['f0']+(s['f1']-s['f0'])*(c-s['p0'])/(e-s['p0']),4),p1=c);shots.insert(k+1,dict(q=s['q'],x=o['x'],p0=c,p1=e,f0=0,f1=round(e-c,4),**o.get('view',{})))
at={i:s for i,s,_ in C}
for h in A.get('tops',[]): s=at[str(h['at'])]+h.get('d',0);tops.append(dict(s=max(0,s),e=max(0,s)+h.get('len',1.6),t=h['t'],y=h.get('y',300),size=h.get('size',92),col=h.get('col','#FFD93B')))
m=[f"{s['q']} only {s['p1']-s['p0']:.2f} s" for s in shots if s['p1']-s['p0']<.79]
m+=[f"the line {i} ends after the last picture" for i,_,e in C if e>card-.05]
for s in shots[1:]:
    for g in groups:
        for w in g['w']:
            if w['s']+.06<s['p0']<w['e']-.06: m.append(f"the picture changes to {s['q']} inside the word \"{w['t']}\"")
if S=='teaser' and not 25<=end<=45: m.append(f'the teaser has {end:.1f} s, it must be 25 to 45')
if S=='shorts_full' and end>178.5: m.append(f'{end:.1f} s, at most 178')
P=dict(n=1,of=1,end=end,card=card,top='',recap='',end_yt=A.get('end_yt','SUBSCRIBE FOR MORE'),end_ig=A.get('end_ig','FOLLOW FOR MORE'),last=A.get('last',[]),shots=shots,groups=groups,tops=tops,boxes=[],mode=LN['mode']);json.dump(P,open(f'{d}/{S}/p1.json','w'),ensure_ascii=False)
D=[s['p1']-s['p0'] for s in shots];print(f"{S}: {end:.1f} s | {len(shots)} pictures, {min(D):.2f} to {max(D):.2f} s, mean {sum(D)/len(D):.2f} | {len(seg)} pieces, {len(use)} lines | slower than the film: "+(', '.join(f"{s['q']} {(s['f1']-s['f0'])/(s['p1']-s['p0']):.2f}" for s in shots[:-1] if (s['f1']-s['f0'])/(s['p1']-s['p0'])<.97) or 'none'))
if m: print('STOP:\n  '+'\n  '.join(m[:20]));sys.exit(1)
if 'plan' in sys.argv: sys.exit()
dry,_=sf.read(os.path.expanduser('~/cut/dry_'+where.tag(d)+'.wav'),dtype='float32');N=int(end*SR);o=np.zeros(N+SR,np.float32)
for g in seg:
    x=dry[int(g['a']*SR):int(g['b']*SR)].copy();n1,n2=int(.03*SR),int(.06*SR);x[:n1]*=np.linspace(0,1,n1,dtype=np.float32);x[-n2:]*=np.linspace(1,0,n2,dtype=np.float32);i=int(g['at']*SR);o[i:i+len(x)]+=x
if A.get('music'):
    n,db=A['music'][:2];f=[p for p in(f'{d}/audio/sfx/{n}.mp3',f'{d}/audio/sfx/{n}.wav',f'{R}/library/sounds/music_{n}.mp3',f'{R}/library/sounds/{n}.mp3') if os.path.exists(p)][0]
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32);y=np.tile(x,math.ceil(N/len(x)))[:N].copy()*(10**(db/20)/math.sqrt(float((x**2).mean())+1e-9));k=int(.3*SR);y[:k]*=np.linspace(0,1,k);k=int(1.2*SR);y[-k:]*=np.linspace(1,0,k);o[:N]+=y
r=os.path.expanduser('~/cut/short.wav');sf.write(r,np.clip(o[:N],-1,1),SR,subtype='FLOAT')
subprocess.run(['ffmpeg','-y','-v','error','-i',r,'-af','loudnorm=I=-14.5:TP=-1.3:LRA=11','-ar',str(SR),'-ac','2','-c:a','aac','-b:a','192k',f'{d}/{S}/mix.m4a'],check=True);print('sound ready')
