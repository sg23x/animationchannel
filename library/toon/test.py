#!/usr/bin/env python3
"""python3 library/toon/test.py OUT.jpg CODEFILE.js [width]   draws a piece of code on a 1920x1080 canvas: m = everything of base.js and people.js, c = the canvas"""
import sys,os,base64,threading,http.server,functools;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','tools'));import where
from playwright.sync_api import sync_playwright
import cv2,numpy as np
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
S=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=R));threading.Thread(target=S.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=where.chrome(),args=['--no-sandbox']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]));g.on('console',lambda m:print('LOG',m.text[:500]) if m.type=='error' else None)
    g.goto(f'http://127.0.0.1:{S.server_port}/library/toon/test.html');g.wait_for_function('window.ok',timeout=30000)
    im=cv2.imdecode(np.frombuffer(base64.b64decode(g.evaluate('c=>go(c)',open(sys.argv[2]).read()).split(',')[1]),np.uint8),1)
    w=int(sys.argv[3]) if len(sys.argv)>3 else 1600;cv2.imwrite(sys.argv[1],cv2.resize(im,(w,w*9//16),interpolation=cv2.INTER_AREA),[1,90]);b.close()
