import http.server,threading,functools,base64,cv2,numpy as np
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='.')); threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); pg=b.new_page(); pg.on('pageerror',lambda e:print('ERR',e)); pg.goto(f'http://127.0.0.1:{srv.server_port}/index.html'); pg.evaluate('ok')
    for n,w,h in [('eye',1080,1080),('window',1080,1080),('face',1080,1080),('banner',2560,1440)]: open(n+'.png','wb').write(base64.b64decode(pg.evaluate('([n,w,h])=>make(n,w,h)',[n,w,h]).split(',')[1]))
    b.close()
def circ(im,d,bg):
    s=cv2.resize(im,(d*4,d*4),interpolation=cv2.INTER_AREA); m=np.zeros((d*4,d*4),np.uint8); cv2.circle(m,(d*2,d*2),d*2-1,255,-1); o=np.full_like(s,bg); o[m>0]=s[m>0]; return cv2.resize(o,(d,d),interpolation=cv2.INTER_AREA)
R=np.full((760,1650,3),24,np.uint8)
for i,n in enumerate(['eye','window','face']):
    im=cv2.imread(n+'.png'); R[20:520,20+i*550:520+i*550]=circ(im,500,24)
    x=40+i*550
    for d in (120,64,40): R[560:560+d,x:x+d]=circ(im,d,24); x+=d+30
cv2.imwrite('sheet.jpg',R,[1,92]); bn=cv2.imread('banner.png'); q=bn.copy(); cv2.rectangle(q,(507,508),(2053,931),(255,0,255),3); cv2.imwrite('bsheet.jpg',cv2.resize(q,(1400,788),interpolation=cv2.INTER_AREA),[1,90])
