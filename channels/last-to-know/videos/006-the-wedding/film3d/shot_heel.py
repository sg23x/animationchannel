"""her heel, close: it lifts, or it comes down again"""
import numpy as np,film as FM
from look import *;import props as PR,world as W
from play import spring
def heel(R,up):
    (a,fa),(b,fb)=PR.shoe();M=mat('satin',(.80,.76,.70),.30,Sheen_Weight=.3,Coat_Weight=.15);S=mat('leg',(.66,.40,.29),.45,Subsurface_Weight=.2,Subsurface_Scale=.6);B=[];X,Y=-4,-76
    for dx,dy in((0,0),(-3.5,12)): B.append((add('shoe',a,fa,M),add('foot',b,fb,S),a,b,dx,dy))
    v,f,p=PR.hem();L=PR.lace('hemlace',1.,9.);h=add('hem',v,f,L);q=h.data.attributes.new('pat','FLOAT_VECTOR','POINT');q.data.foreach_set('vector',p.astype(np.float32).ravel());T=np.arange(0,5,1/240);s=spring(np.where(T<.35,0. if up else 1.,1. if up else 0.)[:,None],[0. if up else 1.],2.6 if up else 2.0,.55 if up else .75,1/240)[:,0];lamp((X-55,Y-90,W.DECK+60),(X,Y,W.DECK+8),26,52000,(1,.87,.74))
    def go(t):
        q=float(np.interp(t,T,s));an=.30*max(q,0)+.008*np.sin(t*9)*min(max(q,0),1)
        for i,(o,fo,v,w,dx,dy) in enumerate(B):
            for ob,p in((o,v),(fo,w)): r=PR.liftfoot(p,an if i==0 else .02*q).astype(np.float32)+np.float32([dx+X,dy+Y,W.DECK]);ob.data.vertices.foreach_set('co',r.ravel());ob.data.update()
        v,_,_=PR.hem(t,2.6*q);h.data.vertices.foreach_set('co',(v+[X,Y,W.DECK]).astype(np.float32).ravel());h.data.update()
    return go
