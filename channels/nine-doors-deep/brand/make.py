# python3 brand/make.py  makes icon.png (1080), banner.png (2560x1440) and check.jpg
import os,base64,json
from playwright.sync_api import sync_playwright
os.chdir(os.path.dirname(os.path.abspath(__file__)));js=open('art.js').read();G=open('glyphs.json').read()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page();pg.on('pageerror',lambda e:print('ERR',e));pg.set_content('<canvas id=k></canvas>')
    pg.add_script_tag(content=js+f';const G={G};window.go=(n,w,h)=>{{const k=document.createElement("canvas");k.width=w;k.height=h;const c=k.getContext("2d");n=="icon"?icon(c,w):banner(c,w,h,G);return k.toDataURL("image/png")}}')
    for n,w,h in(('icon',1080,1080),('banner',2560,1440)): open(n+'.png','wb').write(base64.b64decode(pg.evaluate('([n,w,h])=>go(n,w,h)',[n,w,h]).split(',')[1]))
    b.close()
import cv2,numpy as np
im=cv2.imread('icon.png');bn=cv2.imread('banner.png');R=np.full((1000,1400,3),24,np.uint8);x=20
for d in(300,120,64,40,24):
    q=cv2.resize(im,(d*4,d*4),interpolation=cv2.INTER_AREA);m=np.zeros((d*4,d*4),np.uint8);cv2.circle(m,(d*2,d*2),d*2-1,255,-1);o=np.full_like(q,24);o[m>0]=q[m>0];R[10:10+d,x:x+d]=cv2.resize(o,(d,d),interpolation=cv2.INTER_AREA);x+=d+30
q=bn.copy();cv2.rectangle(q,(507,508),(2053,931),(255,0,255),3);R[330:330+656,20:20+1167]=cv2.resize(q,(1167,656),interpolation=cv2.INTER_AREA);cv2.imwrite('check.jpg',R,[1,92])
