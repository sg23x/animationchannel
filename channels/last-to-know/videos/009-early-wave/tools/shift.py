import json,os,sys
D=os.path.expanduser('~/render/ltk-009_rough/')
n=json.load(open('/home/claude/animationchannel/channels/last-to-know/videos/009-early-wave/timeline.json'));o={x['id']:x for x in json.load(open('/root/work/st/timeline_old.json'))}
f=lambda t:round(t*24)
for x in n[:0]: print(x['id'],round(x['t0'],2),round(x['t1']-x['t0'],2),'old',round(o[x['id']]['t0'],2) if x['id'] in o else '-')
late=[x for x in n if x['id'] in o]
print(len(n),{f(x['t0'])-f(o[x['id']]['t0']) for x in late if x['t0']>45})
ch={'33a','82b','87a','87b','87c','99b'}
mv={}
for x in late:
    q=o[x['id']]
    if f(x['t1'])-f(x['t0'])==f(q['t1'])-f(q['t0']) and x['id'] not in ch: mv[f"{f(q['t0']):06d}.mp4"]=f"{f(x['t0']):06d}.mp4"
print(len(mv),'pieces can be kept; new:',[x['id'] for x in n if f"{f(x['t0']):06d}.mp4" not in mv.values()])
if 'go' in sys.argv:
    os.makedirs(D+'tmp',exist_ok=True)
    for a,b in mv.items():
        if os.path.exists(D+a): os.rename(D+a,D+'tmp/'+b)
    for a in os.listdir(D):
        if a.endswith('.mp4'): os.remove(D+a)
    for b in os.listdir(D+'tmp'): os.rename(D+'tmp/'+b,D+b)
    print('left',len([a for a in os.listdir(D) if a.endswith('.mp4')]))
