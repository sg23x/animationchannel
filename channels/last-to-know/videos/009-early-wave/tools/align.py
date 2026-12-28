import json,math,numpy as np,soundfile as sf,subprocess
V='/home/claude/animationchannel/channels/last-to-know/videos/009-early-wave/'; s=json.load(open(V+'script.json')); o=json.load(open('/root/work/st/script_old.json'))
O={l['id']:l for l in o['lines']}; st=json.load(open(V+'sound.json'))['start']
def dur(i):
    a,sr=sf.read(V+f'audio/draft/{i}.wav',dtype='float32');a=a if a.ndim==1 else a.mean(1);SR=48000
    if sr!=SR:a=np.interp(np.arange(int(len(a)*SR/sr))*sr/SR,np.arange(len(a)),a).astype(np.float32)
    k=np.where(np.abs(a)>.008)[0];return (min(len(a),k[-1]+4800)-max(0,k[0]-1440))/SR
import re
tl=json.load(open('/root/work/st/timeline_old.json')); To={}
for x in tl:      # start of every old line = first word of that line
    for w in x.get('words') or []: pass
OLDD=json.load(open('/root/work/st/olddur.json'))
t=st
for i,l in enumerate(o['lines']):
    if i:t+=l.get('gap',.18)
    To[l['id']]=t;t+=OLDD[l['id']]
t=st;n=0
for i,l in enumerate(s['lines']):
    if i:
        t+=l.get('gap',.18)
        q=(t-To[l['id']])*24; e=math.ceil(q-.06)-q
        if abs(e)>.03: l['gap']=round(l.get('gap',.18)+e/24,5); t+=e/24; n+=1
    t+=dur(l['id'])
json.dump(s,open(V+'script.json','w'),ensure_ascii=False,indent=1); print(n,'gaps moved by less than a frame; last line shifts by',round((t-dur(l['id'])-To[l['id']]),3),'s')
