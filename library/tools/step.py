#!/usr/bin/env python3
"""Keeps every video on the same track. A step only starts when everything before it is there.
VIDEO is the channel and the number: ltk-004, ndd-001 (library/tools/where.py)
python3 library/tools/step.py [CHANNEL]                   all videos, one line each
python3 library/tools/step.py new ltk-005 juror-7 "Name"  make a new video folder
python3 library/tools/step.py VIDEO                       what is done, what is missing, what is next
python3 library/tools/step.py VIDEO start STEP            may this step start? says STOP if not
python3 library/tools/step.py VIDEO done STEP MIN TOKENS  mark a step finished, with real minutes and tokens
python3 library/tools/step.py VIDEO no GATE "his words"   he did not say yes to pitch, story or script: the team does this step again, only a new round counts
python3 library/tools/step.py VIDEO yes GATE "his words"  write down the owner's yes: pitch, title (title and thumbnail, before the story), story, script or rough (the rough film, the last one before both films are finished)
python3 library/tools/step.py VIDEO autopilot "his words"  only when he said the word: the team may pass pitch, story, script and rough film for this one video
python3 library/tools/step.py VIDEO team GATE "why"        on autopilot: the team passes pitch, story, script or rough. Reads the newest round in team.md
python3 library/tools/step.py VIDEO redo STEP             go back: this step and all after it are open again
python3 library/tools/step.py VIDEO title "New title"      the owner picked another title
python3 library/tools/step.py VIDEO shelve "why"          stop this video"""
import sys,os,json,glob,shutil,datetime,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import guard,where,thumb_prompt,wave_stage
STEPS=['pitch','story','script','voice','scenes','render','check','final','publish']
NAMES=['Pitch','Story','Script','Free voices and rough film','Scenes','Render','Check','Final voices and short version','Publishing']
FILES={'story':['story.md'],'script':['script.json'],'voice':['cast.json','sound.json','timeline.json','tags.json'],'scenes':['scenes/parts.json'],'render':[],'check':['check.md'],'publish':['titles.md','thumb.png','publish.md']}   # facts.md comes with the story in a channel that tells true stories (channel.json, "facts")
files=lambda d,q:FILES.get(q,[])+(['facts.md'] if q=='story' and where.channel(d)['facts'] else [])
# title and thumbnail prompt come first (28 December 2026, all channels; the picture is his, from ChatGPT). What was here before, "last" of 26 December, no longer counts: title and thumbnail come last (owner, 26 December 2026, 18:04: "will be decided before publishing (always, make it a rule)"): after both versions are finished, before the upload
GATE={'story':'pitch','script':'story','voice':'script','scenes':'rough'}   # step: the yes it needs first. After the rough film no yes is needed until both films are finished (owner, 27 December 2026: "i will only say yes to rough film"). Going public still needs his yes in chat
now=lambda:datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5,minutes=30))).strftime('%Y-%m-%d %H:%M')
def find(v):
    return where.find(v)
