#!/usr/bin/env python3
"""Every claim has a source. No source, no voice, no upload.
python3 library/tools/facts.py VIDEO
facts.md holds one table line for every fact:  | F1 | the fact in one sentence | measured / written / told / legend | https://… | https://… |
  measured = a study or an official body says so, one link is enough. written = an old text or a newspaper, told = somebody says it about himself: both need two links or a line in the script that says who says it. legend = only as "the story goes".
script.json: every line that states a fact carries  "src":["F1","F4"].  A line with a number, a year or a name and without src is a STOP.
"free":"why" on a line switches the check off for it (a number of the door, a question, a thing the viewer sees)."""
import sys,os,re,json,glob
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if len(sys.argv)<2: sys.exit(__doc__)
d=[x for x in sorted(glob.glob(R+'/videos/[0-9]*')) if os.path.basename(x).startswith(sys.argv[1])]
if len(d)!=1: sys.exit(f'STOP: {len(d)} videos match "{sys.argv[1]}"')
d=d[0];KIND={'measured':1,'written':2,'told':2,'legend':1};F={};bad=[]
for l in open(d+'/facts.md').read().splitlines():
    c=[x.strip() for x in l.strip().strip('|').split('|')]
    if re.fullmatch(r'F\d+',c[0]):
        n=len(re.findall(r'https?://\S+',l));k=c[2] if len(c)>2 else ''
        if c[0] in F: bad.append(f'{c[0]} is there twice')
        if k not in KIND: bad.append(f'{c[0]}: kind must be one of {", ".join(KIND)}')
        elif n<KIND[k] and 'says who' not in l: bad.append(f'{c[0]} ({k}) has {n} link(s), needs {KIND[k]}')
        F[c[0]]=c[1] if len(c)>1 else ''
if not F: bad.append('facts.md has no facts yet')
NUM=r'\d|\b(hundred|thousand|million|billion|ton|tons|percent|dozen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|century|centuries)\b';used=set();n=0
if os.path.exists(d+'/script.json'):
    for l in json.load(open(d+'/script.json'))['lines']:
        n+=1;s=l.get('src') or [];used|=set(s);gone=[x for x in s if x not in F]
        if gone: bad.append(f"{l['id']}: {', '.join(gone)} is not in facts.md")
        t=l['say'];names=[w for w in re.findall(r"(?<![.!?] )(?<!^)\b[A-Z][a-z]{2,}",t)]
        if not s and not l.get('free') and (re.search(NUM,t,re.I) or names): bad.append(f"{l['id']}: a number or a name without a source: {t[:70]}")
print(f'{len(F)} facts, {n} lines, {len(used)} facts used');[print('  ',b) for b in bad]
sys.exit(f'STOP: {len(bad)} claims without a good source' if bad else None)
