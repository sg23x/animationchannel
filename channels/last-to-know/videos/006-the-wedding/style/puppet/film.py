import sys,os,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
CUT,T=8.5,13.1;SUB=[(.5,2.0,'YOU AND MY SISTER?',(255,170,190),1.0),(4.6,5.7,'YES.',(140,200,255),.1),(8.8,11.7,'BUT HE SQUEEZES YOUR HAND. THREE TIMES.',(244,233,210),2.6)]
n0,n1=int(sys.argv[1]),int(sys.argv[2]);F=ImageFont.truetype('/tmp/t10/lg.ttf',62);sc=ha=None
f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-crf','15','-preset','veryfast','-pix_fmt','yuv420p',sys.argv[3]],stdin=subprocess.PIPE)
for i in range(n0,n1):
    t=i/24
    if t<CUT:
        if sc is None: import scene as sc
        x=sc.frame(t)
    else:
        if ha is None: import hands as ha
        x=ha.frame(t-CUT)
    k=min(1,t/.4,max(0,(T-t)/.5));o=Image.new('RGB',(1920,1080));o.paste(Image.fromarray((x[...,::-1]*k).astype(np.uint8)),(0,138));d=ImageDraw.Draw(o)
    for a,e,s,c,l in SUB:
        if a<=t<e: w=s.split();n=min(len(w),1+int((t-a)/l*len(w)));d.text(((1920-d.textlength(s,font=F))/2,972),' '.join(w[:n]),font=F,fill=c)
    f.stdin.write(o.tobytes())
f.stdin.close();f.wait()
