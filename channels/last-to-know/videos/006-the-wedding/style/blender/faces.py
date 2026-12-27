import cv2;from actor import *
s=scene(420,470,8);s.world.node_tree.nodes['Background'].inputs[0].default_value=(.2,.26,.38,1);D=Daniel();lamp((-85,-70,55),(0,0,-3),38,90000,(1,.88,.76));lamp((60,55,28),(0,0,2),16,200000,(1,.58,.30));cam((-22,-118,0),(0,0,-3),105);I=[]
K=[{},dict(blink=1),dict(blink=.5,gy=-.25),dict(wide=1,bin=1,bout=.8,jaw=.35),dict(frown=1,squint=.7,corner=-.4),dict(jaw=1,lift=.3),dict(corner=1,jaw=.25,lift=.4,squint=.4),dict(head=(.35,.1,-.6),gx=-.3,bin=.8)]
for k in K: D.pose(k,vel=None);shoot('/tmp/b3/x.png');I.append(cv2.imread('/tmp/b3/x.png'))
cv2.imwrite('/tmp/b3/f.png',np.vstack([np.hstack(I[:4]),np.hstack(I[4:])]))
