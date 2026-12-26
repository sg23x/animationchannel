#!/usr/bin/env python3
"""Nine Doors Deep had its own repo (sg23x/ninedoorsdeep) until 27 December 2026. This brings over what was made there since then, also a video that is only half finished.
python3 library/tools/bring_ndd.py             from GitHub: the branch main, or autosave if it is newer
python3 library/tools/bring_ndd.py FOLDER      from a chat's own copy of the old repo: also half-finished files, voices and mixes that are not on GitHub
add "look" at the end: only say what would come, change nothing.
Videos, log, ideas, brand, handoff go to channels/nine-doors-deep/. Drawings, sounds and scripts are joined with library/ (three-way, nothing of the shared library gets lost).
RULES ARE NEVER TAKEN OVER BY THEMSELVES: every changed rule is printed, somebody decides: common (top) or only this channel (rules/).
An older copy is no problem: a file that is only an old version of ours never comes over.
It never changes the old repo, never commits, and can be run again as often as needed. Afterwards: guard, step.py ndd, look, commit, push."""
import sys,os,re,json,subprocess,tempfile
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));C='channels/nine-doors-deep';URL='https://github.com/sg23x/ninedoorsdeep';MARK=f'{R}/{C}/.old_repo'
A=[x for x in sys.argv[1:] if x!='look'];LOOK='look' in sys.argv
def git(*a,d=R,raw=False,ok=False):
    r=subprocess.run(['git','-C',d,*a],capture_output=True)
    if r.returncode and not ok: sys.exit('STOP: git '+' '.join(a)+': '+r.stderr.decode()[-300:])
    return (r.stdout if raw else r.stdout.decode().strip()) if not r.returncode else None
K=json.load(open(MARK));mark=K['commit'];W=K['written']   # the last state that came over, and what was written then (path here: its hash)
if git('rev-parse','--is-shallow-repository')=='true': git('fetch','-q','--unshallow','origin')
sha=lambda b:__import__('hashlib').sha1(b'blob %d\0'%len(b)+b).hexdigest()
if A:
    src=os.path.abspath(A[0]);os.path.exists(src+'/videos') or sys.exit('STOP: no folder "videos" in '+src);git('fetch','-q','--no-filter',src,'HEAD');head=git('rev-parse','FETCH_HEAD')
    files=[os.path.relpath(os.path.join(p,f),src) for p,D,F in os.walk(src) if not D.__setitem__(slice(None),[x for x in D if x not in('.git','node_modules','__pycache__')]) for f in F]
    read=lambda p:open(f'{src}/{p}','rb').read();print('from the folder',src)
else:
    git('fetch','-q','--no-filter',URL,'+refs/heads/main:refs/remotes/ndd/main');git('fetch','-q','--no-filter',URL,'+refs/heads/autosave:refs/remotes/ndd/autosave',ok=True)
    t={b:int(git('log','-1','--format=%ct','ndd/'+b,ok=True) or 0) for b in('main','autosave')};b=max(t,key=t.get);head=git('rev-parse','ndd/'+b)
    files=git('ls-tree','-r','-z','--name-only',head).split('\0');files=[f for f in files if f];read=lambda p:git('show',f'{head}:{p}',raw=True);print('from GitHub, branch',b,head[:7])
base=git('merge-base',mark,head,ok=True) or mark   # where the two ways parted: only what was changed after that counts
OLD={}   # every version a file ever had up to the last state that came over
for l in git('log','--raw','--no-abbrev','--no-renames','-m','--format=',mark).split('\n'):
    if l[:1]==':': a,p=l.split('\t',1);OLD.setdefault(p,set()).update(a.split()[2:4])
