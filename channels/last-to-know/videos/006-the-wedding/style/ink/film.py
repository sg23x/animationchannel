"""10 seconds in ink: painted pictures, moved by code. python3 film.py"""
import cv2,numpy as np,subprocess,sys
W,H,FPS=1920,804,24;T=10.4;PIC='/tmp/t10/'
L=lambda n:cv2.imread(PIC+n+'.png')
sm=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
def big(i,w=2560): return cv2.resize(i,(w,round(i.shape[0]*w/i.shape[1])),interpolation=cv2.INTER_LANCZOS4)
A,Y,C,HD=big(L('away_gpt')),big(L('yes')),big(L('closed')),big(L('hands2'))
h,w=Y.shape[:2]
# eyes only from the picture with closed eyes, soft edge; color matched so nothing flickers
def patch(a,b,boxes):
    m=np.zeros(a.shape[:2],np.float32)
    for x,y,rx,ry,an in boxes: cv2.ellipse(m,(int(x*2),int(y*2)),(int(rx*2),int(ry*2)),an,0,360,1,-1)
    m=cv2.GaussianBlur(m,(0,0),9)[...,None];return (a*(1-m)+b*m).astype(np.uint8)
EYES=[(515,148,44,25,-14),(633,121,46,25,-10)]
SHUT=patch(Y,C,EYES);HALF=None
gx,gy=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
def cam(img,cx,cy,z,t,warp=None):
    """cx,cy: centre in the 2560 picture; z: picture pixels per screen pixel"""
    X=cx+(gx-W/2)*z;Yy=cy+(gy-H/2)*z
    if warp is not None: dx,dy=warp(X,Yy,t);X=X+dx;Yy=Yy+dy
    return cv2.remap(img,X.astype(np.float32),Yy.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def bump(X,Y,x,y,rx,ry): return np.exp(-(((X-x)/rx)**2+((Y-y)/ry)**2))
def sway(hairs,breath):
    def f(X,Y,t):
        dx=np.zeros_like(X);dy=np.zeros_like(X)
        for x,y,rx,ry,a,p in hairs:
            b=bump(X,Y,x,y,rx,ry);dx+=b*a*(np.sin(t*2.7+p)+.5*np.sin(t*4.9+p*2));dy+=b*a*.35*np.sin(t*3.3+p)
        x,y,rx,ry,a=breath;dy+=bump(X,Y,x,y,rx,ry)*a*np.sin(t*1.7)
        return dx,dy
    return f
WA=sway([(720,80,170,150,5,0),(1560,60,240,150,5,1.3)],(1300,1250,900,330,3.2))
WY=sway([(800,90,130,170,5,0),(1410,70,150,130,4.5,1.1)],(1250,1000,650,330,3.2))
def talk(X,Y,t):
    dx,dy=WY(X,Y,t);u=(t-4.58)/.62
    if 0<u<1:
        k=np.sin(u*np.pi)**.8*(1 if u<.5 else .8);low=1/(1+np.exp(-(Y-(498-(X-1190)*.16))/5));dy=dy-low*bump(X,Y,1195,545,150,120)*15*k
    return dx,dy
def squeeze(ts):
    def f(X,Y,t):
        k=0
        for s in ts:
            u=(t-s)/.42
            if 0<u<1: k+=np.sin(u*np.pi)**1.5
        x,y,rx,ry=HX;b=bump(X,Y,x,y,rx,ry);return (X-x)*b*.13*k,(Y-y)*b*.15*k-5*k*b
    return f
# the sea glitters: brighter dots on the water, never on him
def glitter(img,t,box,z,cx,cy,seed):
    x0,y0,x1,y1=box;r=np.random.RandomState(seed);n=70;px=r.uniform(x0,x1,n);py=y0+(y1-y0)*r.uniform(0,1,n)**1.4;ph=r.uniform(0,6.3,n);sp=r.uniform(2,5,n);o=img.astype(np.float32)
    for x,y,p,s in zip(px,py,ph,sp):
        a=max(0,np.sin(t*s+p))**3
        if a<.05: continue
        sx,sy=int((x-cx)/z+W/2),int((y-cy)/z+H/2)
        if 8<sx<W-20 and 3<sy<H-3: cv2.ellipse(o,(sx,sy),(int(3+9*a),1),0,0,360,(150+60*a,205+40*a,255),-1,cv2.LINE_AA)
    return cv2.addWeighted(img.astype(np.float32),.45,o,.55,0).astype(np.uint8)
G=np.random.RandomState(1).normal(0,3.2,(6,H,W,1)).astype(np.float32)
vx=1-.32*(((gx-W/2)/(W/2))**2*.6+((gy-H/2)/(H/2))**2*.5);vx=vx[...,None]
from PIL import Image,ImageDraw,ImageFont
LG='/tmp/t10/lg.ttf'
S=[(0.55,1.95,'YOU AND MY SISTER?',(238,226,126)),(4.55,5.5,'YES.',(200,216,255)),(6.45,9.35,'BUT HE SQUEEZES YOUR HAND. THREE TIMES.',(233,232,210))]
S=[(.55,1.95,'YOU AND MY SISTER?',(255,170,190)),(4.55,5.6,'YES.',(140,200,255)),(6.4,9.3,'BUT HE SQUEEZES YOUR HAND. THREE TIMES.',(244,233,210))]
def frame(t):
    if t<3.0:
        u=sm(t/3.0);z=.92-.05*u;cx,cy=1120+18*u,520-6*u;f=cam(A,cx,cy,z,t,WA);f=glitter(f,t,(60,430,560,800),z,cx,cy,2);f=np.clip(f.astype(np.float32)*np.array([1.09,1.0,.95],np.float32),0,255)
    elif t<6.2:
        q=t-3.0;u=sm(q/3.2);z=.78-.14*u;cx,cy=1170-10*u,330+18*u
        k=0
        for s in(.62,2.75):
            v=(q-s)/.26
            if 0<v<1: k=max(k,min(1,2.2*np.sin(v*np.pi)))
        src=Y if k==0 else SHUT if k>=1 else cv2.addWeighted(Y,1-k,SHUT,k,0)
        f=cam(src,cx,cy,z,t,talk);f=glitter(f,t,(20,440,660,700),z,cx,cy,3)
    else:
        q=t-6.2;u=sm(q/4.2);z=.98-.07*u;f=cam(HD,HC[0]+20*u,HC[1],z,t,squeeze([7.75,8.35,8.95]))
    f=f.astype(np.float32)*vx+G[int(t*12)%6]
    return np.clip(f,0,255).astype(np.uint8)
def sub(im,t):
    for a,b,s,c in S:
        if a<=t<b:
            n=len(s.split()) if len(s.split())<5 and t>a+.8 else max(1,min(len(s.split()),1+int((t-a)/(b-a-.35)*len(s.split()))));d=ImageDraw.Draw(im);x=(W-d.textlength(s,font=F))/2;d.text((x,972),' '.join(s.split()[:n]),font=F,fill=c)
    return im
HX=(1300,760,420,330);HC=(1280,720)
if __name__=='__main__':
    exec(open('/tmp/t10/hands.cfg').read())
    F=ImageFont.truetype(LG,62)
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','silent.mp4'],stdin=subprocess.PIPE)
    for i in range(round(T*FPS)):
        t=i/FPS;o=np.zeros((1080,1920,3),np.uint8);o[138:942]=frame(t)
        if t<.35: o=(o*(t/.35)).astype(np.uint8)
        if t>T-.5: o=(o*max(0,(T-t)/.5)).astype(np.uint8)
        im=sub(Image.fromarray(o[...,::-1]),t);p.stdin.write(np.asarray(im)[...,::-1].tobytes())
    p.stdin.close();p.wait()
