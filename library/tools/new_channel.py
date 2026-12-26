#!/usr/bin/env python3
"""A new channel, with everything common from the first minute: rules, skills, agents, library, narrator, checks.
python3 library/tools/new_channel.py ID "Name" @handle "one line: what the channel is"
ID: 3 small letters, the short name in front of every video (ltk-004). Makes channels/name-of-the-channel/ out of channels/_template/ and adds the line in the table of CLAUDE.md.
Afterwards: the owner's answers in place of every TO DECIDE. Before that step.py starts no video there.
Extras a channel can switch on in its channel.json: "facts": true (every claim has a source, facts.py) and "short_check": 1 in "from" (every cut of the short version is heard and looked at again, short_check.py)."""
import sys,os,re,shutil,datetime
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import where
if len(sys.argv)!=5: sys.exit(__doc__)
i,name,handle,what=[x.strip() for x in sys.argv[1:]];folder=re.sub(r'[^a-z0-9]+','-',name.lower()).strip('-');d=f'{where.R}/channels/{folder}'
if not re.fullmatch('[a-z]{3}',i): sys.exit('STOP: the ID has 3 small letters')
if i in where.CH: sys.exit(f"STOP: {i} is {where.CH[i]['name']}")
if not re.fullmatch(r'@[A-Za-z0-9._-]{3,30}',handle): sys.exit('STOP: the handle starts with @')
if not folder or os.path.exists(d): sys.exit(f'STOP: channels/{folder} is there already')
m=f'{where.R}/CLAUDE.md';s=open(m).read();rows=re.findall(r'^\| `[a-z]{3}` \| .*\| `channels/.*\n',s,re.M)
if not rows: sys.exit('STOP: the table of the channels in CLAUDE.md is not where it was')
shutil.copytree(f'{where.R}/channels/_template',d);t=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5.5)));day=f'{t.day} {t:%B %Y}'
for p,_,F in os.walk(d):
    for f in F:
        x=open(f'{p}/{f}').read()
        for a,b in(('ID',i),('NAME',name),('HANDLE_BIG',handle.upper()),('HANDLE',handle),('WHAT',what if what[-1] in '.!?' else what+'.'),('DATE',day)): x=x.replace('{{'+a+'}}',b)
        open(f'{p}/{f}','w').write(x)
open(m,'w').write(s.replace(rows[-1],rows[-1]+f'| `{i}` | {name}: {what.rstrip(".")} | `channels/{folder}/` |\n',1))
print(f'made channels/{folder}/ ({i})');print('to decide with the owner, in one message:')
import subprocess;print(subprocess.run(['grep','-rn','TO DECIDE',d],capture_output=True,text=True).stdout.replace(where.R+'/',''))
