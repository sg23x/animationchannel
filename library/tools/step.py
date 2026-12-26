#!/usr/bin/env python3
"""Keeps every video on the same track. A step only starts when everything before it is there.
python3 library/tools/step.py                             all videos, one line each
python3 library/tools/step.py new 003 juror-7 "Title"     make a new video folder
python3 library/tools/step.py VIDEO                       what is done, what is missing, what is next
python3 library/tools/step.py VIDEO start STEP            may this step start? says STOP if not
python3 library/tools/step.py VIDEO done STEP MIN TOKENS  mark a step finished, with real minutes and tokens
python3 library/tools/step.py VIDEO yes GATE "his words"  write down the owner's yes: pitch, story, rough (the rough film) or video
python3 library/tools/step.py VIDEO redo STEP             go back: this step and all after it are open again
python3 library/tools/step.py VIDEO title "New title"      the owner picked another title
python3 library/tools/step.py VIDEO shelve "why"          stop this video"""
import sys,os,json,glob,shutil,datetime,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import guard
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));V=R+'/videos'
STEPS=['pitch','story','title','voice','scenes','render','check','approval','publish']
NAMES=['Pitch','Story','Title and thumbnail','Script and voice','Scenes','Render','Check','Your approval','Publishing']
FILES={'story':['story.md'],'title':['titles.md'],'voice':['script.json','cast.json','sound.json','timeline.json','tags.json'],'scenes':['scenes/parts.json','thumb.png'],'render':[],'check':['check.md'],'publish':['publish.md']}
GATE={'story':'pitch','voice':'story','scenes':'rough','publish':'video'}   # step: the yes it needs first
now=lambda:datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5,minutes=30))).strftime('%Y-%m-%d %H:%M')
def find(v):
    d=[x for x in sorted(glob.glob(V+'/[0-9]*')) if os.path.basename(x).startswith(v)]
    if len(d)!=1: sys.exit(f'STOP: {len(d)} videos match "{v}"')
    return d[0]
load=lambda d:json.load(open(d+'/status.json'));save=lambda d,s:json.dump(s,open(d+'/status.json','w'),ensure_ascii=False,indent=1)
# title_last: the thumbnail belongs to the title, so it is asked for only at publishing (his words are in status.json)
need=lambda s,q,step:[f for f in FILES.get(q,[]) if not(f=='thumb.png' and s.get('title_last') and step!='publish')]
def missing(d,s,step):
    k=STEPS.index(step);m=[]
    for q in STEPS[:k]:
        if q in('approval',): continue
        # the owner wants title and thumbnail at the very end of this video: "title_last" in status.json holds his words. Nothing is published without them
        if q=='title' and s.get('title_last') and step!='publish': continue
        if q=='pitch':
            if not s['yes'].get('pitch'): m.append("the owner's yes to the pitch")
        elif not s['steps'].get(q,{}).get('done'): m.append(f'step "{q}" is not marked done')
        m+=[f'file {f}' for f in need(s,q,step) if not os.path.exists(f'{d}/{f}')]
    for q,g in GATE.items():
        if STEPS.index(q)<=k and not s['yes'].get(g) and g!='pitch': m.append(f"the owner's yes to the {g}")
    return m
# THE GUARD (owner, 25 December 2026): from video 3 on nobody goes through things, glides or floats. No pass, no render, no check, no yes, no upload. There is no way around it.
def guarded(d,s,step):
    if s.get('no',0)<3 or STEPS.index(step)<STEPS.index('scenes'): return []
    r=guard.state(d);m=[r] if r else []
    if step in('check','approval','publish') and not r:
        t=open(d+'/check.md').read() if os.path.exists(d+'/check.md') else '';ids=json.load(open(d+'/guard.json'))['scenes'];gone=[i for i in ids if not re.search(r'^\|\s*'+re.escape(i)+r'\s*\|[^|]*\w[^|]*\|\s*ok\s*\|',t,re.M|re.I)]
        if gone: m.append(f'check.md, table "Movement": {len(gone)} scenes without "ok" ({", ".join(gone[:8])}{" ..." if len(gone)>8 else ""})')
    return m
# WHISPERS (owner, 25 December 2026): at most 2 in a video, all people together. Counted in the script and the directions, heard in the final recordings.
def whispers(d,s,step):
    if not 3<=s.get('no',0)<900 or step not in('voice','publish') or not os.path.exists(d+'/script.json'): return []
    import subprocess;r=subprocess.run([sys.executable,os.path.dirname(os.path.abspath(__file__))+'/whispers.py',os.path.basename(d)],capture_output=True,text=True)
    return [(r.stderr.strip().splitlines() or ['whispers.py failed'])[-1]] if r.returncode else []
# CLOSING FRAME (owner, 25 December 2026): every video ends with 1 to 3 seconds of "subscribe / follow for more". Long film: shot "close", written by cut.py. Short version: its last card.
def closing(d,s,step):
    if not 3<=s.get('no',0)<900 or STEPS.index(step)<STEPS.index('voice') or not os.path.exists(d+'/timeline.json'): return []
    q=json.load(open(d+'/timeline.json'))[-1];n=q['t1']-q['t0']
    return [] if q['id']=='close' and .99<=n<=3.01 else ['the closing frame of 1 to 3 seconds at the end of timeline.json (shot "close", library/cut.py writes it)']
