# python3 thumb_text.py OUT.png ["ax=..&ay=.."] : the owner's picture with our letters
import sys,http.server,threading,functools,os
from playwright.sync_api import sync_playwright
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../..'))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=R));threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox']);g=b.new_page(viewport=dict(width=1280,height=720))
    g.goto(f'http://127.0.0.1:{s.server_port}/channels/last-to-know/videos/002-night-guard/scenes/thumb.html?'+(sys.argv[2] if len(sys.argv)>2 else ''));g.wait_for_function('window.ok');g.wait_for_timeout(300);g.screenshot(path=sys.argv[1]);b.close()
