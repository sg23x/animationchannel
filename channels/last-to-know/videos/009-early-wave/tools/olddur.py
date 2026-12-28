import json
tl=json.load(open('/root/work/st/timeline_old.json')); o=json.load(open('/root/work/st/script_old.json'))['lines']
seen=[]
for w in [w for x in tl for w in (x.get('words') or [])]:
    if not seen or w!=seen[-1]: seen.append(w)
k=0;S={}
for l in o:
    n=len(l['say'].split()); assert seen[k]['t']==l['say'].split()[0],(l['id'],seen[k]); S[l['id']]=seen[k]['s']-.03; k+=n
D={a['id']:round(S[b['id']]-b.get('gap',.18)-S[a['id']],5) for a,b in zip(o,o[1:])}; D[o[-1]['id']]=2.0
json.dump(D,open('/root/work/st/olddur.json','w')); print(len(seen),k)
