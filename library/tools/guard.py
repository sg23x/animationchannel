#!/usr/bin/env python3
"""THE GUARD. Checks every frame of every scene for things that cannot be: somebody goes through an object, a wall or another person, glides, walks on the spot, floats, jumps,
pops up, is painted in the wrong order, a thing hangs in the air or moves by itself, the camera stands in a wall, the car drives through somebody. (Owner, 25 December 2026: never again, at any cost.)
python3 library/tools/guard.py VIDEO            all scenes. Writes guard.json into its folder. Without 0 faults nothing is rendered: step.py and room.py say STOP
python3 library/tools/guard.py VIDEO s3 s9      only these scenes, while drawing (does not write guard.json)
python3 library/tools/guard.py library          the library itself: places, cameras, sample pictures
python3 library/tools/guard.py selftest         faults on purpose: does the guard still catch every kind? Runs by itself before every full check
python3 library/tools/guard.py VIDEO ok?        is guard.json still true for the files as they are now? (exit 0 or 1)"""
import sys,os,json,glob,hashlib,threading,http.server,functools,datetime
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import where
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def find(v):
    return where.find(v)
def print_of(d):
    h=hashlib.sha256()
    if where.since(d,'toon'):   # the cartoon look (Last to Know since ltk-008) has its own library and its own guard with the same hard rule
        for f in sorted(glob.glob(R+'/library/toon/*.js'))+(sorted(glob.glob(R+'/library/toon/lit/*.js')) if any('toon/lit/' in open(f,encoding='utf-8').read() for f in glob.glob(d+'/scenes/*.js')) else [])+[R+'/library/core.js']+sorted(glob.glob(d+'/scenes/*.js'))+[d+'/scenes/parts.json',d+'/timeline.json']:
            if os.path.exists(f): h.update(os.path.basename(f).encode()+open(f,'rb').read())
        return h.hexdigest()
    for f in sorted(glob.glob(R+'/library/flat/*.js')+[R+'/library/core.js',R+'/library/stage.js']+glob.glob(d+'/scenes/*.js')+[d+'/scenes/parts.json',d+'/timeline.json']):
        if os.path.exists(f) and not f.endswith('sheets.js'): h.update(os.path.basename(f).encode()+open(f,'rb').read())
    return h.hexdigest()
def state(d,cards=0):
    """None if the guard has passed for exactly these files, otherwise the reason. cards=1: pictures that are not drawn yet are allowed (only the rough film)"""
    f=d+'/guard.json'
    if not os.path.exists(f): return 'the guard has not run: python3 library/tools/guard.py '+where.tag(d)
    g=json.load(open(f))
    if g['faults']: return f"the guard found {len(g['faults'])} faults, see guard.json"
    if g.get('missing') and not cards: return f"{len(g['missing'])} pictures are not drawn yet: {', '.join(g['missing'][:12])}"
    if g['print']!=print_of(d): return 'scenes or library changed after the guard ran, run it again: python3 library/tools/guard.py '+where.tag(d)
def toon(d,only):
    """the guard of the cartoon look: library/toon/guard.js, every frame of every shot. First its self-test: faults on purpose, every one must be caught"""
    sys.path.insert(0,R+'/library/toon');import film;from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b,g,bad=film.page(p,'library/toon/selftest/videos/001');T=g.evaluate('guard(0,999)');miss=[x['id'] for x in T if x['id'].startswith('bad-') and not any(e['kind']==x['id'][4:].split('_')[0].replace('-',' ') for e in x['E'])]+[x['id']+': '+x['E'][0]['msg'] for x in T if x['id'].startswith('good') and x['E']]
        if miss or len(T)<16: sys.exit('STOP, the guard is broken: '+'; '.join(miss)+f' ({len(T)} tests)')
        print(f'Self-test: {len(T)} shots, every fault made on purpose was caught, the good ones passed');b.close()
        b,g,bad=film.page(p,where.rel(d));ids=g.evaluate('TL');gone=g.evaluate('info()')['missing'];out=[]
        for i,x in enumerate(ids):
            if x!='close' and x not in gone and (not only or x in only): out+=g.evaluate('([a,b])=>guard(a,b)',[i,i+1])
        F=[e for s in out for e in s['E']]+[dict(id='files',t=0,kind='crash',msg=m) for m in g.evaluate('err')];b.close()
    for e in F: print(f"FAULT  {e['id']} at {e['t']} s  [{e['kind']}]  {e['msg']}")
    look=[f"{s['id']}: {h}" for s in out for h in s['hand']];print(f"\n{len(out)} shots, every frame, {len(F)} faults")
    if gone and not only: print(f"{len(gone)} pictures are not drawn yet (a plain card stands there): {', '.join(gone[:40])}")
    if look: print('\nThe guard cannot judge these, look with your own eyes:\n  '+'\n  '.join(look))
    if not only: json.dump(dict(at=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5,minutes=30))).strftime('%Y-%m-%d %H:%M'),print=print_of(d),scenes=[s['id'] for s in out],missing=gone,faults=F,eyes=look,cuts=[],moves={}),open(d+'/guard.json','w'),indent=1)
    sys.exit(1 if F else 0)
