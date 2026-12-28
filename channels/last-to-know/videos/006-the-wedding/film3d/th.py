import film as FM;FM.load();from film import *
H=FM.Hand((0,0,0),np.eye(3),FM.FX['flat'],FM.TH['flat'],1.,1.,.05,True)
(v,f),(nv,nf)=H.build(.25)
G=FM.Hand((0,0,0),np.eye(3),FM.FX['grip'],FM.TH['grip'],1.,1.,.05,True).build(.25);print('grip nails z',G[1][0].mean(0),G[0][0].min(0))
import numpy as np
# nails centroids by connected comp: use far |y|
i=nv[:,0].argsort();print('nail y at smallest x',nv[i[:20]].mean(0),'others',nv[i[-20:]].mean(0))
for r in(True,False): M=FM.frame((0,-1,0),(0,0,1),r);print(r,'thumb world',(nv[i[:20]].mean(0)@M.T))
