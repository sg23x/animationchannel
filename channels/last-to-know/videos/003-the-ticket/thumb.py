#!/usr/bin/env python3
"""python3 thumb.py OUTDIR : draws the thumbnails of thumbs.json (name: {p: panels, w: words, e: extras}), 1280x720"""
import sys,http.server,threading,functools,os,json,base64
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../../../..')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=R));threading.Thread(target=s.serve_forever,daemon=True).start();J=json.load(open(H+'/thumbs.json'));O=sys.argv[1];only=sys.argv[2:]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    g.goto(f'http://127.0.0.1:{s.server_port}/channels/last-to-know/videos/003-the-ticket/scenes/thumb.html');g.wait_for_function('window.ok',timeout=60000)
    for k,v in J.items():
        if only and k not in only: continue
        open(f'{O}/{k}.png','wb').write(base64.b64decode(g.evaluate('v=>shot(v.p,v.w||[],v.e||{})',v).split(',')[1]))
    b.close()
