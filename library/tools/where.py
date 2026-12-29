#!/usr/bin/env python3
"""Where a video lives. Every script asks here, nobody builds a path to a video himself.
VIDEO is the short name of the channel and the number:  ltk-004   ndd-001      (also with the rest of the name: ltk-004-the-school)
A number alone works only while just one channel has it. Two channels with the same number: STOP, never a guess.
python3 library/tools/where.py            the channels and their videos
python3 library/tools/where.py ndd-001    the folder of this video
Everything that is different from channel to channel and that a script must know stands in channels/NAME/channel.json."""
import sys,os,json,glob
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MINP=.8   # the shortest picture in a short version, in seconds, all channels (owner, 27 December 2026)
CH={}   # short name: channel.json, with its folder
for f in sorted(glob.glob(R+'/channels/[!_]*/channel.json')): q=json.load(open(f));q['dir']=os.path.dirname(f);CH[q['id']]=q
def channel(x):
    """the settings of a channel: by its short name, or of the channel a video folder belongs to"""
    if x in CH: return CH[x]
    p=os.path.abspath(x)+'/'
    for q in CH.values():
        if p.startswith(q['dir']+'/'): return q
    sys.exit(f'STOP: no channel "{x}". There are: '+', '.join(f"{k} ({q['name']})" for k,q in CH.items()))
def videos(ch=None): return [x for k,q in CH.items() if ch in(None,k) for x in sorted(glob.glob(q['dir']+'/videos/[0-9]*')) if os.path.isdir(x)]
def tag(d): return channel(d)['id']+'-'+os.path.basename(d)[:3]      # ltk-004
def rel(d): return os.path.relpath(d,R)                               # channels/last-to-know/videos/004-the-school: what the pages get as ?v=
def fixture(v):
    """test pictures of the library (library/toon/acting/videos/…): the drawing tools take them by their path, no list of videos and no step ever sees them"""
    p=os.path.relpath(os.path.join(R,v),R);return p.startswith('library/toon/') and os.path.exists(R+'/'+p+'/timeline.json')
def find(v):
    """the folder of a video, or STOP"""
    v=v.strip().rstrip('/')
    if fixture(v): return os.path.join(R,v)
    if v.startswith('channels/') or os.path.isabs(v):
        d=os.path.join(R,v)
        if d in videos(): return d
    c,_,n=v.replace('/','-',1).partition('-')
    if c.lower() in CH: D=[x for x in videos(c.lower()) if n and os.path.basename(x).startswith(n)]
    else: D=[x for x in videos() if v and os.path.basename(x).startswith(v)]
    if len(D)==1: return D[0]
    sys.exit(f'STOP: {len(D)} videos match "{v}"'+(': '+', '.join(tag(x)+os.path.basename(x)[3:] for x in D)+'. Say the channel too, like '+tag(D[0]) if D else ''))
def since(d,rule):
    """does this rule count for this video? channel.json "from": the number of the first video a rule counts for. Test films from 900 on never go up: only the guard counts there"""
    if fixture(d): return rule in('toon','fps60','guard')
    n=int(os.path.basename(d)[:3]) if os.path.basename(d)[:3].isdigit() else 0;a=channel(d)['from'].get(rule);u=channel(d).get('until',{}).get(rule)   # until: the last video a rule counts for (short versions: none after video 8, owner, 28 December 2026)
    if u is not None and n>u: return False
    return a is not None and n>=a and (n<900 or rule=='guard' or rule=='toon' and n>904)
def chrome():
    """the browser that draws the pictures, on this machine (cloud or Mac). CHROME=… in front of a command names another one"""
    import glob,shutil,platform
    h=os.path.expanduser('~');mac=platform.system()=='Darwin'
    L=[os.environ.get('CHROME'),'/usr/bin/google-chrome','/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',h+'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','/Applications/Chromium.app/Contents/MacOS/Chromium']+[shutil.which(x) for x in('google-chrome-stable','chromium','chromium-browser')]
    L+=sorted(glob.glob(h+'/Library/Caches/ms-playwright/chromium-*/chrome-mac*/*.app/Contents/MacOS/*') if mac else glob.glob(h+'/.cache/ms-playwright/chromium-*/chrome-linux*/chrome'),reverse=True)
    for x in L:
        if x and os.path.exists(x): return x
    sys.exit('STOP: no Chrome on this machine. Run ./setup.sh')
if __name__=='__main__':
    if len(sys.argv)>1: print(rel(find(sys.argv[1])))
    else:
        for k,q in CH.items(): print(k,'|',q['name'],'|',os.path.relpath(q['dir'],R));[print('   ',tag(x)+os.path.basename(x)[3:]) for x in videos(k)]