load=lambda d:json.load(open(d+'/status.json'));save=lambda d,s:json.dump(s,open(d+'/status.json','w'),ensure_ascii=False,indent=1)
needs=lambda d,s,g:g!='script' or where.since(d,'team') or bool(s.get('autopilot'))   # his yes to the script and the rounds of the team: from the video in channel.json on ("team", owner, 27 December 2026, 4:59 am)
ready=lambda s,q:bool(s['steps'].get(q,{}).get('done') or q=='script' and s['steps'].get('voice',{}).get('done') or q=='final' and s['steps'].get('publish',{}).get('done'))   # until video 3 the script belonged to the step "voice", until 27 December 2026 the final voices to "publish"
# THE WAVE (28 December 2026, branch title-waves): the title pattern is proven, our blank is free, title and thumbnail are passed BEFORE the story. From the video in channel.json on ("wave")
def wave(d,s,step):
    if not where.since(d,'wave') or STEPS.index(step)<1: return []
    f=d+'/wave.json';m=[]
    if not os.path.exists(f): m.append('wave.json (skill ideas: the title pattern and its proof)')
    else:
        w=json.load(open(f));ok={e['channel'].lower() for e in w.get('examples',[]) if e.get('subs',1e9)<50000 and e.get('views',0)>=100000 and e.get('age_days',99)<=7}
        early=where.since(d,'early');need=2 if early else 3   # early beats proven (owner, 28 December 2026, 2:34 pm: "hop on the trends early")
        c=w.get('check') or {};lack=[x for x in('small_hits_7_days','first_small_hit_days','giants','uploads_24h') if x not in c]
        if early and lack: m.append('wave.json, "check": '+', '.join(lack)+' (W.check in library/tools/wave_scan.js)')
        g=wave_stage.stage(c) if early and not lack else None;done=ready(s,'story')
        if g=='LATE' and not done: m.append('the wave is LATE: everybody makes it. Take another one (library/waves.md)')
        if g=='SEED' and not w.get('seed_yes'): m.append('the wave is only a SEED: no film from it without his word ("seed_yes": "his words")')
        if g=='MIDDLE' and not w.get('why_middle'): m.append('the wave is in the MIDDLE: "why_middle" says why there was no EARLY or OPEN one')
        if len(ok)<need and g!='SEED': m.append(f'wave.json: {len(ok)} channels under 50,000 subscribers with 100,000 views in 7 days, needed are {need}')
        if not w.get('title') or not w.get('blank'): m.append('wave.json: our title and its blank')
        if w.get('search',{}).get('same')!=0: m.append('wave.json: somebody has our blank already, or nobody searched ("search": {"q":…,"same":0})')
        if step=='story' and not ready(s,'story'):
            a=(datetime.datetime.strptime(now(),'%Y-%m-%d %H:%M')-datetime.datetime.strptime(w.get('read','2000-01-01 00:00'),'%Y-%m-%d %H:%M')).total_seconds()/86400
            if a>(1.5 if early else 3): m.append(f'wave.json was read {a:.1f} days ago, look again: a wave lasts about ten days')
    # the picture is made by the owner in ChatGPT with our prompt (owner, 28 December 2026, 9:32 am): the prompt is enough for the story, the upload needs the picture (FILES, publish)
    if not os.path.exists(d+'/titles.md'): m.append('file titles.md')
    if not any(os.path.exists(f'{d}/{x}') for x in('thumb.png','thumb_prompt.md')): m.append('file thumb_prompt.md (skill titles-thumbnails, "The thumbnail comes from ChatGPT")')
    elif not os.path.exists(d+'/thumb.png'): m+=['thumb_prompt.md: '+x for x in thumb_prompt.faults(d+'/thumb_prompt.md',where.channel(d).get('thumb_free',()))[:5]]   # "Same style, same everything" (owner, 28 December 2026, 2:29 pm)
    if not s['yes'].get('title'): m.append('the yes to title and thumbnail (step.py VIDEO yes title, on autopilot: team title)')
    return m
def missing(d,s,step):
    k=STEPS.index(step);m=wave(d,s,step)
    for q in STEPS[:k]:
        if q=='pitch':
            if not s['yes'].get('pitch'): m.append("the owner's yes to the pitch")
        elif not ready(s,q): m.append(f'step "{q}" is not marked done')
        m+=[f'file {f}' for f in files(d,q) if not os.path.exists(f'{d}/{f}')]
    for q,g in GATE.items():
        if STEPS.index(q)<=k and not s['yes'].get(g) and g!='pitch' and needs(d,s,g): m.append(f"the owner's yes to the {g}")
    return m
# From which video on a rule counts stands in channel.json ("from"), asked with where.since
# THE GUARD (owner, 25 December 2026): nobody goes through things, glides or floats. No pass, no render, no check, no yes, no upload. There is no way around it.
def guarded(d,s,step):
    if not where.since(d,'guard') or STEPS.index(step)<STEPS.index('scenes'): return []
    r=guard.state(d);m=[r] if r else []
    if step in('check','final','publish') and not r:
        t=open(d+'/check.md').read() if os.path.exists(d+'/check.md') else '';ids=json.load(open(d+'/guard.json'))['scenes'];gone=[i for i in ids if not re.search(r'^\|\s*'+re.escape(i)+r'\s*\|[^|]*\w[^|]*\|\s*ok\s*\|',t,re.M|re.I)]
        if gone: m.append(f'check.md, table "Movement": {len(gone)} scenes without "ok" ({", ".join(gone[:8])}{" ..." if len(gone)>8 else ""})')
    return m
# WHISPERS (owner, 25 December 2026): at most 2 in a video, all people together. Counted in the script and the directions, heard in the final recordings.
def whispers(d,s,step):
    if not where.since(d,'whispers') or step not in('script','voice','final','publish') or not os.path.exists(d+'/script.json'): return []
    import subprocess;r=subprocess.run([sys.executable,os.path.dirname(os.path.abspath(__file__))+'/whispers.py',where.rel(d)],capture_output=True,text=True)
    return [(r.stderr.strip().splitlines() or ['whispers.py failed'])[-1]] if r.returncode else []
