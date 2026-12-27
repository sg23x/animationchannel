"""the photo Maya sends: laughing on the beach, the ring on her thumb"""
import film as FM,beach as BE;from look import *;import numpy as np
FM.load();s=FM.scene(720,820,64);S3=FM.S3;S3.light(sea=False,sunaz=-60,sunh=14);b=BE.Beach();x,y=70,860;z=b.z(x,y)+150
R=dict(id=0,t0=0,D=2);u=FM.person(R,'maya','green',[(-1,dict(head=(-.06,.16,.10),smile=1.35,corner=.45,jaw=.20,squint=.55,lift=.35,bin=.3,bout=.35,gx=.02))],at=(x,y,z,0),k=False);u(.5);lamp((x-90,y-110,z+50),(x,y,z),60,230000,(1,.86,.72))
w=np.array([x+17,y-17,z-15.]);FM.hand('maya','thumb',w,(-.80,-.15,.42),(.45,-.35,.80),True,'bare',elbow=(x+26,y-4,z-42))
H=FM.Hand((0,0,0),np.eye(3),FM.FX['thumb'],FM.TH['thumb'],.86,.88,.05,False);M=FM.frame((-.80,-.15,.42),(.45,-.35,.80),True);J=[w+M@np.array(j) for j in H.T[0]];p=J[2]*.55+J[3]*.45 if len(J)>3 else J[-1];d=J[3]-J[2];r=FM.B.Ring(1.22);q=mathutils.Vector(d).to_track_quat('Y','Z').to_euler();r.at(tuple(p),q)
rs=np.random.RandomState(2);sm_=bpy.data.materials['sand'];hv=np.empty(len(u.p.o['head'][0].data.vertices)*3,np.float32);u.p.o['head'][0].data.vertices.foreach_get('co',hv);hv=hv.reshape(-1,3);c=hv[(hv[:,1]<y-3)&(hv[:,2]<z+2)&(hv[:,2]>z-9)];
for k in range(260): a=c[rs.randint(len(c))];o=FM.W.box((0,0,0),(.13,.13,.13),FM.mat('gr',(.62,.46,.30),.8) if k==0 else bpy.data.materials['gr'],.03) if k==0 else S3.inst(g0,(0,0,0),sc=rs.uniform(.5,1.5));g0=o if k==0 else g0;o.location=tuple(a+[0,-.05,0])
cam((x-14,y-92,z+3),(x+5,y,z-7),46,2.,88);shoot('/tmp/wed/pics/selfie.png')
