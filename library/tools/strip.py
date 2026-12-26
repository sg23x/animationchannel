# python3 library/tools/strip.py VIDEO SEG out.jpg cols width id:n … → n evenly spaced frames of each shot, from the rendered pieces
import os,sys
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import json,where,cv2,numpy as np
VID,S=sys.argv[1:3];sys.argv=sys.argv[2:];T={q['id']:q for q in json.load(open(where.find(VID)+'/timeline.json'))}
P=sorted(int(f[:6]) for f in os.listdir(S) if f.endswith('.mp4') and f[:6].isdigit() and '.t.' not in f)
def fr(F):
    b=max((p for p in P if p<=F),default=None)
    if b is None or F-b>=60: return None
    c=cv2.VideoCapture(f'{S}/{b:06d}.mp4');c.set(cv2.CAP_PROP_POS_FRAMES,F-b);ok,im=c.read();return im if ok else None
out,cols,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);R=[]
for a in sys.argv[4:]:
    i,n=a.split(':');i,n=int(i),int(n);q=T[i];f0,f1=round(q['t0']*24),round(q['t1']*24)
    for k in range(n):
        F=f0+round((f1-f0-1)*(k+.5)/n) if n>1 else (f0+f1)//2;im=fr(F)
        im=np.zeros((1080,1920,3),np.uint8) if im is None else im
        im=cv2.resize(im[138:],(w,int(942*w/1920)),interpolation=cv2.INTER_AREA);cv2.putText(im,f'{i} {(F-f0)/24:.1f}s',(5,16),0,.45,(255,255,255),1,cv2.LINE_AA);R.append(im)
while len(R)%cols:R.append(R[0]*0)
cv2.imwrite(out,np.vstack([np.hstack(R[i:i+cols]) for i in range(0,len(R),cols)]),[1,86])