def main():
    a=sys.argv[1:]
    if not a: sys.exit(__doc__)
    lib=a[0]=='library';me=a[0]=='selftest';d=None if lib or me else find(a[0]);only=a[1:]
    if only==['ok?']:
        r=state(d);print(r or 'OK, the guard has passed');sys.exit(1 if r else 0)
    if d and where.since(d,'toon'): return toon(d,only)
    from playwright.sync_api import sync_playwright
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(s,*x): pass
    S=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=R));threading.Thread(target=S.serve_forever,daemon=True).start()
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=where.chrome(),args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader']);g=b.new_page();bad=[]
        g.on('pageerror',lambda e:bad.append(str(e)[:300]))
        if me or not only:
            g.goto(f'http://127.0.0.1:{S.server_port}/library/flat/guard.html?self=1');g.wait_for_function('window.ok',timeout=60000);T=g.evaluate('run(0,999)');miss=[x for x in T if x['want'] not in x['got']]
            if me:
                for x in T: print('caught ' if x not in miss else 'MISSED ',x['id'],'->',', '.join(x['got']) or 'nothing')
            if miss: sys.exit('STOP, the guard is broken, it did not catch: '+'; '.join(x['id'] for x in miss))
            print(f'Self-test: {len(T)} faults made on purpose, all {len(T)} caught')
            if me: return
        g.goto(f'http://127.0.0.1:{S.server_port}/library/flat/guard.html'+('' if lib else '?v='+where.rel(d)))
        try: g.wait_for_function('window.ok',timeout=60000)
        except Exception: sys.exit('STOP, the guard could not start: '+'; '.join(bad))
        ids=g.evaluate('TL.map(s=>String(s.id))');pick=[i for i,x in enumerate(ids) if not only or x in only];out=[]
        for i in pick: out+=g.evaluate('([a,b])=>run(a,b)',[i,i+1])
        F=[e for s in out for e in s['E']]+[dict(id='files',t=0,kind='crash',msg=m) for m in g.evaluate('err')]
        if lib: F=g.evaluate('library()')+F
        cuts=g.evaluate('L=>cuts(L)',out);b.close()
    for e in F: print(f"FAULT  {e['id']} at {e['t']} s  [{e['kind']}]  {e['msg']}")
    look=[f"{s['id']}: {h}" for s in out for h in s['hand']]
    print(f"\n{len(out)} scenes, every frame, {len(F)} faults")
    if look: print('\nThe guard cannot judge these, look with your own eyes:\n  '+'\n  '.join(look))
    if cuts: print('\nFrom scene to scene, is this meant? \n  '+'\n  '.join(f"{c['id']}: {c['msg']}" for c in cuts))
    if not lib and not only:
        json.dump(dict(at=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5,minutes=30))).strftime('%Y-%m-%d %H:%M'),print=print_of(d),scenes=[str(s['id']) for s in out],faults=F,eyes=look,cuts=cuts,moves={str(s['id']):s['info'].get('mv') or [] for s in out}),open(d+'/guard.json','w'),indent=1)
    sys.exit(1 if F else 0)
if __name__=='__main__': main()