# CLOSING FRAME (owner, 25 December 2026): every video ends with 1 to 3 seconds of "subscribe / follow for more". Long film: shot "close", written by cut.py. Short version: its last card.
def closing(d,s,step):
    if not where.since(d,'closing') or STEPS.index(step)<STEPS.index('voice') or not os.path.exists(d+'/timeline.json'): return []
    q=json.load(open(d+'/timeline.json'))[-1];n=q['t1']-q['t0']
    return [] if q['id']=='close' and .99<=n<=3.01 else ['the closing frame of 1 to 3 seconds at the end of timeline.json (shot "close", library/cut.py writes it)']
# FACTS (Nine Doors Deep): every claim has a source, or no voice and no upload.
def facts(d,s,step):
    if not where.channel(d)['facts'] or s.get('no',0)<1 or step not in('story','script','voice','final','publish'): return []
    if not os.path.exists(d+'/facts.md'): return ['file facts.md']
    import subprocess;r=subprocess.run([sys.executable,os.path.dirname(os.path.abspath(__file__))+'/facts.py',where.rel(d)],capture_output=True,text=True)
    return [(r.stderr.strip().splitlines() or ['facts.py failed'])[-1]+' (python3 library/tools/facts.py '+where.tag(d)+')'] if r.returncode else []
# TWO VERSIONS (owner, 25 December 2026): every video also gets one tall version under 3 minutes with the whole story, for Reels and Shorts.
# 18:43 the same day: "short version should come after voice is finalised". So it is asked for when the step "final" is marked done, not at the check.
def short(d,s,step):
    if not where.since(d,'short') or step not in('final','publish'): return []
    f=d+'/shorts_full/p1.json'
    if not os.path.exists(f): return ['the version under 3 minutes (shorts_full/p1.json, skill shorts)']
    P=json.load(open(f));T={x['id']:x for x in json.load(open(d+'/timeline.json'))};m=[]
    if P['end']>179: m.append(f"the short version is {P['end']:.0f} seconds long, at most 179")
    if not .99<=P['end']-P.get('card',P['end'])<=3.01: m.append('the closing frame of the short version must be 1 to 3 seconds long')
    old=[x['q'] for x in P['shots'] if x['q'] not in T or not T[x['q']]['t0']-.1<=x['f0']<T[x['q']]['t1']]
    if old: m.append(f'the short version does not fit the times of the long film any more ({len(old)} pictures), make its plan again')
    # HARD RULE of cutting (owner, 26 December 2026: "make sure this never happens"): no poor cut, no sound cut off
    if where.since(d,'short_check'):
        import subprocess
        if subprocess.run([sys.executable,os.path.dirname(os.path.abspath(__file__))+'/short_check.py',where.rel(d),'ok?'],capture_output=True).returncode: m.append('the pass of library/tools/short_check.py for the short version (no poor cuts, no sound cut off)')
    return m
# THE TEASER (owner, 27 December 2026, 15:15): the YouTube Short of every video has 25 to 45 seconds and keeps the main mystery closed. Asked for when step 8 is marked done.
def teaser(d,s,step):
    if not where.since(d,'teaser') or step not in('final','publish') or step=='final' and not where.since(d,'early'): return []
    f=d+'/teaser/p1.json'
    if not os.path.exists(f): return ['the teaser of 25 to 45 seconds for YouTube Shorts (teaser/p1.json, skill shorts)']
    P=json.load(open(f));T={x['id']:x for x in json.load(open(d+'/timeline.json'))};m=[]
    if not 25<=P['end']<=45.05: m.append(f"the teaser is {P['end']:.0f} seconds long, it must be 25 to 45")
    if not .99<=P['end']-P.get('card',P['end'])<=3.01: m.append('the closing frame of the teaser must be 1 to 3 seconds long')
    if [x for x in P['shots'] if x['q'] not in T or not T[x['q']]['t0']-.1<=x['f0']<T[x['q']]['t1']]: m.append('the teaser does not fit the times of the long film any more, make its plan again')
    return m
