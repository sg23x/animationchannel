import sys,base64,cv2,numpy as np;sys.path.insert(0,'/home/claude/animationchannel/library/toon');sys.path.insert(0,'/home/claude/animationchannel/library/tools');import film
from playwright.sync_api import sync_playwright
import glob
V='channels/last-to-know/videos/008-title-wave'
with sync_playwright() as p:
    b,g,bad=film.page(p,V)
    for f in sys.argv[1:]:
        s=open('/tmp/nt/common.js').read()+open(f'/tmp/nt/{f}.js').read()
        r=g.evaluate('''async s=>{const m={};for(const f of['base','people','death','props','places','fx'])Object.assign(m,await import('/library/toon/'+f+'.js'));m.K=await import('/%s/scenes/kit.js');const a=new OffscreenCanvas(1920,1080),c=a.getContext('2d');try{(new Function('c','m',s))(c,m)}catch(e){return 'ERR '+e.stack}const q=document.createElement('canvas');q.width=1920;q.height=1080;q.getContext('2d').drawImage(a,0,0);return q.toDataURL('image/png')}'''%V,s)
        if r.startswith('ERR'): print(f,r[:600]);continue
        im=cv2.imdecode(np.frombuffer(base64.b64decode(r.split(',')[1]),np.uint8),1);im=cv2.resize(im,(1280,720),interpolation=cv2.INTER_AREA)
        h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);h[...,1]=cv2.LUT(h[...,1],np.clip(np.arange(256)*1.14,0,255).astype(np.uint8));im=cv2.cvtColor(h,cv2.COLOR_HSV2BGR);cv2.imwrite(f'/tmp/nt/{f}.png',im);print(f,'ok')
    print(bad[:2])
