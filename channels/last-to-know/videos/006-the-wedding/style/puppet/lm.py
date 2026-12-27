import cv2,numpy as np
from ai_edge_litert.interpreter import Interpreter
I=Interpreter('mp/mediapipe/modules/face_landmark/face_landmark.tflite');I.allocate_tensors();i0=I.get_input_details()[0];O=I.get_output_details();print(i0['shape'],[ (o['name'],o['shape']) for o in O])
def run(img,c,s,roll):
    """c centre, s side of the crop, roll in degrees; iterated: the crop follows the points"""
    for k in range(4):
        M=cv2.getRotationMatrix2D(c,roll,192/s);M[:,2]+=np.array([96,96])-np.array(c);x=cv2.warpAffine(img,M,(192,192),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
        I.set_tensor(i0['index'],(x[...,::-1].astype(np.float32)/255)[None]);I.invoke();o=[I.get_tensor(q['index']).ravel() for q in O];P=[q for q in o if q.size==1404][0].reshape(-1,3).copy();sc=[float(q[0]) for q in o if q.size==1]
        A=cv2.invertAffineTransform(M);p=P[:,:2]@A[:,:2].T+A[:,2];z=P[:,2]*s/192
        a,b=p[33],p[263];roll=np.degrees(np.arctan2(b[1]-a[1],b[0]-a[0]));lo,hi=p.min(0),p.max(0);c=tuple(((lo+hi)/2).tolist());s=float((hi-lo).max()*1.5)
    return np.c_[p,z],sc,roll
if __name__=='__main__':
    for n,c,s in(('yes',(575,185),480),('closed',(575,185),480),('away_gpt',(560,270),640),('away_seed',(1290,760),1300)):
        im=cv2.imread(n+'.png');P,sc,r=run(im,c,s,0);np.save(n+'.npy',P);print(n,sc,round(r,1),P[1],P[152]);v=im.copy()
        for x,y,z in P: cv2.circle(v,(int(x),int(y)),max(1,im.shape[1]//900),(0,255,0),-1)
        lo,hi=P[:,:2].min(0)-40,P[:,:2].max(0)+40;lo=np.maximum(lo,0).astype(int);hi=hi.astype(int);w=v[lo[1]:hi[1],lo[0]:hi[0]];cv2.imwrite(n+'_v.jpg',cv2.resize(w,(700,700)))
