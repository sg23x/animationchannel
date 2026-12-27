#!/usr/bin/env python3
"""python3 thumb.py [names] : draws thumbs/thumbs.js as 1280x720 into thumbs/, and thumbs/small.png (160 wide)"""
import sys,http.server,threading,functools,os,base64,cv2,numpy as np
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../../../..')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=R));threading.Thread(target=s.serve_forever,daemon=True).start();T=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:400]))
    g.goto(f'http://127.0.0.1:{s.server_port}/{os.path.relpath(H,R)}/thumbs/thumbs.html');g.wait_for_function('window.ok',timeout=60000)
    for n in sys.argv[1:] or g.evaluate('names'):
        im=cv2.imdecode(np.frombuffer(base64.b64decode(g.evaluate('n=>pic(n)',n).split(',')[1]),np.uint8),1);im=cv2.resize(im,(1280,720),interpolation=cv2.INTER_AREA);cv2.imwrite(f'{H}/thumbs/pair{n}.png',im);T.append(im)
    b.close()
cv2.imwrite('/tmp/thumbs_all.png',np.vstack([cv2.resize(i,(900,506),interpolation=cv2.INTER_AREA) for i in T]));cv2.imwrite(H+'/thumbs/small.png',np.hstack([cv2.resize(i,(160,90),interpolation=cv2.INTER_AREA) for i in T]))