# THE TEAM (owner, 27 December 2026): many readers argue about topic, page and script before he sees them, in every video. Its rounds stand in team.md (skill team). On autopilot, only on his word, its pass stands for his yes. No other check changes.
def team(d,g):
    f=d+'/team.md';t=open(f).read() if os.path.exists(f) else '';p=re.search(r'^## '+g+r'\b[^\n]*\n(.*?)(?=^## |\Z)',t,re.M|re.S)
    if not p: return [f'team.md, part "## {g}"']
    q=re.split(r'^### ',p[1],flags=re.M)[-1];R=[[x.strip() for x in l.strip().strip('|').split('|')] for l in q.split('\n') if l.startswith('|')];R=[x for x in R if len(x)==4 and re.fullmatch(r'\d+([.,]\d+)?',x[1])]
    k=4 if g in('story','script') else 3;m=[]
    if len({x[0].lower() for x in R})<k: m.append(f'team.md, "{g}": the newest round needs at least {k} different readers with a score')
    low=[f'{x[0]} {x[1]}' for x in R if float(x[1].replace(',','.'))<(9 if g in('pitch','title','story','script') else 8 if 'hook' in x[0].lower() else 7)]   # topic, page and script: 9 for every reader (owner, 27 December 2026, 18:01: "If last threshold was 8 then make it 9"). Rough film as before
    if low: m.append(f'team.md, "{g}": too low, one more round ({", ".join(low)})')
    if any(not x[3] for x in R): m.append(f'team.md, "{g}": a note without an answer in the last column')
    return m
def nxt(s):
    if s.get('shelved'): return None
    for q in STEPS:
        if q=='pitch' and s['yes'].get('pitch'): continue
        if not ready(s,q): return q
def wait(d,s):
    n=nxt(s)
    return n in GATE and not s['yes'].get(GATE[n]) and needs(d,s,GATE[n])
a=sys.argv[1:]
if not a or a[0] in where.CH and len(a)==1:
    for d in where.videos(*a):
        if not os.path.exists(d+'/status.json') or not a and where.channel(d).get('paused'): continue   # a paused channel shows only when it is asked for: step.py ndd
        s=load(d);n=nxt(s);print(where.tag(d)+os.path.basename(d)[3:],'|',s['title'],'|','shelved: '+s['shelved'] if s.get('shelved') else 'finished' if not n else ('waiting for the owner, then ' if wait(d,s) else 'next: ')+NAMES[STEPS.index(n)])
    sys.exit()
if a[0]=='new':
    c,_,n=a[1].partition('-')
    if not re.fullmatch(r'\d{3}',n): sys.exit('STOP: channel and number, like ltk-005')
    if where.channel(c).get('paused'): sys.exit('STOP: this channel is paused ('+where.channel(c)['paused']+')')
    V=where.channel(c)['dir']+'/videos';d=f'{V}/{n}-{a[2]}'
    if glob.glob(f'{V}/{n}-*'): sys.exit('STOP: this number is taken')
    ch=where.channel(c)['dir'];o=[f for f in ['CLAUDE.md']+['rules/'+x for x in sorted(os.listdir(ch+'/rules')) if x!='publish.md'] if 'TO DECIDE' in open(f'{ch}/{f}').read()]   # a new channel: first the owner's answers
    if o: sys.exit('STOP: this channel is not decided yet, ask the owner (TO DECIDE in '+', '.join(o)+')')
    shutil.copytree(V+'/_template',d);s=load(d);s.update(no=int(n),title=a[3],started=now());save(d,s);print('made',d);sys.exit()
d=find(a[0]);s=load(d)
if len(a)==1:
    print(s['title']);n=nxt(s)
    for i,q in enumerate(STEPS):
        t=s['steps'].get(q,{});ok=ready(s,q) or q=='pitch' and s['yes'].get('pitch')
        print(' ','x' if ok else '>' if q==n else ' ',i,NAMES[i],f"({t['min']} min, {t['tokens']:,} tokens)" if t.get('min') else '')
    for g,y in s['yes'].items():
        if y or g!='video': print('   yes to',g+':',f"\"{y['words']}\" {y['at']}" if y else 'not yet')
    if s.get('shelved'): print('   SHELVED:',s['shelved'])
    elif n: print('NEXT:',NAMES[STEPS.index(n)],'| missing first:',', '.join(missing(d,s,n)) or 'nothing')
    sys.exit()
c=a[1]
if c in('start','done','redo') and (len(a)<3 or a[2] not in STEPS): sys.exit('STOP: steps are '+', '.join(STEPS))
if c=='start':
    m=missing(d,s,a[2])+(guarded(d,s,'scenes') if a[2]=='render' else guarded(d,s,'check') if a[2] in('final','publish') else guarded(d,s,'scenes') if a[2]=='check' else [])+closing(d,s,'voice' if a[2] in STEPS[4:] else 'pitch')
    if a[2]=='publish' and 'TO DECIDE' in open(where.channel(d)['dir']+'/rules/publish.md').read(): m.append('the accounts and the way of uploading (TO DECIDE in rules/publish.md)')
    if s.get('shelved'): m=['this video is shelved']
    if m: sys.exit('STOP, missing: '+'; '.join(m))
    print('OK to start',a[2])
