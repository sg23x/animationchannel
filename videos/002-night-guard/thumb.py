"""python3 videos/002-night-guard/thumb.py   draws scenes/thumb.js at 2560x1440, saves thumb.png at 1280x720"""
import sys,os,base64,threading,functools,http.server
import cv2,numpy as np
from playwright.sync_api import sync_playwright
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(os.path.dirname(HERE)); V=os.path.basename(HERE)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=ROOT)); threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    exe='/usr/bin/google-chrome'; b=p.chromium.launch(**({'executable_path':exe} if os.path.exists(exe) else {}),args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page()
    pg.on('pageerror',lambda e:print('PAGEERR',str(e)[:400]))
    pg.goto(f'http://127.0.0.1:{srv.server_port}/videos/{V}/scenes/thumb.html'); pg.wait_for_function('window.ok',timeout=60000)
    for n in sys.argv[1:] or ['1']:
        im=cv2.imdecode(np.frombuffer(base64.b64decode(pg.evaluate('n=>save(n)',n).split(',')[1]),np.uint8),1)
        im=cv2.resize(im,(1280,720),interpolation=cv2.INTER_AREA); out=os.path.join(HERE,'thumb.png' if n=='1' else f'thumb{n}.png')
        cv2.imwrite(out,im,[cv2.IMWRITE_PNG_COMPRESSION,9]); print(out,os.path.getsize(out)//1024,'KB')
    b.close()
