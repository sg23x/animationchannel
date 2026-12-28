#!/usr/bin/env python3
"""Is the thumbnail prompt of a video in the form the owner loves? (28 December 2026: "Same style, same everything")
python3 library/tools/thumb_prompt.py ltk-009
Every line of .claude/skills/titles-thumbnails/prompt_template.md without a [blank] must stand word for word in VIDEO/thumb_prompt.md,
of a line with blanks every fixed piece, in order. No blank left open.
A channel without a kid and a monster names in channel.json, "thumb_free", the headings under which its own lines stand. The headings
themselves, the text, the style and everything under DO NOT ADD never change."""
import os,re,sys
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
TEMPLATE=ROOT+'/.claude/skills/titles-thumbnails/prompt_template.md'
def block(p):
    m=re.search(r'```[a-z]*\n(.*?)```',open(p,encoding='utf-8').read(),re.S)
    return [x.strip() for x in m.group(1).split('\n') if x.strip()] if m else []
def words(x): return re.sub(r'\b(he|she|it|his|her|its|him)\b','his',re.sub(r'[^\w]+',' ',x.lower())).strip()   # a grandma or a machine may stand there, too
def faults(p,free=()):
    """list of what is missing, empty = right"""
    if not os.path.exists(p): return ['no thumb_prompt.md']
    have=block(p); out=[]
    if not have: return ['no copy block (``` … ```) in it']
    for l in have:
        if re.search(r'\[[^\]]{2,}\]',l): out.append('a blank is still open: '+l[:70])
    norm=[' '+words(l)+' ' for l in have]
    sec=''
    for t in block(TEMPLATE):
        head=re.match(r'[A-Z][A-Z ,]+(?=:|$)',t)
        if head: sec=t; t=next((x for x in free if t.startswith(x)),t)
        elif any(sec.startswith(x) or x in t for x in free): continue
        parts=[words(x) for x in re.split(r'\[[^\]]*\]',t)]; parts=[x for x in parts if len(x.split())>=2 or (len(parts)==1 and x)]
        if not parts: continue
        if not any(re.search('.*?'.join(' '+re.escape(x)+r'(?= )' for x in parts),n) for n in norm): out.append('missing or changed: '+t[:90])
    n=sum(len(l.split()) for l in have)
    if n<600: out.append(f'only {n} words, the one he loves has about 880')
    return out
if __name__=='__main__':
    sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
    import where
    d=where.find(sys.argv[1]);f=faults(d+'/thumb_prompt.md',where.channel(d).get('thumb_free',()))
    print('\n'.join(f) if f else 'the prompt has the form he loves'); sys.exit(1 if f else 0)
