#!/usr/bin/env python3
"""After a repair of the short version: python3 library/tools/tall_again.py VIDEO OLDDIR NEWDIR [s29c,s30]   keeps every finished piece in which nothing changed (picture, window, words), so that tall_cloud.py VIDEO NEWDIR draws only the rest. OLDDIR/p1.json must be the plan the old pieces were drawn from (this tool copies the new one into NEWDIR). Shots whose own drawing in scenes/tall.js changed are named at the end."""
import json,os,sys,subprocess,functools,http.server,threading,shutil
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));import glob;v=os.path.basename(glob.glob(f'{R}/videos/{sys.argv[1]}*')[0]);OD,ND=sys.argv[2:4];os.makedirs(ND,exist_ok=True)
N=json.load(open(R+'/videos/'+v+'/shorts_full/p1.json'));O=json.load(open(OD+'/p1.json'))
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=R));threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader']);pg=b.new_page();pg.goto(f'http://127.0.0.1:{srv.server_port}/library/tall.html?v={v}&set=shorts_full');pg.wait_for_function('window.ok',timeout=90000);G=pg.evaluate('G()');b.close()
C=sorted(set(G['cut'])|{0,G['n']});L=[]
for a,e in zip(C,C[1:]):
    while a<e: n=min(e-a,48);L.append([a,n]);a+=n
def what(P,f):   # everything that stands in picture f of the first part of the list
    c=round(P['card']*24)
    if f>=c: return None
    t=f/24+1e-4;s=next((x for x in P['shots'] if x['p0']<=t<x['p1']),P['shots'][-1]);u=(t-s['p0'])/(s['p1']-s['p0'])
    v=json.dumps([{k:s[k] for k in('q','cx','z','up','jump','span','p0','p1','f0','f1')} ,[g for g in P['groups'] if g['s']<=t<g['e']],[g for g in P['tops'] if g['s']<=t<g['e']],[g for g in P['boxes'] if g['s']<=t<g['e']],P['cue'] if P['cue'][0]<=t<P['cue'][1] else 0],sort_keys=True);return v
own=set(sys.argv[4].split(',')) if len(sys.argv)>4 else set()
OL={tuple(x) for x in json.load(open(OD+'/pieces.json'))};k=0;d=0;c=round(N['card']*24)
for i,n in L:
    same=(i,n) in OL and os.path.exists(f'{OD}/{i:05d}.mp4') and i+n<=c and all(what(N,f)==what(O,f) for f in range(i,i+n)) and not any(s['q'] in own and s['p0']*24<i+n and s['p1']*24>i for s in N['shots'])
    if same:
        if not os.path.exists(f'{ND}/{i:05d}.mp4'): os.link(f'{OD}/{i:05d}.mp4',f'{ND}/{i:05d}.mp4')
        k+=n
    else: d+=n
shutil.copy(R+'/videos/'+v+'/shorts_full/p1.json',ND+'/p1.json');print(k,'pictures kept,',d,'to draw')
