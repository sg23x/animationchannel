"""python3 shot.py OUTDIR   the still pictures of faces.js"""
import sys,os,base64,threading,http.server,functools
from playwright.sync_api import sync_playwright
R=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../../../..')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
S=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=R));threading.Thread(target=S.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:400]))
    g.goto(f'http://127.0.0.1:{S.server_port}/library/flat/test.html?f=../../channels/last-to-know/videos/006-the-wedding/style/faces.js');g.wait_for_function('window.ok',timeout=30000)
    for n in g.evaluate('names'): open(f'{sys.argv[1]}/{n}.jpg','wb').write(base64.b64decode(g.evaluate('n=>pic(n,1.2)',n).split(',')[1]));print(n)
    b.close()