OWN=re.compile(r'(videos|log|brand)/|(ideas|HANDOFF)\.md$');SH=re.compile(r'(library|render-room)/');RULE=re.compile(r'\.claude/|CLAUDE\.md$|voice\.json$|README\.md$')
SKIP=re.compile(r'videos/000-example/|examples/|\.gitignore$|library/package(-lock)?\.json$|.*\.pyc$')
def paths(p,b):   # scripts of a video lie two folders deeper here
    if not re.match(r'videos/',p) or not p.endswith(('.py','.html','.js','.sh')): return b
    s=b.decode()
    s=re.sub(r"(?<!\.\./)\.\./\.\./library/tools",'../../../../library/tools',s);s=re.sub(r"(?:\.\./){2,3}library/(?!tools)",'/library/',s) if p.endswith(('.html','.js')) else s
    s=re.sub(r"H\+'/\.\./\.\.'","H+'/../../../..'",s);return re.sub(r"(?<![\w-])/videos/(\d{3}-)",'/'+C+r'/videos/\1',s).encode()
new=[];same=0;con=[];rules=[];odd=[]
for p in sorted(files):
    if SKIP.match(p): continue
    b=read(p);o=git('show',f'{base}:{p}',raw=True,ok=True)
    if o==b or sha(b) in OLD.get(p,()): same+=1;continue
    if RULE.match(p): rules.append(p);continue
    if not(OWN.match(p) or SH.match(p)): odd.append(p);continue
    q=f'{C}/{p}' if OWN.match(p) else p;t=f'{R}/{q}';b=paths(p,b);have=open(t,'rb').read() if os.path.exists(t) else None
    if have==b: same+=1;continue
    if have is None or o is not None and have==paths(p,o) or W.get(q)==sha(have): out=b   # untouched here
    elif p.startswith('log/') and all(l in have.split(b'\n') for l in b.split(b'\n') if l not in (o or b'').split(b'\n')): same+=1;continue   # their new lines are here already
    else:   # both sides changed it
        try: b.decode();have.decode()
        except UnicodeDecodeError: con.append(q+' (not text: ours stays)');continue
        with tempfile.TemporaryDirectory() as d:
            for n,x in(('ours',have),('base',paths(p,o or b'')),('theirs',b)): open(f'{d}/{n}','wb').write(x)
            r=subprocess.run(['git','merge-file','-p',*(['--union'] if p.startswith('log/') else []),f'{d}/ours',f'{d}/base',f'{d}/theirs'],capture_output=True)
        if r.returncode:
            con.append(q);LOOK or open(t+'.from-old-repo','wb').write(b);continue
        out=r.stdout
    if out==have: same+=1;continue
    new.append(q)
    if not LOOK: os.makedirs(os.path.dirname(t),exist_ok=True);open(t,'wb').write(out);W.pop(q,None);W.update({q:sha(out)} if out==b else {})   # only a file that is theirs alone may be replaced as a whole next time
V=sorted({x.split('/')[3] for x in new if x.startswith(C+'/videos/')})
print(len(new),'files come over,',same,'are the same','| videos:',', '.join(V) or 'none');[print('  +',x) for x in new if '/videos/' not in x]
if con: print('BOTH SIDES CHANGED, join by hand (theirs lies next to it as *.from-old-repo, delete it afterwards):');[print('  !',x) for x in con]
if odd: print('not known here, look at them:',', '.join(odd))
if rules:
    print('RULES THAT CHANGED THERE. For each: common (top, for both) or only this channel? Then write it down here by hand:')
    with tempfile.TemporaryDirectory() as d:
        for p in rules:
            open(d+'/a','wb').write(git('show',f'{base}:{p}',raw=True,ok=True) or b'');open(d+'/b','wb').write(read(p));x=subprocess.run(['diff',d+'/a',d+'/b'],capture_output=True,text=True).stdout
            print('  #',p);[print('     ',l[:600]) for l in x.split('\n') if l[:1] in '<>' and l]
if LOOK: sys.exit('only looked, nothing changed')
if git('merge-base',mark,head,ok=True)==mark and git('cat-file','-e',head,ok=True) is not None and not A: mark=head
json.dump(dict(what='the last state of sg23x/ninedoorsdeep that came over (library/tools/bring_ndd.py)',commit=mark,written=W),open(MARK,'w'),indent=0)
if any(x.startswith(('library/flat/','library/core.js','library/stage.js')) for x in new): print('The shared drawings changed: run the guard for EVERY open video of both channels.')
print('Next: guard.py for the open video, step.py ndd, look at the pictures, then commit and push.')
