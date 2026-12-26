# python3 library/tools/sheets.py VIDEO film.mp4 OUTDIR : every scene at start, middle and end, on contact sheets
import os,sys
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import json,where,cv2,numpy as np
VID,FILM,OUT=sys.argv[1:4]
T=json.load(open(where.find(VID)+'/timeline.json'));c=cv2.VideoCapture(FILM);W=320;H=180;R=[]
want=[]
for q in T:
    a,b=round(q['t0']*24),round(q['t1']*24)
    for u in(.12,.5,.92): want.append((a+int((b-a-1)*u),q['id'],q['t0'],u))
want.sort();f=-1;j=0
while j<len(want):
    ok=c.grab();f+=1
    if not ok:break
    if f==want[j][0]:
        _,im=c.retrieve();im=cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA);cv2.putText(im,f"{want[j][1]}  {int(want[j][2]//60)}:{want[j][2]%60:04.1f}",(4,13),0,.42,(255,255,255),1,cv2.LINE_AA);R.append(im);j+=1
n=72
for k in range(0,len(R),n):
    r=R[k:k+n]
    while len(r)%6:r.append(r[0]*0)
    cv2.imwrite(f'{OUT}/sheet{k//n+1}.jpg',np.vstack([np.hstack(r[i:i+6]) for i in range(0,len(r),6)]),[1,88])
print(len(R))
