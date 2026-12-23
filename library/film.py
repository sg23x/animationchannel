import sys,base64,subprocess,os,time,http.server,threading,functools
from playwright.sync_api import sync_playwright
import cv2,numpy as np
R=os.path.dirname(os.path.abspath(__file__)); mode=sys.argv[1]
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=R)); threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page()
    pg.on('pageerror',lambda e:print('PAGEERR',e)); pg.on('console',lambda m:print('LOG',m.text[:400]) if m.type=='error' and '404' not in m.text else None)
    pg.goto(f'http://127.0.0.1:{srv.server_port}/index.html'); pg.wait_for_function('window.ok',timeout=60000)
    J=lambda i,t:base64.b64decode(pg.evaluate('([i,t])=>shot(i,t)',[i,t]).split(',')[1])
    if mode=='stills':   # stills out.jpg id@t id@t … [w=960]
        w=int(os.environ.get('w',960)); ims=[]
        for a in sys.argv[3:]:
            i,t=a.split('@'); t0=time.time(); im=cv2.imdecode(np.frombuffer(J(i,float(t)),np.uint8),1)[int(os.environ.get('y0',138)):int(os.environ.get('y1',942))]; print(a,round(time.time()-t0,2),'s')
            ims.append(cv2.resize(im,(w,int(im.shape[0]*w/1920)),interpolation=cv2.INTER_AREA))
        c=int(os.environ.get('c',2 if len(ims)>1 else 1))
        while len(ims)%c: ims.append(ims[-1]*0)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(ims[i:i+c]) for i in range(0,len(ims),c)]),[1,90])
    else:                # film out.mp4 id t0 t1 fps
        out,i,t0,t1,fps=sys.argv[2],sys.argv[3],float(sys.argv[4]),float(sys.argv[5]),int(sys.argv[6]); tmp=out.replace('.mp4','_t.mp4')
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-framerate',str(fps),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','20','-preset','veryfast','-r','24','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',tmp],stdin=subprocess.PIPE); a=time.time()
        for f in range(round((t1-t0)*fps)): ff.stdin.write(J(i,t0+f/fps))
        ff.stdin.close(); assert ff.wait()==0; os.replace(tmp,out); print(out,round(time.time()-a,1),'s',flush=True)
    b.close()
