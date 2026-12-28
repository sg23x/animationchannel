"""words and light on the thumbnails: thumb.py -> thumb1..3.jpg and a sheet"""
import cv2,numpy as np,os
from PIL import Image,ImageDraw,ImageFont
R=os.path.dirname(os.path.abspath(__file__));A='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
def grade(i,cx,cy,k=.62,cool=.35,con=1.22):
    f=i.astype(np.float32)/255;h,w=f.shape[:2];y,x=np.mgrid[0:h,0:w];d=np.sqrt(((x/w-cx)/.62)**2+((y/h-cy)/.75)**2);v=(1-k*np.clip(d-.35,0,1))[...,None];l=f.mean(2,keepdims=True);sh=np.clip(1-l*1.9,0,1)*cool;f=f*(1-sh)+f*np.float32([1.55,.92,.62])*sh;f=np.clip((f*v-.5)*con+.49,0,1);g=(f*255).astype(np.uint8);return cv2.addWeighted(g,1.35,cv2.GaussianBlur(g,(0,0),2.2),-.35,0)
def words(im,x,y,L,s,cols,sp=1.08):
    d=ImageDraw.Draw(im);f=ImageFont.truetype(A,s)
    for k,t in enumerate(L): d.text((x,y+k*s*sp),t,font=f,fill=cols[k%len(cols)],stroke_width=9,stroke_fill=(8,8,16),anchor='lt')
P={1:dict(g=(.30,.45),w=None),2:dict(g=(.5,.55,.55,.3,1.18),w=(44,34,['THEY ALL','KNOW'],138,[(255,255,255),(255,206,40)])),3:dict(g=(.42,.45),w=(800,120,['SHE','CAN’T','COME'],150,[(255,255,255),(255,255,255),(255,206,40)]))}
S=[]
for n,p in P.items():
    im=Image.fromarray(grade(cv2.imread('/tmp/th%d.png'%n),*p['g'])[...,::-1])
    if p['w']: words(im,*p['w'])
    im.save(f'{R}/thumb{n}.jpg',quality=93);S.append(np.asarray(im)[...,::-1])
b=np.vstack(S);cv2.imwrite('/tmp/thumbs.jpg',b);cv2.imwrite('/tmp/small.jpg',np.hstack([cv2.resize(s,(160,90),interpolation=cv2.INTER_AREA) for s in S]))
