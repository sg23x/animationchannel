"""the pictures for the thumbnails. python3 thumbs.py N [spp]"""
import film as FM,sys;from look import *;import numpy as np
FM.load();S3,K3,DK,B=FM.S3,FM.K3,FM.DK,FM.B;n=int(sys.argv[1]);spp=int(sys.argv[2]) if len(sys.argv)>2 else 10;q=(1280,720,spp) if spp>20 else (640,360,spp);R=None
if n==1:                                                                  # the phone in front, the bride behind it
    R=FM.world('full',q=q,skip=(S3.MAYA,S3.GRAN));R.update(id=0,t0=0,D=1);R['cr'].pose(lambda g:(.1,0,0,0));b=FM.Standing((52,-190,0),FM.HD['bouquet']);b.pose(30);c=np.array([-8,-385,DK+128]);nn=np.array([.10,-.97,.22]);H,P=FM.held('old',c,nn,(0,.22,.97),'thumb1.png','granny',e=1.9);lamp((-60,-470,DK+190),tuple(c),30,60000,(1,.87,.74));lamp((-120,-330,DK+230),(44,-150,DK+110),80,260000,(1,.85,.7));cam((2,-432,DK+133),(6.5,-385,DK+127.5),42,7.5,90)
if n==2:                                                                  # 47 faces, all on you
    R=FM.world('full',q=q,skip=(S3.MAYA,),face=dict(blink=.0,gy=0.,wide=.7,bin=.5),phones=True);R.update(id=0,t0=0,D=1);T_=np.array([10.,60.,DK+150])
    def look(g): d=T_-np.array([g['x'],g['y'],g['z']]);return (-math.atan2(d[2],math.hypot(d[0],d[1]))*.9+.03*g['j'][0],-math.atan2(d[0],d[1])*1.0,.05*g['j'][2],0)
    R['cr'].pose(look);b=FM.Standing((0,-96,np.pi),FM.HD['bouquet']);b.pose(30);lamp((-260,60,DK+420),(0,-560,DK+100),140,1.6e6,(1,.84,.66));cam((4,52,DK+160),(0,-460,DK+104),40,3.,520)
if n==3:                                                                  # he hangs outside
    R=FM.world('sea',q=q);R.update(id=0,t0=0,D=2);u=FM.person(R,'daniel','torn',[(-1,dict(head=(.02,.06,-.16),bin=1.1,bout=.5,wide=1.3,jaw=.30,gx=.03,breath=.8))],at=(16,163,-52,0),k=False,seed=3);u(.4);H=[FM.hand('him','hook',(x,152.5,DK+102.2),(yaw,-1,.22),(0,.22,1),x<20,'shirt',elbow=(x*1.05,176,DK+76)) for x,yaw in((39,.10),(-8,-.08))];lamp((-70,10,-10),(16,160,-55),34,170000,(1,.87,.74));cam((-26,56,-60),(26,160,-60),48,2.4,110)
shoot('/tmp/th%d.png'%n)
