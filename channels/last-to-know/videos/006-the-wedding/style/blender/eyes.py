"""eyeballs: white, iris with fibres, pupil, a clear cornea"""
import numpy as np,bpy
from look import *
from daniel import EYE,ER
def ball(n=64,m=48,r=ER):
    a=np.linspace(0,np.pi,m)[:,None];b=np.linspace(0,2*np.pi,n,endpoint=False)[None];v=np.stack([(np.sin(a)*np.cos(b)),-np.cos(a)*np.ones_like(b),np.sin(a)*np.sin(b)],-1).reshape(-1,3)*r;i,j=np.meshgrid(np.arange(m-1),np.arange(n),indexing='ij');f=np.stack([i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j],-1).reshape(-1,4);return v,f
def eye_mat(iris=(.055,.17,.23),rim=(.012,.03,.045)):
    m=bpy.data.materials.new('eye');m.use_nodes=True;nt=m.node_tree;N=nt.nodes;b=N['Principled BSDF'];L=nt.links.new
    tc=N.new('ShaderNodeAttribute');tc.attribute_name='rest';sp=N.new('ShaderNodeSeparateXYZ');L(tc.outputs['Vector'],sp.inputs[0])
    ln=N.new('ShaderNodeVectorMath');ln.operation='LENGTH';cb=N.new('ShaderNodeCombineXYZ');L(sp.outputs[0],cb.inputs[0]);L(sp.outputs[2],cb.inputs[1]);L(cb.outputs[0],ln.inputs[0])
    at=N.new('ShaderNodeMath');at.operation='ARCTAN2';L(sp.outputs[0],at.inputs[0]);L(sp.outputs[2],at.inputs[1]);nc=N.new('ShaderNodeCombineXYZ');mu=N.new('ShaderNodeMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=9;L(at.outputs[0],mu.inputs[0]);L(mu.outputs[0],nc.inputs[0]);L(ln.outputs['Value'],nc.inputs[1]);no=N.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=1.6;no.inputs['Detail'].default_value=3;L(nc.outputs[0],no.inputs['Vector'])
    ir=N.new('ShaderNodeValToRGB');e=ir.color_ramp.elements;e[0].position=.30;e[0].color=(*[c*.45 for c in iris],1);e[1].position=.72;e[1].color=(*[min(1,c*2.3) for c in iris],1);L(no.outputs[0],ir.inputs[0])
    def ramp(st,out):
        r=N.new('ShaderNodeValToRGB');q=r.color_ramp;q.elements[0].position,q.elements[0].color=st[0][0],(*[st[0][1]]*3,1);q.elements[1].position,q.elements[1].color=st[-1][0],(*[st[-1][1]]*3,1)
        for p,c in st[1:-1]: x=q.elements.new(p);x.color=(c,c,c,1)
        L(ln.outputs['Value'],r.inputs[0]);return r.outputs[0]
    def mix(a,b_,f):
        x=N.new('ShaderNodeMix');x.data_type='RGBA';L(f,x.inputs[0])
        for k,v in((6,a),(7,b_)):
            if isinstance(v,tuple): x.inputs[k].default_value=(*v,1)
            else: L(v,x.inputs[k])
        return x.outputs[2]
    c=mix(ir.outputs[0],rim,ramp([(.56,0),(.71,1)],0));c=mix((.004,.004,.006),c,ramp([(.27,0),(.31,1)],0));c=mix(c,(.80,.76,.73),ramp([(.74,0),(.80,1)],0));L(c,b.inputs['Base Color']);b.inputs['Roughness'].default_value=.28;b.inputs['Coat Weight'].default_value=1;b.inputs['Coat Roughness'].default_value=.015;b.inputs['Subsurface Weight'].default_value=.08;b.inputs['Subsurface Radius'].default_value=(.4,.15,.1);return m
def eyes():
    v,f=ball();r=np.hypot(v[:,0],v[:,2]);fr=v[:,1]<0;v[:,1]-=np.where(fr,.15*np.clip(1-(r/.8)**2,0,1)**.7,0);M=eye_mat();O=[]
    for s in(1,-1): o=add('eye',v,f,M);o.location=(s*EYE[0],EYE[1],EYE[2]);O.append(o)
    return O
