# finds the paper in the two pictures at a cut and gives the window that makes the second one start where the first one ends
import json,subprocess,sys,cv2,numpy as np,os
os.chdir('/home/claude/lasttoknowstories')
def box(im):
    h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);m=((h[...,2]>205)&(h[...,1]<45)).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((25,25)));n,l,s,c=cv2.connectedComponentsWithStats(m);i=1+np.argmax(s[1:,4]);x,y,w,hh=s[i][:4];return x+w/2,y+hh/2,w,hh
P=json.load(open('videos/003-the-ticket/shorts_full/p1.json'));S={s['q']:s for s in P['shots']}
z=[]
for a,b in [('s26a','s26b'),('s26b','s27'),('s143b','s144'),('s144','s145'),('s145','s146')]:
    if a in S and b in S: z+=[(a,S[a]['p1']-.045),(b,S[b]['p0']+.045)]
subprocess.run(['python3','library/tools/tall_look.py','003','/tmp/m.png','w=1080','c=1']+[f'1@{t:.3f}' for _,t in z],env={**os.environ,'SET':'shorts_full'},stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
im=cv2.imread('/tmp/m.png');H=im.shape[0]//len(z)
for i,(q,t) in enumerate(z):
    f=im[i*H:(i+1)*H].copy();f[:270]=0;f[1100:]=0 if False else f[1100:];print(q,round(t,2),[round(v,1) for v in box(f)],{k:S[q][k] for k in('cx','z','up')})
