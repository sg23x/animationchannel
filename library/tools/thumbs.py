#!/usr/bin/env python3
"""python3 library/tools/thumbs.py VIDEO [names]   draws the thumbnails of videos/NNN/scenes/thumbs.js as 1280x720 PNG and JPG into videos/NNN/thumbs/ and a test sheet where they are 160 pixels wide, like on a phone"""
import sys,os,glob,base64,threading,http.server,functools
from playwright.sync_api import sync_playwright
import cv2,numpy as np
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));d=os.path.basename(glob.glob(f'{R}/videos/{sys.argv[1]}*')[0]);o=f'{R}/videos/{d}/thumbs';os.makedirs(o,exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
S=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=R));threading.Thread(target=S.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:400]))
    g.goto(f'http://127.0.0.1:{S.server_port}/videos/{d}/scenes/thumbs.html');g.wait_for_function('window.ok',timeout=15000);T=[]
    for n in sys.argv[2:] or g.evaluate('names'):
        im=cv2.imdecode(np.frombuffer(base64.b64decode(g.evaluate('n=>pic(n,1)',n).split(',')[1]),np.uint8),1);im=cv2.resize(im,(1280,720),interpolation=cv2.INTER_AREA);cv2.imwrite(f'{o}/thumb_{n}.png',im);cv2.imwrite(f'{o}/thumb_{n}.jpg',im,[1,92]);T.append(cv2.resize(im,(160,90),interpolation=cv2.INTER_AREA));print(n,os.path.getsize(f'{o}/thumb_{n}.jpg')//1024,'KB')
    cv2.imwrite('/tmp/thumbs_small.png',np.hstack(T))
