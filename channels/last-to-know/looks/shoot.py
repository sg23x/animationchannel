"""python3 channels/last-to-know/looks/shoot.py stills OUT.jpg 1:wide@.5 2:close@1 ...   |   film OUT.mp4 1:wide:4 1:close:4 ... (look:shot:seconds)"""
import sys,os,base64,threading,http.server,functools,subprocess
from playwright.sync_api import sync_playwright
import cv2,numpy as np
R=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../..');mode,out=sys.argv[1:3]
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
S=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=R));threading.Thread(target=S.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page()
    g.on('pageerror',lambda e:print('ERR',str(e)[:400]));g.goto(f'http://127.0.0.1:{S.server_port}/channels/last-to-know/looks/view.html');g.wait_for_function('window.ok',timeout=30000)
    dec=lambda s:base64.b64decode(s.split(',')[1])
    if mode=='stills':
        w=int(os.environ.get('w',960));n=int(os.environ.get('c',2));I=[]
        for a in sys.argv[3:]:
            k,t=a.split('@');l,s=k.split(':');I.append(cv2.resize(cv2.imdecode(np.frombuffer(dec(g.evaluate('([l,s,t])=>pic(l,s,t)',[int(l),s,float(t)])),np.uint8),1),(w,w*9//16),interpolation=cv2.INTER_AREA))
        while len(I)%n: I.append(np.zeros_like(I[0]))
        cv2.imwrite(out,np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]),[1,92])
    else:
        f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r','24','-i','-','-c:v','libx264','-crf','20','-preset','fast','-pix_fmt','yuv420p','-movflags','+faststart',out],stdin=subprocess.PIPE)
        for a in sys.argv[3:]:
            l,s,d=a.split(':')
            for i in range(round(float(d)*24)): f.stdin.write(dec(g.evaluate('([l,s,t,n])=>pic(l,s,t,.95,n)',[int(l),s,i/24,['','1  PAINT','2  CARTOON','3  INK','4  FLAT','5  COMIC','6  WHITEBOARD','7  STICKMAN','8  DRAMA','9  PIXEL','10  TAPE','2 + 4  MIX'][int(l)]])))
        f.stdin.close();f.wait()
    b.close()
