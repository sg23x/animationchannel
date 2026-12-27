import cv2,sys;from look import *;import eyes as E,hair as HH
H=np.load('head.npz')
def skin():
    sk=mat('skin',(.58,.33,.215),.46,Subsurface_Weight=.20,Subsurface_Scale=1.0,Specular_IOR_Level=.42);N=sk.node_tree.nodes;L=sk.node_tree.links.new;b=N['Principled BSDF'];b.inputs['Subsurface Radius'].default_value=(1.0,.32,.16)
    a=N.new('ShaderNodeAttribute');a.attribute_name='tint';L(a.outputs['Color'],b.inputs['Base Color']);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=7;n.inputs['Detail'].default_value=6;tc=N.new('ShaderNodeAttribute');tc.attribute_name='rest';L(tc.outputs['Vector'],n.inputs['Vector']);u=N.new('ShaderNodeBump');u.inputs['Strength'].default_value=.16;u.inputs['Distance'].default_value=.05;L(n.outputs[0],u.inputs['Height']);L(u.outputs[0],b.inputs['Normal']);return sk
def tint(o,H):
    v,l=H['v'],H['lip'];x,y,z=np.abs(v[:,0]),v[:,1],v[:,2];c=np.tile(np.float32([.56,.325,.215]),(len(v),1));w=lambda a:a[:,None]
    red=np.exp(-(((x-3.9)/2.2)**2+((z+3.2)/1.7)**2))*(y<-2)+.8*np.exp(-((v[:,0]/1.1)**2+((z+3.6)/1.1)**2))*(y<-7)+.9*(x>6.7)*np.exp(-((z+1)/3)**2);c=c*(1-w(red)*.42)+np.float32([.60,.215,.14])*w(red)*.42
    b=HH.sm((-4.4-z)/2)*(y<2)*(z>-13)*HH.sm((13+z)/2);c=c*(1-w(b)*.20)+np.float32([.25,.19,.17])*w(b)*.20
    rs=np.random.RandomState(1);sc=(sum(HH.hairline(v+q) for q in rs.normal(0,.42,(24,3))-[0,-.25,.35])/24)[:,None]**1.4*.78;c=c*(1-sc)+np.float32([.045,.026,.018])*sc
    e=np.exp(-(((x-3.1)/1.9)**2+((z+.1)/1.15)**2))*(y<-3);c=c*(1-w(e)*.28)+np.float32([.36,.17,.13])*w(e)*.28
    k=np.clip((.16-l)/.16,0,1)*(y<-5.8);c=c*(1-w(k)*.75)+np.float32([.47,.17,.135])*w(k)*.75
    a=o.data.color_attributes.new('tint','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.c_[c,np.ones(len(c))].astype(np.float32).ravel())
def daniel():
    o=add('head',H['v'],H['f'],skin());tint(o,H);E.eyes();m=HH.hair_mat();P,_=HH.comb(H);HH.curves('hair',P,.021,.006,m);d=HH.hair_mat(.80,.4,.42,.15)
    for s in(1,-1): HH.curves('brow',HH.brows(H,s),.015,.004,d);HH.curves('lash',HH.lashes(s),.017,.004,d);HH.curves('lash2',HH.lashes(s,False,50),.010,.003,d)
    HH.curves('stub',HH.stubble(H),.0075,.004,d);return o
if __name__=='__main__':
    s=scene(620,700,14);s.world.node_tree.nodes['Background'].inputs[0].default_value=(.13,.17,.25,1);daniel();lamp((-50,-60,38),(0,0,0),30,85000,(1,.88,.74));lamp((55,40,30),(0,0,2),18,110000,(1,.62,.36));lamp((40,-70,0),(0,0,0),40,12000,(.6,.75,1));I=[]
    for a in(0,.62,1.5)[:int(sys.argv[1]) if len(sys.argv)>1 else 3]: cam((math.sin(a)*95,-math.cos(a)*95,-1),(0,0,-.8),92);shoot('/tmp/b3/x.png');I.append(cv2.imread('/tmp/b3/x.png'))
    cv2.imwrite('/tmp/b3/v.png',np.hstack(I))
