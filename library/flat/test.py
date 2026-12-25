"""Look at the new library. python3 library/flat/test.py OUT.jpg NAME[@second] …   (no names: all; env w=960 c=2, band=1 cuts the black bars)
python3 library/flat/test.py film OUT.mp4 NAME:seconds …"""
import sys,os,base64,threading,http.server,functools,subprocess
from playwright.sync_api import sync_playwright
import cv2,numpy as np
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));A=sys.argv[1:];film=A[0]=='film'
if film: A=A[1:]
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
S=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=R));threading.Thread(target=S.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page()
    g.on('pageerror',lambda e:print('ERR',str(e)[:500]));g.on('console',lambda m:print('LOG',m.text[:300]) if m.type=='error' and '404' not in m.text else None)
    g.goto(f'http://127.0.0.1:{S.server_port}/library/flat/test.html');g.wait_for_function('window.ok',timeout=30000)
    pic=lambda n,t:base64.b64decode(g.evaluate('([n,t])=>pic(n,t)',[n,t]).split(',')[1])
    if film:
        f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r','24','-i','-','-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart',A[0]],stdin=subprocess.PIPE)
        for a in A[1:]:
            n,d=a.split(':')
            for i in range(round(float(d)*24)): f.stdin.write(pic(n,i/24))
        f.stdin.close();f.wait()
    else:
        w=int(os.environ.get('w',960));k=int(os.environ.get('c',2));I=[]
        for a in A[1:] or g.evaluate('names'):
            n,_,t=a.partition('@');i=cv2.imdecode(np.frombuffer(pic(n,float(t or 1.2)),np.uint8),1)
            if os.environ.get('band'): i=i[138:942]
            I.append(cv2.resize(i,(w,round(w*i.shape[0]/1920)),interpolation=cv2.INTER_AREA))
        while len(I)%k: I.append(np.zeros_like(I[0]))
        cv2.imwrite(A[0],np.vstack([np.hstack(I[i:i+k]) for i in range(0,len(I),k)]))
    b.close()