elif c=='done':
    if a[2]=='final' and where.since(d,'early') and not os.path.exists(d+'/sounds.json'): sys.exit('STOP: the final voice is not recorded (sounds.json is missing, handbook/10_FINAL_VOICE.md)')
    m=missing(d,s,a[2])+[f'file {f}' for f in files(d,a[2]) if not os.path.exists(f'{d}/{f}')]+guarded(d,s,a[2])+whispers(d,s,a[2])+facts(d,s,a[2])+short(d,s,a[2])+teaser(d,s,a[2])+closing(d,s,a[2])+(team(d,a[2]) if a[2] in('story','script') and needs(d,s,'script') else [])+(['file shorts_full/publish.md'] if a[2]=='publish' and where.since(d,'short') and not os.path.exists(d+'/shorts_full/publish.md') else [])
    if m: sys.exit('STOP, missing: '+'; '.join(m))
    s['steps'][a[2]]=dict(done=now(),min=int(a[3]) if len(a)>3 else 0,tokens=int(a[4]) if len(a)>4 else 0);save(d,s);print('done',a[2],'| dashboard stage',STEPS.index(nxt(s)) if nxt(s) else 9)
elif c=='yes':
    if a[2:3]==['title'] and where.since(d,'wave') and not os.path.exists(d+'/thumb.png'):
        f=thumb_prompt.faults(d+'/thumb_prompt.md',where.channel(d).get('thumb_free',()))
        if f: sys.exit('STOP, the prompt for the thumbnail is not in the form he loves: '+'; '.join(f[:5]))
    if a[2] not in('pitch','title','story','script','rough') or len(a)<4: sys.exit('STOP: gates are pitch, title, story, script, rough, and his words are needed')
    if a[2] in('story','script') and needs(d,s,'script') and not ready(s,a[2]): sys.exit(f'STOP: the step "{a[2]}" is not marked done, the team has not passed it')
    s['yes'][a[2]]=dict(words=a[3],at=now());save(d,s);print('written down: yes to',a[2])
elif c=='autopilot':
    if len(a)<3 or not re.search(r'auto[ -]?pilot',a[2],re.I): sys.exit('STOP: only with his own words, and the word autopilot is in them')
    s['autopilot']=dict(words=a[2],at=now());save(d,s);print('autopilot for this video: the team passes pitch, title, story, script and rough film. Every check stays')
elif c=='team':
    if not s.get('autopilot'): sys.exit("STOP: not on autopilot, this needs the owner's yes")
    if len(a)<4 or a[2] not in('pitch','title','story','script','rough'): sys.exit('STOP: gates are pitch, title, story, script, rough, and the reason is needed')
    m=team(d,a[2])
    if m: sys.exit('STOP, missing: '+'; '.join(m))
    s['yes'][a[2]]=dict(words='AUTOPILOT, the team: '+a[3],at=now());save(d,s);print('passed by the team:',a[2])
elif c=='no':
    if len(a)<4 or a[2] not in('pitch','title','story','script'): sys.exit('STOP: no to pitch, title, story or script, and his words are needed')
    f=d+'/team.md';t=open(f).read() if os.path.exists(f) else '';h=f'## {a[2]}';x=f'### The owner said no, {now()}: "{a[3]}"\n'
    if not re.search('^'+h+r'\b',t,re.M): t=t.rstrip('\n')+('\n\n' if t.strip() else '')+h+'\n'
    P=re.split(r'(?m)^(?=## )',t);P=[p.rstrip('\n')+'\n'+x if re.match(h+r'\b',p) else p for p in P];open(f,'w').write('\n'.join(p.rstrip('\n') for p in P if p.strip())+'\n')
    for q in STEPS[max(1,STEPS.index('story' if a[2]=='title' else a[2])):]: s['steps'].pop(q,None)
    G=['pitch','title','story','script','rough']
    for g in G[G.index(a[2]):]: s['yes'][g]=None
    save(d,s);print(f'written down. The team does the step "{a[2]}" again, his words first (skill team)')
elif c=='redo':
    for q in STEPS[STEPS.index(a[2]):]: s['steps'].pop(q,None)
    if STEPS.index(a[2])<=1: s['yes']['story']=None
    if STEPS.index(a[2])<=2 and s['yes'].get('script'): s['yes']['script']=None
    if STEPS.index(a[2])<=3: s['yes']['rough']=None
    if 'video' in s['yes']: s['yes']['video']=None
    save(d,s);print('open again from',a[2])
elif c=='title': s['title']=a[2];save(d,s);print('title:',a[2])
elif c=='shelve': s['shelved']=a[2];save(d,s);print('shelved')
else: sys.exit(__doc__)
