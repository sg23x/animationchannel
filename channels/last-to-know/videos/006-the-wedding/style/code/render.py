"""python3 render.py still OUT.jpg t t t …   |   python3 render.py film OUT.mp4"""
import sys,os,base64,threading,http.server,functools,subprocess,io
from playwright.sync_api import sync_playwright
import numpy as np
from PIL import Image,ImageDraw,ImageFont
D=os.path.dirname(os.path.abspath(__file__))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
    def end_headers(s): s.send_header('Cache-Control','no-store');super().end_headers()
S=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=D));threading.Thread(target=S.serve_forever,daemon=True).start()
H='''<canvas id=k width=1920 height=804></canvas><script type=module>import{draw}from'./scene.js';const k=document.getElementById('k'),c=k.getContext('2d');window.pic=t=>{c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;draw(c,t);return k.toDataURL('image/jpeg',.95)};window.ok=1</script>'''
open(D+'/page.html','w').write(H)
T=14.4;SUB=[(.5,2.0,'YOU AND MY SISTER?',(255,170,190),1.0),(5.45,6.6,'YES.',(140,200,255),.1),(10.0,13.0,'BUT HE SQUEEZES YOUR HAND. THREE TIMES.',(244,233,210),2.6)]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:500]));g.on('console',lambda m:print('LOG',m.text[:300]) if m.type=='error' else None)
    g.goto(f'http://127.0.0.1:{S.server_port}/page.html');g.wait_for_function('window.ok',timeout=20000)
    pic=lambda t:Image.open(io.BytesIO(base64.b64decode(g.evaluate('t=>pic(t)',t).split(',')[1])))
    if sys.argv[1]=='still':
        I=[pic(float(t)).resize((960,402)) for t in sys.argv[3:]];o=Image.new('RGB',(1920,402*-(-len(I)//2)))
        for i,x in enumerate(I): o.paste(x,(960*(i%2),402*(i//2)))
        o.save(sys.argv[2],quality=90)
    else:
        F=ImageFont.truetype('/tmp/t10/lg.ttf',62);f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-i','/tmp/t10/mix2.wav','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',sys.argv[2]],stdin=subprocess.PIPE)
        for i in range(round(T*24)):
            t=i/24;o=Image.new('RGB',(1920,1080));x=pic(t);k=min(1,t/.35,max(0,(T-t)/.5));o.paste(x if k==1 else x.point(lambda v:int(v*k)),(0,138));d=ImageDraw.Draw(o)
            for a,e,s,c,l in SUB:
                if a<=t<e: w=s.split();n=min(len(w),1+int((t-a)/l*len(w)));d.text(((1920-d.textlength(s,font=F))/2,972),' '.join(w[:n]),font=F,fill=c)
            f.stdin.write(o.tobytes())
        f.stdin.close();f.wait()
    b.close()
