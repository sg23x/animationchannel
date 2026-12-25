#!/usr/bin/env python3
"""Stills of the tall Shorts pictures, straight from the drawing code (cloud is fine).
python3 library/tools/tall_look.py VIDEO OUT.jpg [w=270] [c=8] 1@3.5 2@10 3@49:ig      chosen moments
python3 library/tools/tall_look.py VIDEO OUTDIR step=1 [part=1]                          contact sheets, two processesSET=shorts_full in front uses the folder shorts_full/ (one video with the whole story)."""
import sys,os,base64,functools,http.server,threading,subprocess,json,glob
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));v,out=sys.argv[1:3];SET=os.environ.get('SET','shorts');A=dict(a.split('=') for a in sys.argv[3:] if '=' in a);Z=[a for a in sys.argv[3:] if '=' not in a];w=int(A.get('w',270));c=int(A.get('c',8))
if 'step' in A:
    os.makedirs(out,exist_ok=True);D=os.path.join(glob.glob(f'{R}/videos/{v}*')[0],SET);run=[];q=[]
    for f in sorted(glob.glob(D+'/p?.json')):
        P=json.load(open(f))
        if 'part' in A and str(P['n']) not in A['part']: continue
        n=0;T=[]
        while (n+.5)*float(A['step'])<P['end']: T.append(f"{P['n']}@{(n+.5)*float(A['step']):.2f}");n+=1
        for i in range(0,len(T),24): q.append((f"{out}/p{P['n']}_{i//24+1}.jpg",T[i:i+24]))
    while q or run:
        while q and len(run)<2: o,T=q.pop(0);run.append((o,subprocess.Popen([sys.executable,__file__,v,o,f'w={w}',f'c={c}']+T,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)))
        o,p=run.pop(0);x=p.communicate()[0];print(o,*[l for l in x.splitlines() if 'LOG' in l or 'ERR' in l][:6])
    sys.exit()
from playwright.sync_api import sync_playwright
import cv2,numpy as np
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=R));threading.Thread(target=srv.serve_forever,daemon=True).start();vid=os.path.basename(glob.glob(f'{R}/videos/{v}*')[0])
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page()
    pg.on('pageerror',lambda e:print('PAGEERR',str(e)[:400]));pg.on('console',lambda m:print('LOG',m.text[:500]) if m.type=='error' and '404' not in m.text else None)
    pg.goto(f'http://127.0.0.1:{srv.server_port}/library/tall.html?v={vid}&set={SET}');pg.wait_for_function('window.ok',timeout=90000);I=[]
    for a in Z:
        n,t=a.split('@');t,_,ver=t.partition(':')
        try: im=cv2.imdecode(np.frombuffer(base64.b64decode(pg.evaluate('([n,t,v])=>pic(n,t,v)',[int(n),float(t),ver or 'yt']).split(',')[1]),np.uint8),1)
        except Exception as e: print('ERR',a,str(e)[:400]);im=np.zeros((1920,1080,3),np.uint8)
        im=cv2.resize(im,(w,w*16//9),interpolation=cv2.INTER_AREA) if w<1080 else im
        if w<1080: cv2.rectangle(im,(0,0),(74,20),(0,0,0),-1);cv2.putText(im,a,(3,15),0,.45,(255,255,255),1,cv2.LINE_AA)
        I.append(im)
    while len(I)%c and len(I)>1: I.append(I[-1]*0)
    cv2.imwrite(out,np.vstack([np.hstack(I[i:i+c]) for i in range(0,len(I),c)]) if len(I)>1 else I[0],[1,90]);b.close()
