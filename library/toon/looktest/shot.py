import http.server,threading,functools,sys
from playwright.sync_api import sync_playwright
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory=__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=__import__('os').path.dirname(__import__('os').path.abspath(__file__)),**k)
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8931),Q);threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':1920,'height':1080});g.on('console',lambda m:print('LOG',m.text[:300]));g.on('pageerror',lambda e:print('ERR',str(e)[:400]))
    g.goto('http://127.0.0.1:8931/index.html');
    try: g.wait_for_function('window.ok===1',timeout=20000)
    except Exception as e: print('no ok')
    import base64;d=g.evaluate("document.getElementById('k').toDataURL('image/jpeg',.93)");open('/root/looktest/'+(sys.argv[1] if len(sys.argv)>1 else 'a')+'.jpg','wb').write(base64.b64decode(d.split(',')[1]));b.close()
