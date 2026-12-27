import cv2,sys;from view import *;import body,world as W
def setup(w=1280,h=536,spp=24):
    C=np.load('cloth.npz');C={k:(C[k+'v'],C[k+'f']) for k in('shirt','jacket','lapel')};s=scene(w,h,spp);W.sky();W.sun();W.sea();W.railing();W.deck();daniel();body.dress(C)
    lamp((-85,-70,55),(0,0,-3),38,72000,(1,.88,.76));return s
if __name__=='__main__':
    import time;s=setup();cam((-34,-122,1),(5,0,-1.5),80,2.4,120);t=time.time();shoot('/tmp/b3/v.png');print(time.time()-t)