# TWO VERSIONS (owner, 25 December 2026): every video also gets one tall version under 3 minutes with the whole story, for Reels and Shorts.
# 18:43 the same day: "short version should come after voice is finalised". So it is asked for only when publishing is marked done, not at the check or his yes to the film.
def short(d,s,step):
    if not 3<=s.get('no',0)<900 or step!='publish': return []
    f=d+'/shorts_full/p1.json'
    if not os.path.exists(f): return ['the version under 3 minutes (shorts_full/p1.json, skill shorts)']
    P=json.load(open(f));T={x['id']:x for x in json.load(open(d+'/timeline.json'))};m=[]
    if P['end']>179: m.append(f"the short version is {P['end']:.0f} seconds long, at most 179")
    if not .99<=P['end']-P.get('card',P['end'])<=3.01: m.append('the closing frame of the short version must be 1 to 3 seconds long')
    old=[x['q'] for x in P['shots'] if x['q'] not in T or not T[x['q']]['t0']-.1<=x['f0']<T[x['q']]['t1']]
    if old: m.append(f'the short version does not fit the times of the long film any more ({len(old)} pictures), run shorts.py plan again')
    return m
def nxt(s):
    if s.get('shelved'): return None
    for q in STEPS:
        if q=='pitch' and s['yes'].get('pitch'): continue
        if q=='approval':
            if s['yes'].get('video'): continue
            return q
        if not s['steps'].get(q,{}).get('done'): return q
def wait(s):
    n=nxt(s)
    return n in GATE and not s['yes'].get(GATE[n]) or n=='approval'
a=sys.argv[1:]
if not a:
    for d in sorted(glob.glob(V+'/[0-9]*')):
        if not os.path.exists(d+'/status.json'): continue
        s=load(d);n=nxt(s);print(os.path.basename(d),'|',s['title'],'|','shelved: '+s['shelved'] if s.get('shelved') else 'finished' if not n else ('waiting for the owner, then ' if wait(s) else 'next: ')+NAMES[STEPS.index(n)])
    sys.exit()
if a[0]=='new':
    d=f'{V}/{a[1]}-{a[2]}'
    if os.path.exists(d): sys.exit('STOP: that folder exists')
    shutil.copytree(V+'/_template',d);s=load(d);s.update(no=int(a[1]),title=a[3],started=now());save(d,s);print('made',d);sys.exit()
d=find(a[0]);s=load(d)
if len(a)==1:
    print(s['title']);n=nxt(s)
    for i,q in enumerate(STEPS):
        t=s['steps'].get(q,{});ok=t.get('done') or q=='pitch' and s['yes'].get('pitch') or q=='approval' and s['yes'].get('video')
        print(' ','x' if ok else '>' if q==n else ' ',i,NAMES[i],f"({t['min']} min, {t['tokens']:,} tokens)" if t.get('min') else '')
    for g,y in s['yes'].items(): print('   yes to',g+':',f"\"{y['words']}\" {y['at']}" if y else 'not yet')
    if s.get('shelved'): print('   SHELVED:',s['shelved'])
    elif n: print('NEXT:',NAMES[STEPS.index(n)],'| missing first:',', '.join(missing(d,s,n)) or 'nothing')
    sys.exit()
c=a[1]
if c in('start','done','redo') and (len(a)<3 or a[2] not in STEPS): sys.exit('STOP: steps are '+', '.join(STEPS))
if c=='start':
    m=missing(d,s,a[2])+(guarded(d,s,'scenes') if a[2]=='render' else guarded(d,s,'check') if a[2]=='publish' else guarded(d,s,'scenes') if a[2]=='check' else [])+closing(d,s,'voice' if a[2] in STEPS[4:] else 'pitch')
    if s.get('shelved'): m=['this video is shelved']
    if m: sys.exit('STOP, missing: '+'; '.join(m))
    print('OK to start',a[2])
elif c=='done':
    m=missing(d,s,a[2])+[f'file {f}' for f in need(s,a[2],a[2]) if not os.path.exists(f'{d}/{f}')]+guarded(d,s,a[2])+whispers(d,s,a[2])+short(d,s,a[2])+closing(d,s,a[2])+(['file shorts_full/publish.md'] if a[2]=='publish' and 3<=s.get('no',0)<900 and not os.path.exists(d+'/shorts_full/publish.md') else [])
    if m: sys.exit('STOP, missing: '+'; '.join(m))
    s['steps'][a[2]]=dict(done=now(),min=int(a[3]) if len(a)>3 else 0,tokens=int(a[4]) if len(a)>4 else 0);save(d,s);print('done',a[2],'| dashboard stage',STEPS.index(nxt(s)) if nxt(s) else 9)
elif c=='yes':
    if a[2] not in('pitch','story','rough','video') or len(a)<4: sys.exit('STOP: gates are pitch, story, rough, video, and his words are needed')
    if a[2]=='video' and guarded(d,s,'check'): sys.exit('STOP, missing: '+'; '.join(guarded(d,s,'check')))
    s['yes'][a[2]]=dict(words=a[3],at=now());save(d,s);print('written down: yes to',a[2])
elif c=='redo':
    for q in STEPS[STEPS.index(a[2]):]: s['steps'].pop(q,None)
    if STEPS.index(a[2])<=2: s['yes']['story']=None
    if STEPS.index(a[2])<=3: s['yes']['rough']=None
    s['yes']['video']=None;save(d,s);print('open again from',a[2])
elif c=='title': s['title']=a[2];save(d,s);print('title:',a[2])
elif c=='shelve': s['shelved']=a[2];save(d,s);print('shelved')
else: sys.exit(__doc__)
